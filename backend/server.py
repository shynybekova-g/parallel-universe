"""Local HTTP server. No arbitrary client code execution; only bundled templates + validated numeric data."""
import os, sys, json, shutil, tempfile, subprocess, threading, secrets, time, signal, io, zipfile, pathlib, re, webbrowser, argparse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from validation import checked
from reports import make_report, make_zip
ROOT=pathlib.Path(__file__).resolve().parent.parent
PORT=8765
PUBLIC=os.environ.get("PU_PUBLIC")=="1"
SESSIONS={}; SESSION_LOCK=threading.Lock()
PUBLIC_HOST=os.environ.get("RENDER_EXTERNAL_HOSTNAME") or os.environ.get("PU_PUBLIC_HOST", "")
ENV_CACHE=None
ENV_LOCK=threading.Lock()
TEMPLATES=json.loads((ROOT/'backend/templates.json').read_text(encoding='utf-8'))
TOKEN=secrets.token_urlsafe(32); JOBS={}; LOCK=threading.Lock(); STOPPING=threading.Event()

def find(name,paths=()):
    exe=shutil.which(name)
    if exe:return exe
    for p in paths:
        p=pathlib.Path(p)
        if p.is_file():return str(p)
    return None

def _environment():
    pf=os.environ.get('ProgramFiles','C:/Program Files');pf86=os.environ.get('ProgramFiles(x86)','C:/Program Files (x86)')
    # Explicit paths can be configured without changing Windows PATH.
    def configured(key):
        value=os.environ.get(key,'').strip().strip('"')
        return pathlib.Path(value) if value else None
    roots=[pathlib.Path(x) for x in (pf,pf86,'C:/','C:/Program Files','C:/Program Files (x86)')]
    g_candidates=[configured('PU_GXX')]+[root/rel for root in roots for rel in ('CodeBlocks/MinGW/bin/g++.exe','Code::Blocks/MinGW/bin/g++.exe','CodeBlocks 25.03/MinGW/bin/g++.exe','MinGW/bin/g++.exe','mingw64/bin/g++.exe','msys64/mingw64/bin/g++.exe','msys64/ucrt64/bin/g++.exe')]
    for root in roots[:2]:
        try:
            g_candidates.extend(root.glob('Code*/*/bin/g++.exe'))
        except OSError:pass
    g=next((str(p) for p in g_candidates if p and p.is_file()),None) or find('g++')
    mpi=find('mpiexec',[pathlib.Path(os.environ.get('MSMPI_BIN','').strip().strip('"'))/'mpiexec.exe',pathlib.Path(pf)/'Microsoft MPI/Bin/mpiexec.exe',pathlib.Path(pf86)/'Microsoft MPI/Bin/mpiexec.exe'])
    sdk_candidates=[configured('MSMPI_INC')]+[root/'Microsoft SDKs/MPI/Include' for root in roots[:2]]
    sdk=next((p for p in sdk_candidates if p and (p/'mpi.h').is_file()),None)
    target=None
    if g:
        try:target=subprocess.check_output([g,'-dumpmachine'],timeout=4,text=True,stderr=subprocess.DEVNULL).strip()
        except (OSError,subprocess.SubprocessError):pass
    arch='x64' if target and ('x86_64' in target or 'amd64' in target.lower()) else 'x86' if target and ('i686' in target or 'i386' in target) else None
    lib_candidates=[configured('MSMPI_LIB64' if arch=='x64' else 'MSMPI_LIB32')]+[root/f'Microsoft SDKs/MPI/Lib/{arch}' for root in roots[:2]] if arch else []
    lib=next((p/'msmpi.lib' for p in lib_candidates if p and (p/'msmpi.lib').is_file()),None)
    try:
        p=subprocess.run([sys.executable,'-c','from mpi4py import MPI; print(MPI.Get_library_version().splitlines()[0])'],capture_output=True,text=True,timeout=5)
        py=p.stdout.strip() if p.returncode==0 else None
    except (OSError,subprocess.SubprocessError):py=None
    mpicxx=find('mpic++') or find('mpicxx')
    pt4=next((str(pathlib.Path(x)) for x in ('C:/PT4Work',str(pathlib.Path(pf)/'PT4'),str(pathlib.Path(pf86)/'PT4')) if pathlib.Path(x).is_dir()),None)
    return {'Python':sys.executable,'g++':g,'Compiler target':target,'mpiexec':mpi,'mpi.h':str(sdk/'mpi.h') if sdk else None,'msmpi.lib':str(lib) if lib and lib.is_file() else None,'mpi4py / runtime':py,'mpic++':mpicxx,'PT4 path':pt4}

def environment():
    global ENV_CACHE
    with ENV_LOCK:
        if ENV_CACHE is None: ENV_CACHE=_environment()
        return ENV_CACHE

def issue_token():
    if not PUBLIC:return TOKEN
    with SESSION_LOCK:
        now=time.monotonic()
        for t,v in list(SESSIONS.items()):
            if now-v>86400:SESSIONS.pop(t,None)
        if len(SESSIONS)>=2048:SESSIONS.pop(next(iter(SESSIONS)))
        t=secrets.token_urlsafe(32);SESSIONS[t]=now;return t


def cpp_source(task,a):
    data='{'+','.join('{'+','.join(repr(v) for v in x)+'}' for x in a)+'}'
    return '''#define MSMPI_NO_SAL
#include <mpi.h>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cstddef>
#include <iostream>
#include <iomanip>
using namespace std;
int main(int argc,char** argv){
MPI_Init(&argc,&argv);
int r,n,typ=0;MPI_Comm w=MPI_COMM_WORLD;MPI_Status st;MPI_Comm_rank(w,&r);MPI_Comm_size(w,&n);vector<double> a,out;
vector<vector<double>> data='''+data+''';
if(n!=int(data.size())){MPI_Finalize();return 1;}a=data[r];
'''+TEMPLATES['C'][task]+'''
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;}
'''

def python_source(task,a):
    return '''from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size(); status=MPI.Status()
data='''+repr(a)+'''
if n!=len(data):raise SystemExit(1)
a=data[r];out=[]
'''+TEMPLATES['P'][task]+'''
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
'''

def kill_tree(proc):
    if proc.poll() is not None:return
    try:
        if os.name=='nt':subprocess.run(['taskkill','/PID',str(proc.pid),'/T','/F'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=5)
        else:os.killpg(proc.pid,signal.SIGKILL)
    except (OSError,subprocess.SubprocessError):
        try:proc.kill()
        except OSError:pass

def execute(j,cmd,cwd,timeout):
    if j['cancel'].is_set():raise InterruptedError('Stopped')
    env=os.environ.copy();env['PYTHONIOENCODING']='utf-8'
    if os.name!='nt':
        env['OMPI_MCA_rmaps_base_oversubscribe']='1';env['OMPI_MCA_mpi_yield_when_idle']='1';env['OMP_NUM_THREADS']='1';env['OPENBLAS_NUM_THREADS']='1'
        if not PUBLIC:env['OMPI_ALLOW_RUN_AS_ROOT']='1';env['OMPI_ALLOW_RUN_AS_ROOT_CONFIRM']='1'
    with open(pathlib.Path(cwd)/'stdout.log','w+b') as stdout,open(pathlib.Path(cwd)/'stderr.log','w+b') as stderr:
        kw={'creationflags':subprocess.CREATE_NEW_PROCESS_GROUP} if os.name=='nt' else {'start_new_session':True}
        p=subprocess.Popen(cmd,cwd=cwd,env=env,stdout=stdout,stderr=stderr,stdin=subprocess.DEVNULL,**kw);j['proc']=p
        start=time.monotonic()
        try:
            while p.poll() is None:
                if j['cancel'].is_set():kill_tree(p);raise InterruptedError('Stopped')
                if time.monotonic()-start>timeout:kill_tree(p);raise TimeoutError('Process timeout: possible deadlock or unavailable runtime')
                if os.fstat(stdout.fileno()).st_size+os.fstat(stderr.fileno()).st_size>2_000_000:kill_tree(p);raise RuntimeError('Output limit reached')
                time.sleep(.08)
            p.wait()
        finally:
            if p.poll() is None:kill_tree(p)
            p.wait()
            j['proc']=None
        stdout.seek(0);stderr.seek(0)
        return p.returncode,stdout.read(1_000_000).decode('utf-8',errors='replace'),stderr.read(1_000_000).decode('utf-8',errors='replace'),round(time.monotonic()-start,5)

def run_worker(j,task,language,n,a):
    try:
        env=environment();mpi=env['mpiexec']
        if not mpi:raise RuntimeError('mpiexec not recognized. MPI runtime серверде қолжетімсіз.')
        with tempfile.TemporaryDirectory(prefix='pu-mpi-') as td:
            td=pathlib.Path(td)
            if language=='python':
                if not env['mpi4py / runtime']:raise RuntimeError('Серверде mpi4py немесе MPI runtime табылмады.')
                p=td/'program.py';p.write_text(python_source(task,a),encoding='utf-8');cmd=[mpi,'-n',str(n),sys.executable,str(p)]
            else:
                p=td/'program.cpp';p.write_text(cpp_source(task,a),encoding='utf-8');exe=td/('program.exe' if os.name=='nt' else 'program')
                if os.name=='nt':
                    if not all(env[k] for k in ['g++','mpi.h','msmpi.lib']):raise RuntimeError('Missing: '+', '.join(k for k in ['g++','mpi.h','msmpi.lib'] if not env[k])+'; compiler target: '+str(env['Compiler target'])+'. See CHECK_ENVIRONMENT.bat / README.md.')
                    cmdc=[env['g++'],'-std=c++17','-O2','-I',str(pathlib.Path(env['mpi.h']).parent),str(p),env['msmpi.lib'],'-o',str(exe)]
                elif env['mpic++']:cmdc=[env['mpic++'],'-std=c++17','-O2',str(p),'-o',str(exe)]
                else:raise RuntimeError('mpic++ compiler wrapper not found.')
                code,out,err,elapsed=execute(j,cmdc,td,120 if PUBLIC else 30);j['compile']=out+err
                if code:raise RuntimeError('Compilation failed:\n'+out+err)
                cmd=[mpi,'-n',str(n),str(exe)]
            rc,out,err,seconds=execute(j,cmd,td,90 if PUBLIC else 25);j.update(stdout=out,stderr=(j.get('compile','')+'\n'+err).strip(),seconds=seconds,returncode=rc,status='success' if rc==0 else 'error')
    except InterruptedError as e:j.update(status='stopped',stderr=str(e))
    except Exception as e:j.update(status='error',stderr=str(e))

def bench_worker(j,n,repeat,scaling):
    rows=[]
    try:
        env=environment();mpi=env['mpiexec']
        if not mpi or not env['mpi4py / runtime']:raise RuntimeError('Native benchmark requires mpiexec and mpi4py.')
        with tempfile.TemporaryDirectory(prefix='pu-bench-') as td:
            for p in (1,2,4,8):
                if j['cancel'].is_set():raise InterruptedError('Stopped')
                size=n*p if scaling=='weak' else n
                try:
                    rc,out,err,_=execute(j,[mpi,'-n',str(p),sys.executable,str(ROOT/'backend/benchmark.py'),str(size),str(repeat)],td,90 if PUBLIC else 30)
                    if rc:raise RuntimeError(err or out or f'Exit {rc}')
                    row=json.loads(next(x for x in reversed(out.splitlines()) if x.startswith('{')))
                    if not row.get('correct') or row['seconds']<=0:raise RuntimeError('Unexpected numerical result or nonpositive elapsed time')
                    base=rows[0].get('seconds') if rows else row['seconds'];s=base/row['seconds'] if base else None
                    row.update(speedup=(s if scaling=='strong' else s*p) if s is not None else None,efficiency=(s/p if scaling=='strong' else s) if s is not None else None)
                    rows.append(row)
                except InterruptedError:raise
                except Exception as e:rows.append({'p':p,'n':size,'seconds':None,'error':str(e)[:2000]})
        j.update(status='success' if all(r.get('seconds') for r in rows) else 'partial',rows=rows)
    except InterruptedError as e:j.update(status='stopped',stderr=str(e),rows=rows)
    except Exception as e:j.update(status='error',stderr=str(e),rows=rows)

def start_job(fn,*args,owner=TOKEN):
    with LOCK:
        if any(x['status']=='running' for x in JOBS.values()):raise ValueError('Серверде басқа MPI жұмысы орындалуда. Аяқталған соң қайта іске қосыңыз.')
        while len(JOBS)>=24:del JOBS[next(iter(JOBS))]
        id=secrets.token_hex(12);j={'status':'running','stdout':'','stderr':'','cancel':threading.Event(),'proc':None,'owner':owner};JOBS[id]=j
    threading.Thread(target=fn,args=(j,*args),daemon=True).start();return id

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT/'web'),**kwargs)
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('Cache-Control','no-store');super().end_headers()
    def local(self):
        host=self.headers.get('Host','');origin=self.headers.get('Origin')
        if PUBLIC:
            allowed={f'127.0.0.1:{PORT}',f'localhost:{PORT}'}
            if PUBLIC_HOST:allowed.add(PUBLIC_HOST)
            if host not in allowed:return False
            return origin is None or origin==f'https://{PUBLIC_HOST}' or (host in {f'127.0.0.1:{PORT}',f'localhost:{PORT}'} and origin==f'http://{host}')
        return host in (f'127.0.0.1:{PORT}',f'localhost:{PORT}') and origin in (None,f'http://127.0.0.1:{PORT}',f'http://localhost:{PORT}')
    def auth(self):
        t=self.headers.get('X-PU-Token','')
        if PUBLIC:
            with SESSION_LOCK:
                if t in SESSIONS and time.monotonic()-SESSIONS[t]<86400:return t
            return None
        return TOKEN if secrets.compare_digest(t,TOKEN) else None
    def response(self,data,status=200,content_type='application/json; charset=utf-8'):
        if not isinstance(data,bytes):data=json.dumps(data,ensure_ascii=False).encode('utf-8')
        self.send_response(status);self.send_header('Content-Type',content_type);self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
    def do_GET(self):
        if urlparse(self.path).path=='/healthz':return self.response({'ok':True})
        if not self.local():return self.response({'error':'Local host only'},403)
        p=urlparse(self.path)
        try:
            if p.path=='/healthz':return self.response({'ok':True})
            if p.path=='/api/environment':
                env=environment();return self.response({'environment':{k:bool(v) for k,v in env.items()} if PUBLIC else env,'token':issue_token(),'public':PUBLIC})
            if p.path=='/api/job':
                j=JOBS.get(parse_qs(p.query).get('id',[''])[0]);j=j if j and (not PUBLIC or j['owner']==self.auth()) else None;return self.response({k:v for k,v in j.items() if k not in ('cancel','proc','owner')} if j else {'error':'Unknown job'},200 if j else 404)
            if p.path=='/api/benchmark-code':
                b=io.BytesIO();
                with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
                    for f in ['benchmark.py','benchmark.cpp']:z.write(ROOT/'backend'/f,f)
                return self.response(b.getvalue(),content_type='application/zip')
            if p.path.startswith('/api/'):return self.response({'error':'Unknown endpoint'},404)
            return super().do_GET()
        except (BrokenPipeError,ConnectionResetError):return
        except Exception as e:return self.response({'error':str(e)},500)
    def do_POST(self):
        owner=self.auth()
        if not self.local() or not owner:return self.response({'error':'Session authorization required'},403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=3_000_000:raise ValueError('Request too large or empty')
            d=json.loads(self.rfile.read(size));path=urlparse(self.path).path
            if path=='/api/run':
                task=checked(d['task'],d['n'],d['inputs']);language=d['language']
                if PUBLIC and d['n']>12:raise ValueError('Ортақ серверде 12 процеске дейін рұқсат.')
                if task not in TEMPLATES['C'] or language not in ('cpp','python'):raise ValueError('Unknown template/language')
                return self.response({'id':start_job(run_worker,task,language,d['n'],d['inputs'],owner=owner)})
            if path=='/api/benchmark':
                n,repeat,scaling=d['n'],d['repeat'],d['scaling'];
                if type(n)is not int or not 1<=n<=1_000_000 or type(repeat)is not int or not 2<=repeat<=9 or scaling not in ('strong','weak'):raise ValueError('Invalid N, repeat or scaling')
                return self.response({'id':start_job(bench_worker,n,repeat,scaling,owner=owner)})
            if path=='/api/stop':
                j=JOBS.get(d['id']);
                if j and j['owner']!=owner:j=None
                if j:j['cancel'].set()
                return self.response({'ok':bool(j)})
            if path=='/api/report':
                w=d['work'];checked(w['id'],w['n'],w['inputs']);
                if d['format']=='docx':return self.response(make_report(d),content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
                if d['format']=='zip':return self.response(make_zip(d),content_type='application/zip')
                raise ValueError('Unknown report format')
            if path=='/api/shutdown':
                if PUBLIC:return self.response({'error':'Disabled'},403)
                for j in JOBS.values():j['cancel'].set()
                self.response({'ok':True});threading.Thread(target=self.server.shutdown,daemon=True).start();return
            return self.response({'error':'Unknown endpoint'},404)
        except (ValueError,KeyError,TypeError,IndexError) as e:return self.response({'error':str(e)},400)
        except Exception as e:return self.response({'error':str(e)},500)

def main():
    global PORT
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');ap.add_argument('--no-browser',action='store_true');ap.add_argument('--port',type=int,default=8765);args=ap.parse_args();PORT=args.port
    if args.check:print(json.dumps(environment(),ensure_ascii=False,indent=2));return
    server=ThreadingHTTPServer(('0.0.0.0' if PUBLIC else '127.0.0.1',PORT),Handler);print(f'Parallel Universe: http://127.0.0.1:{PORT}',flush=True)
    if not args.no_browser and not PUBLIC:threading.Timer(.6,lambda:webbrowser.open(f'http://127.0.0.1:{PORT}')).start()
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:
        for j in JOBS.values():
            j['cancel'].set()
            if j.get('proc'):kill_tree(j['proc'])
        server.server_close()
if __name__=='__main__':main()
