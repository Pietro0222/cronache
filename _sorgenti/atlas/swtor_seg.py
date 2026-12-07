# fotogrammi del video (fonti/swtor, fuori dal repo): maschere Impero/Repubblica -> poligoni HOLOMAP via TPS swtor
import json,numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
from skimage import measure
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
import tps
F=tps.fwd('swtor',sm=150)
K=2622/2576; CX,CY,R=1105*K,595*K,640*K
def masks(y):
    a=np.array(Image.open('/home/claude/fonti/swtor/%s.png'%y).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    H,W=r.shape; yy,xx=np.mgrid[:H,:W]; disk=((xx-CX)**2+(yy-CY)**2<R**2)&(xx<1760*K)
    red=(r>90)&(r>2*g)&(r>1.3*b)&disk
    blue=(b>120)&(b>1.4*r)&disk
    gold=(r>150)&(g>110)&(b<120)&(r>g)&disk
    out={}
    for k,m in [('red',red),('blue',blue),('gold',gold)]:
        m=nd.binary_closing(m,structure=np.ones((3,3)),iterations=6); m=nd.binary_fill_holes(m); m=nd.binary_opening(m,iterations=3)
        out[k]=m
    return out
def poly(m,minpx=400):
    lab,n=nd.label(m); ps=[]
    for i in range(1,n+1):
        mm=lab==i
        if mm.sum()<minpx: continue
        for c in measure.find_contours(np.pad(mm,1).astype(float),0.5):
            c=c[::3][:,::-1]-1; pts=F(c)
            p=Polygon(pts).buffer(0)
            if p.area>20: ps.append(p)
    u=unary_union(ps) if ps else Polygon()
    return u.simplify(1.5)
if __name__=='__main__':
    res={}
    for y in sys.argv[1:]:
        m=masks(y); res[y]={k:json.loads(json.dumps(poly(v).__geo_interface__)) for k,v in m.items()}
        print(y,{k:round(poly(v).area) for k,v in m.items()})
    json.dump(res,open('seg/swtor_polys.json','w'))
