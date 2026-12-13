#!/usr/bin/env python3
# apply124 — v328 (Mihir 13 Dec 22:56 / 22:57): "Dariya Priya per day CBM avg is wrong, the vessel has also discharged via barges" · "AG Varvara also discharged via barges".
# TIMBER.done rows may now carry brg = CBM discharged by barge at midstream BEFORE berthing (from the DPRs), or brgq:1 = barge discharge known, quantity not on a paper.
# The discharge rate (record, month totals, record average) counts only the CBM worked at the berth.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
B.rep("if(sailed){if(q&&done!=null&&w0!=null&&done>w0){avg=q/((done-w0)/24);avgHow=(comm!=null?'commencement':'made fast')+' → '+(tr.done?'completion':'leaving the berth');}}",
      "if(sailed){if(q&&done!=null&&w0!=null&&done>w0){avg=(q-(tr.brg||0))/((done-w0)/24);avgHow=(comm!=null?'commencement':'made fast')+' → '+(tr.done?'completion':'leaving the berth')+(tr.brg?' · AT THE BERTH ONLY: '+nf.format(Math.round(q-tr.brg))+' CBM — '+nf.format(tr.brg)+' CBM came off by barge at midstream before she berthed':'')+(tr.brgq?' · part of this cargo came off by barge (Mihir, 13 Dec) — the quantity is not on a DPA paper, so this rate is too high':'');}}")
B.rep("if(dr.upto>0&&w0!=null&&h(DPR.asOf)>w0+1){avg=dr.upto/((h(DPR.asOf)-w0)/24);", "if(dr.upto>0&&w0!=null&&h(DPR.asOf)>w0+1){avg=(dr.upto-(tr.brg||0))/((h(DPR.asOf)-w0)/24);")
B.rep("const recAvg=full.length?full.reduce((a,r)=>a+r.q,0)/full.reduce((a,r)=>a+(r.done-r.comm)/24,0):null;", "const recAvg=full.length?full.reduce((a,r)=>a+r.q-(r.tr.brg||0),0)/full.reduce((a,r)=>a+(r.done-r.comm)/24,0):null; // barge CBM before berthing is not berth work")
B.rep("stq=S.reduce((a,r)=>a+(r.q||0),0),sth=S.reduce((a,r)=>a+r.stay,0);", "stq=S.reduce((a,r)=>a+(r.q||0)-(r.tr.brg||0),0),sth=S.reduce((a,r)=>a+r.stay,0);")
B.rep("<td>${r.avg!=null?nf.format(Math.round(r.avg/10)*10):'—'}</td><td>${resC(r)}</td>", "<td>${r.avg!=null?nf.format(Math.round(r.avg/10)*10):'—'}${r.tr.brg?'<br><small style=\"color:var(--dim)\">berth only · '+nf.format(tr0(r.tr.brg))+' by barge</small>':''}${r.tr.brgq?'<br><small style=\"color:var(--warn)\">incl. barge cargo</small>':''}</td><td>${resC(r)}</td>")
B.rep("TH='<tr><th class=\"l\">Vessel</th><th>Timber</th><th>Berth</th><th>Berthed under</th><th>CBM</th><th>Arrived</th><th>Berthed</th><th>Completed</th><th>Waited</th><th>At berth</th><th>Total days</th><th>CBM a day</th>", "tr0=x=>Math.round(x),TH='<tr><th class=\"l\">Vessel</th><th>Timber</th><th>Berth</th><th>Berthed under</th><th>CBM</th><th>Arrived</th><th>Berthed</th><th>Completed</th><th>Waited</th><th>At berth</th><th>Total days</th><th>CBM a day</th>")
B.rep("{n:'Dariya Priya',cbm:44968,pcs:160848,from:'New Zealand',c:'Pine logs',ag:'DBC',berth:'16',pri:'SAAGAR',", "{n:'Dariya Priya',cbm:44968,brg:20785,pcs:160848,from:'New Zealand',c:'Pine logs',ag:'DBC',berth:'16',pri:'SAAGAR',")
B.rep("note:'stevedore RSIPL · began at CJ-7, shifted to CJ-16 on the night of 5 Dec (port\\'s convenience) · part of the cargo came off at midstream before berthing · ", "note:'stevedore RSIPL · began at CJ-7, shifted to CJ-16 on the night of 5 Dec (port\\'s convenience) · 20,785 CBM CAME OFF BY BARGE AT MIDSTREAM (20 Nov – 3 Dec, DPR 04.12) before she berthed; 24,183 CBM was worked at the berth — the daily rate counts the berth cargo only (Mihir, 13 Dec) · ")
B.rep("{n:'AG Varvara',cbm:39113,pcs:286513,from:'Australia',c:'Pine logs',ag:'DBC',berth:'5',pri:'SAAGAR',", "{n:'AG Varvara',cbm:39113,brgq:1,pcs:286513,from:'Australia',c:'Pine logs',ag:'DBC',berth:'5',pri:'SAAGAR',")
B.rep("note:'stevedore RSIPL · began at CJ-13, moved to CJ-5 on 28 Nov · ", "note:'stevedore RSIPL · began at CJ-13, moved to CJ-5 on 28 Nov · ALSO DISCHARGED BY BARGE (Mihir, 13 Dec) — the DPRs count the whole 39,112 CBM at the berth and show no barge line for her, so the barge quantity is not known and the daily rate is too high until it is · ")
B.rep("const UPDATED='13 Dec 2026 · 22:43 IST';", "const UPDATED='13 Dec 2026 · 22:58 IST';")
B.save(); print('saved 124')
