# rimuove le frasi «impalcatura» dal sito costruito
P='/home/claude/cronache/index.html'
s=open(P).read()
REP=[
('<footer>Prototipo privato · Volume I completo; sommari dei Volumi II e III in bozza, con i capitoli II.4 e III.15.</footer>',''),
('.toc li span:after{content:" · in preparazione";opacity:.55;font-size:11px}',''),
("<em>${c[3]?'Legends · ':''}scritto</em>","${c[3]?'<em>Legends</em>':''}"),
("<em>${c[3]?'Legends · ':''}in preparazione</em>","${c[3]?'<em>Legends</em>':''}"),
("'<ol><li><span>Volume da scrivere</span></li></ol>'","''"),
("<section class=\"pt cut\"><h2><small>In fondo al volume</small>Frammenti dell'era</h2><div class=\"span\">Storie dell'era senza un momento preciso</div><p class=\"nfl\">Da definire mentre si scrivono i capitoli.</p></section>",''),
("(v.lg||v.pro?'':`<div class=\"sec\"><a href=\"#frammenti-${v.id}\">Frammenti dell'era</a></div>`)","''"),
('<a href="#frammenti">Frammenti</a><a href="#antologie">Antologie</a>',''),
('<span class="nx">In preparazione<b>I capitoli successivi</b></span>',''),
]
n=0
for a,b in REP:
    c=s.count(a)
    if c==0: print('MANCA:',a[:70])
    s=s.replace(a,b); n+=c
open(P,'w').write(s); print('impalcatura rimossa:',n)
