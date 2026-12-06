# sovrappone le aree del sito (coordinate HOLOMAP) alla scansione dell'Atlas, con la registrazione a spline
import sys,json,cv2,numpy as np
sys.path.insert(0,'/home/claude/build/atlas')
from tps import inv
from shapely.geometry import Polygon,MultiPolygon
def polys(v):
    d=0;x=v
    while isinstance(x,list): x=x[0];d+=1
    return [v] if d==2 else v
def run(name,img,keys,out,src='/home/claude/build/atlas/retrace.json',extra=None,scale=1.0):
    R=json.load(open(src)); 
    if extra: R.update(extra)
    f=inv(name); im=cv2.imread(img)
    cols=[(0,255,255),(255,120,0),(0,255,0),(255,0,255),(255,255,255),(0,128,255)]
    for i,k in enumerate(keys):
        for p in polys(R[k]['poly']):
            q=f(np.array(p,float)).astype(np.int32)
            cv2.polylines(im,[q],True,cols[i%len(cols)],3,cv2.LINE_AA)
        cv2.putText(im,k,(20,40+30*i),cv2.FONT_HERSHEY_SIMPLEX,0.9,cols[i%len(cols)],2)
    if scale!=1: im=cv2.resize(im,None,fx=scale,fy=scale)
    cv2.imwrite(out,im)
if __name__=='__main__':
    run(sys.argv[1],sys.argv[2],sys.argv[3].split(','),sys.argv[4],scale=float(sys.argv[5]) if len(sys.argv)>5 else 1)
