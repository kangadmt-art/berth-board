#!/usr/bin/env python3
# apply158c — v361 part 3: header for the morning of 26 Dec (list 26.12, DPR 26.12, signals to the day sheet of 26 Dec).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
B.rep("const NOW=h('12-25 23:01');", "const NOW=h('12-26 10:59');")
B.rep("const HZ=h('12-29 00:00'); let HZRUN=HZ;", "const HZ=h('12-30 00:00'); let HZRUN=HZ;")
B.rep('<i>List</i><b>24.12 (revised)</b>', '<i>List</i><b>26.12</b>')
B.rep('<i>Signals to</i><b>25 Dec evening (disp 1720)</b>', '<i>Signals to</i><b>26 Dec day (disp 1035)</b>')
a = B.s.index("berthing list 24.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) ·"); e = B.s.index("HM signal sheets to the evening sheet of 25 Dec (disp 17:20) ·", a) + len("HM signal sheets to the evening sheet of 25 Dec (disp 17:20) ·")
print(B.s[a:e])
B.s = B.s[:a] + "berthing list 26.12 (no list came for 22.11, 24.11, 06.12, 13.12, 20.12 or 25.12) · programme 26.12 · DPR 26.12 (position 07:00; no DPR came for 25.12) · HM signal sheets to the day sheet of 26 Dec (disp 08:48, amended 10:35) ·" + B.s[e:]
B.rep("const BOARD_SRC='HM signal 25 Dec evening sheet (disp 1720) ·", "const BOARD_SRC='HM signal 26 Dec day sheet (disp 0848, amended 1035) · berthing list 26.12 (0700) · DPR 26.12 (0700) · HM signal 25 Dec evening sheet, last issue (disp 1720, 2100, 2115; signed 0320 on 26 Dec) ·")
B.save(); print('saved 158c')
