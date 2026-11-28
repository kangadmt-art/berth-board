#!/usr/bin/env python3
# apply94d — v298: the "next meeting, berth by berth" section reads the same rules — a berth is "khali" only when the declaration rule says her completion is declared at this meeting; HP names: 40,000 MT+, the 50K cargoes first; 30K names: clay last.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html')
B.rep("      r.st=r.t<=WE+0.01?'K':'C';r.est=!!last.est||!!last.dpr;if(r.st==='C')return r;}",
      "      r.st=(last.decl?(!!last.decl.prog||!!last.decl.on):r.t<=WE+0.01)?'K':'C';r.est=!!last.est||!!last.dpr;if(r.st==='C')return r;} // v298: the declaration rule decides (a berth free exactly at the window's end is for the next meeting)")
B.rep("    const queue=L=>L==='HP'?(HP_NO_BID?[]:pool.map(c=>c.w)):W.filter(",
      "    const queue=L=>L==='HP'?(HP_NO_BID?[]:(l=>l.filter(w=>BID50(w.c)).concat(l.filter(w=>!BID50(w.c))))(pool.map(c=>c.w).filter(w=>(+w.q||0)>=40000))):W.filter(")
B.rep("c=W.filter(w=>Q7(w)&&RK(w,'HP')&&ready(w)).sort((a,z)=>rkv(a,'HP')-rkv(z,'HP')).filter(suits);if(c.length)v5='Q7';}",
      "c=W.filter(w=>Q7(w)&&RK(w,'HP')&&ready(w)).sort((a,z)=>(QTIER(a.c)-QTIER(z.c))||(rkv(a,'HP')-rkv(z,'HP'))).filter(suits);if(c.length)v5='Q7';}")
# the live call: a berth that comes free exactly at the window's end belongs to the next meeting (CJ-7 behind Jumbo Kinetic put Tai Keystone into the 29 Nov call)
B.rep("x.prevAt!=null&&fa(x)<=end&&x.F<=end+6&&", "x.prevAt!=null&&fa(x)<end-0.01&&x.F<=end+6&&")
B.save(); print('saved 94d')
