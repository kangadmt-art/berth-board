#!/usr/bin/env python3
# apply140e — v343 part 5: Eva Shanghai's quantity as list 18.12 prints it; the stamp.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 18.12'); q = B.q
B.wrow('Eva Shanghai', q('8K 3 · GEN 8 · "SR NO 7" · quantity now printed 50,700 MT (52,000 before) · 200 m · draught 7.0 m'), qty=50700, dr='7')
B.rep("const UPDATED='18 Dec 2026 · 17:20 IST';", "const UPDATED='18 Dec 2026 · 17:17 IST';")
B.save(); print('saved 140e')
