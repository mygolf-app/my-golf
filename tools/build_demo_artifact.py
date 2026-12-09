"""Builds the files of the Claude artifact "My Golf · Demo" from this repo.
Run from the repo root:  python3 tools/build_demo_artifact.py
Output: _demo_artifact/ (index.html, app.html, demo.js, courses.json) -> publish those 4 files to the artifact."""
import os,shutil
o='_demo_artifact';os.makedirs(o,exist_ok=True)
d=open('demo.html').read().replace('src="./?demo=1&framed=1"','src="app.html"')
open(f'{o}/index.html','w').write(d)
s=open('index.html').read()
s=s.replace('<script>window.DEMO=','<script>window.FORCE_DEMO=1;window.DEMO=',1)
assert 'FORCE_DEMO=1' in s
open(f'{o}/app.html','w').write(s)
for f in ['demo.js','courses.json']: shutil.copy(f,f'{o}/{f}')
print('ok',os.listdir(o))
