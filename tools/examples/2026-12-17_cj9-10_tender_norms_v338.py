#!/usr/bin/env python3
# apply134a — v338 (Mihir 17 Dec 16:22, one scanned page, no text): the O&M tender's indicative norms for CJ-9 / CJ-10 — dry bulk 20,000 and break bulk 7,000 tonnes a day, minimum guaranteed throughput 4.5 million MT a year.
# The page itself is NOT a DPA paper: it is not archived and not on the register. On the board: one small new table on the CJ-9 · 10 tab (norm against actual), and a vessel moved between CJ-9 and CJ-10 is counted as one call.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='v338'); q = B.q
# 1 — the new card, between the quay picture and the status list
B.rep("""<div id="pppquay"></div></section>
  <section class="card"><div class="sechead"><h2>CJ-9 and CJ-10 · PPP berths</h2>""",
"""<div id="pppquay"></div></section>
  <section class="card"><div class="sechead"><h2>Tender norm vs actual output</h2><p>Tender mein kitna output likha hai, aur in berths ne asal mein kitna diya — cargo ke hisaab se, aur mahine ke hisaab se.</p></div><div id="pppnorm"></div></section>
  <section class="card"><div class="sechead"><h2>CJ-9 and CJ-10 · PPP berths</h2>""")
# 2 — one call for a vessel moved between the two berths
B.rep("  const rec=PPP_DONE.map(r=>({n:r.n,b:r.b,c:r.c,q:r.q,ie:r.ie,ag:r.ag,F:h(r.mf),T:h(r.out),est:r.est}));", "  let rec=PPP_DONE.map(r=>({n:r.n,b:r.b,c:r.c,q:r.q,ie:r.ie,ag:r.ag,F:h(r.mf),T:h(r.out),est:r.est}));")
B.rep("  rec.sort((a,z)=>z.F-a.F);\n  const stay=r=>(r.T-r.F)/24,mk=",
"""  // v338: a vessel moved between CJ-9 and CJ-10 is ONE call — her rows are joined (made fast at the first berth, left the last); while she is still alongside she is not on the record at all (Coral Bay, CJ-9 12 Dec, CJ-10 from 14 Dec)
  {const J=[];rec.sort((a,z)=>a.F-z.F).forEach(r=>{const p=J.find(x=>x.n===r.n&&r.F-x.T>=-0.01&&r.F-x.T<=6);if(p){if(p.b!==r.b)p.b=p.b+' → '+r.b;p.T=r.T;p.est=r.est;p.q=r.q;}else J.push(Object.assign({},r));});
   rec=J.filter(r=>!P.some(v=>v.T>NOW&&base(v.n)===r.n&&v.F-r.T>=-0.01&&v.F-r.T<=6));}
  rec.sort((a,z)=>z.F-a.F);
  const stay=r=>(r.T-r.F)/24,mk=""")
# 3 — the table itself
B.rep("  H+=head('Completed vessels · record')+recH;\n  el.innerHTML=H;\n",
"""  H+=head('Completed vessels · record')+recH;
  el.innerHTML=H;
  // ---- tender norm against actual (v338; paper given by Mihir, 17 Dec): the O&M tender's indicative norms — dry bulk 20,000 and break bulk 7,000 tonnes a day — and its minimum guaranteed throughput, 4.5 million MT a year
  {const NORM={db:20000,bb:7000,mgt:4500000},isLog=c=>/log|timber/i.test(c||''),kd=r=>isLog(r.c)?'lg':isBreak(r.c||'')?'bb':'db';
   const KD=[['db','Dry bulk',NORM.db,'MT'],['bb','Break bulk · bags, steel, project',NORM.bb,'MT'],['lg','Break bulk · logs',NORM.bb,'CBM']];
   const nrows=KD.map(([k,lab,nm,u])=>{const G=rec.filter(r=>kd(r)===k),S=sum(G),hit=G.filter(r=>(r.q||0)/Math.max(stay(r),0.05)>=nm).length;
     if(!G.length)return `<tr><td class="l"><b>${lab}</b></td><td>${f(nm)} MT</td><td>0</td><td>—</td><td>—</td><td>—</td><td class="l">no vessel completed yet</td></tr>`;
     return `<tr><td class="l"><b>${lab}</b></td><td>${f(nm)} MT</td><td>${S.n}</td><td>${f(S.q)} ${u}</td><td>${S.d.toFixed(1)}</td><td><b>${f(S.rate)} ${u}</b></td><td class="l">${u==='CBM'?'counted in CBM, not tonnes — not compared':`<b>${Math.round(S.rate/nm*100)} %</b> of the norm · ${hit} of ${S.n} vessels at or above it`}</td></tr>`;});
   const nd=dt(NOW),kN=nd.getUTCFullYear()*100+nd.getUTCMonth(),PACE=NORM.mgt/12,dim=k=>new Date(Date.UTC(Math.floor(k/100),k%100+1,0)).getUTCDate(),k0=Math.min(...keys);
   const live=P.filter(v=>v.F<=NOW&&v.T>NOW);
   const mrows=keys.slice().sort((a,z)=>z-a).map(k=>{const G=rec.filter(r=>mk(r)===k),qm=G.filter(r=>!isLog(r.c)).reduce((a,r)=>a+(r.q||0),0),lg=G.filter(r=>isLog(r.c)).reduce((a,r)=>a+(r.q||0),0),cur=k===kN,pace=cur?PACE*(nd.getUTCDate()-1+nd.getUTCHours()/24)/dim(k):PACE;
     return `<tr><td class="l"><b>${FMN[k%100]} ${Math.floor(k/100)}</b>${cur?' <small>so far</small>':''}</td><td><b>${f(qm)}</b>${lg?` <small>+ ${f(lg)} CBM logs</small>`:''}</td><td>${k===k0?'—':f(pace)}</td><td class="l">${k===k0?'record starts 28 Oct — not compared':`<b>${Math.round(qm/pace*100)} %</b> of the pace`+(cur&&live.length?' · working now, counted when they sail: '+live.map(v=>base(v.n)+' '+f(v.q)+' '+(v.u||'MT')).join(', '):'')}</td></tr>`;});
   const pn=document.getElementById('pppnorm');
   if(pn)pn.innerHTML=head('By cargo · completed vessels since 28 October')+tbl(['Cargo','Tender norm · a day','Vessels','Cargo handled','Days at berth','Actual output · a day','Against the norm'],nrows)
     +head('By month · against the guaranteed throughput (4.5 million MT a year = '+f(PACE)+' MT a month)')+tbl(['Month (by berthing)','Cargo handled · MT','Guaranteed pace · MT','Against the pace'],mrows)
     +`<div class="empty" style="text-align:left;margin:6px 0 2px">The norms are the indicative norms of the O&amp;M tender for CJ-9 and CJ-10 — dry bulk <b>20,000</b> and break bulk <b>7,000</b> tonnes a day — and its minimum guaranteed throughput, <b>4.5 million MT a year</b>, as given to the board on 17 Dec; the board has not seen the tender document itself. The berthing list prints the same norms against vessels at these berths (TB Pisces, steam coal: 20,000 · Coral Bay, rice bags: 7,000). Actual output = cargo ÷ days alongside, idle hours included, so it reads a little lower than a rate counted on working hours. A vessel counts in the month she berthed.</div>`;}
""")
B.rep("const UPDATED='17 Dec 2026 · 14:37 IST';", "const UPDATED='17 Dec 2026 · 16:28 IST';")
B.save(); print('saved 134a')
