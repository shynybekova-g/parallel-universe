"""Run on a machine/container with real Open MPI. Exits nonzero on failed results."""
import sys,pathlib,json,subprocess,tempfile,os,math
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'backend'))
from server import environment, cpp_source, python_source
from validation import checked

def rows(text):
    out={}
    for l in text.splitlines():
        if l.startswith('P') and ':' in l:
            k,v=l.split(':',1);out[int(k[1:])]=[float(x) for x in v.split()]
    return out

def main():
    e=environment();assert e['mpiexec'] and e['mpic++'] and e['mpi4py / runtime'],e
    values=[[2],[1.5],[4],[3.5]];expected={0:[4],1:[3],2:[8],3:[7]};task=checked(3,4,values)
    env=dict(os.environ,OMPI_MCA_rmaps_base_oversubscribe='1',OMPI_MCA_mpi_yield_when_idle='1')
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d);(p/'program.cpp').write_text(cpp_source(task,values));(p/'program.py').write_text(python_source(task,values));subprocess.run([e['mpic++'],'-std=c++17',str(p/'program.cpp'),'-o',str(p/'program')],check=True,timeout=120,env=env)
        for language,cmd in [('C++',[str(p/'program')]),('Python',[sys.executable,str(p/'program.py')])]:
            r=subprocess.run([e['mpiexec'],'-n','4',*cmd],capture_output=True,text=True,check=True,timeout=90,env=env);assert rows(r.stdout)==expected,(language,r.stdout,r.stderr);print(language+': actual MPIBegin3 passed\n'+r.stdout)
if __name__=='__main__':main()
