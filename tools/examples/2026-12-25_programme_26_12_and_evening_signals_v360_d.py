#!/usr/bin/env python3
# apply157d — v360 part 4: the open question on sailings by signal gets its second case (Lanna Naree / Sarocha Naree, 25 Dec).
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
k = "\n {d:'23 Dec · Marina L not declared',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
assert ln.count(",act:'") == 1
ln = ln.replace(",act:'", ",act:'" + q("SECOND CASE, 25 Dec: Lanna Naree (CJ-5) is on no programme — her sailing, cancelled on the morning of 25 Dec for non-completion of cargo, is on the evening signal sheet (disp 17:20), and SAROCHA NAREE (SGR 1) is berthed behind her on the same sheet, not on programme 26.12. So twice in two days a berth has changed hands by signal alone, each time to the senior vessel of the line. "))
B.s = B.s[:a] + ln + B.s[e:]
B.save(); print('saved 157d')
