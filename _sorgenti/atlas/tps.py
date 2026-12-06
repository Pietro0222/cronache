# registrazione a spline (thin plate) di una carta dell'Atlas su HOLOMAP, con punti di controllo sui pianeti
import json,sys,numpy as np
sys.path.insert(0,'/home/claude/build/atlas/seg')
from reg import S
from scipy.interpolate import RBFInterpolator
def load(name):
    cp=json.load(open('/home/claude/build/atlas/cp/%s.json'%name)); cp={k:v for k,v in cp.items() if k in S}
    P=np.array(list(cp.values()),float); Q=np.array([S[k][:2] for k in cp],float); return cp,P,Q
def fwd(name,sm=30):
    cp,P,Q=load(name); return RBFInterpolator(P,Q,kernel='thin_plate_spline',smoothing=sm,degree=1)
def inv(name,sm=30,size=(2000,2000)):
    # inversa esatta della trasformazione diretta: griglia fitta di pixel mappata e interpolata all'indietro
    from scipy.interpolate import LinearNDInterpolator
    f=fwd(name,sm); xs,ys=np.meshgrid(np.arange(-200,size[0],8),np.arange(-200,size[1],8)); px=np.c_[xs.ravel(),ys.ravel()].astype(float)
    q=f(px); L=LinearNDInterpolator(q,px)
    return lambda pts: np.nan_to_num(L(np.asarray(pts,float)))
def loo(name,sm=30):
    cp,P,Q=load(name); e=[]
    for i in range(len(P)):
        m=np.ones(len(P),bool);m[i]=0
        f=RBFInterpolator(P[m],Q[m],kernel='thin_plate_spline',smoothing=sm,degree=1); e.append(np.linalg.norm(f(P[i:i+1])[0]-Q[i]))
    e=np.array(e); ks=list(cp)
    return np.median(e),[(ks[j],round(e[j],1)) for j in np.argsort(e)[-6:]]
if __name__=='__main__':
    cp,P,Q=load(sys.argv[1]); print(len(cp),'missing',[k for k in json.load(open('/home/claude/build/atlas/cp/%s.json'%sys.argv[1])) if k not in S])
    for sm in [0,30,150]: print(sm,loo(sys.argv[1],sm))
