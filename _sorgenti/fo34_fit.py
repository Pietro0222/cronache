import json,numpy as np
c=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
C={s['name']:(s['x'],s['y']) for s in c['systems']}
P={'Coruscant':(793,997),'Alderaan':(873,999),'Kashyyyk':(1068,1000),'Jakku':(620,1203),'Mon Calamari':(1372,799),'Lothal':(1386,816),
'Mandalore':(995,812),'Yavin':(1083,736),'Mygeeto':(733,680),'Dantooine':(828,635),'Belkadan':(829,487),'Csilla':(418,915),'Exegol':(412,849),
'Naboo':(1003,1433),'Ryloth':(1222,1477),'Kessel':(1340,1015),'Eadu':(1340,1034),'Hoth':(741,1553),'Bespin':(733,1540),'Mustafar':(775,1615),
'Utapau':(925,1633),'Dagobah':(897,1609),'Sullust':(868,1486),'Scarif':(1252,1355),'Kamino':(1245,1333),'Bakura':(515,1428),'Endor':(577,1441),
'Batuu':(548,1355),'Takodana':(668,1410),'Kijimi':(1216,898),'Taris':(950,805),'Dathomir':(967,759),'Polis Massa':(771,1672),'Tython':(793,1057),'Byss':(765,1117),'Kuat':(927,1044)}
ks=[k for k in P if k in C]
A=np.array([[P[k][0],P[k][1],1] for k in ks]);B=np.array([C[k] for k in ks])
for it in range(3):
  M,_,_,_=np.linalg.lstsq(A,B,rcond=None);R=np.linalg.norm(A@M-B,axis=1)
  print(round(np.median(R),1),[ (k,round(r)) for k,r in zip(ks,R) if r>15])
  keep=R<max(15,np.median(R)*3);A,B=A[keep],B[keep];ks=[k for k,kp in zip(ks,keep) if kp]
np.save('M.npy',M);print(M)
