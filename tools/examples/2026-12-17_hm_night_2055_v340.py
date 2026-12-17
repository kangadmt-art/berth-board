#!/usr/bin/env python3
# apply136a — v340 (Mihir 17 Dec 23:17, two images, no text): the HM NIGHT SIGNAL of 17 Dec as re-issued at 20:55 — one row added (12: TCI Anand IN, container berth). The second image is the 19:55 issue again, already on the board.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='HM SIGNAL 17 Dec'); q = B.q
old = "['HM SIGNAL 17 Dec night sheet (disp 19:10, 19:55) — the early morning of 18 Dec: SN Opal and El Matador in, four tanker moves',[["
if B.s.count(old) != 1: B.die('MV night sheet title: %d' % B.s.count(old))
B.s = B.s.replace(old, "['HM SIGNAL 17 Dec night sheet (disp 19:10, 19:55, 20:55) — the early morning of 18 Dec: SN Opal and El Matador in, four tanker moves',[[")
last = "['07:20','SHIFT','Alor 2','CJ-12 · 100–109½ → OTB','Verma','12-18 07:20','container · \"Agent A/C\"']]]"
if B.s.count(last) != 1: B.die('MV night sheet last row: %d' % B.s.count(last))
B.s = B.s.replace(last, last[:-2] + ",['o/c','IN','TCI Anand','OTB → CJ-12 · 101–109½','Deepak','12-18 10:00','" + q('container · 187.3 m · flood · "ETA" (list: due 04:00 on 18 Dec) · behind Alor 2, out 07:20 — est · row added at the 20:55 dispatch') + "']]]")
B.rep('<i>Signals to</i><b>17 Dec night (disp 1910, 1955)</b>', '<i>Signals to</i><b>17 Dec night (disp 1910, 1955, 2055)</b>')
B.rep("HM signal sheets to the night sheet of 17 Dec (disp 19:10, 19:55) · timber desk sheet", "HM signal sheets to the night sheet of 17 Dec (disp 19:10, 19:55, 20:55) · timber desk sheet")
B.rep("const BOARD_SRC='HM signal 17 Dec night sheet (disp 1910, 1955) and day sheet (disp 1021, 1549)", "const BOARD_SRC='HM signal 17 Dec night sheet (disp 1910, 1955, 2055) and day sheet (disp 1021, 1549)")
B.rep("const UPDATED='17 Dec 2026 · 20:39 IST';", "const UPDATED='17 Dec 2026 · 23:18 IST';")
B.save(); print('saved 136a')
