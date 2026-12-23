#!/usr/bin/env python3
# apply149c — v352 part 3: header for the morning of 23 Dec; and ONE ENGINE RULE from the team's answer of 23 Dec:
# the port berths an incoming LOG vessel at CJ-1 to 5 when she is 10 to 15 cm over 10.5 m, on tidal benefit and the agent's undertaking.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 23.12')
B.rep("const NOW=h('12-22 15:04');", "const NOW=h('12-23 12:25');")
B.rep("const HZ=h('12-26 12:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');", "const HZ=h('12-27 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');")
B.rep('<i>List</i><b>22.12 (revised)</b>', '<i>List</i><b>23.12</b>')
B.rep('<i>Signals to</i><b>22 Dec day (disp 0640)</b>', '<i>Signals to</i><b>23 Dec day (disp 1055)</b>')
B.rep("berthing list 22.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 23.12 · DPR 22.12 (position 07:00) · HM signal sheets to the day sheet of 22 Dec (disp 06:40) ·", "berthing list 23.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 23.12 · DPR 23.12 (position 07:00) · HM signal sheets to the day sheet of 23 Dec (disp 10:55) ·")
B.rep("const BOARD_SRC='programme 23.12 (meeting of 22 Dec) ·", "const BOARD_SRC='berthing list 23.12 (as at 0700) · DPR 23.12 (0700) · HM signal 22 Dec evening sheet (disp 1618) and night amendment sheet (disp 2130) · HM signal 23 Dec day sheet (disp 0630 to 1055) · the team\\'s answers of 23 Dec · programme 23.12 (meeting of 22 Dec) ·")
# --- engine: tidal benefit of up to 15 cm at the 10.5 m berths for an incoming log vessel (team, 23 Dec) ---
k = "const maxDr=(b,t)=>(b&&b.tide)?Math.max(b.dr,chanMax(t)||TIDE_MAX):(b&&b.dr)||99;"
B.rep(k, k + "\nconst TIDE5=0.15; // 23 Dec, the team: \"Yes, port is giving\" — an incoming LOG vessel is berthed at CJ-1 to 5 when she is 10 to 15 cm over 10.5 m, on tidal benefit and the agent's undertaking\nconst drv=w=>(w&&w.dr&&isLogs(w.c||'')&&(w.ie||IE[w.n])!=='EXP'&&w.dr>10.5&&w.dr<=10.5+TIDE5+1e-9)?10.5:(w?w.dr:0); // the draught the berth check counts")
for v in ('w', 'x'):
    o = "%s.dr>maxDr(" % v; n = B.s.count(o); assert n == 3, (o, n); B.s = B.s.replace(o, "drv(%s)>maxDr(" % v)
B.rep("const tideFlag=(w,B)=>!(B&&B.dr&&w.dr&&w.dr>B.dr)?null:", "const tideFlag=(w,B)=>!(B&&B.dr&&w.dr&&w.dr>B.dr)?null:(!B.tide&&drv(w)<=B.dr)?`draught ${w.dr} m > chart ${B.dr} m · the port gives tidal benefit of up to 15 cm at CJ-1 to 5 to an incoming log vessel, on the agent's undertaking (the team, 23 Dec)`:")
B.save(); print('saved 149c')
