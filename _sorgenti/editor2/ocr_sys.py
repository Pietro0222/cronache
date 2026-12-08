# Sistemi leggibili sulle carte delle fonti: OCR (tesseract) + confronto con i nomi e le posizioni di HOLOMAP
import sys,json,re,subprocess,difflib,unicodedata,numpy as np,cv2,csv,io
sys.path.insert(0,'/home/claude/build/atlas'); sys.path.insert(0,'/home/claude/build/atlas/seg'); sys.path.insert(0,'.')
from tps import fwd
import importlib.util
src=open('fonti.py').read(); MAPS=eval(src[src.find('MAPS={')+5:src.find('}\nOUT')+1],{'F':'/home/claude/fonti/essential-atlas/'})
SEG='/home/claude/build/atlas/seg/'
core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
def nz(t): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower())
NM={}
for x in core['systems']:
    for n in {x['name'],x.get('alias') or x['name']}:
        if len(nz(n))>=4: NM.setdefault(nz(n),[]).append(x)
KEYS=list(NM)
RES={}
for k,(tit,img,reg,aff) in MAPS.items():
    im=cv2.imread(img); h,w=im.shape[:2]; sc=max(1,3000/max(h,w))
    big=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
    words=[]
    for var in (cv2.cvtColor(big,cv2.COLOR_BGR2GRAY), 255-cv2.cvtColor(big,cv2.COLOR_BGR2GRAY)):
        cv2.imwrite('/tmp/ocr.png',var)
        out=subprocess.run(['tesseract','/tmp/ocr.png','-','--psm','11','tsv'],capture_output=True,text=True).stdout
        for r in csv.DictReader(io.StringIO(out),delimiter='\t',quoting=csv.QUOTE_NONE):
            t=(r.get('text') or '').strip()
            if t and float(r['conf'])>30: words.append((t,(int(r['left'])+int(r['width'])/2)/sc,(int(r['top'])+int(r['height'])/2)/sc,int(r['width'])/sc))
    f=fwd(reg,**({'sm':150} if reg=='swtor' else {}))
    A3=np.vstack([np.load(SEG+aff+'.npy'),[0,0,1]]) if aff else None
    def tomap(x,y):
        p=np.array([[x,y,1.]]); 
        if A3 is not None: p=p@A3.T
        return f(p[:,:2])[0]
    words.sort(key=lambda z:(round(z[2]/8),z[1]))
    found={}
    for i,(t,x,y,ww) in enumerate(words):
        cands=[(t,x,y)]
        for j in range(i+1,min(i+6,len(words))):  # parola successiva sulla stessa riga
            t2,x2,y2,w2=words[j]
            if abs(y2-y)<6 and 0<x2-x<ww+w2: cands.append((t+' '+t2,(x+x2)/2,y)); break
        for tt,cx,cy in cands:
            n=nz(tt)
            if len(n)<4: continue
            m=[n] if n in NM else difflib.get_close_matches(n,KEYS,1,.86 if len(n)>=6 else .95)
            if not m: continue
            p=tomap(cx,cy)
            best=min(NM[m[0]],key=lambda s:(s['x']-p[0])**2+(s['y']-p[1])**2)
            d=((best['x']-p[0])**2+(best['y']-p[1])**2)**.5
            if d<70: found[best['id']]=round(d)
    RES[k]=sorted(found); print(k,len(found),[core_id for core_id in sorted(found)][:40])
json.dump(RES,open('fonti_sys.json','w'))
