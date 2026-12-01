#!/usr/bin/env python3
# apply106b — v310 engine, from programme 02.12. usage: apply106b.py [board.html]
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/dpa-berth-board.html', list_tag='x'); q = B.q
# (1) Sea Postman loads 40,015 MT of clay at CJ-4, a 10.5 m berth
B.rep("Object.assign(SAILDR,{'Hai Nam 81':12.6,'Zheng Run':12.63,", "Object.assign(SAILDR,{'Sea Postman':10.5,'Hai Nam 81':12.6,'Zheng Run':12.63,")
# (2) a vessel that can also be served at a general (non-clean) berth freeing later in the window leaves the clean berth to a vessel that has no such berth
B.rep("    if(ranked.length){pick=ranked[0].w;cat=ranked[0].cat;via=ranked[0].via;}\n",
      "    // 1 Dec (programme 02.12): Sea Postman (Govt place, 30K quote, clay) was put at CJ-4 behind Safi Alfa, and CJ-15A, 16, 15 and 13 went to the HP, project and 24-hours vessels, none of which had a general berth to go to.\n"
      "    // So: at a CLEAN berth, the first candidate stands aside when a general berth she can use frees later in this window on a declared sailing, and the next candidate has no such berth.\n"
      "    if(CLEAN.includes(e.b)&&ranked.length>1){const WXn=winEnd(e.t),ncLater=x=>{const A=allowedBerths(x);return o.some(y=>!CLEAN.includes(y.b)&&A.includes(y.b)&&y.T>e.t&&y.T<=WXn&&!(y.est&&!y.nm&&!y.dpr&&y.cat!=='24H')&&(!y.decl||y.decl.on||y.decl.prog)&&!V.some(v=>v.b===y.b&&v.n!==y.n&&v.F>y.T-0.01)&&!((BERTHS.find(bb=>bb.id===y.b)||{}).maxLoa<x.loa));};\n"
      "      while(ranked.length>1&&ncLater(ranked[0].w)&&ranked.slice(1).some(r=>!ncLater(r.w)))ranked.shift();}\n"
      "    if(ranked.length){pick=ranked[0].w;cat=ranked[0].cat;via=ranked[0].via;}\n")
# (3) bag vessel under General past her list ETC: counted at her DPR pace
B.rep("    else if(bagGen){let k=0;while(!(perm<S(k)-7)&&k<60)k++;d=win(Math.min(e,perm+48,S(k)+18),'bagext');}",
      "    else if(bagGen)d=win(e,'bagext'); // 1 Dec, programme 02.12: Blue Shark, 2 days past her list ETC with 7,265 MT left, was NOT declared; Safi Alfa was ordered out on 30 Nov only because the steel vessel needed CJ-4, and then stayed 46 hours past her ETC. The port lets a General bag vessel work on unless a priority vessel needs her berth — so she is counted at her DPR pace. (The rule of this morning — declared at the first meeting after the ETC — failed at once.)")
B.rep("    bagext:'bag cargo under General — past her list ETC '+fmt(perm||0)+'; she is declared at the first meeting held after it and leaves about midday of that programme (North Gate 19 Nov, Safi Alfa 1 Dec), never more than 2 days past it; DPR '+DPR.d+': '+bl,",
      "    bagext:'bag cargo under General — past her list ETC '+fmt(perm||0)+'; the port lets her work on unless a priority vessel needs her berth (Blue Shark not declared on 1 Dec; Safi Alfa ordered out for the steel vessel) — counted at her DPR pace; DPR '+DPR.d+': '+bl,")
B.rep("bagext:'bag vessel (General) — list ETC ke baad wali meeting mein declare',", "bagext:'bag vessel (General) — ETC nikal chuki, DPR ki raftaar se',")
B.rep("bag cargo under General: declared at the first meeting after perm, out about midday of that programme, perm + 2 days at most (Mihir, 15 Nov; North Gate, Safi Alfa) ·",
      "bag cargo under General: at her DPR pace — the port lets her work on unless a priority vessel needs her berth (programme 02.12) ·")
B.save(); print('saved 106b')
