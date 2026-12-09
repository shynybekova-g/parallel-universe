import sys, json, pathlib, unittest, subprocess, time, urllib.request, urllib.error, io, zipfile, ast
ROOT=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'backend'))
from validation import checked
from server import python_source, cpp_source
from reports import make_report, make_zip
class TestBackend(unittest.TestCase):
    def test_templates(self):
        files=list((ROOT/'examples').glob('*/example.json'));self.assertEqual(len(files),39)
        for f in files:
            e=json.loads(f.read_text());t=checked(e['task'],e['n'],e['inputs']);ast.parse(python_source(t,e['inputs']));self.assertIn('MPI_Init',cpp_source(t,e['inputs']));self.assertRaises(ValueError,checked,e['task'],e['n'],[])
    def test_validation(self):
        self.assertRaises(ValueError,checked,3,2,[[1.5],[2]]);self.assertRaises(ValueError,checked,3,2,[[True],[2]]);self.assertRaises(ValueError,checked,24,3,[[1],[2],[3]]);self.assertRaises(ValueError,checked,'SUM',2,[[1],['x']]);self.assertRaises(ValueError,checked,98,4,[[1],[2],[3],[4]])
    def test_reports(self):
        from docx import Document
        data={'title':'MPIBegin3 — Жұп және тақ рангтер','student':'Студент','group':'IT','statement':'Test','theory':'MPI','algorithm':'Rank → result','work':{'id':3,'n':2,'inputs':[[7],[2.5]],'outputs':[[14],[5]],'date':'2026-12-09','cpp':'int main() {\n\nreturn 0;\n}','python':'print(1)','pt4':'void Solve() {}','events':0}}
        blob=make_report(data);doc=Document(io.BytesIO(blob));self.assertEqual(len(doc.tables),1);self.assertIn('Ранг',doc.tables[0].cell(0,0).text);self.assertAlmostEqual(doc.sections[0].left_margin.cm,3,places=2)
        with zipfile.ZipFile(io.BytesIO(make_zip(data))) as z:self.assertIn('report.docx',z.namelist());self.assertIn('results.csv',z.namelist());self.assertIsNone(z.testzip())
    def test_http(self):
        port=18765;url=f'http://127.0.0.1:{port}/';server=subprocess.Popen([sys.executable,str(ROOT/'backend/server.py'),'--no-browser','--port',str(port)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            for _ in range(30):
                try:
                    with urllib.request.urlopen(url+'api/environment',timeout=2) as f:env=json.load(f)
                    break
                except OSError:time.sleep(.15)
            else:self.fail('Local server failed to start')
            self.assertIn('Python',env['environment']);token=env['token']
            with urllib.request.urlopen(url) as f:self.assertIn(b'Parallel Universe',f.read())
            def post(path,data,tok=token):return urllib.request.urlopen(urllib.request.Request(url+'api/'+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json','X-PU-Token':tok}),timeout=10)
            with self.assertRaises(urllib.error.HTTPError) as e:post('run',{'task':3,'n':2,'inputs':[[1],[2]],'language':'python'},'bad')
            self.assertEqual(e.exception.code,403)
            with self.assertRaises(urllib.error.HTTPError) as e:post('run',{'task':3,'n':2,'inputs':[[1.5],[2]],'language':'python'})
            self.assertEqual(e.exception.code,400)
            with post('run',{'task':3,'n':2,'inputs':[[7],[2]],'language':'python'}) as f:job=json.load(f)['id']
            for _ in range(60):
                with urllib.request.urlopen(url+'api/job?id='+job) as f:j=json.load(f)
                if j['status']!='running':break
                time.sleep(.2)
            self.assertNotEqual(j['status'],'running')
            if not env['environment']['mpiexec']:self.assertIn('mpiexec',j['stderr']);self.assertEqual(j['status'],'error')
            with post('shutdown',{}) as f:self.assertTrue(json.load(f)['ok'])
        finally:
            try:server.wait(timeout=5)
            except subprocess.TimeoutExpired:server.terminate();server.wait(timeout=5)
if __name__=='__main__':unittest.main(verbosity=2)
