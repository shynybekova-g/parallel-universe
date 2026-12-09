"""DOCX report via python-docx; user input is text, not executed."""
import io, json, csv, zipfile, base64, re
from pathlib import Path

def make_report(data):
    from docx import Document
    from docx.shared import Cm, Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    d=Document();s=d.sections[0];s.left_margin=Cm(3);s.right_margin=s.top_margin=s.bottom_margin=Cm(2);s.page_width=Cm(21);s.page_height=Cm(29.7)
    for name in ('Normal','Heading 1','Heading 2','Title','Caption'):
        st=d.styles[name];st.font.name='Times New Roman';st.font.size=Pt(12 if name=='Caption' else 14);st.paragraph_format.line_spacing=1;st.paragraph_format.space_after=Pt(4);st.paragraph_format.space_before=Pt(4)
    d.styles['Normal'].paragraph_format.first_line_indent=Cm(1.25)
    def para(t,center=False):
        p=d.add_paragraph(str(t));
        if center:p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Cm(0)
        return p
    def head(t):d.add_heading(t,1)
    def code(t):
        for line in str(t).splitlines():
            p=d.add_paragraph(line);p.paragraph_format.first_line_indent=Cm(0);p.paragraph_format.space_after=Pt(0);p.paragraph_format.space_before=Pt(0);run=p.runs[0] if p.runs else p.add_run(' ');run.font.name='Times New Roman';run.font.size=Pt(14)
    w=data['work'];name=str(data.get('title','MPI'))
    for _ in range(8):para('')
    para('Parallel Universe',True).runs[0].bold=True;para('Зертханалық жұмыс',True);para(name,True);para('Студент: '+str(data.get('student','')),True);para('Тобы: '+str(data.get('group','')),True);para(str(w.get('date','')),True);d.add_page_break()
    head('Мазмұны');p=d.add_paragraph();field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'TOC \\o "1-2" \\h \\z \\u');p._p.append(field);para('Word: мазмұнды жаңарту үшін Ctrl+A, F9.');d.add_page_break()
    head('Жұмыстың мақсаты');para('MPI технологиясы арқылы '+name+' тапсырмасын зерттеу.')
    head('Теориялық мәліметтер');para(data.get('theory',''))
    head('Тапсырманың шарты');para(data.get('statement',''))
    head('Алгоритм');para(data.get('algorithm',''))
    head('Бастапқы деректер және MPI нәтижесі');para('Процесс саны: '+str(w['n'])+'. Нақты MPI орындауының сақталған деректері.')
    t=d.add_table(rows=1,cols=3);t.style='Table Grid'
    for i,txt in enumerate(('Ранг','Кіріс','MPI нәтижесі')):t.rows[0].cells[i].text=txt
    for i,(a,b) in enumerate(zip(w['inputs'],w['outputs'])):
        cells=t.add_row().cells
        for c,x in zip(cells,[f'P{i}',json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False)]):c.text=x
    head('Нақты орындау нәтижесі');native=w.get('native');para('Орындалмаған немесе сақталмаған.' if not native else 'Күйі: '+str(native.get('status'))+'; эталонмен сәйкестігі: '+str(native.get('match')))
    if native: code(str(native.get('stdout',''))+'\n'+str(native.get('stderr','')))
    for i,(img,caption) in enumerate([(w.get('image'),'Сайттағы логикалық MPI визуализациясы'),(data.get('evidence'),'Пайдаланушы тіркеген PT4 скриншоты')],1):
        if isinstance(img,str) and re.match(r'^data:image/(png|jpeg);base64,',img):
            try:
                raw=base64.b64decode(img.split(',',1)[1],validate=True)
                if len(raw)>1000000:continue
                p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Cm(0);p.add_run().add_picture(io.BytesIO(raw),width=Cm(14));cap=para(f'Сурет {i} — {caption}',True);cap.style='Caption'
            except Exception:pass
    for title,key in [('C++ MPI коды','cpp'),('Python mpi4py коды','python'),('MPIBegin PT4 коды','pt4')]:
        if w.get(key):head(title);code(w[key])
    head('Қорытынды');para(f"{w['n']} процесс үшін {w.get('events',0)} логикалық хабар алгоритм схемасында көрсетілді. PT4 ресми тексерісі тек Taskbook ортасында орындалады.")
    d.add_page_break();head('Пайдаланылған әдебиеттер');para('Абрамян М. Э. Практикум по параллельному программированию с использованием технологии MPI. Ростов-на-Дону, 2011.');para('MPI Forum. MPI Standard. https://www.mpi-forum.org/');para('mpi4py documentation. https://mpi4py.readthedocs.io/')
    out=io.BytesIO();d.save(out);return out.getvalue()

def make_zip(data):
    w=data['work'];out=io.BytesIO();f=io.StringIO();wr=csv.writer(f);wr.writerow(['rank','input','mpi_output']);wr.writerows((i,json.dumps(a),json.dumps(b)) for i,(a,b) in enumerate(zip(w['inputs'],w['outputs'])))
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('report.docx',make_report(data));z.writestr('report.json',json.dumps(data,ensure_ascii=False,indent=2));z.writestr('results.csv',f.getvalue());z.writestr('program.cpp',w.get('cpp',''));z.writestr('program.py',w.get('python',''))
        if w.get('pt4'):z.writestr('PT4_Solve.cpp',w['pt4'])
    return out.getvalue()
