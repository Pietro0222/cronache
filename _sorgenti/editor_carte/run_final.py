exec(open('final.py').read())
E=loadE();OUT={}
for i,ch in enumerate(caps):
    o,l,m,D=stato(i,E)
    l=smooth(l,o,D)
    L=[(f,m[f][0],m[f][1],l[f]) for f in reversed(o) if not l[f].is_empty]
    OUT[ch]=pulisci_capitolo(L); print(i,ch,flush=True)
pickle.dump(OUT,open('/tmp/pre_cont.pkl','wb'))
# continuità: schegge che cambiano padrone per un capitolo solo tornano come prima
def owner_fix(prev,cur,th=30):
    P={f:g for f,n,c,g in prev}; Cd={f:g for f,n,c,g in cur}
    tot=0;give={};back={}
    for f in list(Cd):
        if f not in P: continue
        add=sdiff(Cd[f],P[f]); rem=sdiff(P[f],Cd[f])
        sa=[q for q in getattr(add,'geoms',[add]) if q.geom_type=='Polygon' and 0<q.area<th]
        sr=[q for q in getattr(rem,'geoms',[rem]) if q.geom_type=='Polygon' and 0<q.area<th]
        if sa: give[f]=unary_union(sa)
        if sr: back[f]=unary_union(sr)
        tot+=len(sa)+len(sr)
    for f,u in give.items():
        Cd[f]=sdiff(Cd[f],u)
        for k in P:
            if k!=f and k in Cd: Cd[k]=Cd[k].union(P[k].intersection(u))
    for f,u in back.items():
        for k in Cd:
            if k!=f: Cd[k]=sdiff(Cd[k],u)
        Cd[f]=Cd[f].union(u)
    return [(f,n,c,Cd[f].buffer(0)) for f,n,c,g in cur],tot
resets={ci['mandalore-grande'],ci['guerra-civile-jedi'],ci['frontiera']}
n=0
for i in range(1,len(caps)):
    if i in resets: continue
    OUT[caps[i]],t=owner_fix(OUT[caps[i-1]],OUT[caps[i]]); n+=t; print('c',i,t,flush=True)
print('schegge riallineate',n)
pickle.dump(OUT,open('/home/claude/evo/finale_editor.pkl','wb'))
