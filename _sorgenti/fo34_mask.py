import json,numpy as np,cv2
from scipy.interpolate import RBFInterpolator
from shapely.geometry import Polygon,mapping
from shapely.ops import unary_union
exec(open('fit.py').read().split('ks=[k for k')[0])
ks=[k for k in P if k in C and k!='Kamino']
src=np.array([P[k] for k in ks],float);dst=np.array([C[k] for k in ks],float)
tps=RBFInterpolator(src,dst,kernel='thin_plate_spline',smoothing=2.0)
a=cv2.imread('/mnt/user-data/uploads/8985c0e8-image.png')[:,:,::-1].astype(int)
R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]
red=((R>200)&(G<140)&(B<140)).astype(np.uint8)*255
blue=((B>200)&(R<140)&(G<170)).astype(np.uint8)*255
red[:300]=0;red[1850:]=0;blue[:300]=0;blue[1850:]=0  # titolo e legenda
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))
def polys(m,minpx):
  m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
  cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  out=[]
  for c_ in cs:
    if cv2.contourArea(c_)<minpx: continue
    pts=c_[:,0,:].astype(float);w=tps(pts)
    out.append(Polygon(w).buffer(0))
  return unary_union(out)
FO=polys(red,1500);NR=polys(blue,1500)
print(FO.area,NR.area,FO.bounds)
json.dump({'fo':mapping(FO),'nr':mapping(NR)},open('/home/claude/build/fo34.json','w'))
