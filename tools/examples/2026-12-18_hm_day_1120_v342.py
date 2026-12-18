#!/usr/bin/env python3
# apply138a — v342 (Mihir 18 Dec 11:26, one image, no text): the HM DAY SHEET of 18 Dec re-issued at 11:20 — the same two moves (TB Pisces out 16:00, Predator in); the red remark now reads "At the time of arrival, restricted engine" (the 11:05 issue: "berthing"); the pilot's standby hour is 14:45–15:45 (was 15:00–16:00).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='HM SIGNAL 18 Dec'); q = B.q
old = "['HM SIGNAL 18 Dec day sheet (disp 11:05) — the GFPL berth turns over',[["
if B.s.count(old) != 1: B.die('day sheet title: %d' % B.s.count(old))
B.s = B.s.replace(old, "['HM SIGNAL 18 Dec day sheet (disp 11:05, re-issued 11:20) — the GFPL berth turns over',[[")
o = "'GFPL · rice bags · \"At the time of berthing, restricted engine\" — est']"
if B.s.count(o) != 1: B.die('Predator row: %d' % B.s.count(o))
B.s = B.s.replace(o, "'" + q('GFPL · rice bags · "At the time of arrival, restricted engine" (the 11:05 issue said "berthing") — est') + "']")
k = "\n {b:'9',n:'Predator',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q('HM SIGNAL 18 Dec day sheet, re-issued 11:20: the same move; the red remark now reads "At the time of arrival, restricted engine"; pilot Mittal on standby 14:45–15:45. ') + ln[i:] + B.s[b:]
B.rep('<i>Signals to</i><b>18 Dec day (disp 1105)</b>', '<i>Signals to</i><b>18 Dec day (disp 1105, 1120)</b>')
B.rep("HM signal sheets to the day sheet of 18 Dec (disp 11:05) · timber desk sheet", "HM signal sheets to the day sheet of 18 Dec (disp 11:05, 11:20) · timber desk sheet")
B.rep("morning sheet (disp 0746) and day sheet (disp 1105) · HM signal 17 Dec", "morning sheet (disp 0746) and day sheet (disp 1105, 1120) · HM signal 17 Dec")
B.rep("const UPDATED='18 Dec 2026 · 11:22 IST';", "const UPDATED='18 Dec 2026 · 11:27 IST';")
B.save(); print('saved 138a')
