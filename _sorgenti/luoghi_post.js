
/* indice dei luoghi: anche i capitoli in cui il luogo è nominato senza collegamento; Legends riconosciuto da tutte le marcature */
(()=>{Object.keys(luoghi).forEach(k=>luoghi[k]=[]);
 document.querySelectorAll('.body[data-ch] a.pl').forEach(a=>{const ch=a.closest('.body').dataset.ch,l=a.closest('.lgonly,.lgb,.lgp,.lgi')?1:0,L=(luoghi[a.dataset.p]=luoghi[a.dataset.p]||[]);const e=L.find(x=>x[0]==ch);if(!e)L.push([ch,l]);else if(!l)e[1]=0});
 const esc=q=>q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const pats=Object.keys(luoghi).map(k=>[k,new RegExp('(^|[^\\p{L}\\p{N}])'+esc(PL[k][0])+'(?![\\p{L}\\p{N}])','u')]).filter(x=>PL[x[0]][0].length>=4);
 document.querySelectorAll('.body[data-ch]').forEach(b=>{const ch=b.dataset.ch;if(!CH[ch])return;let can='',lg='';const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let x;
  while(x=w.nextNode()){const p=x.parentElement;if(!p||p.closest('aside,.note,.oob,.src,.lgsrc,.pager,.cidx,.box,.meta2,.map'))continue;if(p.closest('.lgonly,.lgb,.lgp,.lgi'))lg+=' '+x.textContent;else can+=' '+x.textContent}
  pats.forEach(([k,r])=>{const L=luoghi[k];const e=L.find(z=>z[0]===ch);if(e&&!e[1])return;if(r.test(can)){if(e)e[1]=0;else L.push([ch,0])}else if(!e&&r.test(lg))L.push([ch,1])})})})();
