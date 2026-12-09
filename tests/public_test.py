"""Public-mode API test (does not pretend native MPI is installed)."""
import os,sys,json,pathlib,subprocess,urllib.request,urllib.error,time,unittest
ROOT=pathlib.Path(__file__).resolve().parent.parent
class PublicTest(unittest.TestCase):
 def test_separate_sessions(self):
  port=18766; url=f'http://127.0.0.1:{port}/'; env=dict(os.environ,PU_PUBLIC='1',PU_PUBLIC_HOST='parallel.example.test');env.pop('RENDER_EXTERNAL_HOSTNAME',None)
  p=subprocess.Popen([sys.executable,str(ROOT/'backend/server.py'),'--no-browser','--port',str(port)],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  def req(path,token='',data=None,origin=None,host=None):
   headers={'X-PU-Token':token};
   if origin:headers['Origin']=origin
   if host:headers['Host']=host
   if data is not None:headers['Content-Type']='application/json'
   try:
    with urllib.request.urlopen(urllib.request.Request(url+path,headers=headers,data=None if data is None else json.dumps(data).encode()),timeout=8) as f:return f.status,json.load(f)
   except urllib.error.HTTPError as e:return e.code,json.load(e)
  try:
   for _ in range(40):
    try:
     if req('healthz')[0]==200:break
    except OSError:time.sleep(.1)
   else:self.fail('Server did not start')
   a=req('api/environment',host='parallel.example.test')[1];b=req('api/environment',host='parallel.example.test')[1];self.assertNotEqual(a['token'],b['token']);self.assertTrue(all(type(v) is bool for v in a['environment'].values()))
   self.assertEqual(req('api/environment',host='evil.example.test')[0],403)
   self.assertEqual(req('api/shutdown',a['token'],{},host='parallel.example.test')[0],403)
   task={'task':3,'n':2,'inputs':[[7],[2.5]],'language':'python'}
   self.assertEqual(req('api/run',a['token'],task,origin='https://evil.example.test',host='parallel.example.test')[0],403)
   status,j=req('api/run',a['token'],task,origin='https://parallel.example.test',host='parallel.example.test');self.assertEqual(status,200);j=j['id']
   self.assertEqual(req('api/job?id='+j,b['token'],host='parallel.example.test')[0],404)
   self.assertEqual(req('api/job?id='+j,host='parallel.example.test')[0],404)
   self.assertFalse(req('api/stop',b['token'],{'id':j},host='parallel.example.test')[1]['ok'])
   self.assertEqual(req('api/job?id='+j,a['token'],host='parallel.example.test')[0],200)
   for _ in range(80):
    res=req('api/job?id='+j,a['token'],host='parallel.example.test')[1]
    if res['status']!='running':break
    time.sleep(.1)
   if not a['environment']['mpiexec']:self.assertEqual(res['status'],'error');self.assertIn('MPI runtime',res['stderr']);self.assertEqual(res['stdout'],'')
  finally:
   p.terminate();p.wait(timeout=5)
if __name__=='__main__':unittest.main(verbosity=2)
