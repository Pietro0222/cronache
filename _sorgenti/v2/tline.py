# frontespizio: descrizione e date colorate; linea del tempo nell'intestazione dei capitoli
_old_card="<span class=\"s\">${esc(v.a)}</span><span class=\"st\">${v.lg?`Legends · <b>${v.parts[0].ch.filter(c=>c[2]).length}</b> capitoli`:v.parts?`Sommario in bozza · <b>${written(v)}</b> su ${total(v)} capitoli`:'In preparazione'}</span>"
_new_card="<span class=\"s\">${esc(VDESC[v.id]||'')}</span><span class=\"st\">${esc(VDATE[v.id]||v.a)}</span>"
if _old_card in s: s=s.replace(_old_card,_new_card,1)
else: print('CARD frontespizio non trovata')
_vd='''const VDESC={prologo:'La nascita della galassia, i mondi della Forza, i primi popoli e i primi viaggi fra le stelle.',vecchia:'La nascita dei Jedi e della Repubblica, le grandi rotte e i millenni di guerre contro i Sith.',alta:"L'età d'oro: la Frontiera, i Jedi pionieri, il Sentiero della Mano Aperta e la guerra contro i Nihil.",caduta:"Il secolo che porta da una Repubblica in crisi alle Guerre dei Cloni e all'Ordine 66.",impero:"L'Impero di Palpatine, la caccia ai Jedi e i primi semi della ribellione.",ribellione:"L'Alleanza Ribelle, la Morte Nera e la guerra fino alla battaglia di Endor.",nuova:"La Nuova Repubblica, i resti dell'Impero e una pace fragile.",ordine:'Il Primo Ordine, la Resistenza e la guerra che riapre il conflitto fra Jedi e Sith.',jedi:'Dopo Exegol: una galassia da ricostruire e un nuovo Ordine Jedi.'};
const VDATE={prologo:'Dalle origini al 25.000 BBY circa',vecchia:'c. 25.000 – 501 BBY'};
'''
s=s.replace("$('#vols').innerHTML=",_vd+"$('#vols').innerHTML=",1)
s=s.replace(".vc.wip{opacity:.62}.vc.wip .st{color:var(--ink-dim)}",".vc.wip{opacity:.62}",1)
_tl_js=r'''
/* pulsanti di capitolo sopra «Fuori dagli archivi» */
document.querySelectorAll('article.chap .body').forEach(b=>{const p=b.querySelector('.pager'),o=b.querySelector('.oob');if(p&&o)o.parentNode.insertBefore(p,o)});
/* linea del tempo nell'intestazione dei capitoli */
(()=>{const VS=VOLS.filter(v=>!v.lg);
 const pos=(v,sl)=>{const all=[];(v.parts||[]).forEach(p=>(p.ch||[]).forEach(c=>all.push(c[2]||'')));const i=all.indexOf(sl);return i<0?.5:(i+.5)/all.length};
 document.querySelectorAll('article.chap .chead .cl').forEach(cl=>{const sec=cl.closest('section');if(!sec)return;const sl=sec.id.replace(/^v-/,'');const ch=CH[sl];if(!ch)return;
  const cur=VS.find(v=>v.id===ch.v);if(!cur)return;const dd=sec.querySelector('.meta2 dd');const dt=dd?dd.textContent.trim():'';
  const segs=VS.map(v=>{const on=v.id===cur.id;return `<a class="tl-s${on?' on':''}" href="#${v.parts?'volume-'+v.id:'frontespizio'}" style="--c:${v.c}" title="${esc((v.pro?'Prologo':'Volume '+v.n)+' · '+v.t+' · '+(VDATE[v.id]||v.a))}"><i></i><b>${v.pro?'P':v.n}</b>${on?`<span class="tl-m" style="left:${(pos(v,sl)*100).toFixed(1)}%"></span>`:''}</a>`}).join('');
  const nav=document.createElement('div');nav.className='tline';nav.setAttribute('aria-label','Posizione nella storia');
  nav.innerHTML=`<div class="lab">Nella storia</div><div class="tl-bar">${segs}</div><div class="tl-cap"><span style="color:${cur.c}">${esc(cur.t)}</span>${dt?' · '+esc(dt):''}</div>`;
  cl.appendChild(nav)})})();
'''
s=s.replace("/* pagina di volume */\nconst renderVol",_tl_js+"\n/* pagina di volume */\nconst renderVol",1)
_tl_css='''
.tline{margin-top:22px;max-width:640px}
.tl-bar{display:flex;gap:3px;margin-top:10px}
.tl-s{position:relative;flex:1;display:block;text-decoration:none;padding-top:14px}
.tl-s i{position:absolute;left:0;right:0;top:0;height:6px;background:var(--c);opacity:.28;border-radius:1px;transition:opacity .2s}
.tl-s:hover i{opacity:.6}
.tl-s.on i{opacity:1;box-shadow:0 0 10px color-mix(in srgb,var(--c) 70%,transparent)}
.tl-s b{display:block;font:600 10px/1 var(--f-d);letter-spacing:.08em;color:var(--ink-dim);text-align:center}
.tl-s.on b{color:var(--c)}
.tl-m{position:absolute;top:-4px;width:2px;height:14px;margin-left:-1px;background:#eafaff;box-shadow:0 0 8px #eafaff;border-radius:1px}
.tl-cap{margin-top:8px;font:500 12px/1.4 var(--f-d);letter-spacing:.06em;color:var(--ink-dim)}
'''
s=s.replace("/* pagina di volume */\n.volhead",_tl_css+"/* pagina di volume */\n.volhead",1)
