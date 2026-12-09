# Zona mista come una valle: l'azzurro della Frontiera (il mare) entra dal lato in cui la zona tocca la Frontiera
# e si spegne salendo verso il giallo pieno (le montagne). Intensità t = d_giallo / (d_giallo + d_mare).
import numpy as np
from scipy import ndimage
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import vectorized
from skimage import measure
def livelli(I,C,R,N=10,res=1.5):
    if I.is_empty: return [],[]
    x0,y0,x1,y1=R.buffer(18).bounds
    xs=np.arange(x0,x1,res); ys=np.arange(y0,y1,res); X,Y=np.meshgrid(xs,ys)
    inC=vectorized.contains(C.buffer(0.5),X,Y)
    inR=vectorized.contains(R.buffer(-0.5),X,Y)
    dC=ndimage.distance_transform_edt(~inC)*res
    dS=ndimage.distance_transform_edt(inR)*res      # distanza dal fuori della Repubblica (la Frontiera, il mare)
    t=dC/(dC+dS+1e-9)
    t=ndimage.gaussian_filter(t,sigma=14)   # niente pieghe scure al centro della valle
    t=np.where(inC,0,np.where(~inR,1,t))
    ya,az=[],[]
    for k in range(1,N+1):
        lv=k/(N+1)
        for arr,dst in ((t,az),(1-t,ya)):
            cs=measure.find_contours(np.pad(arr,1,constant_values=0),lv)
            ps=[]
            for c in cs:
                if len(c)<4: continue
                pts=[(x0+(j-1)*res,y0+(i-1)*res) for i,j in c]
                p=Polygon(pts).buffer(0)
                if not p.is_empty: ps.append(p)
            # anelli annidati: pari/dispari
            g=Polygon()
            for p in sorted(ps,key=lambda q:-q.area): g=g.symmetric_difference(p)
            g=g.intersection(R.buffer(12)).simplify(0.7).buffer(0)
            dst.append(g)
    return ya,az
