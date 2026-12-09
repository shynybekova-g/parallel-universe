"""Browser layout and no-fake-output checks; uses local assets, no native MPI assertions."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent.parent; web=root/'web'
html=(web/'index.html').read_text()
for f in ['catalog','engine','generator','knowledge','visual','app']:
 html=html.replace(f'<script src="{f}.js"></script>', '')
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+(web/'style.css').read_text()+'</style>')
html=html.replace('<body>','<body><script>const memory={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>memory[k]??null,setItem:(k,v)=>memory[k]=String(v)}});</script>')
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path=os.environ.get('PU_CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':950});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_default_timeout(3500);page.set_content(html)
 for f in ['catalog','engine','generator','knowledge','visual','app']:page.add_script_tag(content=(web/(f+'.js')).read_text())
 print(errors);page.wait_for_selector('.hero')
 for r in ['home','modules','theory','catalog','lab','cpp','python','pt4','visual','algorithms','reference','performance','quiz','assistant','history','reports','errors','progress','about']:
  page.evaluate('(x)=>{location.hash=x;render()}',r);assert page.locator('main h1').count() or page.locator('.hero').count(),r
 page.evaluate('location.hash="task/3";render()');page.fill('#rank0','7');page.click('[data-action=calculate]');assert 'Нақты нәтиже' in page.locator('#results').inner_text();assert '14' not in page.locator('#results').inner_text()
 page.click('[data-action="lang:cpp"]');page.click('[data-action=run]');page.wait_for_timeout(300);assert 'сервері қолжетімсіз' in page.locator('#toast').inner_text().lower();assert '14' not in page.locator('#results').inner_text()
 page.click('[data-action=saveWork]');assert not page.evaluate('profile().works.length');page.click('[data-action="lang:python"]');assert 'from mpi4py import MPI' in page.locator('#editor').input_value()
 page.evaluate('location.hash="catalog";render()');assert page.locator('.task').count()==100;page.select_option('#modFilter','2');page.select_option('#variantFilter','21');assert page.locator('.task').count()==8
 assert not errors,errors;print('PASS: 19 pages, catalog/variant filter, actual-only result and save guards, Python editor, no page errors.');b.close()
