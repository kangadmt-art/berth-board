#!/usr/bin/env python3
# apply147c — v350 part 3: header for the morning of 22 Dec (list 22.12 + DPR 22.12 + signal sheets to the day sheet of 22 Dec, disp 06:40). Programme 22.12 still runs (to 18:00 on 22 Dec).
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 22.12')
B.rep("const NOW=h('12-21 17:59');", "const NOW=h('12-22 09:58');")
B.rep("const HZ=h('12-25 06:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');", "const HZ=h('12-26 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');")
B.rep('<i>List</i><b>21.12 (revised)</b>', '<i>List</i><b>22.12</b>')
B.rep('<i>Signals to</i><b>21 Dec evening (disp 1650)</b>', '<i>Signals to</i><b>22 Dec day (disp 0640)</b>')
B.rep("berthing list 21.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 22.12 · DPR 21.12 (position 07:00) · HM signal sheets to the evening sheet of 21 Dec (disp 16:50) ·", "berthing list 22.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 22.12 · DPR 22.12 (position 07:00) · HM signal sheets to the day sheet of 22 Dec (disp 06:40) ·")
B.rep("const BOARD_SRC='programme 22.12 (meeting of 21 Dec) ·", "const BOARD_SRC='berthing list 22.12 (as at 0700) · DPR 22.12 (0700) · HM signal 21 Dec evening sheet, later issues (disp 1650, 1950) · HM signal 22 Dec day sheet (disp 0640) · programme 22.12 (meeting of 21 Dec) ·")
B.rep("const RUN_TOL=1.10; // the HM berths 229 m vessels in 58¼–68 (~208 m by the panel scale) — allow ~10 % over the measured run", "const RUN_TOL=1.20; // the HM berths 229 m vessels in 58–68: Alisios, 229.2 m, lay at 58–67¾ on 21–23 Dec between Amalfi (49–57) and Predator (69–76½) — a measured clear run of 192 m, ratio 1.19. It was 1.10 till v349, which wrongly ruled a 229 m vessel (Vishva Vijay) out of CJ-8 on 22 Dec")
B.save(); print('saved 147c')
