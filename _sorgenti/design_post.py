import os
# Grafica rinnovata di Cronache della Galassia (Pietro, 13 dicembre 2026): stesso archivio olografico, più leggibile e d'impatto.
# Si applica alla fine, dopo ritocchi_post.py: python3 design_post.py [index]
import sys,re
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/cronache/index.html'
s=open(F).read()
s=re.sub(r'<style id="d2">.*?</style>\n?','',s,flags=re.S);s=re.sub(r'<script id="d2js">.*?</script>\n?','',s,flags=re.S)
CSS=r'''
:root{--f-r:'Chakra Petch','IBM Plex Sans',system-ui,sans-serif}
.body p,.cl .pres,.lead,.nfb p,.lgb p,.box p,.front p.d,.vc .s{font-family:var(--f-r)}
.body p{line-height:1.8;font-size:17.5px;max-width:60ch}
/* barra in alto: pulsanti su una riga */
.home,.lgbtn{white-space:nowrap;display:inline-flex;align-items:center}
.lgbtn{flex:none}
.brand{white-space:nowrap;flex:none}
.crumb{display:block!important;flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:right}
.crumb span{display:inline}
@media (max-width:1279px){.crumb{display:none!important}}
/* carta dell'intestazione: punti dimezzati, nomi più piccoli del 20% */
.map svg a .pin{r:2.3}
.map svg a:hover .pin{r:3.5}
.map svg a text{font-size:10.4px!important;stroke-width:3.5px!important}
/* frontespizio: volumi in griglia 3x3 da tablet in su */
@media (min-width:700px){.vols{grid-template-columns:repeat(3,minmax(0,1fr))}}
/* GRAFICA 2 — stesso archivio olografico; ritocchi di navigazione e leggibilità (Pietro, 13 dicembre 2026). */
#prog{position:fixed;left:0;top:0;height:2px;width:0;z-index:30;background:var(--era,#6fd9ff);box-shadow:0 0 10px var(--era,#6fd9ff);transition:width .1s linear}
.toc .vol:not([open])>summary{color:var(--ink-dim)}
.toc .vol[open]{padding-bottom:8px;margin-bottom:8px;border-bottom:1px solid var(--line)}
.body h3{font:600 18px/1.3 var(--f-d);color:#eafaff;margin:30px 0 10px}
.pager a{padding:16px 18px;background:rgba(6,18,28,.55)}
.pager b{font:600 17px/1.3 var(--f-d)}
@media (max-width:900px){
  .top{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:10px}
  .menu{font:0/0 a;width:40px;height:36px;padding:0;position:relative;border:1px solid var(--line)}
  .menu:before{content:"";position:absolute;left:11px;right:11px;top:12px;height:2px;background:var(--ink);box-shadow:0 5px var(--ink),0 10px var(--ink)}
  .brand{font-size:14px;letter-spacing:.08em;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .lgbtn{margin-left:0;padding:7px 9px}
}
@media (max-width:560px){.lgbtn{font-size:0;gap:0;padding:0;width:48px;height:36px;justify-content:center;overflow:visible}.lgbtn:before{flex:none}}
/* DISPOSIZIONE PER DISPOSITIVO (Pietro, 13 dicembre 2026)
   pc >=1280: sommario fisso, testo, note a margine · tablet orizzontale 1024-1279: sommario a scomparsa, note a margine
   tablet verticale 700-1023: sommario a scomparsa, intestazione su due colonne, note a richiesta · telefono <700: una colonna, note a richiesta */
@media (max-width:1279px){
  .shell{grid-template-columns:minmax(0,1fr)}
  nav.toc{position:fixed;top:0;left:0;bottom:0;width:min(360px,88vw);z-index:40;background:#040a12;transform:translateX(-102%);transition:transform .25s;height:auto;padding-top:70px}
  body.open nav.toc{transform:none;box-shadow:20px 0 60px rgba(0,0,0,.6)}
  body.open .shell{z-index:41}
  body.open main{opacity:.45;transition:opacity .2s}
  .top{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto;gap:14px;z-index:45;align-items:center}
  .brand{white-space:nowrap}
  .menu{display:inline-block;font:0/0 a;width:40px;height:36px;padding:0;position:relative;border:1px solid var(--line)}
  .menu:before{content:"";position:absolute;left:11px;right:11px;top:12px;height:2px;background:var(--ink);box-shadow:0 5px var(--ink),0 10px var(--ink)}
  .crumb{display:flex;min-width:0;overflow:hidden;white-space:nowrap;flex-wrap:nowrap}
  .lgbtn{margin-left:0}
  main{padding:34px clamp(20px,4vw,56px) 80px}
  .chap{max-width:none}
}
@media (max-width:1023px){
  .home{display:none}
  .top{grid-template-columns:auto minmax(0,1fr) auto}
  .brand{text-align:center}
  .chead{grid-template-columns:minmax(0,1fr) minmax(0,300px);gap:28px}
  .cr .map,.cr .meta2{max-width:none;width:100%}
}
@media (max-width:699px){
  .chead{grid-template-columns:minmax(0,1fr);gap:22px}
  .cr{max-width:460px;width:100%;margin:0 auto}
  .cr .map{max-width:none;margin:0}
  .chead h1{font-size:clamp(32px,9vw,44px)}
  .cl .pres{font-size:17px}
  .body p{font-size:17px;line-height:1.75}
  .pager{grid-template-columns:1fr}
  .vols{grid-template-columns:1fr}
}
/* nota a richiesta (tablet verticale e telefono) */
#notepop{position:fixed;left:50%;bottom:16px;transform:translate(-50%,calc(100% + 30px));width:min(560px,calc(100vw - 24px));z-index:50;padding:16px 46px 18px 18px;background:#06121c;border:1px solid var(--line);border-left:3px solid var(--era,#6fd9ff);box-shadow:0 18px 50px rgba(0,0,0,.6);font:15px/1.55 var(--f-t);color:var(--ink);transition:transform .22s ease}
#notepop.on{transform:translate(-50%,0)}
#notepop b{display:block;font:600 16px/1.3 var(--f-d);color:#eafaff;margin-bottom:4px}
#notepop button{position:absolute;right:8px;top:8px;width:32px;height:32px;font:400 22px/1 var(--f-d);color:var(--ink-dim)}
/* note: sempre a richiesta, nessuna colonna a lato; i termini spiegati si riconoscono dal colore, senza sottolineatura */
.body{padding-right:0}
.body .note{display:none!important}
.nm,.nm:hover{border-bottom:0!important;text-decoration:none!important;cursor:pointer;color:#f2fbff;font-weight:500;padding-bottom:1px;background:linear-gradient(color-mix(in srgb,var(--era) 55%,transparent),color-mix(in srgb,var(--era) 55%,transparent)) bottom/100% 1px no-repeat;box-shadow:0 6px 6px -7px color-mix(in srgb,var(--era) 60%,transparent);transition:box-shadow .2s,background-color .2s}
.nm:hover,.nm.act{background-image:linear-gradient(var(--era),var(--era));box-shadow:0 7px 8px -7px var(--era)}
@media (min-width:1024px){
  #notepop{position:absolute;left:0;bottom:auto;top:0;transform:none;width:320px;opacity:0;visibility:hidden;transition:opacity .15s;padding:14px 40px 14px 16px;font-size:14px}
  #notepop.on{transform:none;opacity:1;visibility:visible}
}
/* pagina di volume: fascicoli dell'Archivio Storico Galattico, uno per parte */
#v-volume .vband,#v-volume .parts.vt{display:none!important}
.dz{--l:color-mix(in srgb,var(--era) 40%,transparent);margin:30px 0 0;max-width:1060px}
.dz .hd{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:8px 2px 10px;margin-bottom:22px;border-bottom:1px solid var(--l);font:700 11.5px 'Saira Condensed',var(--f-d);letter-spacing:.16em;color:color-mix(in srgb,var(--era) 70%,#cfe);text-transform:uppercase}
.dz .hd u{text-decoration:none;font:400 12px 'AurebeshCanon',sans-serif;letter-spacing:.08em;opacity:.55;white-space:nowrap}
.dz .gr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px 18px}
.dz .w{position:relative;margin-top:14px;display:flex;flex-direction:column}
.dz .w .tab{position:absolute;left:0;top:auto;bottom:calc(100% - 1px);z-index:2;padding:4px 22px 5px 12px;font:800 11px 'Saira Condensed',var(--f-d);letter-spacing:.14em;text-transform:uppercase;color:#06101e;background:var(--era);clip-path:polygon(0 0,calc(100% - 12px) 0,100% 100%,0 100%)}
.dz a{position:relative;display:flex;flex-direction:column;flex:1;padding:18px 20px 16px;text-decoration:none;color:inherit;border:1px solid var(--l);
 background:repeating-linear-gradient(0deg,transparent 0 23px,color-mix(in srgb,var(--era) 5%,transparent) 23px 24px),linear-gradient(180deg,color-mix(in srgb,var(--era) 13%,transparent),color-mix(in srgb,var(--era) 3%,transparent));
 clip-path:polygon(0 0,100% 0,100% calc(100% - 16px),calc(100% - 16px) 100%,0 100%);transition:border-color .2s,box-shadow .25s,filter .25s}
.dz a .cd{display:flex;justify-content:space-between;gap:8px;font:600 10.5px 'Saira Condensed',var(--f-d);letter-spacing:.14em;color:#6f8399;text-transform:uppercase;padding-bottom:9px;margin-bottom:12px;border-bottom:1px dashed color-mix(in srgb,var(--era) 30%,transparent)}
.dz a .cd b{color:var(--era);font-weight:700}
.dz .t{font:700 23px/1.1 'Saira Condensed',var(--f-d);color:#fff;text-transform:uppercase;letter-spacing:.02em}
.dz .au{font:400 11px 'AurebeshCanon',sans-serif;text-transform:uppercase;color:var(--era);opacity:.5;margin:5px 0 8px;letter-spacing:.05em;overflow:hidden;white-space:nowrap;text-overflow:clip}
.dz .s{font:600 13px 'Saira Condensed',var(--f-d);color:#8B9EB2;letter-spacing:.06em}
.dz p{margin:10px 0 14px;font:400 14px/1.6 var(--f-r,'Chakra Petch');color:#C9D6E5;max-width:none}
.dz .go{display:flex;justify-content:space-between;align-items:center;margin-top:auto;padding-top:10px;border-top:1px solid color-mix(in srgb,var(--era) 18%,transparent);font:700 11.5px 'Saira Condensed',var(--f-d);letter-spacing:.14em;color:var(--era);text-transform:uppercase}
.dz .go i{font-style:normal;font-weight:600;color:#6f8399;letter-spacing:.1em}
.dz a:hover,.dz a:focus-visible{border-color:color-mix(in srgb,var(--era) 88%,#fff 12%);box-shadow:inset 0 0 14px color-mix(in srgb,var(--era) 18%,transparent);filter:drop-shadow(0 0 8px color-mix(in srgb,var(--era) 45%,transparent));outline:none}
@media (max-width:1100px){.dz .gr{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:699px){.dz .gr{grid-template-columns:1fr}.dz .hd u{display:none}}
/* Legends in oro */
:root{--lg:#e6b84a}
/* Legends: paragrafi in riquadro con intestazione «L · LEGENDS» e riga laterale; frasi evidenziate con bollo L */
.lgp{position:relative;margin:26px 0 22px -16px!important;padding:42px 20px 14px 20px!important;border:1px solid color-mix(in srgb,var(--lg) 25%,transparent)!important;border-left:2px solid var(--lg)!important;clip-path:polygon(0 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%);background:linear-gradient(90deg,color-mix(in srgb,var(--lg) 11%,transparent),transparent 60%);color:var(--ink)!important}
.lgp:before{content:"L";position:absolute;left:20px;top:11px;width:22px;height:22px;display:grid;place-items:center;font:800 13px 'Saira Condensed',var(--f-d);color:#1a1203;background:var(--lg);border-radius:4px}
.lgp:after{content:"LEGENDS";position:absolute;left:50px;top:15px;font:800 11px 'Saira Condensed',var(--f-d);letter-spacing:.2em;color:var(--lg)}
.lgi{color:inherit!important;background:color-mix(in srgb,var(--lg) 14%,transparent);border-radius:5px;padding:2px 5px}
.lgi.lb{margin-left:.3em}.lgi.la{margin-right:.3em}
.lgi:before{content:"L";display:inline-block;margin-right:6px;width:14px;height:14px;line-height:14px;text-align:center;font:800 9px 'Saira Condensed',var(--f-d);color:#1a1203;background:var(--lg);border-radius:3px;vertical-align:2px}
@media (max-width:699px){.lgp{margin-left:0!important;padding:40px 14px 12px!important}.lgp:before{left:14px}.lgp:after{left:44px}}
/* 1. caratteri armonizzati: Saira Condensed per sommario ed etichette; capitolo attivo nel colore del volume */
.toc h3,.toc summary,.toc .sec a,.toc li a,.toc a,.view .k,.lab,.crumb,.crumb *,.home,.lgbtn,.tline .lab,.cap2 .lb{font-family:'Saira Condensed',var(--f-d)!important}
.toc h3{font-weight:800!important;font-size:12px!important;letter-spacing:.2em!important}
.toc details.vol>summary{font-weight:700!important;font-size:15px!important;letter-spacing:.06em!important;text-transform:uppercase}
.toc details.part>summary{font-weight:700!important;font-size:13px!important;letter-spacing:.08em!important;text-transform:uppercase;color:var(--ink-dim)}
.toc .sec a{font-weight:600!important;font-size:14px!important;letter-spacing:.04em!important}
.toc li a{font-size:15px!important;font-weight:500!important;letter-spacing:.02em!important}
.toc li a data{font-weight:800;color:var(--c)}.toc li a data:after{content:'.'}
.toc li a[aria-current]{color:#fff!important;background:color-mix(in srgb,var(--c) 18%,transparent)!important;box-shadow:inset 2px 0 0 var(--c)!important;border-color:transparent!important}
.view .k{font-weight:700!important;font-size:13px!important;letter-spacing:.18em!important}
.lab{font-weight:700!important;font-size:12px!important;letter-spacing:.18em!important}
/* 2. «In questo capitolo» come scheda d'archivio */
.cidx{position:relative;margin-top:22px;padding:14px 18px 10px;border:1px solid color-mix(in srgb,var(--era) 35%,transparent);border-left:2px solid var(--era);background:linear-gradient(90deg,color-mix(in srgb,var(--era) 10%,transparent),transparent 70%);clip-path:polygon(0 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%)}
.cidx .lab{display:flex;justify-content:space-between;gap:10px;font:800 11px 'Saira Condensed',var(--f-d)!important;letter-spacing:.18em!important;color:var(--era)!important;text-transform:uppercase;padding-bottom:8px;margin-bottom:4px;border-bottom:1px dashed color-mix(in srgb,var(--era) 30%,transparent)}

.cidx ol li{border:0!important}
.cidx ol li a{font:500 16px var(--f-r)!important;padding:7px 0!important;border-bottom:1px solid rgba(148,178,206,.08)!important}
.cidx ol li:last-child a{border-bottom:0!important}
.cidx ol li a i{display:inline-grid!important;place-items:center;flex:none;width:24px;height:20px;margin-right:12px;font:800 12px 'Saira Condensed',var(--f-d)!important;font-style:normal;color:#06101e!important;background:var(--era);border-radius:3px}

/* 4. registro delle fonti */
.oob{position:relative;padding:44px 22px 18px!important;border:1px solid color-mix(in srgb,var(--era) 35%,transparent)!important;border-left:2px solid var(--era)!important;background:repeating-linear-gradient(0deg,transparent 0 23px,color-mix(in srgb,var(--era) 4%,transparent) 23px 24px),linear-gradient(180deg,color-mix(in srgb,var(--era) 10%,transparent),transparent)!important;clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%)}
.oob>.k{position:absolute!important;left:0;top:0;margin:0!important;padding:6px 26px 5px 14px!important;font:800 11px 'Saira Condensed',var(--f-d)!important;letter-spacing:.18em!important;color:#06101e!important;background:var(--era);clip-path:polygon(0 0,calc(100% - 12px) 0,100% 100%,0 100%);text-transform:uppercase}
.oob>.k:after{content:" · Registro delle fonti"}
.oob h3{font:800 12px 'Saira Condensed',var(--f-d)!important;letter-spacing:.18em!important;text-transform:uppercase;color:var(--era)!important;padding-bottom:7px;border-bottom:1px dashed color-mix(in srgb,var(--era) 30%,transparent);margin:16px 0 10px!important}
.oob .watch li{display:block;position:relative;padding-left:28px;margin:7px 0}
.oob .watch li:before{box-sizing:border-box;padding-top:.5px;content:"C";position:absolute;left:0;top:2px;display:grid;place-items:center;width:18px;height:18px;font:800 11px 'Saira Condensed',var(--f-d);color:#06101e;background:var(--era);border-radius:4px}
.oob .watch li.lgonly:before{content:"L";background:var(--lg)}
.oob .src,.oob .watch li,.oob .watch a,.oob .lgsrc{font-family:var(--f-r)!important}.oob .src{font-size:13.5px!important;color:#9fb0c3!important}.oob .watch a{font-size:15px!important}
/* 5. note d'archivio */
#notepop{border:1px solid color-mix(in srgb,var(--era) 45%,transparent)!important;border-left:2px solid var(--era)!important;border-radius:0!important;background:linear-gradient(90deg,color-mix(in srgb,var(--era) 14%,#060b14),#060b14 70%)!important;clip-path:polygon(0 0,100% 0,100% calc(100% - 10px),calc(100% - 10px) 100%,0 100%);padding:34px 40px 14px 16px!important}
#notepop:before{content:"Nota d'archivio";position:absolute;left:16px;top:11px;font:800 10.5px 'Saira Condensed',var(--f-d);letter-spacing:.18em;text-transform:uppercase;color:var(--era)}
#notepop b{display:block;font:700 18px 'Saira Condensed',var(--f-d)!important;text-transform:uppercase;letter-spacing:.03em;color:#fff;margin-bottom:4px}
/* 7. ricerca nell'archivio */
.sx{display:flex;align-items:center;gap:8px;width:280px;height:34px;padding:0 10px;margin-left:auto;margin-right:12px;border:1px solid rgba(111,217,255,.28);background:rgba(10,16,27,.85);color:#7f92a6;cursor:text;clip-path:polygon(0 0,100% 0,100% calc(100% - 8px),calc(100% - 8px) 100%,0 100%);font:500 14px var(--f-r)}
.sx span{flex:1;text-align:left}.sx kbd{font:700 10.5px 'Saira Condensed',var(--f-d);letter-spacing:.1em;color:#7f92a6;border:1px solid rgba(111,217,255,.25);padding:1px 5px;border-radius:3px}
.sx svg,.sxb svg{flex:none}
.sx span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
@media (hover:none),(pointer:coarse){.sx kbd{display:none}}
@media (max-width:1100px){.sx{width:210px}}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
.lgbtn:before{background-image:radial-gradient(ellipse 18% 33% at 27% 50%,#9fb3c2 96%,transparent 100%)!important}
body.lg .lgbtn:before{background-image:radial-gradient(ellipse 18% 33% at 73% 50%,var(--lg) 96%,transparent 100%)!important}
html,body{-webkit-text-size-adjust:none!important;text-size-adjust:none!important}
@supports (height:100dvh){nav.toc{height:calc(100dvh / var(--zf,1) - 57px)!important}.chead>.cr{max-height:calc(100dvh / var(--zf,1) - 84px)!important}}
@media (max-height:500px) and (orientation:landscape){.sx{width:190px;height:32px;font-size:13px}}
.sxb{display:none;width:36px;height:36px;place-items:center;border:1px solid rgba(111,217,255,.3);background:none;cursor:pointer;padding:0}
#sxr{display:none;position:fixed;z-index:90;top:54px;right:150px;width:480px;max-height:min(70vh,640px);overflow:auto;border:1px solid rgba(111,217,255,.3);border-left:2px solid #6fd9ff;background:#060b14;box-shadow:0 18px 40px rgba(0,0,0,.55);padding:10px 0 12px}
#sxr.on{display:block}
#sxr input{display:block;width:calc(100% - 28px);margin:0 14px 6px;padding:9px 11px;border:1px solid rgba(111,217,255,.4);background:#0a111c;color:#fff;font:500 16px var(--f-r);outline:none;border-radius:0}
#sxr h4{margin:12px 14px 4px;font:800 10.5px 'Saira Condensed',var(--f-d);letter-spacing:.18em;text-transform:uppercase;color:#6fd9ff}
#sxr a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 10px;padding:7px 14px;text-decoration:none}
#sxr a b{font:500 15px var(--f-r);color:#e2eaf4}#sxr mark{background:rgba(111,217,255,.22);color:#fff;border-radius:2px}
#sxr a em{font:600 12px 'Saira Condensed',var(--f-d);color:#7f92a6;font-style:normal;letter-spacing:.06em;white-space:nowrap}
#sxr a small{grid-column:1/-1;font:400 13px/1.45 var(--f-r);color:#8B9EB2}
#sxr a.on,#sxr a:hover{background:color-mix(in srgb,#3B6FE0 18%,transparent);box-shadow:inset 3px 0 0 #3B6FE0}
#sxr .no{margin:10px 14px;font:400 14px var(--f-r);color:#8B9EB2}
#sxr .ft{margin:8px 14px 0;padding-top:8px;border-top:1px dashed rgba(111,217,255,.2);font:600 11px 'Saira Condensed',var(--f-d);letter-spacing:.12em;color:#6f8399;text-transform:uppercase}
@media (max-width:1279px){header.top{grid-template-columns:auto auto minmax(0,1fr) auto auto!important;column-gap:10px!important}header.top>*{grid-row:1!important}header.top .menu{grid-column:1!important}header.top .home{grid-column:2!important}header.top .brand{grid-column:3!important}.sx{display:none!important}.sxb{display:grid;grid-column:4!important}header.top .lgbtn{grid-column:5!important}#sxr{left:0;right:0;width:auto;top:var(--hh,56px);bottom:0;max-height:none;border-left:0;border-right:0}#sxr .ft{display:none}}
@media (max-width:699px){header.top .brand{font-size:12px!important;letter-spacing:.06em!important}header.top{column-gap:8px!important;padding-left:14px!important;padding-right:14px!important}}
@media (max-width:1023px){header.top{grid-template-columns:auto minmax(0,1fr) auto auto!important}header.top .brand{grid-column:2!important}.sxb{grid-column:3!important}header.top .lgbtn{grid-column:4!important}}
/* 3. capitolo precedente / successivo come schede d'archivio */
.pager{display:grid!important;grid-template-columns:1fr 1fr;gap:16px;border:0!important}
.pager a{display:block!important;padding:16px 22px!important;border:1px solid color-mix(in srgb,var(--era) 35%,transparent)!important;border-left:2px solid var(--era)!important;border-radius:0!important;background:linear-gradient(90deg,color-mix(in srgb,var(--era) 12%,transparent),transparent 75%)!important;clip-path:polygon(0 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%);font:700 12px 'Saira Condensed',var(--f-d)!important;letter-spacing:.16em!important;text-transform:uppercase;color:var(--era)!important;text-decoration:none;transition:box-shadow .2s,background .2s}
.pager a.nx{text-align:right;border-left:1px solid color-mix(in srgb,var(--era) 35%,transparent)!important;border-right:2px solid var(--era)!important;background:linear-gradient(270deg,color-mix(in srgb,var(--era) 12%,transparent),transparent 75%)!important;clip-path:polygon(0 0,100% 0,100% 100%,12px 100%,0 calc(100% - 12px))}
.pager a b{display:block;margin-top:6px;font:700 20px/1.15 'Saira Condensed',var(--f-d)!important;letter-spacing:.02em!important;color:#fff!important;text-transform:uppercase}
.pager a:hover{background:linear-gradient(90deg,color-mix(in srgb,var(--era) 22%,transparent),transparent 80%)!important}.pager a.nx:hover{background:linear-gradient(270deg,color-mix(in srgb,var(--era) 22%,transparent),transparent 80%)!important}
@media (max-width:699px){.pager{grid-template-columns:1fr;gap:10px}.pager a b{font-size:18px!important}}
/* 6. copertina: colore dell'era sullo sfondo dei riquadri */
.vc{background:linear-gradient(160deg,color-mix(in srgb,var(--c) 16%,transparent),color-mix(in srgb,var(--c) 3%,transparent) 70%)!important}
.vc{border-color:color-mix(in srgb,var(--c) 45%,transparent)!important;border-left-color:var(--c)!important}
/* date in un colore unico (argento), titoli di «Dove vederlo» e riquadri nel colore dell'era: l'oro resta solo alle Legends */
.body .dt{color:#e8eef6!important;text-shadow:0 0 10px rgba(200,220,245,.25)}
.yr,.meta2 dd a.yr{color:#e8eef6!important;border-bottom-color:rgba(232,238,246,.35)!important}
.oob ul.watch li{padding-left:0!important;margin:0!important}.oob ul.watch li:before{left:12px!important;top:50%!important;transform:translateY(-50%)}.oob ul.watch li:not(:has(a)){padding:9px 12px 9px 40px!important;color:#9fb0c3;border-bottom:1px solid rgba(148,178,206,.1)}.oob ul.watch a{display:flex!important;justify-content:space-between;align-items:center;gap:12px;padding:9px 12px 9px 40px!important;color:#e2eaf4!important;text-decoration:none;border-bottom:1px solid rgba(148,178,206,.1);transition:background .15s}.oob ul.watch a:after{content:"Timeline";flex:none;font:700 11px 'Saira Condensed',var(--f-d);letter-spacing:.16em;text-transform:uppercase;color:var(--era)}.oob ul.watch a:hover,.oob ul.watch a:focus-visible{background:color-mix(in srgb,var(--era) 16%,transparent);box-shadow:inset 3px 0 0 var(--era);outline:none}@media (max-width:699px){.oob ul.watch a:after{content:"";}}
.box{position:relative;padding:40px 22px 16px!important;border:1px solid color-mix(in srgb,var(--era) 35%,transparent)!important;border-left:2px solid var(--era)!important;border-radius:0!important;background:linear-gradient(90deg,color-mix(in srgb,var(--era) 10%,transparent),transparent 70%)!important;clip-path:polygon(0 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%)}
.box>.k{position:absolute!important;left:0;top:0;margin:0!important;padding:5px 26px 6px 14px!important;font:800 11px 'Saira Condensed',var(--f-d)!important;letter-spacing:.18em!important;color:#06101e!important;background:var(--era);clip-path:polygon(0 0,calc(100% - 12px) 0,100% 100%,0 100%);text-transform:uppercase}
.box h3{margin-top:0!important;font:700 21px 'Saira Condensed',var(--f-d)!important;text-transform:uppercase;letter-spacing:.02em!important;color:#fff!important}
/* 9. riprendi la lettura: dentro il riquadro del volume in cui ci si è fermati */
.vc .resume{display:flex;align-items:baseline;gap:8px;align-self:stretch;margin-top:4px;padding-top:9px;border-top:1px dashed color-mix(in srgb,var(--c) 40%,transparent);cursor:pointer;min-width:0}
.vc .resume i{flex:none;font:700 11px 'Saira Condensed',var(--f-d);letter-spacing:.14em;text-transform:uppercase;color:var(--c);font-style:normal}
.vc .resume b{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font:600 13px 'Saira Condensed',var(--f-d);text-transform:uppercase;letter-spacing:.04em;color:#c9d6e5}
.vc .resume:hover b,.vc .resume:focus-visible b{color:#fff;text-shadow:0 0 10px color-mix(in srgb,var(--c) 60%,transparent)}.vc .resume:focus-visible{outline:none}

/* capitoli solo Legends: colore dell'era, con bollo L oro accanto al titolo e etichetta Legends in oro */
.lgch .chead h1{color:var(--lg)!important;text-shadow:0 0 26px color-mix(in srgb,var(--lg) 45%,transparent)!important}
.lgch .chead .k .lgw{color:var(--lg)}
.lgch .chead .k{color:var(--era)!important}
/* righe Data, Luogo e Lettura tolte (la data è nella linea del tempo, i luoghi sulla mappa); restano nel codice perché DATE le legge */
.meta2{display:none!important}
.rx .rxh{position:relative;border:1px solid rgba(111,217,255,.22);background:linear-gradient(180deg,rgba(111,217,255,.06),rgba(111,217,255,.015));padding:30px 22px 0;margin:6px 0 22px;clip-path:polygon(0 0,calc(100% - 16px) 0,100% 16px,100% 100%,0 100%)}
.rx .rxh .tab{position:absolute;top:-1px;left:-1px;font:700 11px 'Saira Condensed',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#04101a;background:#6fd9ff;padding:4px 22px 5px 12px;clip-path:polygon(0 0,100% 0,calc(100% - 10px) 100%,0 100%)}
.rx .rxh h1{margin:6px 0 6px}.rx .rxh p.d{margin:0 0 16px;max-width:62ch;color:#9fb7c8}
.rx .rxs{display:flex;align-items:center;gap:10px;height:40px;border:1px solid rgba(111,217,255,.28);background:rgba(2,10,18,.6);padding:0 12px;color:#6fd9ff}
.rx .rxs input{flex:1;min-width:0;background:none;border:0;outline:0;color:#e8eef6;font:16px inherit;font-family:inherit}
.rx .rxs:focus-within{border-color:#6fd9ff;box-shadow:0 0 0 1px rgba(111,217,255,.25)}
.rx .rxc{font:600 12px 'Saira Condensed',sans-serif;letter-spacing:.1em;color:#7f98aa;white-space:nowrap}
.rx .rxa{display:flex;flex-wrap:wrap;gap:2px;margin:12px -22px 0;padding:8px 22px;border-top:1px solid rgba(111,217,255,.14)}
.rx .rxa a{min-width:26px;height:28px;display:grid;place-items:center;font:700 14px 'Saira Condensed',sans-serif;color:#cfe6f3;text-decoration:none;border:1px solid transparent}
.rx .rxa a:hover{border-color:rgba(111,217,255,.4);color:#fff;background:rgba(111,217,255,.08)}
.rx .rxa a.off{opacity:.25;pointer-events:none}
.rx dl{display:block!important;columns:auto!important;margin:0}
.rx .ix:before,.rx .ix:after{content:none!important;display:none!important}.rx dl>.rxg{border:0!important;padding:0!important;display:block!important}.rx dl>.rxg[hidden]{display:none!important}.rx .rxl,.rx .rxb{border:0!important;padding:0!important}.rx .rxg{scroll-margin-top:calc(var(--hh,58px) + 14px);margin:0 0 26px}
.rx .rxl{display:flex;align-items:center;gap:14px;font:700 30px/1 'Saira Condensed',sans-serif;color:#6fd9ff;margin:0 0 10px;text-shadow:0 0 18px rgba(111,217,255,.35)}
.rx .rxl:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,rgba(111,217,255,.35),transparent)}
.rx .rxb{display:grid;grid-template-columns:minmax(0,1fr);gap:0}
@media(max-width:900px){.rx .rxb{grid-template-columns:1fr}}
.rx .rxe{break-inside:avoid;padding:11px 0 12px;border-bottom:1px solid rgba(111,217,255,.1)}
.rx .rxe[hidden]{display:none}
body:not(.lg) .rx .rxe:not(:has(dd .ix:not(.lgonly))){display:none}
.rx .rxe dt{display:flex;align-items:center;gap:10px;font-weight:600;font-size:16px;color:#e8eef6;margin:0 0 6px}
.rx .rxe dt .hmx{margin-left:auto;font:700 10.5px 'Saira Condensed',sans-serif;letter-spacing:.14em;color:#6fd9ff;border:1px solid rgba(111,217,255,.35);padding:3px 7px;text-decoration:none;white-space:nowrap}
.rx .rxe dt .hmx:after{content:" ↗"}
.rx .rxe dt .hmx:hover{background:rgba(111,217,255,.12);color:#fff}
.rx .rxe dd{margin:0;display:flex;flex-direction:column;gap:3px}
.rx .rxe dd .ix{display:block}
.rx a.rxr{display:flex;align-items:baseline;gap:8px;text-decoration:none;color:#a9c3d4;font-size:14px;line-height:1.35;padding:2px 0}
.rx a.rxr b{flex:none;min-width:30px;font:700 12px 'Saira Condensed',sans-serif;letter-spacing:.06em;color:var(--c,#6fd9ff);text-align:center;border:1px solid color-mix(in srgb,var(--c,#6fd9ff) 45%,transparent);background:color-mix(in srgb,var(--c,#6fd9ff) 10%,transparent);padding:1px 4px}
.rx a.rxr i{flex:none;font-style:normal;min-width:20px;text-align:right;font:600 13px 'Saira Condensed',sans-serif;color:#e8eef6}
.rx a.rxr span{min-width:0}
.rx a.rxr em{flex:none;font:800 10px/1 'Saira Condensed',sans-serif;font-style:normal;color:#04101a;background:var(--lg);border-radius:3px;padding:2px 4px 2px;align-self:center}
.rx a.rxr:hover span{color:#fff}
.rx .rxe dd{gap:4px!important}
.rx a.rxr{align-items:center!important;gap:10px!important;padding:7px 14px 7px 12px!important;border:1px solid color-mix(in srgb,var(--c,#6fd9ff) 22%,transparent);border-left:3px solid var(--c,#6fd9ff);background:linear-gradient(90deg,color-mix(in srgb,var(--c,#6fd9ff) 11%,transparent),transparent 75%);color:#e8eef6!important;clip-path:polygon(0 0,100% 0,100% calc(100% - 8px),calc(100% - 8px) 100%,0 100%)}
.rx a.rxr b{border:0!important;background:none!important;min-width:30px!important;padding:0!important;text-align:left!important}
.rx a.rxr i{color:#9fb7c8!important;min-width:18px!important}
.rx a.rxr:after{content:"\203A";margin-left:auto;padding-left:8px;color:var(--c,#6fd9ff);font-size:18px;line-height:1;opacity:.6}
.rx a.rxr:hover{background:linear-gradient(90deg,color-mix(in srgb,var(--c,#6fd9ff) 24%,transparent),color-mix(in srgb,var(--c,#6fd9ff) 5%,transparent));border-color:color-mix(in srgb,var(--c,#6fd9ff) 55%,transparent)}
.rx a.rxr:hover:after{opacity:1}
.rx a.rxr:focus-visible{outline:2px solid var(--c,#6fd9ff);outline-offset:2px}
.pager>span{text-transform:uppercase;letter-spacing:.16em;font:700 12px 'Saira Condensed',Oxanium,sans-serif!important;color:#9fb7d6!important}
.pager>span b{text-transform:uppercase;letter-spacing:.02em;font:700 20px 'Saira Condensed',Oxanium,sans-serif!important;color:#fff!important}
.rx .rxe{padding:16px 0 16px!important}
.rx .rxe dt{font-size:20px!important;font-weight:700!important;letter-spacing:.01em;color:#fff!important;margin:0 0 9px!important;text-shadow:0 0 18px rgba(111,217,255,.28)}
.rx a.rxr{font-size:13.5px!important;padding:5px 12px 5px 10px!important;background:linear-gradient(90deg,color-mix(in srgb,var(--c,#6fd9ff) 8%,transparent),transparent 70%)!important}
.rx a.rxr:hover{background:linear-gradient(90deg,color-mix(in srgb,var(--c,#6fd9ff) 22%,transparent),color-mix(in srgb,var(--c,#6fd9ff) 4%,transparent))!important}
.rx a.rxr span{color:#b8ccd9}.rx a.rxr:hover span{color:#fff}
.rx a.rxr b{font-size:11px!important}
@media(max-width:699px){.rx .rxe dt{font-size:18px!important}}
.rx .rxb{align-items:start}
.rx .rxe{padding:0!important}
.rx .rxe dt{margin:0!important;gap:8px!important}
.rx .rxn{all:unset;box-sizing:border-box;flex:1;min-width:0;display:flex;align-items:center;gap:12px;cursor:pointer;padding:13px 4px 13px 0;font:inherit;color:inherit}
.rx .rxn:focus-visible{outline:2px solid #6fd9ff;outline-offset:2px}
.rx .rxn:after{content:"";flex:none;width:8px;height:8px;border-right:2px solid #6fd9ff;border-bottom:2px solid #6fd9ff;transform:rotate(45deg) translate(-2px,-2px);transition:transform .18s;opacity:.75}
.rx .rxe.open .rxn:after{transform:rotate(-135deg) translate(-2px,-2px)}
.rx .rxn:hover{color:#6fd9ff}
.rx .rxm{margin-left:auto;display:flex;align-items:center;gap:4px;flex-wrap:wrap;justify-content:flex-end;text-shadow:none}
.rx .rxm b{font:700 10.5px 'Saira Condensed',sans-serif;letter-spacing:.06em;color:var(--c,#6fd9ff);border:1px solid color-mix(in srgb,var(--c,#6fd9ff) 45%,transparent);background:color-mix(in srgb,var(--c,#6fd9ff) 10%,transparent);padding:1px 5px;line-height:1.3}
.rx .rxm i{font:600 12px 'Saira Condensed',sans-serif;font-style:normal;letter-spacing:.06em;color:#7f98aa;margin-left:6px;white-space:nowrap}
.rx .rxe dd{display:none!important;padding:0 0 14px}
.rx .rxe.open dd{display:flex!important}
@media(max-width:699px){.rx .rxm b{display:none}}

header.top .menu:before{top:calc(50% - 6px)!important}
header.top .menu,header.top .sxb,header.top .lgbtn,header.top .home{height:34px!important;box-sizing:border-box!important}header.top .menu,header.top .sxb{width:38px!important}header.top .home{display:flex!important;align-items:center;font-size:0!important;padding:0 12px!important}header.top .home:after{content:"← Cambusa";font-size:12px;line-height:1;letter-spacing:.14em;text-transform:uppercase}@media(max-width:1023px){header.top .home{display:none!important}}
@media(min-width:1280px){header.top{gap:12px!important}header.top .crumb{display:none!important}header.top .sx{margin:0 0 0 auto!important;width:250px!important;height:34px!important;clip-path:none!important}header.top .lgbtn{margin:0!important;height:34px!important;box-sizing:border-box}}
.cr .map{border-bottom-width:1px!important;border-bottom-style:solid!important;border-bottom-color:rgba(111,217,255,.24)!important}
/* linea del tempo nell'intestazione: pulsanti come quelli della Timeline Canonica di cambusadelfalcon.it
   (riquadri arrotondati colorati dall'era, riempimento che avanza, era corrente con bordo luminoso) */
.tline{margin-top:30px;max-width:660px}
.tline .lab{margin-bottom:12px}
.tl-bar{gap:5px;height:auto;align-items:stretch;padding:0}
.tl-s{position:relative;flex:1 1 0;min-width:0;padding:7px 4px 8px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;transform:none;
  border-radius:0;clip-path:polygon(8px 0,100% 0,100% calc(100% - 8px),calc(100% - 8px) 100%,0 100%,0 8px);border:1px solid color-mix(in srgb,var(--c) 26%,transparent);
  background:linear-gradient(to bottom,color-mix(in srgb,var(--c) 15%,transparent),color-mix(in srgb,var(--c) 4%,transparent));
  overflow:hidden;isolation:isolate;box-shadow:none;transition:border-color .2s ease,box-shadow .25s ease,transform .22s cubic-bezier(.3,.8,.3,1)}
.tl-s i{position:absolute;z-index:0;inset:1px;width:auto;height:auto;border-radius:0;opacity:1;box-shadow:none;
  background:linear-gradient(90deg,color-mix(in srgb,var(--c) 28%,transparent),color-mix(in srgb,var(--c) 17%,transparent));
  transform:scaleX(calc(var(--fp,0)));transform-origin:left center}
.tl-s b{position:relative;z-index:1;margin:0;transform:none;font:800 13px/1 'Saira Condensed',var(--f-d);letter-spacing:.04em;color:color-mix(in srgb,var(--c) 65%,#E2EAF4 35%);text-shadow:none}
.tl-s:after{content:none;display:none;position:relative;z-index:1;width:60%;height:2px;border-radius:2px;background:var(--c);opacity:.55}
.tl-s.done{border-color:color-mix(in srgb,var(--c) 62%,#DCE7F4 8%);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 17%,transparent),0 0 8px color-mix(in srgb,var(--c) 13%,transparent)}
.tl-s.on{border-color:color-mix(in srgb,var(--c) 88%,#fff 12%);background:linear-gradient(to bottom,color-mix(in srgb,var(--c) 15%,transparent),color-mix(in srgb,var(--c) 4%,transparent));
  box-shadow:0 0 10px color-mix(in srgb,var(--c) 54%,transparent),0 0 22px color-mix(in srgb,var(--c) 24%,transparent),inset 0 0 10px color-mix(in srgb,var(--c) 14%,transparent)}
.tl-s.on b{color:#fff;font-size:14px}

@media (hover:hover){.tl-s:hover{transform:scale(1.06);z-index:2;border-color:color-mix(in srgb,var(--c) 62%,transparent)}.tl-s:hover b{color:#fff;text-shadow:0 0 12px var(--c)}}
.tl-m{display:none}
.tl-cap a{color:var(--era);text-decoration:none}
/* CARTA CHE SEGUE LA LETTURA (solo pc, da 1280 px): la carta dell'intestazione resta fissa a destra per tutto il capitolo
   e mostra i nomi dei luoghi del paragrafo in lettura; legenda e dati si ritirano quando si entra nel testo */
@media (min-width:1280px){
  .chap{max-width:1240px;display:grid;grid-template-columns:minmax(0,1fr) clamp(300px,34%,400px);column-gap:44px}
  .chead{display:contents}
  .chead>.cl{grid-column:1;grid-row:1;padding-bottom:34px;border-bottom:1px solid var(--line)}
  .chead>.cr{grid-column:2;grid-row:1 / span 2;align-self:start;position:sticky;top:72px;max-width:none;max-height:calc(100vh - 84px);overflow-y:auto;scrollbar-width:thin}
  .chap>.body{grid-column:1;grid-row:2;padding-right:0}
  .cr .map svg a{display:none}
  .cr .rp circle{fill:var(--era);stroke:#03070d;stroke-width:1.2}
  .cr .rp text{fill:#eafaff;font:600 12px var(--f-d);letter-spacing:.02em;paint-order:stroke;stroke:#03070d;stroke-width:4px}
  .cr .rd circle{fill:#d9f3ff;opacity:.4}
  .cr .rp circle.old{fill:color-mix(in srgb,var(--era) 55%,#8aa3b2);opacity:.8}
  .cr .rp text.old{fill:#9fb7c4;font-size:10.4px}
  .cr .cap2 .pv{display:block;margin-top:6px;font:12.5px/1.4 var(--f-t);letter-spacing:0;text-transform:none;color:var(--ink-dim)}
  .cr .cap2{padding:10px 14px 12px;border-top:1px solid var(--line);font:500 11px/1.4 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:var(--ink-dim)}
  .cr .cap2 b{display:block;margin-top:4px;font:600 15px/1.35 var(--f-d);letter-spacing:.02em;text-transform:none;color:var(--ink)}
  .cr .map .leg,.cr .meta2{transition:opacity .2s}
  .pl.hot{color:#eafaff;text-shadow:0 0 8px var(--holo)}
}
@media (max-width:1279px){.cr .cap2,.cr .map svg .rp,.cr .map svg .rd{display:none}}
/* PAGINA DI VOLUME: nastro obliquo delle parti in alto (largo quanto i capitoli) e sotto le parti come tappe di una linea del tempo verticale */
.vband{display:flex;gap:8px;margin:34px 0 8px;max-width:960px;padding:0 10px}
.vband a{flex:var(--w) 1 0;min-width:0;padding:10px 12px 10px;text-decoration:none;border-radius:4px;transform:skewX(-16deg);border:1px solid color-mix(in srgb,var(--era) 26%,transparent);
  background:linear-gradient(to bottom,color-mix(in srgb,var(--era) 15%,transparent),color-mix(in srgb,var(--era) 4%,transparent));display:flex;flex-direction:column;align-items:center;gap:5px;text-align:center;transition:border-color .2s,box-shadow .25s,transform .22s}
.vband a>*{transform:skewX(16deg)}
.vband a b{font:800 12px/1 'Saira Condensed',var(--f-d);letter-spacing:.06em;text-transform:uppercase;color:var(--era)}
.vband a span{font:700 12.5px/1.25 'Saira Condensed',var(--f-d);text-transform:uppercase;letter-spacing:.02em;color:color-mix(in srgb,var(--era) 65%,#E2EAF4 35%);white-space:normal;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vband a:after{display:none;content:"";width:50%;height:2px;border-radius:2px;background:var(--era);opacity:.55}
.vband a:hover,.vband a.on{transform:skewX(-16deg) scale(1.04);border-color:color-mix(in srgb,var(--era) 88%,#fff 12%);box-shadow:0 0 10px color-mix(in srgb,var(--era) 54%,transparent),0 0 22px color-mix(in srgb,var(--era) 24%,transparent)}
.vband a:hover span,.vband a.on span{color:#fff}
.parts.vt{position:relative;display:block;max-width:960px;margin-top:30px;padding-left:150px}
.parts.vt:before{content:"";position:absolute;left:129px;top:8px;bottom:8px;width:2px;background:linear-gradient(var(--era),color-mix(in srgb,var(--era) 25%,transparent))}
.parts.vt .pt{position:relative;clip-path:none;background:none;border:0;padding:0 0 30px;scroll-margin-top:90px}
.parts.vt .pt:before{content:"";position:absolute;left:-27px;top:5px;width:12px;height:12px;transform:rotate(45deg);background:#03070d;border:2px solid var(--era);box-shadow:0 0 6px color-mix(in srgb,var(--era) 70%,transparent)}
.parts.vt .pt .span{position:absolute;left:-150px;top:3px;width:104px;margin:0;text-align:right;font:500 12px/1.35 var(--f-m);color:var(--ink-dim)}
.parts.vt .pt h2{font:600 19px/1.25 var(--f-d);letter-spacing:.03em}
.parts.vt .pt h2 small{display:inline;margin:0 10px 0 0;font:500 11px var(--f-m);letter-spacing:.14em;color:var(--era)}
.parts.vt .pt ol{margin-top:10px;display:grid;grid-template-columns:minmax(0,1fr);max-width:620px;gap:0;background:none;border:0}
.parts.vt .pt li{background:none;padding:6px 0;border-bottom:1px solid rgba(111,217,255,.1);gap:10px}
.parts.vt .pt li i{width:1.8em;font:600 12.5px/1 var(--f-d)}
.parts.vt .pt li a{color:var(--ink);font:500 15px/1.35 var(--f-r,var(--f-t))}
.parts.vt .pt li a:hover{color:var(--holo);text-decoration:none}
.parts.vt .pt li em{margin-left:auto;font:11.5px var(--f-m);color:var(--ink-dim);white-space:nowrap}
.vtabs .parts.vt{padding-left:0}.vtabs .parts.vt:before{display:none}.vtabs .parts.vt .pt{display:none;border-left:2px solid var(--era);padding:2px 0 6px 18px}.vtabs .parts.vt .pt.on{display:block}
.vtabs .parts.vt .pt:before{display:none}.vtabs .parts.vt .pt .span{position:static;width:auto;text-align:left;margin:4px 0 0}
@media (max-width:899px){.vband{display:none}.parts.vt{padding-left:30px}.parts.vt:before{left:9px}.parts.vt .pt .span{position:static;width:auto;text-align:left;margin-bottom:4px}.parts.vt .pt:before{left:-27px}.parts.vt .pt ol{grid-template-columns:1fr}}

'''
JS=r'''
(()=>{
 /* barra di avanzamento della lettura */
 const pr=document.createElement('div');pr.id='prog';document.body.appendChild(pr);
 const upd=()=>{const v=document.querySelector('.view.on article.chap');if(!v){pr.style.width='0';return}
  const r=v.getBoundingClientRect(),h=r.height-innerHeight;pr.style.width=(h>0?Math.min(1,Math.max(0,-r.top/h))*100:0)+'%';
  pr.style.setProperty('--era',getComputedStyle(v.closest('section')).getPropertyValue('--era'))};
 addEventListener('scroll',upd,{passive:true});addEventListener('hashchange',()=>setTimeout(upd,60));
 /* sommario: aperto solo il volume corrente */
 const toc=()=>{const cur=document.querySelector('.toc a[aria-current]');const vols=document.querySelectorAll('.toc details.vol');
  if(!cur){vols.forEach(d=>d.open=false);return}const mine=cur.closest('details.vol');vols.forEach(d=>{if(d!==mine)d.open=false});if(mine){mine.open=true;cur.scrollIntoView({block:'nearest'})}};
 addEventListener('hashchange',()=>setTimeout(toc,30));setTimeout(toc,120);

 /* riempimento della linea del tempo: ere passate piene, era corrente fino al capitolo */
 document.querySelectorAll('.tline').forEach(t=>{const sg=[...t.querySelectorAll('.tl-s')];const k=sg.findIndex(a=>a.classList.contains('on'));const m=t.querySelector('.tl-m');const p=m?parseFloat(m.style.left)||50:50;
  sg.forEach((a,i)=>{a.style.setProperty('--fp',i<k?1:i===k?(p/100).toFixed(3):0);a.classList.toggle('done',i<k)})});

 /* frasi Legends: spazio prima solo se c'è testo prima, spazio dopo solo se c'è testo dopo */
 document.querySelectorAll('.lgi').forEach(e=>{const fw=n=>{while(n&&n.nodeType!==3)n=n.firstChild;return n},lw=n=>{while(n&&n.nodeType!==3)n=n.lastChild;return n};
  let a=fw(e.firstChild);if(a&&/^\s/.test(a.textContent)){a.textContent=a.textContent.replace(/^\s+/,'');e.before(' ')}
  let z=lw(e.lastChild);if(z&&/\s$/.test(z.textContent)){z.textContent=z.textContent.replace(/\s+$/,'');e.after(' ')}});
 document.querySelectorAll('.lgi').forEach(e=>{const t=(n,d)=>{while(n){if((n.textContent||'').trim())return true;n=n[d]}return false};if(t(e.previousSibling,'previousSibling'))e.classList.add('lb');if(t(e.nextSibling,'nextSibling'))e.classList.add('la')});
 /* pagina di volume: nastro delle parti e linea del tempo verticale con la data di ogni capitolo */
 const DATE={};document.querySelectorAll('section.view').forEach(sec=>{const dd=sec.querySelector('.meta2 dd');if(dd)DATE[sec.id.slice(2)]=dd.textContent.trim()});
 const volFix=()=>{const v=document.getElementById('v-volume');if(!v)return;const ps=v.querySelector('.parts');if(!ps||ps.classList.contains('vt'))return;
  ps.classList.add('vt');const pts=[...ps.querySelectorAll('.pt')];
  pts.forEach((p,i)=>{p.id='vpart-'+(i+1);p.querySelectorAll('li').forEach(li=>{const a=li.querySelector('a');if(!a||li.querySelector('em'))return;const d=DATE[(a.getAttribute('href')||'').slice(1)];if(d){const e=document.createElement('em');e.textContent=d;li.appendChild(e)}})});
  const band=document.createElement('nav');band.className='vband';band.setAttribute('aria-label','Parti del volume');
  band.innerHTML=pts.map((p,i)=>{const n=p.querySelectorAll('li').length||1;const sm=p.querySelector('h2 small');const t=p.querySelector('h2').textContent.replace(sm?sm.textContent:'','');return `<a href="#vpart-${i+1}" style="--w:${Math.max(4,n)}"><b>${sm?sm.textContent:''}</b><span>${t}</span></a>`}).join('');
  band.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();document.querySelector(a.getAttribute('href')).scrollIntoView({behavior:'smooth',block:'start'})});
  ps.parentNode.insertBefore(band,ps);
  const DOSS={"prologo": [["Prima di ogni cronaca: la Forza, i mondi che rese sacri e i popoli antichi nati e scomparsi molto prima della Repubblica, mentre i primi esploratori aprivano le vie fra le stelle.", "Gli Architetti plasmano interi sistemi, l'Impero Infinito dei Rakata domina la galassia per millenni e Xim il Despota sfida gli Hutt."]], "vecchia": [["Su Ahch-To nasce l'Ordine Jedi e su Ilum trova i cristalli delle sue spade: le fondamenta di un'istituzione che veglierà sulla galassia per venticinque millenni.", ""], ["Ventidue mondi si uniscono e nasce la Repubblica Galattica. Le grandi rotte la portano fuori dal Nucleo, e le guerre contro schiavisti e sette le insegnano a imporre la propria legge.", "Tion, Alsakan, i Cataclismi Hutt e le crociate di Pius Dea ne mettono alla prova la sopravvivenza."], ["Mandalore forgia i suoi guerrieri, nelle Regioni Ignote nasce l'Ascendenza Chiss e dallo scisma di un Jedi rinnegato nascono i Sith. Per millenni i due ordini si combatteranno.", "Revan, le Guerre Mandaloriane e la Purga dei Jedi portano l'Ordine sull'orlo della fine."], ["Su Naboo coloni umani e Gungan imparano a convivere, la Via Hydiana attraversa la galassia da un capo all'altro e i mondi di frontiera si riempiono di coloni e culti.", "Torna l'Impero Sith, Zakuul conquista entrambe le potenze e un millennio di Nuove Guerre Sith spinge la Repubblica verso il Nucleo."], ["I Mandaloriani saccheggiano il Tempio, Coruscant cade e viene ripresa, Darth Bane salva i Sith con la Regola dei Due. Poi cinque secoli di pace preparano l'Alta Repubblica.", ""]], "alta": [["Al suo apogeo la Repubblica guarda all'Orlo Esterno: esploratori, cercatori di rotte e i primi Jedi di frontiera, mentre su Eiram ed E'ronoh una guerra antica aspetta la pace.", ""], ["Nel 382 BBY un culto di Dalna trasforma la pace di Jedha in una battaglia e attira i Jedi nella Notte del Dolore. Dalle sue ceneri nasceranno i Nihil.", ""], ["I Nihil crescono come predoni ai margini della galassia grazie alle Vie della famiglia Ro, mentre la Cancelliera Soh sogna di unire la galassia con le Grandi Opere.", ""], ["Il Grande Disastro, la Fiera di Valo, la caduta di Starlight: in due anni Marchion Ro porta la guerra nel cuore della Repubblica e spezza la fiducia di un'epoca.", ""], ["Dieci settori chiusi dietro un muro di tempeste, i Jedi richiamati a Coruscant, una piaga antica che riaffiora. Fino alla battaglia di Eriadu, che chiude l'epoca dei Nihil.", ""], ["La Repubblica ricostruisce, ma ha perso lo slancio. L'Ordine si chiude nel Tempio, tace su quanto accaduto a Brendok, e nel Senato cresce chi vuole controllarlo.", ""]], "caduta": [["Un secolo di pace apparente: il Senato si inceppa nella burocrazia, i Jedi vegliano su una galassia che non li ascolta più, e nell'ombra Palpatine costruisce la sua carriera.", ""], ["Il blocco di Naboo porta i Sith allo scoperto dopo mille anni. Un ragazzo di Tatooine entra nel Tempio e un senatore diventa Cancelliere.", ""], ["Migliaia di sistemi lasciano la Repubblica sotto la guida di Dooku. Su Kamino si scopre un esercito di cloni, su Geonosis scoppia la guerra.", ""], ["Tre anni di guerra su mille fronti: i Jedi diventano generali, la Repubblica si militarizza e il Cancelliere accumula poteri d'emergenza.", ""], ["Grievous cade, il Cancelliere si rivela Sith, l'Ordine 66 stermina i Jedi. La Repubblica diventa Impero in una sola notte.", ""]], "impero": [["Nei giorni dopo l'Ordine 66 la Repubblica è diventata Impero. Vader impara a servire il suo maestro, pochi Jedi sopravvivono nascondendosi e la città dei cloni su Kamino viene cancellata.", ""], ["L'Imperatore mostra il prezzo della disobbedienza su Antar e Mon Cala. Mentre i futuri capi della ribellione cercano la loro strada, a Tantiss e nel progetto Stardust prendono forma i segreti del regime.", ""], ["Thrawn entra nella marina imperiale, su Ryloth si tenta di uccidere l'Imperatore, Vader si prende Mustafar. Un padawan sopravvissuto parte alla ricerca di un olocron con i nomi dei bambini sensibili alla Forza.", ""], ["Mentre Vader costruisce la sua fortezza su Mustafar, ai margini dell'Impero crescono i protagonisti di domani: Han Solo nei bassifondi di Corellia, Jyn Erso con Saw Gerrera, Kanan Jarrus su Gorse.", ""], ["L'Impero sembra eterno. Obi-Wan lascia Tatooine per salvare Leia, Cal Kestis cerca un rifugio per i perseguitati e il regime stringe la galassia con propaganda, leggi e paura.", ""], ["Su Ferrix un pianeta intero insorge al funerale di una donna, su Lothal un orfano si unisce a una piccola cellula ribelle. La resistenza all'Impero comincia dal basso.", ""], ["Le cellule ribelli si moltiplicano e l'Impero le insegue, da Lothal a Malachor. A sedici anni Leia scopre che i suoi genitori guidano la ribellione e decide di farne parte.", ""], ["Il massacro di Ghorman spinge Mon Mothma a denunciare l'Imperatore in Senato e a fuggire. Le cellule si uniscono nell'Alleanza Ribelle, e Thrawn ne scova una base ad Atollon.", ""], ["Lothal si libera, Luthen Rael cade e l'Alleanza scopre l'esistenza della Morte Nera. Su Scarif un gruppo di volontari ruba i progetti dell'arma e non torna indietro.", ""]], "ribellione": [["I progetti rubati arrivano su Tatooine e cambiano la vita di un ragazzo di campagna. Su Yavin trenta caccia distruggono l'arma che doveva rendere l'Impero invincibile.", ""], ["L'Alleanza abbandona Yavin e soccorre i superstiti di Alderaan, mentre l'Impero crea la Squadra Inferno per vendicarsi. Contrabbandieri e canaglie restano in bilico fra le due parti.", ""], ["Vader scopre che il pilota di Yavin è suo figlio e comincia a cercarlo. Luke impara da solo la via dei Jedi, da Cymoon a Nar Shaddaa a Vrogas Vas.", ""], ["Una nave rubata, un'archeologa senza scrupoli, una prigione infestata e le rovine di Jedha: la ribellione combatte mille piccole guerre mentre l'Impero stringe la caccia.", ""], ["Il tradimento di Mako-Ta costa all'Alleanza i suoi capi e gran parte della flotta. Leia cerca vendetta, e la ribellione deve ricominciare quasi da capo.", ""], ["Dispersa dopo la sconfitta, l'Alleanza cerca un nuovo rifugio, mentre migliaia di droidi sonda imperiali la cercano in ogni angolo della galassia.", ""], ["Hoth cade, Luke trova Yoda su Dagobah e Han viene congelato nella carbonite. Nella Città delle Nuvole Luke scopre chi è suo padre.", ""], ["Con Han nelle mani dei cacciatori di taglie, tutta la malavita se ne contende il corpo. Vader indaga sul proprio passato e l'Alba Cremisi di Qi'ra sfida apertamente i Sith.", ""], ["Luke libera Han dal palazzo di Jabba e torna da Yoda. Su Endor la ribellione cade nella trappola dell'Imperatore, e nella sala del trono Anakin Skywalker ritorna.", ""], ["Morto l'Imperatore, l'Alleanza diventa Nuova Repubblica, ma l'Impero non si arrende: l'Operazione Cenere devasta interi pianeti e la Grande Purga cancella Mandalore.", ""], ["La Nuova Repubblica passa all'offensiva, libera Kashyyyk e avanza verso il Nucleo. Su Jakku si combatte l'ultima battaglia, e l'Impero firma la resa.", ""]], "nuova": [["Con il Concordato Galattico la guerra finisce e la Nuova Repubblica smobilita la flotta. Ai margini, resti imperiali, pirati e vecchi congegni mettono alla prova la pace.", ""], ["Un cacciatore di taglie mandaloriano deve consegnare un bambino all'Impero e invece lo protegge. La sua ricerca dei Jedi lo porta fino a Luke Skywalker.", ""], ["Boba Fett prende il trono di Jabba, e il Mandaloriano aiuta Bo-Katan a riunire i clan e a riprendersi Mandalore, mentre i resti dell'Impero preparano il ritorno di Thrawn.", ""], ["Ahsoka e Sabine inseguono gli alleati di Thrawn fino a un'altra galassia, e quattro ragazzi di un mondo isolato si perdono fra le stelle. La galassia è più grande di quanto la Repubblica creda.", ""], ["Luke fonda un nuovo Ordine Jedi e addestra il nipote Ben, il più dotato dei suoi allievi. Poe Dameron, a sedici anni, impara a volare con i trafficanti di spezia.", ""], ["L'Imperatore è morto, ma qualcosa di lui sopravvive. Nelle Regioni Ignote i superstiti dell'Impero costruiscono in segreto il Primo Ordine.", ""], ["Un segreto rivelato in Senato distrugge la carriera di Leia; una notte Luke accende la spada sopra il nipote addormentato. Il tempio brucia e nasce Kylo Ren.", ""], ["Il Primo Ordine esce allo scoperto e la Repubblica finge di non vedere. Leia guida la Resistenza, e i migliori piloti della flotta cominciano a raggiungerla.", ""], ["Lo Squadrone Nero cerca Lor San Tekka e la mappa per arrivare a Luke, mentre le spie della Resistenza raccolgono prove che il Senato non ascolta. Il Primo Ordine ha finito la sua arma.", ""]], "ordine": [["Una mappa nascosta in un droide riunisce una rigattiera, un assaltatore disertore e due vecchi contrabbandieri. La base Starkiller cancella il governo della Repubblica, e la Resistenza la distrugge.", ""], ["La Resistenza fugge col carburante contato, Rey cerca di riportare Luke e Kylo Ren uccide il suo maestro. Su Crait l'ultimo Jedi compare per salvare i superstiti.", ""], ["Pochi superstiti su una sola nave: Leia ricomincia da capo cercando alleati, mentre Kylo Ren, nuovo Leader Supremo, punisce chi aiuta la Resistenza.", ""], ["La voce di Palpatine torna dopo trent'anni. Rey scopre di essere sua nipote, e su Exegol la galassia insorge contro l'ultima flotta dei Sith.", ""]], "jedi": [["La guerra è finita, ma i resti del Primo Ordine nascondono ancora bambini addestrati a combattere. Rey, ultima erede dei Jedi, comincia a ricostruire l'Ordine.", ""]]}
;
  const key=(location.hash.match(/^#volume-(.+)/)||[])[1];const ds=DOSS[key]||[];
  const sec=(v.querySelector('.k')||{}).textContent||'';const rn=key=='prologo'?'P':((sec.match(/Volume\s+([IVX]+)/)||[])[1]||'');
  const R=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII'];
  const cnt=p=>{const L=[...p.querySelectorAll('li')];const c=L.filter(l=>!l.classList.contains('lgonly')).length;return c===L.length?`${c} registrazioni`:`<span class="nolg">${c} registrazioni</span><span class="lgonly">${L.length} registrazioni</span>`};
  const dz=document.createElement('section');dz.className='dz';dz.setAttribute('aria-label','Parti del volume');
  dz.innerHTML=`<div class="hd"><span>Archivio Storico Galattico · Sezione ${rn} · ${pts.length} ${pts.length==1?'fascicolo':'fascicoli'}</span><u>Archivio Storico Galattico</u></div><div class="gr">`+pts.map((p,i)=>{const sm=p.querySelector('h2 small');const t=p.querySelector('h2').textContent.replace(sm?sm.textContent:'','').trim();const sp=(p.querySelector('.span')||{}).textContent||'';const d=ds[i]||['',''];
   return `<div class="w"><span class="tab">Fascicolo ${pts.length==1&&key=='prologo'?'unico':R[i]}</span><a href="#vpart-${i+1}" data-p="${i}"><div class="cd"><span>Rif. <b>ASG-${rn}.${String(i+1).padStart(2,'0')}</b></span><span>${cnt(p)}</span></div><div class="t">${t}</div><div class="au" aria-hidden="true">${t}</div><div class="s">${sp}</div><p>${d[0]}${d[1]?` <span class="lgonly">${d[1]}</span>`:''}</p><div class="go"><span>Consulta</span><i>Accesso libero</i></div></a></div>`}).join('')+`</div>`;
  dz.addEventListener('click',e=>{const a=e.target.closest('a[data-p]');if(!a)return;e.preventDefault();const p=pts[+a.dataset.p];const f=[...p.querySelectorAll('li a')].find(x=>x.offsetParent!==null||!x.closest('.lgonly'));const first=[...p.querySelectorAll('li')].find(l=>getComputedStyle(l).display!=='none');const ln=(first||p).querySelector('a');if(ln)location.hash=ln.getAttribute('href')});
  ps.parentNode.insertBefore(dz,ps);};
 const vv=document.getElementById('v-volume');if(vv)new MutationObserver(()=>volFix()).observe(vv,{childList:true});volFix();
 /* note a richiesta sotto i 1024 px */
 const pop=document.createElement('div');pop.id='notepop';pop.setAttribute('role','dialog');pop.setAttribute('aria-live','polite');pop.innerHTML='<div></div><button aria-label="Chiudi la nota">×</button>';document.body.appendChild(pop);
 const close=()=>{pop.classList.remove('on');document.querySelectorAll('.nm.act').forEach(x=>x.classList.remove('act'))};pop.querySelector('button').onclick=close;
 const open=nm=>{const n=document.getElementById(nm.getAttribute('aria-describedby')||'');if(!n)return;pop.firstChild.innerHTML=n.innerHTML;
  pop.style.setProperty('--era',getComputedStyle(nm.closest('section')).getPropertyValue('--era'));
  document.querySelectorAll('.nm.act').forEach(x=>x.classList.remove('act'));nm.classList.add('act');
  if(innerWidth>=1024){const r=nm.getBoundingClientRect();const w=320;let x=r.left+scrollX;x=Math.min(x,scrollX+innerWidth-w-16);
   let y=r.bottom+scrollY+8;pop.style.left=x+'px';pop.style.top=y+'px';pop.classList.add('on');
   const ph=pop.offsetHeight;if(r.bottom+ph+16>innerHeight)pop.style.top=(r.top+scrollY-ph-8)+'px'}
  else{pop.style.left='';pop.style.top='';pop.classList.add('on')}};
 document.addEventListener('click',e=>{const nm=e.target.closest('.nm');if(nm){open(nm);e.stopPropagation()}else if(!e.target.closest('#notepop'))close()});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='Enter'&&e.target.classList&&e.target.classList.contains('nm'))open(e.target)});
 addEventListener('hashchange',close);addEventListener('resize',close);addEventListener('scroll',()=>{if(pop.classList.contains('on')&&!pop.dataset.t){pop.dataset.t=1;setTimeout(()=>{delete pop.dataset.t},400)}},{passive:true});


 /* etichette delle carte senza sovrapposizioni: per ogni luogo si prova a destra, a sinistra, sopra, sotto e in diagonale;
    se non c'è posto il nome si nasconde (resta il punto, con il nome al passaggio del mouse) */
 const declutter=(svg,items)=>{const boxes=[];const pad=1.5;
  const ov=(a,b)=>a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];
  items.forEach(it=>boxes.push([it.x-it.r-1,it.y-it.r-1,it.x+it.r+1,it.y+it.r+1]));
  const opts=[[1,0,'start'],[-1,0,'end'],[0,-1,'middle'],[0,1,'middle'],[1,-1,'start'],[1,1,'start'],[-1,-1,'end'],[-1,1,'end']];
  items.forEach(it=>{const t=it.t;t.style.display='';const bb=t.getBBox();const w=bb.width,h=bb.height,g=it.r+3;
   for(const [dx,dy,an] of opts){const x=it.x+dx*g,y=it.y+(dy===0?h*.32:dy<0?-g-h*.18:g+h*.78);
    const x0=an==='start'?x:an==='end'?x-w:x-w/2;const box=[x0-pad,y-h*.8-pad,x0+w+pad,y+h*.2+pad];
    const mine=[it.x-it.r-1,it.y-it.r-1,it.x+it.r+1,it.y+it.r+1];
    if(!boxes.some(b=>ov(b,box)&&!(b[0]===mine[0]&&b[1]===mine[1]))){t.setAttribute('x',x);t.setAttribute('y',y);t.setAttribute('text-anchor',an);boxes.push(box);return}}
   t.style.display='none'})};
 const fixMap=svg=>{if(!svg||!svg.querySelector('a text'))return;const its=[...svg.querySelectorAll('a')].map(a=>{const c=a.querySelector('circle'),t=a.querySelector('text');if(!c||!t)return null;
   return{x:+c.getAttribute('cx'),y:+c.getAttribute('cy'),r:+(getComputedStyle(c).r||'').replace('px','')||+c.getAttribute('r')||3,t,main:c.getAttribute('fill')!=='#d9f3ff'}}).filter(Boolean);
  its.sort((a,b)=>b.main-a.main);declutter(svg,its)};
 const fixAll=()=>document.querySelectorAll('.view.on .map svg').forEach(fixMap);
 addEventListener('hashchange',()=>{setTimeout(fixAll,350);setTimeout(fixAll,1100)});addEventListener('resize',()=>setTimeout(fixAll,200));setTimeout(fixAll,700);setTimeout(fixAll,1800);
 /* la carta dell'intestazione segue la lettura e mostra i luoghi del paragrafo */
 const railOn=()=>innerWidth>=1280;
 const fit=svg=>{const ps=[...svg.querySelectorAll('a')].map(a=>{const id=(a.getAttribute('href')||'').split('#')[1]?.split('/')[0];const c=a.querySelector('circle');return id&&PLC[id]&&c?[PLC[id][1],PLC[id][2],+c.getAttribute('cx'),+c.getAttribute('cy')]:null}).filter(Boolean);
  if(ps.length<2)return null;const a=ps[0],b=ps.find(p=>Math.abs(p[0]-a[0])>5)||ps[1];const k=(b[2]-a[2])/((b[0]-a[0])||1);return{k,ox:a[2]-a[0]*k,oy:a[3]-a[1]*k}};
 const NS='http://www.w3.org/2000/svg';
 const esc2=x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const NAMES=Object.entries(PLC).filter(([id,v])=>v[0].length>3).map(([id,v])=>[id,new RegExp('(?<!Lord|esercito di|Jedi di)(^|[^\\p{L}])'+esc2(v[0])+'($|[^\\p{L}])','u')]);
 const build=sec=>{const b=sec.querySelector('.body'),sv=sec.querySelector('.cr .map svg');if(!b||!sv||!sv.querySelector('path'))return null;
  if(sv._show)return sv;const T=fit(sv)||{k:.3638,ox:-280.1,oy:-331.4};
  const gd=document.createElementNS(NS,'g'),gp=document.createElementNS(NS,'g');gd.setAttribute('class','rd');gp.setAttribute('class','rp');sv.appendChild(gd);sv.appendChild(gp);
  const cap=document.createElement('div');cap.className='cap2';sv.closest('.map').insertBefore(cap,sv.nextSibling);
  const all=[...new Set([...b.querySelectorAll('.pl')].map(a=>a.dataset.p))].filter(id=>PLC[id]);
  all.forEach(id=>{const c=document.createElementNS(NS,'circle');c.setAttribute('cx',PLC[id][1]*T.k+T.ox);c.setAttribute('cy',PLC[id][2]*T.k+T.oy);c.setAttribute('r',1.5);gd.appendChild(c)});
  sv._show=(ids,prev=[])=>{gp.innerHTML='';const names=[],pn=[],boxes=[];
   const hit=b=>boxes.some(q=>b[0]<q[2]&&b[2]>q[0]&&b[1]<q[3]&&b[3]>q[1]);
   const put=(id,cur)=>{const x=PLC[id][1]*T.k+T.ox,y=PLC[id][2]*T.k+T.oy;
    const c=document.createElementNS(NS,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',cur?3:2.25);if(!cur)c.setAttribute('class','old');
    const w=PLC[id][0].length*(cur?6.9:5.9)+3,right=x<150;const bx=right?[x+6,y-7,x+6+w,y+6]:[x-6-w,y-7,x-6,y+6];
    gp.appendChild(c);if(hit(bx)&&!cur)return;boxes.push(bx);
    const t=document.createElementNS(NS,'text');t.setAttribute('x',right?x+(cur?7:6):x-(cur?7:6));t.setAttribute('y',y+4);t.setAttribute('text-anchor',right?'start':'end');if(!cur)t.setAttribute('class','old');t.textContent=PLC[id][0];gp.appendChild(t)};
   const cur=ids.filter(id=>PLC[id]),old=prev.filter(id=>PLC[id]&&!ids.includes(id));const its=[];
   const mk=(id,isCur)=>{const x=PLC[id][1]*T.k+T.ox,y=PLC[id][2]*T.k+T.oy;const c=document.createElementNS(NS,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',isCur?3:2.25);if(!isCur)c.setAttribute('class','old');gp.appendChild(c);
    const t=document.createElementNS(NS,'text');if(!isCur)t.setAttribute('class','old');t.textContent=PLC[id][0];gp.appendChild(t);its.push({x,y,r:isCur?3:2.25,t})};
   cur.forEach(id=>{mk(id,true);names.push(PLC[id][0])});old.forEach(id=>{mk(id,false);pn.push(PLC[id][0])});
   declutter(sv,its);
   cap.innerHTML=(names.length?'Luoghi del paragrafo<b>'+names.join(', ')+'</b>':'Luoghi del capitolo<b>'+all.map(id=>PLC[id][0]).join(', ')+'</b>')};
  sv._show([]);return sv};
 let last=null;
 const spy=()=>{if(!railOn())return;const sec=document.querySelector('.view.on');if(!sec)return;const ar=sec.querySelector('article.chap');if(!ar)return;
  const sv=build(sec);if(!sv)return;const b=sec.querySelector('.body');
  ar.classList.toggle('reading',b.getBoundingClientRect().top<innerHeight*.35);
  let best=null;for(const p of b.querySelectorAll(':scope > p, .nf p')){if(!p.offsetParent)continue;const q=p.getBoundingClientRect();if(q.bottom>innerHeight*.3&&q.top<innerHeight*.75){best=p;break}}
  const pids=p=>{const t=p.textContent;const s=new Set([...p.querySelectorAll('.pl')].map(a=>a.dataset.p));
   for(const [id,v] of NAMES){if(!s.has(id)&&v.test(t))s.add(id)}return [...s]};
  let ids=best?pids(best):[];
  if(best&&!ids.length){let n=best;while(n&&!ids.length){n=n.previousElementSibling;if(!n||n.tagName==='H2')break;ids=pids(n)}}const key=sec.id+'|'+ids.join();
  const prev=[];if(best){for(const p of b.querySelectorAll(':scope > p, .nf p')){if(p===best)break;if(p.offsetParent)pids(p).forEach(id=>{if(!prev.includes(id))prev.push(id)})}prev.reverse()}
  if(key===last)return;last=key;sec.querySelectorAll('.pl.hot').forEach(a=>a.classList.remove('hot'));if(best)best.querySelectorAll('.pl').forEach(a=>a.classList.add('hot'));sv._show(ids,prev)};
 addEventListener('scroll',()=>requestAnimationFrame(spy),{passive:true});addEventListener('resize',()=>{last=null;spy()});addEventListener('hashchange',()=>{last=null;setTimeout(spy,400);setTimeout(spy,1200)});setTimeout(spy,800);setTimeout(spy,2000);
})();
'''
s=re.sub(r'(<nav class="toc".*?</nav>)',lambda m:m.group(1).replace('</data>. ','</data> '),s,count=1,flags=re.S)
CSS+="""
/* linea del tempo: asse dei volumi e lente sul volume corrente */
.tl2{margin-top:22px;position:relative}
.tl2 .lab{margin-bottom:10px}
.tl2-ax{display:grid;grid-template-columns:repeat(9,1fr);gap:4px}
.tl2-s{display:flex;flex-direction:column;align-items:center;gap:5px;text-decoration:none!important;border:0!important;min-width:0}
.tl2-s b{font:700 11px/1 'Saira Condensed',var(--f-d);letter-spacing:.14em;color:var(--ink-dim);opacity:.7}
.tl2-s i{display:block;width:100%;height:3px;background:var(--c);opacity:.3}
.tl2-s small{font:500 9.5px/1 var(--f-m);letter-spacing:.04em;color:var(--ink-dim);opacity:.65;white-space:nowrap}
.tl2-s.on b,.tl2-s.on small{color:var(--c);opacity:1}
.tl2-s.on i{opacity:1;height:5px;margin-top:-1px;margin-bottom:-1px;box-shadow:0 0 12px var(--c)}
.tl2-cone{display:block;width:100%;height:58px;margin-top:2px;position:relative;z-index:-1}

.tl2-z{position:relative}
.tl2-n{opacity:.75}
.tl2-tr{position:relative;height:3px;background:color-mix(in srgb,var(--c) 28%,transparent)}
.tl2-m{position:absolute;top:50%;width:8px;height:8px;margin:-4px 0 0 -4px;border-radius:50%;background:#e8eef6;box-shadow:0 0 0 2px color-mix(in srgb,var(--c) 45%,transparent),0 0 8px var(--c)}
.tl2-tr>i{position:absolute;left:0;top:0;bottom:0;background:var(--c);box-shadow:0 0 10px color-mix(in srgb,var(--c) 60%,transparent)}
.tl2-ends{display:flex;justify-content:space-between;margin-top:7px;font:500 10px/1 var(--f-m);letter-spacing:.1em;text-transform:uppercase;color:var(--ink-dim)}
.tl2-evs{--h:var(--hd);position:relative;height:calc(var(--h)*54px - 4px);margin-top:4px}
.tl2-ev{--r:var(--rd);top:calc(var(--r)*54px)!important}.tl2-ev:before{top:calc(var(--r)*-54px)!important;height:calc(9px + var(--r)*54px)!important}
@media (max-width:640px){.tl2-evs{--h:var(--hm)}.tl2-ev{--r:var(--rm)}}
.tl2-ev{position:absolute;top:0;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:3px;padding-top:12px;font:500 11.5px/1.2 var(--f-d);color:#c9d4e0;width:max-content;max-width:150px;text-align:center}
.tl2-ev:before{content:"";position:absolute;top:0;left:50%;width:1px;height:9px;background:color-mix(in srgb,var(--c) 70%,transparent)}
.tl2-ev b{font:700 10px/1 var(--f-m);letter-spacing:.06em;color:var(--c)}
.tl2-ev.al{transform:translateX(-4px);align-items:flex-start;text-align:left}.tl2-ev.al:before{left:4px}
.tl2-ev.ar{transform:translateX(calc(-100% + 4px));align-items:flex-end;text-align:right}.tl2-ev.ar:before{left:auto;right:4px}
.tl2-ev.on{color:#fff}.tl2-ev.on b{text-shadow:0 0 8px var(--c)}
@media (max-width:640px){.tl2-ends{font-size:9px;letter-spacing:.04em}.tl2-s small{font-size:8px;letter-spacing:0}.tl2-ax{gap:3px}.tl2-ev{font-size:10.5px;max-width:96px}.tl2-n{font-size:9px}}
.tl2-ax{position:relative}
.tl2-era{position:relative;height:16px;margin-top:4px}
.tl2-y0{position:absolute;top:0;transform:translateX(-50%);font:600 10.5px/1 var(--f-m);letter-spacing:.06em;color:#e8eef6;white-space:nowrap}
.tl2-y0 em{font-style:normal;font-weight:500;color:var(--ink-dim);letter-spacing:.08em}
.tl2-y0:before{content:"";position:absolute;left:50%;top:-14px;width:1px;height:12px;background:#e8eef6}
.tl2-ends{display:flex;justify-content:space-between;margin:-16px 0 6px!important;position:relative;z-index:1}
.tl2-evs{margin-top:0!important}
.tl2-yr{position:absolute;bottom:34px;transform:translateX(-50%);white-space:nowrap;font:600 11px/1 var(--f-m);letter-spacing:.06em;color:#e8eef6;text-shadow:0 0 8px var(--c);z-index:2}
.tl2-yr:after{content:"";position:absolute;left:50%;top:calc(100% + 4px);width:1px;height:26px;background:color-mix(in srgb,#e8eef6 55%,transparent)}
.tl2-ev,.tl2-ev.al,.tl2-ev.ar{transform:translateX(-50%)!important;align-items:center!important;text-align:center!important}
.tl2-ev:before{left:50%!important;right:auto!important}
.tl2-tr{background:linear-gradient(90deg,transparent 0,color-mix(in srgb,var(--c) 28%,transparent) 12%,color-mix(in srgb,var(--c) 28%,transparent) 88%,transparent 100%)!important}
.tl2-tr>i{background:linear-gradient(90deg,transparent 0,var(--c) 12%)!important}
.tl2-end{position:absolute;top:50%;width:1px;height:11px;margin-top:-5.5px;background:color-mix(in srgb,var(--c) 70%,#fff)}
.tl2-end em{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);font:500 10px/1 var(--f-m);font-style:normal;letter-spacing:.08em;color:var(--ink-dim);white-space:nowrap}
.tl2-ends{display:none!important}
.tl2-ev.hd{display:none}
@media (max-width:640px){.tl2-ev.hd{display:flex}.tl2-ev.hm{display:none}.tl2-end em{font-size:9px}}
/* rifiniture linea del tempo */
.tl2-tr{z-index:3;background:none!important}
.tl2-ln{position:absolute;inset:0;background:color-mix(in srgb,var(--c) 30%,transparent);-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.08) 3%,rgba(0,0,0,.3) 6%,rgba(0,0,0,.65) 9%,#000 12%,#000 88%,rgba(0,0,0,.65) 91%,rgba(0,0,0,.3) 94%,rgba(0,0,0,.08) 97%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.08) 3%,rgba(0,0,0,.3) 6%,rgba(0,0,0,.65) 9%,#000 12%,#000 88%,rgba(0,0,0,.65) 91%,rgba(0,0,0,.3) 94%,rgba(0,0,0,.08) 97%,transparent 100%)}
.tl2-ln>i{position:absolute;left:0;top:0;bottom:0;background:var(--c)!important;box-shadow:0 0 10px color-mix(in srgb,var(--c) 60%,transparent)}
.tl2-m{z-index:6}
.tl2-evs{position:relative;z-index:1}
.tl2-ev:before{display:none!important}
.tl2-tk{--r:var(--rd);position:absolute;top:0;width:1px;height:calc(9px + var(--r)*54px);background:color-mix(in srgb,var(--c) 70%,transparent)}
.tl2-tk.hd{display:none}
.tl2-ev{text-shadow:0 0 2px #050b12,0 0 4px #050b12,0 0 6px #050b12,0 0 8px #050b12}
@media (max-width:640px){.tl2-tk{--r:var(--rm)}.tl2-tk.hd{display:block}.tl2-tk.hm{display:none}}
/* lente: parte esattamente dal segmento del volume; linea senza sfumature, estremi arrotondati */
.tl2-ax{gap:4px!important}
.tl2-s i{height:4px!important;margin:0!important;border-radius:2px}
.tl2-s.on i{height:4px!important;margin:0!important}
.tl2-cone{--g:4px;--w:calc((100% - 8 * var(--g)) / 9);height:56px!important;margin-top:0!important;background:color-mix(in srgb,var(--c) 14%,transparent);clip-path:polygon(calc(var(--i) * (var(--w) + var(--g))) 0,calc(var(--i) * (var(--w) + var(--g)) + var(--w)) 0,100% 100%,0 100%)}
.tl2-ln{-webkit-mask-image:none!important;mask-image:none!important;border-radius:3px;overflow:hidden}
.tl2-ln>i{border-radius:3px 0 0 3px}
.tl2-tr{height:5px!important;margin-top:-1px}
.tl2-m{width:8px;height:8px!important;margin:-4px 0 0 -4px!important;border-radius:4px!important}
.tl2-yr.al{transform:translateX(-14px)}.tl2-yr.al:after{left:14px}
.tl2-yr.ar{transform:translateX(calc(-100% + 14px))}.tl2-yr.ar:after{left:auto;right:14px}
/* eventi: isolati sotto la tacca, vicini a cartellini con gomito */
.tl2-evs2{position:relative;height:var(--hd);margin-top:0}
.tl2-k{position:absolute;top:0;width:1px;background:color-mix(in srgb,var(--c) 70%,transparent)}
.tl2-h{position:absolute;height:1px;background:color-mix(in srgb,var(--c) 70%,transparent)}
.tl2-e1{position:absolute;top:12px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:3px;text-align:center;width:max-content;max-width:150px;font:500 11.5px/1.2 var(--f-d);color:#c9d4e0}
.tl2-e2{position:absolute;transform:translateY(-50%);white-space:nowrap;font:500 11px/1 var(--f-d);color:#c9d4e0}
.tl2-e2.l{transform:translate(-100%,-50%)}
.tl2-e1 b,.tl2-e2 b{font:700 10px/1 var(--f-m);letter-spacing:.06em;color:var(--c)}
.tl2-e1,.tl2-e2{text-shadow:0 0 2px #050b12,0 0 4px #050b12,0 0 6px #050b12}
.vm{display:none}
@media (orientation:portrait){.tl2-evs2{height:var(--hm)}.vm{display:revert}.tl2-k.vm,.tl2-h.vm{display:block}.tl2-e1.vm{display:flex}.vd{display:none!important}.tl2-e1{font-size:10.5px;max-width:96px}.tl2-e2{font-size:10px}}
/* testo giustificato e blocchi a filo con la colonna (desktop e telefono) */
.chap .body .lgp{margin-left:0!important;margin-right:0!important;max-width:none!important;width:100%;box-sizing:border-box}
.chap .body .lgi{margin-left:0;margin-right:0;padding:2px 3px}
.chap .body .lgi.lb{margin-left:.3em}.chap .body .lgi.la{margin-right:.3em}
.chap .body p,.chap .pres{text-align:justify;text-justify:inter-word;hyphens:auto;-webkit-hyphens:auto;hyphenate-limit-chars:6 3 2}
.chap .body p.src,.chap .body .pager,.chap .body .pager *{text-align:left;hyphens:manual}
.chap .pres,.chap .body .box,.chap .body .pager,.chap .body .oob,.chap .body blockquote.pq{max-width:none;margin-left:0;margin-right:0;box-sizing:border-box;width:100%}

"""
s=s.replace('</head>','<style id="d2">'+CSS+'</style>\n</head>',1)
import json as _j
_jb=s.index('const PL={');_bl=s[_jb:s.index('};',_jb)]
_plc={(a or b):[n,float(x),float(y)] for a,b,n,x,y in re.findall(r"(?:'([a-z0-9-]+)'|\b([a-z][a-z0-9]*)):\[\"([^\"]+)\",(-?[\d.]+),(-?[\d.]+)",_bl)}
_ni=s.index('const NOTE=');_ne=s.index('\n};',_ni)
_nidx=[]
for _ch,_body in re.findall(r"'([a-z0-9-]+)':\{(.*?)\}(?=,\s*\n|\s*$)",s[_ni:_ne],re.S):
    for _nm,_df in re.findall(r'"[^"]+":\s*\["((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"\]',_body):
        _nidx.append([_nm,_df,_ch])
_seen=set();_NI=[]
for n in _nidx:
    if n[0] in _seen: continue
    _seen.add(n[0]);_NI.append(n)
_CT={}
for _id,_t in re.findall(r'<section class="view[^"]*" id="v-([^"]+)"[^>]*>.*?<h1>(.*?)</h1>',s,re.S): _CT[_id]=re.sub('<[^>]+>','',_t)
for n in _NI: n.append(_CT.get(n[2],''))
JS2=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'design_js2.txt')).read()
k=s.rindex('</body>');s=s[:k]+'<script id="d2js">const PLC='+_j.dumps(_plc,ensure_ascii=False)+';const NIDX='+_j.dumps(_NI,ensure_ascii=False)+';'+JS+JS2+'</script>\n'+s[k:]
s=s.replace('family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&display=swap','family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Chakra+Petch:ital,wght@0,400;0,500;0,600;1,400&family=Saira+Condensed:wght@600;700;800&display=swap') if 'Chakra+Petch' not in s else s
s=s.replace('Le parti in verde si basano','Le parti in oro si basano')
_np=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nomi_post.js')).read()
_k="$('#nomi').innerHTML="
assert s.count(_k)==1
s=s.replace(_k,_np+_k)
_lp=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'luoghi_post.js')).read()
_k2="$('#luoghi').innerHTML="
assert s.count(_k2)==1
s=s.replace(_k2,_lp+_k2)

# due sole versioni: orizzontale = PC (scalata in proporzione sotto i 1280px), verticale = telefono
import re as _re
def _mq(m):
    q=m.group(1)
    def rep(mm):
        kind,n=mm.group(1),int(mm.group(2))
        if kind=='max' and n>=699: return '(orientation:portrait)'
        if kind=='min' and n>=700: return '(orientation:landscape)'
        return mm.group(0)
    return '@media '+_re.sub(r'\((max|min)-width:\s*(\d+)px\)',rep,q)+'{'
def _fix_style(mm):
    return _re.sub(r'@media\s*([^{]+)\{',_mq,mm.group(0))
s=_re.sub(r'<style[^>]*>.*?</style>',_fix_style,s,flags=_re.S)

def _vh(mm):
    st=mm.group(0)
    st=_re.sub(r'(\d+(?:\.\d+)?)vh',lambda q:f'calc({q.group(1)}vh / var(--zf,1))',st)
    return st
s=_re.sub(r'<style[^>]*>.*?</style>',_vh,s,flags=_re.S)
s=s.replace('const railOn=()=>innerWidth>=1280;','const railOn=()=>innerWidth>innerHeight;')
s=s.replace('if(innerWidth>=1024){const r=nm.getBoundingClientRect()','if(innerWidth>innerHeight){const r=nm.getBoundingClientRect()')
TFJS=r"""<script id="tocfit">(function(){const fit=()=>{const t=document.querySelector('nav.toc');if(!t)return;t.style.removeProperty('height');const cs=getComputedStyle(t);if(cs.position!=='sticky'||cs.display==='none')return;const r=t.getBoundingClientRect(),h=parseFloat(cs.height);if(!h||!r.height)return;const k=r.height/h,vh=window.visualViewport?visualViewport.height:innerHeight,top=parseFloat(cs.top)||0,w=vh/k-top-3;if(w>80&&w<h-1)t.style.setProperty('height',w+'px','important');};addEventListener('load',fit);addEventListener('resize',()=>setTimeout(fit,60));addEventListener('orientationchange',()=>setTimeout(fit,250));window.visualViewport&&visualViewport.addEventListener('resize',()=>setTimeout(fit,60));setTimeout(fit,400);})();</script>"""
ZJS="""<script id="zoomfit">(function(){const W=1280;const f=()=>{const h=document.documentElement;const land=innerWidth>innerHeight;const z=land?(innerWidth<W?innerWidth/W:1):(innerWidth>600?innerWidth/520:1);h.style.zoom=z===1?'':z.toFixed(4);h.style.setProperty('--zf',z.toFixed(4));};f();addEventListener('resize',f);addEventListener('orientationchange',()=>setTimeout(f,150));})();</script>"""
s=_re.sub(r'<script id="zoomfit">.*?</script>','',s,flags=_re.S)
s=s.replace('</head>',ZJS+'\n</head>',1)
s=_re.sub(r'<script id="tocfit">.*?</script>','',s,flags=_re.S)
s=s.replace('</body>',TFJS+'\n</body>',1)
import sys as _sy;_sy.path.insert(0,'/home/claude/build');from mobland import mobland as _ml;s=_ml(s)
open(F,'w').write(s);print('grafica 2 applicata')
