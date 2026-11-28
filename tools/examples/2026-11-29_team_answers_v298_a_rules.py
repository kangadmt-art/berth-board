#!/usr/bin/env python3
# apply94 — v298. 29 Nov 03:37, no text: the TEAM'S ANSWERS (attachment.txt) to the 7 questions, the blank cargoes, gear by LOA, and the final allotment sequence.
# Their point 1 turns the daily question round: the BOARD is to give, before 10:00, who will declare completion, who bids HP, who is ready at 30K / norm + 15 %, who may decline.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
# ---------- 1. gear by length (team): 225 m and above generally gearless, 200 m and below generally geared ----------
B.rep("const isGearless=w=>{const g=gearOf(w.n).g;return g==='GL'?true:g==='G'?false:(w.loa||LOA[w.n]||0)>200;};",
      "const isGearless=w=>{const g=gearOf(w.n).g,l=(w.loa||LOA[w.n]||0);return g==='GL'?true:g==='G'?false:l>=225?true:l<=200?false:l>215;}; // team, 29 Nov: 225 m and above are generally gearless, 200 m and below generally geared, and vessels of 201–224 m hardly come (the board splits that gap at 215 m); a shore-crane need is printed in the list remark")
B.rep("const GEARLESS=w=>(w.loa||LOA[w.n]||0)>200;", "const GEARLESS=w=>isGearless(w);")
# ---------- 2. the cargoes the team had left blank ----------
B.rep("  if(/windmill/.test(x))return C.slice();\n",
      "  if(/windmill/.test(x))return C.slice();\n  if(/bitumen/.test(x))return ['3'];                                         // a bitumen tanker berths only at CJ-3 (team, 29 Nov)\n")
B.rep("  if(/clay|feldspar|kaolin/.test(x)&&!/bentonite/.test(x))return",
      "  if(/bentonite/.test(x)&&!/bag|clay|kaolin/.test(x))return ['4'];           // bentonite in bulk: only CJ-4, never a gearless vessel (team, 29 Nov)\n  if(/barite|manganese ore/.test(x))return GL?['7','8','16']:['5','7','8','16']; // barite and manganese ore: the berths iron ore uses (team, 29 Nov)\n  if(/clay|feldspar|kaolin/.test(x)&&!/bentonite/.test(x))return")
# ---------- 3. HP and the 30K line ----------
B.rep("const JUMBO=c=>/jumbo|j[- ]?bag/i.test(c||'');",
      "const JUMBO=c=>/jumbo|j[- ]?bag/i.test(c||'');\n"
      "const BID50=c=>/pellet|aggregate|coal|coke|iron ore|\\bore\\b|limestone|gypsum|clinker|bauxite/i.test(c||''); // cargo that can give 50,000 a day — the HP bid goes to these first (MSC Magali coal 26 Nov; Zheng Run pellets and Pacific Apex aggregates 28 Nov, over the clay and salt vessels senior to them). Salt and clay bid too (team, 29 Nov) and take HP when no such vessel is in line.\n"
      "const QTIER=c=>/clay|kaolin|feldspar|bentonite/i.test(c||'')?1:0; // the 30K / 25K / 10K line goes by the quote, highest first: salt, coal, pellets, aggregates give 30K; clay stands behind them (28 Nov: Meghna Prestige, salt, HP 2, took \"GOVT(30K)\" past Sea Postman, clay, HP 1). Board's reading — asked of the team.\n"
      "const QUOTE_IN_HP=false; // team, 29 Nov: a vacant HP berth is never given to a 30K / 25K vessel — it moves to the next priority\n"
      "const DECLINED={'Tai Keystone':'28 Nov ki meeting mein agent ne Govt priority ki berth nahi li (team, 29 Nov)'}; // vessels whose agent refused a berth at a meeting — shown as \"mana kar sakti hai\"; the projection still seats her. Take a name out when she berths.")
B.rep("if(k==='HP'){l=l.filter(w=>(+w.q||0)>=40000&&!/salt|clay/i.test(w.c||'')) /* meeting of 28 Nov: the bid is at 50,000 a day — pellets and aggregates took both places over the salt and clay vessels senior to them in the column; salt takes a vacant Govt / Coastal place at 30K instead */",
      "if(k==='HP'){l=l.filter(w=>(+w.q||0)>=40000) /* team, 29 Nov: salt and clay vessels bid for HP too — the exclusion of 28 Nov is withdrawn; the order below puts the 50K cargoes first */")
B.rep("l=hpOrder(l);}return l;};", "l=hpOrder(l);l=l.filter(w=>BID50(w.c)).concat(l.filter(w=>!BID50(w.c)));}return l;};")
B.rep("baseUse.filter(w=>Q7(w)&&RK(w,k)).sort((a,z)=>rkv(a,k)-rkv(z,k))", "baseUse.filter(w=>Q7(w)&&RK(w,k)).sort((a,z)=>(QTIER(a.c)-QTIER(z.c))||(rkv(a,k)-rkv(z,k)))")
B.rep(":baseUse.filter(w=>RK(w,'HP')||Q7(w)).sort((a,z)=>(a.rep||0)-(z.rep||0))", ":baseUse.filter(w=>RK(w,'HP')||Q7(w)).sort((a,z)=>(QTIER(a.c)-QTIER(z.c))||((a.rep||0)-(z.rep||0)))")
B.rep("      if(!ranked.length&&vac.includes('HP')){const q7=pools.HPQ('HP')", "      if(QUOTE_IN_HP&&!ranked.length&&vac.includes('HP')){const q7=pools.HPQ('HP')")
# ---------- 4. 24 hours: with no 24-hours vessel the berth moves to the NEXT priority — no 30K vessel there (team's sequence, 29 Nov) ----------
B.rep("{k:'24H',l:'24-hour',s:'1 berth · a vessel that completes and sails in 24 hours, by seniority · else a 30k, then 25k, then 10k quote vessel',max:1,fb:'HPQ'},",
      "{k:'24H',l:'24-hour',s:'1 berth · a vessel that completes and sails in 24 hours, by seniority · with no such vessel the berth moves to the next priority (team, 29 Nov — no 30K vessel here)',max:1},")
B.rep("{k:'HP',l:'Higher productivity',s:'2 berths · only a parcel of 40,000 MT or more qualifies · bid 40,000 to 50,000, highest bid wins, equal bids go by seniority · a vacant place: the first SAAGAR project vessel; then the berth goes down the order (sequence note, Mihir 27 Nov)',max:2},",
      "{k:'HP',l:'Higher productivity',s:'2 berths · only a parcel of 40,000 MT or more qualifies · every cargo bids, salt and clay too · highest bid wins, so the cargo that can give 50,000 a day (pellets, aggregates, coal, ore) comes first; equal bids go by seniority · a vacant HP place: only a SAAGAR project vessel, never a 30K vessel — else the berth goes down the order (team, 29 Nov)',max:2},")
# ---------- 5. data: a usable rate where the DPR day is not a day's rate; AG Varvara's list ETC ----------
B.rep("hk:12,noPace:1,note:'THE DAY OF THE SHIFT — work stopped at CJ-5 19:35", "hk:12,noPace:1,rate:2650,note:'THE DAY OF THE SHIFT — work stopped at CJ-5 19:35")
B.rep("hk:11,noPace:1,note:'only 282 packages", "hk:11,noPace:1,rate:1074,note:'only 282 packages")
B.rep("{b:'5',n:'AG Varvara',nm:4000,p:[30.5,39.25],c:'JAS pine logs',q:39113,u:'CBM',cat:'SAAGAR',f:'11-28 23:00',t:'12-05 08:52',est:1,",
      "{b:'5',n:'AG Varvara',nm:4000,p:[30.5,39.25],c:'JAS pine logs',q:39113,u:'CBM',cat:'SAAGAR',f:'11-28 23:00',t:'12-05 08:52',lt:'12-05 08:52',est:1,")
B.rep(" // partial:1 = the vessel worked only part of the 24 h", " // rate = the day's rate to use where the 24-hour figure is not one (a shift day, a short day) — read only by the declaration rule\n // partial:1 = the vessel worked only part of the 24 h")
# ---------- 6. WHEN A BERTH FALLS VACANT — the declaration rule ----------
B.rep("V.forEach(v=>{v.F=h(v.f);v.T=h(v.t);v.T0=v.T;v.listT=v.lt?h(v.lt):v.T;v.g=grp(v.c);v.fixed=1;v.loa=LOA[v.n];",
      "V.forEach(v=>{v.F=h(v.f);v.T=h(v.t);v.T0=v.T;v.est0=!!v.est;v.listT=v.lt?h(v.lt):v.T;v.g=grp(v.c);v.fixed=1;v.loa=LOA[v.n];")
B.rep("  v.paceT=v.T;v.T=PROG_END;v.est=1;v.noOut=1;});\n",
"""  v.paceT=v.T;v.T=PROG_END;v.est=1;v.noOut=1;});
// DECLARATION RULE (v298 — team, 29 Nov, Q1, and what the meetings of 27 and 28 Nov did). A berth is given only when the agent of the vessel alongside DECLARES her completion at the 11:00 meeting.
// He works it out from the cargo left and the present rate, and "if he feels she will not complete by 18:00 the next day he generally does not declare". The record adds that he is in no hurry:
// a vessel finishing inside her permissible time was declared only (a) when the work was over before the meeting, or (b) when her LIST ETC too fell inside that meeting's window.
//   28 Nov, declared: Asian Summit (pace 10:35, ETC 22:59), Zheng Hui (12:55 / 16:15), Hai Nam 81 (ETC 01:54), MSC Magali (pace 23:50). Not declared: Safi Alfa (pace 29 Nov 04:35 but ETC 30 Nov 01:58),
//   DSM London (pace 29 Nov 07:30, ETC 30 Nov 13:50). 27 Nov: nobody — Asian Summit's ETC, MSC Magali's and Zheng Hui's pace all lay outside the window. All eight fit.
// For every vessel alongside that the programme in hand does not send out: e = DPR pace finish, perm = list ETC, S(k) = the start of the window of meeting k (k = 0 the next meeting), 3 hours' margin at the window's end.
//   e inside perm → the first meeting with e before the meeting hour (free at that window's start), or with perm inside its window (free at perm) — in short the LATER of the two, not the earlier (the rule of 11 Nov).
//   e past perm   → a 30K / 24-hours vessel: perm (Hai Nam 81) · bag cargo under General: perm + 2 days at most (Mihir, 15 Nov) · HP: perm + 10 h at most (team, 27 Nov) ·
//                   anyone else runs on at her pace; at the first meeting held after her time is over the port can order her out (Karpathos Dawn 9 Nov, Alberta 13 Nov) — taken as the middle of that window.
//   no day's rate → the list ETC / the estimate entered.        Never before the end of the programme in hand.
// This pass has the last word on T for these vessels; the two passes above still write their flags, which are cleared here (the note of this pass is the one shown).
V.forEach(v=>{if(!POOL.includes(v.b)||v.cat==='SPACE')return;
  const rows=V.filter(x=>x.n===v.n), last=rows.slice().sort((a,z)=>z.T-a.T)[0], first=rows.slice().sort((a,z)=>a.F-z.F)[0];
  if(v!==last||!(v.T>NOW))return;
  if(PROG_SAIL.has(v.n)&&v.T0<=PROG_END){v.decl={prog:1,k:-1,T:v.T,e:null,perm:null,why:'prog'};return;}
  const r=dprOf(v.n), rate=r?(r.rate||((r.partial||r.noPace)?0:r.l24)):0;
  const ok=first.F<=NOW&&r&&NOW-h(DPR.asOf)<=36&&/^CJ/.test(r.loc||'')&&r.bal>0&&rate>0&&(r.rate||first.F<=h(DPR.asOf)-24);
  const e=ok?Math.max(h(DPR.asOf)+r.bal/rate*24+(r.lag||0),v.F+2):null, perm=(v.lt||!v.est0)?v.listT:null;
  const quote=v.cat==='24H'||/30k|25k/i.test(v.via||''), bagGen=/bag/i.test(v.c)&&v.cat==='GEN';
  const S=k=>PROG_END+24*k, MG=3, x0=v.noOut?v.paceT:v.T;
  const win=(x,why)=>{for(let k=0;k<60;k++){if(x<=S(k)-7)return{T:S(k),k,why:'done'};if(x<=S(k)+24-MG)return{T:Math.max(x,S(k)),k,why};}return{T:x,k:60,why};};
  let d=null;
  if(e!=null&&perm!=null){
    if(e<=perm+6){for(let k=0;k<60&&!d;k++){if(e<=S(k)-7)d={T:S(k),k,why:'done'};else if(perm<=S(k)+24-MG)d={T:Math.max(perm,S(k)),k,why:'etc'};} if(!d)d={T:perm,k:60,why:'etc'};}
    else if(quote)d=win(perm,'bound');
    else if(bagGen)d=win(Math.min(e,perm+48),'bagext');
    else if(v.cat==='HP')d=win(Math.min(e,perm+10),'hpext');
    else{let k=0;while(S(k)-7<perm-6&&k<60)k++;const f=S(k)+12;d=e<=f?win(e,'pace'):{T:f,k,why:'forced'};}}
  else if(e!=null)d=win(e,'paceonly');
  else if(first.F>NOW)d=win(x0,'coming');
  else if(perm!=null)d=win(perm,'etconly');
  else{let k=0;while(x0>S(k)-7&&k<60)k++;d={T:S(k),k,why:'guess'};} // a bare estimate — no list ETC, no norm pace, no day's rate: her berth is counted only once the work should be over before a meeting (27 and 28 Nov: Jumbo Kinetic and Xin Hai Tong 71 were not declared)
  const T=Math.max(d.T,PROG_END), M=fmt(S(d.k)-7).replace(/ \\d\\d:\\d\\d$/,''), bl=r&&e!=null?nf.format(r.bal)+' left at '+nf.format(Math.round(rate))+' a day → about '+fmt(e):'';
  const N={done:'DPR '+DPR.d+': '+bl+' — the work is over before the meeting of '+M+', so her completion is declared there and the berth is free from '+fmt(T)+(perm!=null?' (list ETC '+fmt(perm)+')':''),
    etc:'DPR '+DPR.d+': '+bl+'; list ETC '+fmt(perm||0)+' — the agent declares her at the meeting of '+M+', when the list ETC too falls inside the window; berth free at the list ETC',
    bound:'30K / 24-hours vessel — held to her list ETC '+fmt(perm||0)+(bl?'; DPR '+DPR.d+': '+bl:''),
    bagext:'bag cargo under General — up to 2 days beyond the list ETC ('+fmt(perm||0)+' → '+fmt((perm||0)+48)+'); DPR '+DPR.d+': '+bl,
    hpext:'HP — up to 10 hours beyond the list ETC '+fmt(perm||0)+'; DPR '+DPR.d+': '+bl,
    pace:'past her list ETC ('+fmt(perm||0)+') — DPR '+DPR.d+': '+bl+'; declared at the meeting of '+M,
    forced:'DPR '+DPR.d+': '+bl+' — far past her list ETC '+fmt(perm||0)+', so not declared; the port can move her out at the meeting of '+M+', the first after her time is over (Karpathos Dawn, 9 Nov) → taken as '+fmt(T),
    paceonly:'no ETC on the list — DPR '+DPR.d+': '+bl+'; declared at the meeting of '+M,
    etconly:'no day\\'s rate on the DPR — list ETC '+fmt(perm||0)+'; declared at the meeting of '+M,
    guess:'no ETC on the list and no day\\'s rate on the DPR — only the board\\'s estimate ('+fmt(x0)+'); her berth is counted from the meeting of '+M+', when the work should be over',
    coming:''}[d.why]||'';
  v.declWas=v.T; if(Math.abs(T-v.T)>0.01){v.T=T;v.est=1;}
  if(e!=null)v.dpr=1; v.noOut=0;v.overrun=0;v.overstay=0;v.overrunTol=0;v.extTo=0;
  if(N){v.declNote=N;v.dprNote=N;}
  v.decl={on:d.k===0,k:d.k,T,e,perm,why:d.why};});
""")
B.rep("const etcTxt=v=>fmt(v.T)+(v.noOut?", "const etcTxt=v=>v.declNote?fmt(v.T)+' <span style=\"color:var(--brk)\">('+v.declNote+')</span>':fmt(v.T)+(v.noOut?")
# ---------- 7. Priority tab: who will declare completion at the next meeting ----------
B.rep(" const D={NOW,HZ,PE:PROG_END,opt:OPTRES,",
      " const _M=PROG_END-7,_rd=w=>w.rdy!=null&&w.rdy<=_M+0.01,_hp=W.filter(w=>w.rk&&w.rk.HP<98&&(+w.q||0)>=40000&&_rd(w)&&!w.noHP).sort((a,z)=>a.rk.HP-z.rk.HP),_q7=W.filter(w=>Q7(w)&&_rd(w)).sort((a,z)=>(QTIER(a.c)-QTIER(z.c))||((a.rep||0)-(z.rep||0))),_nm=w=>({n:w.n,c:w.c,mine:isMine(w.n)});\n"
      " const D={NOW,HZ,PE:PROG_END,opt:OPTRES,declined:Object.keys(DECLINED).filter(n=>W.some(w=>w.n===n)).map(n=>({n,why:DECLINED[n]})),hp50:_hp.filter(w=>BID50(w.c)).map(_nm),hpX:_hp.filter(w=>!BID50(w.c)).map(_nm),q7a:_q7.filter(w=>!QTIER(w.c)).map(_nm),q7b:_q7.filter(w=>QTIER(w.c)).map(_nm),\n"
      "  decl:V.filter(v=>v.decl&&!v.decl.prog&&POOL.includes(v.b)).map(v=>({b:v.b,n:v.n,c:v.c,cat:v.slot||v.cat,on:v.decl.on,T:v.decl.T,e:v.decl.e,perm:v.decl.perm,why:v.decl.why,mine:isMine(v.n)})),")
B.rep("<div class=\"sec\"><div class=\"sechead\"><h2>Agle 2 din · kaun lagega · priority-wise</h2>",
      "<div class=\"sec\"><div class=\"sechead\"><h2>Agli meeting · kaun berth chhodegi</h2><p id=\"dclsub\"></p></div><div class=\"tw\"><table class=\"pt\" id=\"dcl\"></table></div><div id=\"dclx\" style=\"margin-top:10px;font-size:14px;line-height:1.7\"></div></div>\n<div class=\"sec\"><div class=\"sechead\"><h2>Agle 2 din · kaun lagega · priority-wise</h2>")
B.rep("function next2(){",
"""function declTab(){ // team, 29 Nov: before 10:00 the board says who will declare completion at the meeting, who bids HP, who is ready at 30K, who may decline. One small table + three lines.
 const S=D.PE, M=S-7, E=S+24, ord=['1','2','3','4','5','6','7','8','13','14','15','15A','16'];
 root.getElementById('dclsub').innerHTML=`${fd(M)} · 11:00 ki meeting · berth ${ft(S)} se ${ft(E)} tak ke liye. Agent completion tabhi declare karta hai jab use lage ki vessel is window mein khatam ho jayegi.`;
 const WHY={done:'kaam meeting se pehle khatam',etc:'list ETC bhi window ke andar',bound:'30K / 24-hrs — list ETC par',bagext:'bag vessel — 2 din ki chhoot tak',hpext:'HP — list ETC + 10 ghante tak',pace:'list ETC nikal gaya — speed se',forced:'list ETC nikal gaya — port hata sakta hai',paceonly:'list mein ETC nahi — speed se',etconly:'DPR speed nahi — list ETC se',guess:'sirf andaza — list ETC / speed nahi',coming:'abhi lagni hai — norm se andaza'};
 const rows=D.decl.slice().sort((a,b)=>ord.indexOf(a.b)-ord.indexOf(b.b)).map(r=>{const ex=[WHY[r.why]||''];if(r.e!=null)ex.push('speed se ~'+ft(r.e));if(r.perm!=null)ex.push('list ETC '+ft(r.perm));
   return `<tr class="${r.mine?'me':''}"><td class="bj"${r.on?'':' style="color:var(--dim)"'}>CJ-${r.b}</td><td class="l"><b>${esc(short(r.n))}</b>${r.mine?' <span class="mini m">Mihir</span>':''}<small>${esc(r.c)}</small></td><td class="l"><b style="color:var(--${r.on?'warn':'dim'})">${r.on?'DECLARE':'NAHI'}</b> <span style="white-space:nowrap">· ${r.on?'khali ~'+ft(r.T):'~'+ft(r.T)+' tak'}</span><small>${ex.filter(Boolean).join(' · ')}</small></td></tr>`;}).join('');
 root.getElementById('dcl').innerHTML=`<tr><th>Berth</th><th class="l">Vessel</th><th class="l">Completion declare?</th></tr>`+rows;
 const nm=l=>l.length?l.map(w=>esc(short(w.n))+(w.mine?' (Mihir)':'')).join(' · '):'koi nahi';
 root.getElementById('dclx').innerHTML=`<div><b>HP ki bid</b> — parcel 40,000 MT+, tayyar. 50K de sakti hain: ${nm(D.hp50)}${D.hpX.length?' <span style="color:var(--dim)">| peeche (salt / clay): '+nm(D.hpX)+'</span>':''}</div><div><b>30K / 25K</b> — khali Govt / Coastal jagah ke liye, tayyar: ${nm(D.q7a)}${D.q7b.length?' <span style="color:var(--dim)">| peeche (clay): '+nm(D.q7b)+'</span>':''}</div><div><b>Mana kar sakti hai:</b> ${D.declined.length?D.declined.map(x=>esc(short(x.n))+' <span style="color:var(--dim)">— '+esc(x.why)+'</span>').join(' · '):'koi nahi'}</div>`;
}
function next2(){""")
B.rep("mineHtml();atBerth();next2();render();", "mineHtml();atBerth();declTab();next2();render();")
B.save(); print('saved 94')
