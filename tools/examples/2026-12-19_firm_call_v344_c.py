#!/usr/bin/env python3
# apply141c — v344 part 3: the clock and the header (programme 19.12 is still the last programme; list 19.12, DPR 19.12 and the signal sheets of 19 Dec are in).
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 19.12'); q = B.q
B.rep("const NOW=h('12-18 16:57');", "const NOW=h('12-19 12:17');")
B.rep("const HZ=h('12-22 05:00'); let HZRUN=HZ; const OPT_HZ=h('12-29 17:00');", "const HZ=h('12-23 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-30 12:00');")
B.rep('<i>List</i><b>18.12</b>', '<i>List</i><b>19.12</b>')
B.rep('<i>Signals to</i><b>18 Dec evening (disp 1550, 1620)</b>', '<i>Signals to</i><b>19 Dec afternoon (disp 1155)</b>')
B.rep("berthing list 18.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 19.12 · DPR 18.12 (position 07:00) · HM signal sheets to the evening sheet of 18 Dec (disp 15:50, 16:20) ·", "berthing list 19.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 19.12 · DPR 19.12 (position 07:00) · HM signal sheets to the afternoon sheet of 19 Dec (disp 11:55) ·")
B.rep("const BOARD_SRC='programme 19.12 (meeting of 18 Dec) ·", "const BOARD_SRC='berthing list 19.12 (as at 0700; saved 10:33 on 19 Dec) · DPR 19.12 (0700) · HM signal 19 Dec day sheet (disp 0610, 0700, 0900) and afternoon sheet (disp 1155) · programme 19.12 (meeting of 18 Dec) ·")
B.save(); print('saved 141c')
