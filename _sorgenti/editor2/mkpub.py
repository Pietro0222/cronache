# versione privata su Claude: editor + carte di Wookieepedia, video e di Pietro (escluse le scansioni di Warfare)
import json,shutil,os
s=open('index.html').read()
f=json.load(open('/home/claude/fonti/editor/fonti-editor.json'))
for k in ['alsakan','contispex']: f.pop(k,None)
s=s.replace('<script','<script>window.__DATI='+open('dati.json').read()+';</script><script',1)
s=s.replace('<script','<script>window.__FONTI='+json.dumps(f,separators=(',',':')).replace('</','<\\/')+';</script><script',1)
old="idb('readonly').then(t=>{if(t)try{useFonti(t,'salvate sul dispositivo')}catch(e){}})"
assert old in s
s=s.replace(old,"idb('readonly').then(t=>{try{if(t){const a=JSON.parse(t);useFonti(JSON.stringify(Object.assign({},window.__FONTI,a)),'con quelle del tuo file')}else useFonti(JSON.stringify(window.__FONTI),'incluse')}catch(e){}})",1)
s=s.replace("Scegli una volta il file fonti-editor.json: resta salvato solo su questo dispositivo e non viene caricato da nessuna parte.","Le carte di Wookieepedia sono già incluse. Le due di Warfare restano fuori: se le vuoi, scegli una volta il file fonti-editor.json, che resta solo su questo dispositivo.",1)
s=s.replace('Carte caricate (${src}): ${Object.keys(fonti).length}. Restano solo su questo dispositivo.','Carte sotto: ${Object.keys(fonti).length} (${src}).',1)
import glob
_m=sorted(glob.glob('/home/claude/cronache/_sorgenti/editor2/modifiche/*.json'))
_E={}
for f in _m: _E.update(json.load(open(f))['edits'])
s=s.replace('<script','<script>window.__SALVATE='+json.dumps({'v':1,'edits':_E},separators=(',',':'))+';</script><script',1)
os.makedirs('/home/claude/edpub',exist_ok=True)
open('/home/claude/edpub/index.html','w').write(s); shutil.copy('dati.json','/home/claude/edpub/dati.json')
