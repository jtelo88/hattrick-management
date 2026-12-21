# Scripts del navegador (se pierden en cada login porque cambia el host: recrearlos con este texto)
Se guardan en sessionStorage de la pestaña de fondo y se ejecutan con `(0,eval)('(()=>{'+sessionStorage.getItem('CLAVE')+'})()')`.

## SR — lanza la búsqueda de traspasos (antes: `window.__A={d0:0,d1:111,sk:8,m0:6,m1:8,tsi:0,bid:'',pmax:8}`; sk 8 = Pases, 3 = Defensa)
```js
const P='ctl00_ctl00_CPContent_CPMain_';const s=(id,v)=>{const e=document.getElementById(P+id);e.value=String(v);e.dispatchEvent(new Event('change',{bubbles:true}))};const a=window.__A;s('ddlAgeMin',17);s('ddlAgeDaysMin',a.d0);s('ddlAgeMax',17);s('ddlAgeDaysMax',a.d1);s('ddlSkill1',4);s('ddlSkill1Min',7);s('ddlSkill1Max',a.pmax||7);s('ddlSkill2',a.sk);s('ddlSkill2Min',a.m0);s('ddlSkill2Max',a.m1);$find(P+'txtTSIMin').set_value(a.tsi);document.getElementById(P+'txtBidMax').value=a.bid||'';setTimeout(()=>document.getElementById(P+'butSearch').click(),200);return 'ok'
```

## ROWS2 — lee la tabla de resultados completa (formato que espera `tools/mercado.py ingest`)
```js
const tb=document.querySelector('table.tablesorter');if(!tb)return ['no table'];const hs=[...tb.querySelectorAll('thead th')].map(h=>h.textContent.trim());const iS=hs.indexOf('S');const iF=hs.indexOf('F');return [...tb.querySelectorAll('tbody tr')].map(tr=>{const c=[...tr.children];const g=i=>(c[i]||{textContent:''}).textContent.replace(/\s+/g,' ').trim();const n=nm=>g(hs.indexOf(nm));const a=tr.querySelector('a[href*=playerId]');if(!a)return null;const id=(a.href.match(/playerId=(\d+)/i)||[])[1];const sc=c[iS];const sp=sc?((sc.querySelector('[title]')||{}).title||(sc.querySelector('img')||{}).alt||''):'';return [id,a.textContent.trim(),n('Days'),n('TSI').replace(/\s/g,''),n('Wage').replace(/\D/g,''),n('Ex'),n('Le'),g(iF),g(iF+1),n('Ke'),n('De'),n('Pl'),n('Wi'),n('Pa'),n('Sc'),n('SP'),sp,n('Deadline'),n('Bid').replace(/\D/g,''),n('HB')].join('|')}).filter(Boolean)
```
Paginación: `[...document.querySelectorAll('[id*=ucPager] a')].find(a=>a.textContent.trim()=='2').click()` y esperar 4 s con `computer wait` (no con await dentro del mismo script: la página navega).

## PG — resumen de la ficha de un jugador
```js
const t=document.body.innerText;const g=(r)=>((t.match(r)||[''])[0]).replace(/\s+/g,' ').trim();return [document.title.split(' » ')[0],g(/\d+ years and \d+/),g(/(A|An) [a-z ]+ (guy|person|fellow) who is [a-z ]+ and [a-z]+/i),g(/Owner[^\n]*/),g(/TSI\s*[\d ]+/),g(/Specialty[^\n]*/),g(/Deadline[^\n]*/),g(/Asking Price[^\n]*/),g(/\d+ bids?, \d+ views?, \d+ hotlists?/),g(/Highest Bid[^\n]*/),'min '+((document.querySelector('[id$=txtBid]')||{}).value||'-'),g(/\d{1,2}:\d{2}:\d{2}/)].join(' | ')
```

## CL + TH — historial de traspasos (precio final y comprador)
CL: `setTimeout(()=>{const b=document.querySelector('[id$=btnViewTransferHistory]');if(b)b.click()},50);return 'c'` → esperar 3 s → TH:
```js
const t=document.body.innerText;const m=(t.match(/\d{1,2}-\d{1,2}-\d{4}\s*\n[^\n]*\n\s*\n?[^\n]*\n[^\n]*US\$[^\n]*/g)||[]).slice(0,3).map(s=>s.replace(/\s+/g,' '));return document.title.split(' » ')[0]+' || '+m.join(' || ')
```
El título de la ficha trae el dueño actual (= comprador si ya cerró).

## ST — estado de una subasta en la ficha (para vigilar el cierre)
```js
const t=document.body.innerText;const g=r=>((t.match(r)||[''])[0]).replace(/\s+/g,' ').trim();return [g(/Deadline[^\n]*/),g(/\d+ bids?, \d+ views?/),g(/Highest Bid[^\n]*/),'min '+((document.querySelector('[id$=txtBid]')||{}).value||'-'),g(/\d{1,2}:\d{2}:\d{2}/),/by Satoshian FC/.test(t)?'NUESTRA':'',document.title.split(' » ')[2]].join(' | ')
```

## BID — puja el mínimo si no supera `window.__TOPE` (definirlo antes); no puja si el mínimo es múltiplo exacto de 10,000 (devuelve "redondo": escribir mínimo+700 a mano)
```js
const tb=document.querySelector('[id$=txtBid]');if(!tb)return 'sin campo';let v=parseInt(tb.value.replace(/\D/g,''));if(/by Satoshian FC/.test(document.body.innerText))return 'ya somos los mejores '+v;if(v>window.__TOPE)return 'sobre tope '+v;if(v%10000===0){return 'redondo '+v}setTimeout(()=>document.querySelector('[id$=btnBid]').click(),100);return 'pujado '+v
```
Al guardarlos en sessionStorage usar String.raw para no escapar dos veces.

## R3 — como ROWS2 pero solo devuelve completas las subastas nuevas; las ya vistas con precio distinto salen cortas (`U|id|cierre|precio|postor`) y las iguales se omiten. Guarda lo visto en sessionStorage `SEEN`. Devuelve texto listo para `mercado.py ingest`.
```js
const rows=(0,eval)('(()=>{'+sessionStorage.getItem('ROWS2')+'})()');const seen=JSON.parse(sessionStorage.getItem('SEEN')||'{}');const out=[];for(const r of rows){const p=r.split('|');const k=p[0]+'@'+p[17];if(k in seen){if(seen[k]!==p[18]){seen[k]=p[18];out.push(['U',p[0],p[17],p[18],p[19]].join('|'))}}else{seen[k]=p[18];out.push(r)}}sessionStorage.setItem('SEEN',JSON.stringify(seen));return rows.length+' filas, '+out.length+' con cambios\n'+out.join('\n')
```

## Dato nuevo (19-dic): "Estimated Value"
La ficha de CUALQUIER jugador (propio o ajeno) muestra "Estimated Value: N US$". Leerlo con `(document.body.innerText.match(/Estimated Value[^\n]*/)||[''])[0]` y guardarlo en la nota de la watchlist: Kolczak 42,700 (comprado en 3,000); Cociorvă 261,800.

## TC — resumen de Transfer Compare (abrir antes `/Club/Transfers/TransferCompare.aspx?playerId=ID&browseIds=`)
```js
const t=(document.querySelector('#mainBody')||document.body).innerText;const L=t.split('\n').map(s=>s.trim()).filter(Boolean);const rows=L.filter(s=>/^\d{9}\t/.test(s)).map(s=>{const c=s.split('\t');return c[1].replace('17 (','').replace(')','')+'d/'+c[2].replace(/\s/g,'')+'/'+c[5].slice(0,5)+'/'+c[6].replace(/[^\d]/g,'')});const g=k=>(L.find(s=>s.startsWith(k))||'').replace(/\t+/g,' ');const i=L.indexOf('Search criteria');return document.title.split(' » ')[1]+' | '+g('Average')+' | '+g('Median')+' | '+rows.join(' ; ')+' | CRIT '+L.slice(i+1,i+8).join(', ')
```
Devuelve: nombre | media | mediana | filas `edad/TSI/fecha/precio` | criterios.
