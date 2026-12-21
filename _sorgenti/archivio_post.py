"""Aggiunge l'Archivio Galattico (archivio.css / archivio.js) alla pagina costruita. Idempotente."""
import re, sys, os
p = sys.argv[1]
d = os.path.dirname(os.path.abspath(__file__))
s = open(p).read()
css = open(os.path.join(d, 'archivio.css')).read()
js = open(os.path.join(d, 'archivio.js')).read()
s = re.sub(r'<style id="archcss">.*?</style>', '', s, flags=re.S)
s = re.sub(r'/\*ARCH>\*/.*?/\*<ARCH\*/', '', s, flags=re.S)
s = s.replace('</head>', '<style id="archcss">' + css + '</style></head>', 1)
a = s.index("addEventListener('hashchange',show);show();")
b = s.index('\n}\n', a)
s = s[:b] + '\n/*ARCH>*/' + js + '/*<ARCH*/' + s[b:]

# timeline: niente sovrapposizioni. Telefono: se ci sono gruppi, un evento per riga, ancorato alla sua data, dal lato con più spazio.
# Computer: un gruppo con etichette laterali che coprirebbe l'evento vicino si fonde con esso.
o = "cl.push([z])});\n    let h=46"
if o in s:
    js = r"""cl.push([z])});
    if(cl.some(g=>g.length>1)){const WW=vis==='vm'?300:600;let out='',y=16;const fl=cl.flat(),all=[...fl.filter(z=>z.f<=.5).sort((p,q)=>q.f-p.f),...fl.filter(z=>z.f>.5).sort((p,q)=>p.f-q.f)];all.forEach((z,r)=>{const x=+X(z.f),rt=z.f<=.5,sp=(rt?(100-x):x)/100*WW-16,lw=z.o.e[1].length*6+z.o.e[2].length*5.2,ln=Math.max(1,Math.ceil(lw/Math.max(60,sp)));
      out+=`<i class="tl2-k ${vis}" style="left:${x}%;height:${y}px"></i><i class="tl2-h ${vis}" style="left:${rt?x:x-2}%;width:2%;top:${y}px"></i><span class="tl2-e2 ${vis} tw" style="${rt?`left:calc(${x}% + 10px)`:`right:calc(${(100-x).toFixed(2)}% + 10px)`};top:${y}px;max-width:calc(${(rt?100-x:x).toFixed(2)}% - 14px);text-align:${rt?'left':'right'}"><b>${esc(z.o.e[1])}</b> ${esc(z.o.e[2])}</span>`;
      y+=Math.max(20,ln*12+8)});return {out,h:y+6}}
    if(false){const lw=z=>z.e[1].length*6.6+z.e[2].length*6.1+14,ex=g=>{const tl=g[0].f>.42;const m=Math.max(...g.map(z=>lw(z.o)));return tl?[g[0].px-12-m,g[g.length-1].px]:[g[0].px,g[g.length-1].px+12+m]},ed=g=>g.length===1?[g[0].px-g[0].w/2,g[0].px+g[0].w/2]:ex(g);let ch=true;while(ch){ch=false;for(let i=0;i<cl.length-1;i++){const a=ed(cl[i]),b=ed(cl[i+1]);if(a[1]+8>b[0]){cl.splice(i,2,cl[i].concat(cl[i+1]));ch=true;break}}}}
    let h=46"""
    s = s.replace(o, js, 1)
    print('timeline ok')
s = s.replace('</style></head>', '.tl2-e2.tw{white-space:normal;transform:translateY(-6px)!important;line-height:1.2;background:var(--void);padding:0 3px;z-index:1}</style></head>', 1) if '.tl2-e2.tw' not in s else s
open(p, 'w').write(s)
print('archivio ok')
