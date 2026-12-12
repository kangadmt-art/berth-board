#!/usr/bin/env python3
# apply121b — v325 part 2: the few waiting-sheet changes of the revised list 12.12.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 12.12 (revised)')
B.wrow('Rui Yuan', '(ETA sheet) ETA and READINESS now 13 DEC 05:00 · prilled urea in bulk 22,617 MT EXP · "TRANSHIPMENT" (daughter vessel)', rdy='12-13 05:00')
B.wrow('Predator', '8K 9 · GEN 21 · "SR NO 7"', rk="'8K':9,GEN:21")
B.wrow('Adam A', '(ETA sheet) ETA now 12 Dec 12:00 · N/A · "DD-10.5M 25K/10K"')
B.wrow('Vortex Bulk', '(ETA sheet) ETA now 14 Dec · N/A')
B.wrow('Xin Hai Tong 67', '(ETA sheet) ETA now 14 Dec 20:00 · N/A')
for k, v in [("'Adam A':'12-11 12:00'", "'Adam A':'12-12 12:00'"), ("'Rui Yuan':'12-13 04:00'", "'Rui Yuan':'12-13 05:00'"), ("'Vortex Bulk':'12-13 08:00'", "'Vortex Bulk':'12-14 00:00'"), ("'Xin Hai Tong 67':'12-13 20:00'", "'Xin Hai Tong 67':'12-14 20:00'"), ("'Bao Nice':'12-12 16:00',", "")]:
    a = B.s.index("const ETA={"); e = B.s.index("\n", a); ln = B.s[a:e]; assert ln.count(k) == 1, k
    B.s = B.s[:a] + ln.replace(k, v) + B.s[e:]
B.save(); print('saved 121b')
