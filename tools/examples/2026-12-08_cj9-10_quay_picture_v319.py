#!/usr/bin/env python3
# apply115 — v319 (Mihir 8 Dec 10:18: "9 10 wale mein bhi uska quay panel wise image bana de to apne ko pata chale kaunse vessel kaise lage hue hain"): a panel-wise quay picture on the CJ-9 · 10 page.
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:80]); s = s.replace(o, n)
R('''<section class="card"><div class="sechead"><h2>CJ-9 and CJ-10 · PPP berths</h2><p id="pppsub"></p></div><div id="ppplist"></div></section>''',
  '''<section class="card"><div class="sechead"><h2>Quay by panel number · CJ-9 and CJ-10</h2><p>Kaun sa vessel kis panel se kis panel tak laga hai, aur beech mein kitni jagah khali hai. North (CJ-8 side) left, south (CJ-11 side) right. Drawn to scale.</p></div><div id="pppquay"></div></section>
  <section class="card"><div class="sechead"><h2>CJ-9 and CJ-10 · PPP berths</h2><p id="pppsub"></p></div><div id="ppplist"></div></section>''')
R("  H+=head('Completed vessels · record')+recH;\n  el.innerHTML=H;\n", "  H+=head('Completed vessels · record')+recH;\n  el.innerHTML=H;\n  pppQuay();\n")
R("// \"PPP wale 9 and 10 berth ka bhi page alag bana de to pata chale udhar kya chal raha hai.\"", r'''// Mihir, 8 Dec 10:18: "9 10 wale mein bhi uska quay panel wise image bana de" — the stretch of quay from panel 64 to 90, to scale: the vessels alongside now (solid), the ones named next (dotted), the free panels between them.
function pppQuay(){
  const el=document.getElementById('pppquay'); if(!el)return;
  const P0=64,P1=90,W=760,X0=20,XW=W-40,m0=PM(P0),mm=PM(P1)-m0,x=p=>X0+(PM(Math.max(P0,Math.min(P1,p)))-m0)/mm*XW,base=n=>n.replace(/ \(.*$/,''),esc=t=>String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;');
  const loaOf=v=>(typeof LOA!=='undefined'&&LOA[v.n])||v.loa||0;
  const inR=v=>v.p&&v.cat!=='SPACE'&&v.p[1]>P0&&v.p[0]<P1,own=v=>v.b==='9'||v.b==='10';
  const now=V.filter(v=>inR(v)&&v.F<=NOW&&v.T>NOW).sort((a,z)=>a.p[0]-z.p[0]),nxt=V.filter(v=>inR(v)&&own(v)&&v.F>NOW).sort((a,z)=>a.F-z.F);
  const MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],s2=t=>{const d=dt(t);return d.getUTCDate()+' '+MN[d.getUTCMonth()]+' '+String(d.getUTCHours()).padStart(2,'0')+':'+String(d.getUTCMinutes()).padStart(2,'0');};
  const BB=[['CJ-8',58,68,0],['CJ-9',68,76,1],['CJ-10',76,85,1],['CJ-11',85,98,0]];
  let g='';
  BB.forEach(([n,a,z,o])=>{const xa=x(a),xz=x(z);g+=`<rect x="${xa}" y="30" width="${xz-xa}" height="16" fill="${o?'var(--quay2)':'var(--quay)'}" stroke="var(--line2)" stroke-width="1"/><text x="${(xa+xz)/2}" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="${o?'var(--fg)':'var(--dim)'}">${n}${o?' · 12.0 m':''}</text>`;});
  for(let p=P0;p<=P1;p++){const xp=x(p),big=p%2===0;g+=`<line x1="${xp}" y1="46" x2="${xp}" y2="${big?54:50}" stroke="var(--muted)" stroke-width="1"/>`+(big?`<text x="${xp}" y="66" text-anchor="middle" font-size="11" fill="var(--muted)">${p}</text>`:'');}
  const hull=(v,y,dot)=>{const a=x(v.p[0]),z=x(v.p[1]),w=Math.max(8,z-a),mine=isMine(v.n),o=own(v),col=mine?'var(--brass)':o?'var(--ok)':'var(--dim)',nm=base(v.n),fs=w<110?10:12,max=Math.max(4,Math.floor(w/(fs*0.6))),t1=nm.length>max?nm.slice(0,max-1)+'…':nm,t2=pr(v.p)+(loaOf(v)?' · '+Math.round(loaOf(v))+' m':'');
    return `<path d="M${a+10},${y} H${z-10} Q${z},${y} ${z},${y+10} V${y+24} Q${z},${y+34} ${z-10},${y+34} H${a+10} Q${a},${y+34} ${a},${y+24} V${y+10} Q${a},${y} ${a+10},${y} Z" fill="${dot?'none':o?'var(--panel2)':'none'}" stroke="${col}" stroke-width="${mine?2.2:1.5}"${dot?' stroke-dasharray="4 4"':''}/><text x="${a+w/2}" y="${y+15}" text-anchor="middle" font-size="${fs}" font-weight="700" fill="${o?'var(--fg)':'var(--muted)'}">${esc(t1)}</text><text x="${a+w/2}" y="${y+28}" text-anchor="middle" font-size="${Math.min(fs,10.5)}" fill="var(--muted)">${w>90?esc(t2):esc(pr(v.p))}</text>`;};
  now.forEach(v=>{g+=hull(v,78,false);});
  // free runs between the vessels alongside, inside the two berths
  const occ=now.map(v=>[Math.max(P0,v.p[0]),Math.min(P1,v.p[1])]),gaps=[];let cur=P0;occ.forEach(([a,z])=>{if(a>cur)gaps.push([cur,a]);cur=Math.max(cur,z);});if(cur<P1)gaps.push([cur,P1]);
  const GG=gaps.map(([a,z])=>[Math.max(a,68),Math.min(z,85)]).filter(([a,z])=>z-a>=0.5);
  GG.forEach(([a,z])=>{const xa=x(a),xz=x(z),mt=Math.round(PM(z)-PM(a));g+=`<line x1="${xa+3}" y1="95" x2="${xz-3}" y2="95" stroke="var(--warn)" stroke-width="1.5"/><line x1="${xa+3}" y1="90" x2="${xa+3}" y2="100" stroke="var(--warn)" stroke-width="1.5"/><line x1="${xz-3}" y1="90" x2="${xz-3}" y2="100" stroke="var(--warn)" stroke-width="1.5"/>`+(xz-xa>46?`<text x="${(xa+xz)/2}" y="89" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">khali ${mt} m</text>`:'');});
  if(nxt.length){g+=`<text x="${X0}" y="134" font-size="11" fill="var(--muted)">Next (programme / signal) — dotted:</text>`;nxt.slice(0,2).forEach((v,i)=>{g+=hull(v,140+i*40,true);});}
  const H=nxt.length?150+Math.min(2,nxt.length)*40:124;
  const frac2=q=>frac(q),side=(v,dir)=>{const o=now.filter(u=>u!==v&&(dir<0?u.p[1]<=v.p[0]+0.01:u.p[0]>=v.p[1]-0.01)).sort((a,z)=>dir<0?z.p[1]-a.p[1]:a.p[0]-z.p[0])[0];if(!o)return '—';const a=dir<0?o.p[1]:v.p[1],z=dir<0?v.p[0]:o.p[0];return `${Math.round(PM(z)-PM(a))} m · ${frac2(Math.round((z-a)*4)/4)} panel${z-a>1?'s':''} <small>(${base(o.n)})</small>`;};
  const rows=now.filter(own).map(v=>`<tr><td class="l"><b>${esc(base(v.n))}</b></td><td>CJ-${v.b}</td><td><b>${pr(v.p)}</b></td><td>${loaOf(v)?Math.round(loaOf(v))+' m':'—'}</td><td>${side(v,-1)}</td><td>${side(v,1)}</td><td class="l">${s2(v.F)}</td></tr>`).concat(nxt.map(v=>`<tr><td class="l"><b>${esc(base(v.n))}</b> <small>next</small></td><td>CJ-${v.b}</td><td><b>${pr(v.p)}</b></td><td>${loaOf(v)?Math.round(loaOf(v))+' m':'—'}</td><td>—</td><td>—</td><td class="l">about ${s2(v.F)}</td></tr>`));
  const free=GG.length?GG.map(([a,z])=>`<b>${frac(a)}–${frac(z)}</b> (${Math.round(PM(z)-PM(a))} m)`).join(' · '):'none';
  el.innerHTML=`<div style="overflow-x:auto;-webkit-overflow-scrolling:touch"><svg viewBox="0 0 ${W} ${H}" style="display:block;width:100%;min-width:640px;height:auto" role="img" aria-label="Quay from panel 64 to 90 with the vessels at CJ-9 and CJ-10"><rect x="0" y="0" width="${W}" height="${H}" fill="var(--water)" rx="8"/>${g}</svg></div>
   <div class="empty" style="text-align:left;margin:8px 0 6px">Khali jagah CJ-9 / CJ-10 par abhi: ${free}. Bharा hull = abhi laga hua · <span style="color:var(--brass)">moti line = apna vessel</span> · halka = padosi berth (CJ-8, CJ-11) · dotted = agla vessel. Panels list / signal ke; lambai (m) panel ke naap se.</div>
   ${rows.length?`<div class="sdwrap"><table class="sdt"><tr><th class="l">Vessel</th><th>Berth</th><th>Panels</th><th>LOA</th><th>North side gap</th><th>South side gap</th><th class="l">Alongside since</th></tr>${rows.join('')}</table></div>`:'<div class="empty">No vessel alongside CJ-9 or CJ-10 at this hour.</div>'}`;
}
// "PPP wale 9 and 10 berth ka bhi page alag bana de to pata chale udhar kya chal raha hai."''')
s = s.replace('Bharा hull', 'Bhara hull')
open(p, 'w', encoding='utf-8').write(s); print('ok', p)
