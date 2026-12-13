#!/usr/bin/env python3
# apply125 — v329 (Mihir 13 Dec 23:02): "barge start hua woh DPR mein mil jayega — barging starting date, barging per day avg and berth avg alag alag kar de".
# A timber row may carry brgFrom ('MM-DD HH:MM', commencement at midstream from the DPR), brg (CBM by barge before berthing) and brgTo (when the barge work stopped).
# r.bg = {from,to,q,avg,live}: finished vessels from brg/brgFrom/brgTo; a vessel still working at midstream from her MS line on the DPR. Shown apart from the berth average.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
# 1. the figure
B.rep("    const fin=done!=null&&done<tNow?done:tNow;\n    return {n,tr,rec:!!rec,norSrc,",
      "    const fin=done!=null&&done<tNow?done:tNow;\n"
      "    // barge work (Mihir, 13 Dec 23:02): cargo taken off by barge at midstream has its own start date and daily average, kept apart from the berth average\n"
      "    const drM=rec?null:DPR.rows.find(x=>x.n===n&&x.loc==='MS'); let bg=null;\n"
      "    if(tr.brgFrom){const f=h(tr.brgFrom);\n"
      "      if(tr.brg){const t=tr.brgTo?h(tr.brgTo):mfA; bg={from:f,to:t,q:tr.brg,avg:t!=null&&t>f?tr.brg/((t-f)/24):null,live:false};}\n"
      "      else if(drM&&drM.upto>0){const t=h(DPR.asOf); bg={from:f,to:t,q:drM.upto,avg:t>f?drM.upto/((t-f)/24):null,live:true,l24:drM.l24,bal:drM.bal};}}\n"
      "    else if(tr.brgq)bg={unk:true};\n"
      "    return {n,tr,bg,rec:!!rec,norSrc,")
B.rep("+(tr.brg?' · AT THE BERTH ONLY: '+nf.format(Math.round(q-tr.brg))+' CBM — '+nf.format(tr.brg)+' CBM came off by barge at midstream before she berthed':'')+(tr.brgq?' · part of this cargo came off by barge (Mihir, 13 Dec) — the quantity is not on a DPA paper, so this rate is too high':'');}}",
      "+(tr.brg?' · berth cargo only, '+nf.format(Math.round(q-tr.brg))+' CBM':'');}}")
B.rep("const tmbAvg=r=>r.avg==null?", "const tmbBg=r=>{const g=r.bg;if(!g)return '';if(g.unk)return '<span style=\"display:block;margin-top:6px;color:var(--warn)\">Also discharged by barge (Mihir, 13 Dec) — no barge line for her on any DPR, so the start date and quantity are not known; the berth average above is too high.</span>';\n"
      "  return `<span style=\"display:block;margin-top:6px\"><span style=\"color:var(--tmb);font-weight:700\">BY BARGE${g.avg!=null?' · avg '+nf.format(Math.round(g.avg/10)*10)+' CBM/day':''}</span><br>started ${fmt(g.from)}${g.live?' · '+nf.format(Math.round(g.q))+' CBM off till DPR '+DPR.d.slice(0,5)+' 0700'+(g.l24!=null?' · last 24 h '+nf.format(g.l24):'')+(g.bal!=null?' · balance '+nf.format(g.bal):''):' · till '+fmt(g.to)+' · '+nf.format(Math.round(g.q))+' CBM'}</span>`;};\n"
      "const tmbAvg=r=>r.avg==null?")
# 2. the full record table
B.rep("<td class=\"d\" data-l=\"Average discharge\">${tmbAvg(r)}${r.avg!=null?r.avgHow:''}</td>", "<td class=\"d\" data-l=\"Average discharge\">${tmbAvg(r)}${r.avg!=null?(r.bg&&!r.bg.unk?'AT THE BERTH · ':'')+r.avgHow:''}${tmbBg(r)}</td>")
# 3. the vessels in port: berth work and barge work
B.rep("<td class=\"d full${dr?'':' mt'}\" data-l=\"Average discharge · work\">${work}</td>", "<td class=\"d full${dr||r.bg?'':' mt'}\" data-l=\"Average discharge · work\">${dr?work:r.bg?'':work}${tmbBg(r)}</td>")
B.rep("const s3=dr?`<div class=\"pbar\">", "const s3=!dr&&r.bg&&r.bg.live?`by barge since ${dmo(r.bg.from)}${r.bg.avg!=null?' · avg <b>'+nf.format(Math.round(r.bg.avg/10)*10)+'</b>/day':''} · ${nf.format(Math.round(r.bg.q))} CBM off`:dr?`<div class=\"pbar\">")
# 4. the compact month tables: berth and barge in two columns
B.rep("<th>Total days</th><th>CBM a day</th><th>Demurrage / despatch</th><th class=\"l\">Agent · stevedore</th></tr>';\n    const keys=", "<th>Total days</th><th>Berth<br>CBM a day</th><th>Barge<br>CBM a day</th><th>Demurrage / despatch</th><th class=\"l\">Agent · stevedore</th></tr>';\n    const keys=")
B.rep("<td>${r.avg!=null?nf.format(Math.round(r.avg/10)*10):'—'}${r.tr.brg?'<br><small style=\"color:var(--dim)\">berth only · '+nf.format(tr0(r.tr.brg))+' by barge</small>':''}${r.tr.brgq?'<br><small style=\"color:var(--warn)\">incl. barge cargo</small>':''}</td><td>${resC(r)}</td>",
      "<td>${r.avg!=null?nf.format(Math.round(r.avg/10)*10):'—'}${r.bg&&!r.bg.unk?'<br><small style=\"color:var(--dim)\">'+nf.format(tr0(r.q-r.bg.q))+' CBM</small>':''}</td><td>${!r.bg?'—':r.bg.unk?'<small style=\"color:var(--warn)\">by barge too<br>not on the DPR</small>':(r.bg.avg!=null?nf.format(Math.round(r.bg.avg/10)*10):'—')+'<br><small style=\"color:var(--dim)\">from '+sd(r.bg.from).slice(0,6)+'<br>'+nf.format(tr0(r.bg.q))+' CBM</small>'}</td><td>${resC(r)}</td>")
B.rep("<td>${sth?nf.format(Math.round(stq/(sth/24)/10)*10):'—'}</td><td>${dm?tmbMoney(dm/24*DEM.usd)+' dem':''}", "<td>${sth?nf.format(Math.round(stq/(sth/24)/10)*10):'—'}</td><td></td><td>${dm?tmbMoney(dm/24*DEM.usd)+' dem':''}")
# 5. the data
B.rep("{n:'Dariya Priya',cbm:44968,brg:20785,pcs:160848,", "{n:'Dariya Priya',cbm:44968,brg:20785,brgFrom:'11-20 11:40',brgTo:'12-03 22:00',pcs:160848,")
B.rep("20,785 CBM CAME OFF BY BARGE AT MIDSTREAM (20 Nov – 3 Dec, DPR 04.12) before she berthed;", "20,785 CBM CAME OFF BY BARGE AT MIDSTREAM — commenced 11:40 on 20 Nov (DPR 21.11), stopped 22:00 on 3 Dec (DPR 05.12: \"from OTB 2200 hrs\"), 20,785 CBM on DPR 04.12 — before she berthed;")
B.rep("{n:'Spica Eternity',cbm:35981,from:'Australia',lp:'',lpn:'',c:'Pine logs',eta:'12-03 16:30',etb:'12-18',note:'", "{n:'Spica Eternity',cbm:35981,brgFrom:'12-04 11:35',from:'Australia',lp:'',lpn:'',c:'Pine logs',eta:'12-03 16:30',etb:'12-18',note:'" + q("WORKING BY BARGE AT MIDSTREAM since 11:35 on 4 Dec (DPR 05.12: at OTB 16:30 on 3 Dec, commenced 11:35) · "))
B.rep("const UPDATED='13 Dec 2026 · 22:58 IST';", "const UPDATED='13 Dec 2026 · 23:05 IST';")
B.save(); print('saved 125')
