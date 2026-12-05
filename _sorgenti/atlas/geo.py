import json,sys,numpy as np
from PIL import Image,ImageDraw
S={x['id']:(x['x'],x['y']) for x in json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))['systems']}
def fit(cp):
    A=[];B=[]
    for k,(px,py) in cp.items():
        X,Y=S[k]; A.append([px,py,1]); B.append([X,Y])
    A=np.array(A);B=np.array(B); M,res,_,_=np.linalg.lstsq(A,B,rcond=None)
    err=np.abs(A@M-B).max(1); return M,dict(zip(cp,err.round(1)))
def inv(M,X,Y):
    Mi=np.linalg.inv(np.vstack([M.T,[0,0,1]])); v=Mi@[X,Y,1]; return v[0],v[1]
def overlay(img,M,out,ids,polys=()):
    im=Image.open(img).convert('RGB'); d=ImageDraw.Draw(im)
    for k in ids:
        if k not in S: continue
        x,y=inv(M,*S[k]); d.ellipse([x-5,y-5,x+5,y+5],outline=(0,255,255),width=2); d.text((x+6,y-6),k,fill=(0,255,255))
    for p,c in polys: d.line(p+[p[0]],fill=c,width=3)
    im.save(out)
def tohm(M,poly): return [tuple(np.round(np.array([x,y,1])@M,1)) for x,y in poly]
