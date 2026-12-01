#!/usr/bin/env python3
# apply103c — v307 engine: (1) team answers of 1 Dec (bag vessels past the list ETC; steel slabs) (2) what programme 01.12 showed (24 hours: one berth per programme).
# usage: apply103c.py [board.html]   (default the working board; a second path lets the patch be back-tested on yesterday's board)
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/dpa-berth-board.html', list_tag='TEAM, 1 Dec'); q = B.q

# ---- (1) bag vessels past their list ETC (team, 1 Dec, answer 2)
B.rep("const quote=v.cat==='24H'||/30k|25k/i.test(v.via||''), bagGen=/bag/i.test(v.c)&&v.cat==='GEN';",
      "const quote=v.cat==='24H'||/30k|25k/i.test(v.via||''), bagGen=/bag/i.test(v.c)&&v.cat==='GEN', bagPri=/bag/i.test(v.c)&&v.cat!=='GEN'&&v.cat!=='PPP';")
B.rep("    else if(bagGen)d=win(Math.min(e,perm+48),'bagext');",
      "    else if(bagPri)d=win(perm,'bagpri'); // team, 1 Dec: a bag vessel berthed under a PRIORITY gets no 2-day extension — past her list ETC she is shifted to OTB and loads the rest at anchorage by barge (Manta Sena, 30 Nov). A 6–7 hour extension is a special case when it finishes the cargo — that is the e<=perm+6 branch above.\n"
      "    else if(bagGen){let k=0;while(!(perm<S(k)-7)&&k<60)k++;d=win(Math.min(e,perm+48,S(k)+18),'bagext');} // bag vessel under General: up to 2 days (Mihir, 15 Nov). Seen twice — North Gate (ETC 18 Nov 01:20 → out 19 Nov 09:50) and Safi Alfa (ETC 30 Nov 01:58 → programme out 1 Dec 12:00): she is declared at the first meeting held AFTER her list ETC has passed and goes out about midday of that programme.")
B.rep("    bagext:'bag cargo under General — up to 2 days beyond the list ETC ('+fmt(perm||0)+' → '+fmt((perm||0)+48)+'); DPR '+DPR.d+': '+bl,",
      "    bagext:'bag cargo under General — past her list ETC '+fmt(perm||0)+'; she is declared at the first meeting held after it and leaves about midday of that programme (North Gate 19 Nov, Safi Alfa 1 Dec), never more than 2 days past it; DPR '+DPR.d+': '+bl,\n"
      "    bagpri:'bag cargo under a priority — no extension beyond the list ETC '+fmt(perm||0)+' (team, 1 Dec): she is shifted to OTB and loads the rest at anchorage; DPR '+DPR.d+': '+bl,")
B.rep("bagext:'bag vessel — list ETC ke baad 2 din ki chhoot',", "bagext:'bag vessel (General) — list ETC ke baad wali meeting mein declare',bagpri:'bag vessel priority mein — extension nahi, OTB',")
B.rep("bag cargo under General: perm + 2 days at most (Mihir, 15 Nov) · HP: perm + 10 h at most (team, 27 Nov) ·",
      "bag cargo under General: declared at the first meeting after perm, out about midday of that programme, perm + 2 days at most (Mihir, 15 Nov; North Gate, Safi Alfa) · bag cargo under a PRIORITY: perm, no extension — OTB (team, 1 Dec) · HP: perm + 10 h at most (team, 27 Nov) ·")

# ---- (2) steel slabs (team, 1 Dec, answer 3): geared vessels only · CJ-1 to 5 and CJ-7, 8
B.rep("  if(/steel|coil|slab|plate|project|package|crane|general cargo/.test(x))return R(1,8).concat(C);",
      "  if(/slab/.test(x))return R(1,5).concat(['7','8']);                      // steel slabs: come in geared vessels only · CJ-1 to 5 and CJ-7, 8 (team, 1 Dec)\n"
      "  if(/steel|coil|slab|plate|project|package|crane|general cargo/.test(x))return R(1,8).concat(C);")

# ---- (3) 24 hours: one berth per PROGRAMME — the next 24-hours vessel berths while the earlier one is still alongside with her sailing inside the same window
B.rep("&&!(WINDOW_ALLOT&&x.T>e.t&&x.T<=WX&&firmX(x))).length; // 14 Nov: a General vessel cross-filled against a vacant HP slot never blocks a real HP vessel",
      "&&!((WINDOW_ALLOT||C.k==='24H')&&x.T>e.t&&x.T<=WX&&firmX(x))).length; // 1 Dec: for the 24-HOURS place the window rule is back — programme 01.12 berths Bunun Miracle (24 hrs) at CJ-13 from the morning while Princess Manissa (24 hrs) lies at CJ-7 till 17:45, as Mettle Star / Orion on 7 Nov. Other groups: unchanged (Mihir, 22 Nov). // 14 Nov: a General vessel cross-filled against a vacant HP slot never blocks a real HP vessel")
B.rep("{k:'24H',l:'24-hour',s:'1 berth · a vessel that completes and sails in 24 hours, by seniority ·",
      "{k:'24H',l:'24-hour',s:'1 berth in each programme · the next 24-hours vessel can berth while the earlier one is still alongside, if she sails inside the same window (programme 01.12) · a vessel that completes and sails in 24 hours, by seniority ·")

# ---- (4) a 'Y' flag WITH a printed readiness hour stands in the line, behind the numbered vessels (Kurushima, programme 01.12: STL Y on the expected sheet, readiness 30 Nov 19:00 — she got the steel place at CJ-4 when the two numbered vessels could not use that berth)
B.rep("const RK=(w,k)=>!!(w.rk&&w.rk[k]&&w.rk[k]<98);",
      "const RK=(w,k)=>!!(w.rk&&w.rk[k]&&(w.rk[k]<98||(w.rk[k]===98&&w.rdy!=null))); // 1 Dec: 'Y' (98) with a readiness hour printed counts — last of the line (rkv puts her behind every number); 'Y' with readiness N/A still does not")

# ---- (5) a place is held for a senior only if the first pass really seats her inside the window (Josco Taicang, STL 1: every other berth of the window went to a higher group — HP, SAAGAR, 24 hrs — so the steel place went to the vessel CJ-4 suited)
B.rep("        const s0=sen.find(elsewhere);\n        if(s0){held.push({k:C.k,n:s0.n,r:rkv(s0,C.k),skip:cand[0].n});continue;}",
      "        const s0=sen.find(x=>elsewhere(x)&&(!PRE||PRE.some(p=>p.n===x.n&&(p.prevAt!=null?p.prevAt:p.F)<=WX))); // 1 Dec: second pass — the place waits for the senior only when the first pass seats her inside this window; if the berths she could use go to higher groups, the junior the berth suits takes the place (Kurushima at CJ-4, programme 01.12)\n        if(s0){held.push({k:C.k,n:s0.n,r:rkv(s0,C.k),skip:cand[0].n});continue;}")
B.save(); print('saved 103c', B.path if hasattr(B, 'path') else '')
