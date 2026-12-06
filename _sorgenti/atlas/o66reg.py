import sys,numpy as np;sys.path.insert(0,'/home/claude/build/atlas/seg')
from reg import S
from scipy.interpolate import RBFInterpolator
CP={'saleucami':(641,293),'kashyyyk':(459,402),'tatooine':(573,882),'toydaria':(597,529),'nal-hutta':(625,551),'varl':(667,519),'teth':(765,558),'gamorr':(725,710),'ryloth':(600,941),'nar-kaaga':(623,641),'bothawui':(567,711),'rishi':(639,765),'boz-pity':(624,371),'klatooine':(668,343),'tund':(797,309),'excarga':(707,870),'rothana':(728,795),'circumtore':(621,575),'lannik':(561,641),
 'coruscant':(121,408),'cato-neimoidia':(270,505),'alderaan':(212,415),'abregado':(123,630),'utapau':(268,1103),'dagobah':(241,1072),'felucia':(602,145),'mygeeto':(87,123),'mustafar':(229,1098),'gyndine':(348,566),'umbara':(411,424),'nanth-ri':(498,557),'daalang':(526,593)}
CP={k:v for k,v in CP.items() if k in S}
P=np.array(list(CP.values()),float); Q=np.array([S[k] for k in CP],float)
def make(sm=20,P=P,Q=Q): return RBFInterpolator(P,Q,kernel='thin_plate_spline',smoothing=sm,degree=1)
if __name__=='__main__':
    print(len(CP))
    for sm in [0,20,100,400]:
        e=[]
        for i in range(len(P)):
            m=np.ones(len(P),bool);m[i]=0
            e.append(np.linalg.norm(make(sm,P[m],Q[m])(P[i:i+1])[0]-Q[i]))
        e=np.array(e);print(sm,np.round(np.median(e),1),np.round(e.max(),1),[list(CP)[j] for j in np.argsort(e)[-3:]])
