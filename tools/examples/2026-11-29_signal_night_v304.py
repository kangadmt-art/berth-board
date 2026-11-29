#!/usr/bin/env python3
# apply100 — v304 (Mihir 29 Nov 23:01, no text): HM signal 29 Nov night sheet, two photos — disp 17:20, and the same sheet extended (disp 17:20, 19:40, note 22:15). The later one is used.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return "'" + q(o) + "'"
S = 'HM SIGNAL 29 Nov night sheet (disp 17:20, 19:40; to 22:15)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'8',n:'Zheng Run',", [("t:'11-30 10:00'", "t:'11-30 06:00'")], S + ': OUT 06:00 on 30 Nov · Capt Pankaj · 58–67¾ → OTB — four hours ahead of the programme (10:00); she ran well above the 50,000 norm.')
vedit("{b:'8',n:'Tai Keystone',", [("f:'11-30 12:00',t:'12-04 12:00'", "f:'11-30 08:00',t:'12-04 08:00'")], S + ': IN on completion · Capt Yadav · OTB → 58–67¾, behind Zheng Run (OUT 06:00) → alongside about 08:00 on 30 Nov, est; about 4 Dec 08:00, est.')
MVN = [S + ' — cargo berths, 30 Nov morning', [
 ['06:00', 'OUT', 'Zheng Run', 'CJ-8 · 58–67¾ → OTB', 'Pankaj', '11-30 06:00', 'the programme had 10:00'],
 ['o/c', 'IN', 'Tai Keystone', 'OTB → CJ-8 · 58–67¾', 'Yadav', '11-30 08:00', 'Govt · est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
LQD = [S + ' — oil jetties', [
 ['17:45', 'IN', 'Chemroute Pegasus', 'OTB → OJ-4', 'Mittal', '11-29 17:45', 'as written — SC Draco is OUT 19:00 on the next line'],
 ['19:00', 'OUT', 'SC Draco', 'OJ-4 → OTB', 'Deepak', '11-29 19:00', ''],
 ['23:30', 'SHIFT', 'Maria Glory', 'OJ-6 → OTB', 'Sandeep', '11-29 23:30', 'RT · the 01:00 struck'],
 ['o/c', 'IN', 'Sura', 'OTB → OJ-6', 'Sandeep', '11-30 01:00', 'FLOOD — est'],
 ['01:30', 'OUT', 'Camelia', 'OJ-7 → OTB', 'Yadav', '11-30 01:30', 'the 16:00 sheet had 17:30 on 29 Nov'],
 ['o/c', 'IN', 'Theresa', 'OTB → OJ-7', 'Yadav', '11-30 03:00', 'FLOOD — est'],
 ['05:00', 'OUT', 'Chemroute Pegasus', 'OJ-4 → OTB', 'Sandeep', '11-30 05:00', 'RT · the 06:00 struck'],
 ['o/c', 'IN', 'No.5 Ocean Pioneer', 'OTB → OJ-4', 'Pankaj', '11-30 06:30', 'est']]]
B.rep(" moves:[\n", " moves:[\n  " + js(LQD) + ",\n")
B.rep("const NOW=h('11-29 16:54');", "const NOW=h('11-29 23:01');")
B.rep("const UPDATED='29 Nov 2026 · 17:00 IST';", "const UPDATED='29 Nov 2026 · 23:05 IST';")
B.rep('<i>Signals to</i><b>29 Nov amendment (disp 1600)</b>', '<i>Signals to</i><b>29 Nov night sheet (disp 1940)</b>')
B.rep("const BOARD_SRC='", "const BOARD_SRC='HM signal 29 Nov night sheet (disp 1720, 1940) · ")
B.save(); print('saved 100')
