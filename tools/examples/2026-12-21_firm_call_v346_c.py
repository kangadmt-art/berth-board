#!/usr/bin/env python3
# apply143c — v346 part 3: header — NOW 21 Dec 11:33, programme 21.12 window, chips, sources.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 21.12'); q = B.q
B.rep("const NOW=h('12-20 02:47');", "const NOW=h('12-21 11:33');")
B.rep("const PROG_END=h('12-20 18:00'); // programme 20.12 (meeting of 19 Dec)", "const PROG_END=h('12-21 18:00'); // programme 21.12 (meeting of 20 Dec)")
B.rep("const HZ=h('12-23 14:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 03:00');", "const HZ=h('12-25 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');")
B.rep('<i>List</i><b>19.12 (revised)</b>', '<i>List</i><b>21.12</b>')
B.rep('<i>Programme</i><b>20.12</b>', '<i>Programme</i><b>21.12</b>')
B.rep('<i>Signals to</i><b>19 Dec night (disp 1915)</b>', '<i>Signals to</i><b>21 Dec day (disp 0625)</b>')
B.rep("berthing list 19.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 20.12 · DPR 19.12 (position 07:00) · HM signal sheets to the night sheet of 19 Dec (disp 19:15) ·", "berthing list 21.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 21.12 · DPR 21.12 (position 07:00; the DPR of 20.12 did not come) · HM signal sheets to the day sheet of 21 Dec (disp 06:25) ·")
B.rep("const BOARD_SRC='programme 20.12 (meeting of 19 Dec) ·", "const BOARD_SRC='berthing list 21.12 (as at 0700) · DPR 21.12 (0700) · programme 21.12 (meeting of 20 Dec) · HM signal 21 Dec day sheet (disp 2225, 0050, 0625) · HM signal 20 Dec — day sheet (0620, 0748), second day sheet (0958 to 1550), evening sheet (1725 to 1812) · programme 20.12 (meeting of 19 Dec) ·")
B.save(); print('saved 143c')
