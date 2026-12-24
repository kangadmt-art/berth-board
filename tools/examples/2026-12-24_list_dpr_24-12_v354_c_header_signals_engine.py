#!/usr/bin/env python3
# apply151c — v354 part 3: header for the morning of 24 Dec; the signal sheets — 24 Dec day sheet (disp 06:40, amended 08:35) and the later issues of the
# evening sheet of 23 Dec (re-issued 18:12; red additions marked 20:25), with the real hours DPR 24.12 gives.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 24.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
B.rep("const NOW=h('12-23 18:16');", "const NOW=h('12-24 11:46');")
B.rep("const HZ=h('12-27 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');", "const HZ=h('12-28 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');")
B.rep('<i>List</i><b>23.12 (revised)</b>', '<i>List</i><b>24.12</b>')
B.rep('<i>Signals to</i><b>23 Dec evening (disp 1408)</b>', '<i>Signals to</i><b>24 Dec day (disp 0835)</b>')
B.rep("berthing list 23.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 24.12 · DPR 23.12 (position 07:00) · HM signal sheets to the evening sheet of 23 Dec (disp 14:08) ·", "berthing list 24.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 24.12 · DPR 24.12 (position 07:00) · HM signal sheets to the day sheet of 24 Dec (disp 06:40, amended 08:35) ·")
B.rep("const BOARD_SRC='programme 24.12 (meeting of 23 Dec) ·", "const BOARD_SRC='berthing list 24.12 (as at 0700) · DPR 24.12 (0700) · HM signal 24 Dec day sheet (disp 0640, amended 0835) · HM signal 23 Dec evening sheet as re-issued (1812, 2025) · programme 24.12 (meeting of 23 Dec) ·")

D = 'DPR 24.12'
k = "\n ['HM SIGNAL 23 Dec evening sheet (disp 14:08) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a)
D24 = ['HM SIGNAL 24 Dec day sheet (disp 06:40, amended 08:35) — containers and oil jetties only; NO cargo-jetty movement on either issue. Hours and pilots as on the 08:35 amendment', [
  ['08:15', 'IN', 'SSL Bharat', 'OTB → CJ-11 · 87½–96½', 'Karan', '12-24 08:15', 'container · "FLOOD" · programme 24.12 had her ETA 05:00'],
  ['10:15', 'IN', 'Stolt Breland', 'OTB → OJ-3', 'Deepak', '12-24 13:00', 'chemicals for export · behind Golden Cygnus (out 11:00) — alongside about 13:00, est · "o/c" with pilot Sandeep on the 06:40 issue'],
  ['11:00', 'SHIFT', 'Golden Cygnus', 'OJ-3 → OTB', 'Sandeep', '12-24 11:00', 'NLDFA · 13:00 on the 06:40 issue and on programme 24.12 · ' + D + ': 250 MT left at 07:00'],
  ['11:00', 'OUT', 'Stolt Sequoia', 'OJ-2 → OTB', 'Pathak', '12-24 11:00', 'chemicals · 14:00 with pilot Deepak on the 06:40 issue and on programme 24.12 · ' + D + ': 251 MT left at 07:00'],
  ['o/c', 'IN', 'Bow Lynx', 'OTB → OJ-2', 'Pathak', '12-24 13:00', 'chemicals · behind Stolt Sequoia (out 11:00) — alongside about 13:00, est'],
  ['13:25', 'OUT', 'SCI Mumbai', 'CJ-12 · 98–110 → OTB', 'Karan', '12-24 13:25', 'container · the programme hour · pilot Pathak on the 06:40 issue'],
  ['o/c', 'IN', 'Sepelu', 'OTB → CJ-12 · 102–109½', 'Sandeep', '12-24 15:30', 'container · "FLOOD" · behind SCI Mumbai (out 13:25) — est · 12:30 with pilot Karan on the 06:40 issue'],
  ['14:48', 'OUT', 'Marvels', 'OJ-4 → OTB', 'Deepak', '12-24 14:48', 'MS / HSD · the programme hour · written SHIFT "AGENT A/C" with pilot Karan on the 06:40 issue · ' + D + ': 18,839 MT still on board'],
  ['o/c', 'IN', 'Bow Neon', 'OTB → OJ-4', 'Karan', '12-24 16:45', 'chemicals · behind Marvels (out 14:48) — est']]]
E23 = ['HM SIGNAL 23 Dec evening sheet (disp 14:08, re-issued 18:12; red additions marked 20:25) — Alisios out and VISHVA VIJAY in at CJ-8, Bos Costa out and ORIENT GLORY in at CJ-15, TCI Express out, Kashi out and CULTURE in at OJ-6. The hours in the last column are the real ones from DPR 24.12', [
  ['17:45', 'OUT', 'Alisios', 'CJ-8 · 58–67¾ → OTB', 'G. Raj', '12-24 01:05', 'coal · HP · ' + D + ': completed 14:55 on 23 Dec, "LB 0105" — left 01:05 on 24 Dec, seven hours after the signal hour (the same hour is printed against Kashi; taken as printed)'],
  ['20:30', 'SHIFT', 'Bos Costa', 'CJ-15 · 143–155¼ → OTB', 'G. Raj', '12-23 20:44', 'rice in bags · re-written from OUT to SHIFT · ' + D + ': completed 17:10, left 20:44 on 23 Dec'],
  ['o/c', 'IN', 'Orient Glory', 'OTB → CJ-15 · 143–155¼', 'G. Raj', '12-23 22:54', 'JAS pine logs · "BIT (6.5K)" on programme 23.12 · ' + D + ': made fast 22:54 on 23 Dec, commenced 00:20'],
  ['23:30', 'IN', 'Culture', 'OTB → OJ-6', 'Sachin', '12-24 03:24', 'VLSFO for export · "FLOOD" · added in red · ' + D + ': made fast 03:24, commenced 06:00 on 24 Dec'],
  ['01:30', 'SHIFT', 'Kashi', 'OJ-6 → OTB', 'Verma', '12-24 01:05', 'MS · added in red · ' + D + ': completed 22:24 on 23 Dec, left 01:05 on 24 Dec'],
  ['01:30 o/c', 'OUT', 'TCI Express', 'CJ-11 · 87–95 → OTB', 'Sachin', '12-24 04:00', 'container · marked "o/c", sixth in the night\'s order · ' + D + ': completed 01:32, left 04:00 on 24 Dec'],
  ['23:15 o/c', 'IN', 'Vishva Vijay', 'OTB → CJ-8 · 58–67¾', 'Verma', '12-24 04:06', 'steam coal · "CSTL (25K)" · marked "o/c", seventh in the night\'s order · ' + D + ': made fast 04:06, commenced 04:55 on 24 Dec']]]
B.s = B.s[:a] + " " + js(D24) + ",\n " + js(E23) + "," + B.s[e:]
B.save(); print('saved 151c')

# --- engine: the "under a day's norm left and past her list ETC → out" step does not apply when the board has entered her pace by hand (Lanna Naree: project cargo sets it)
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 24.12')
B.rep("    else if(r&&v.nm&&r.bal<=v.nm&&(()=>{for(let k=0;k<60;k++){if(perm<=S(k)+24-MG){d={T:Math.max(perm,S(k)),k,why:'etcout'};return true;}}return false;})()){}",
      "    else if(r&&v.nm&&!r.rate&&r.bal<=v.nm&&(()=>{for(let k=0;k<60;k++){if(perm<=S(k)+24-MG){d={T:Math.max(perm,S(k)),k,why:'etcout'};return true;}}return false;})()){} // v354 (24 Dec): not when her pace was entered by hand (r.rate) — Lanna Naree, a day past her ETC with under a norm-day left, was NOT declared on 23 Dec: her project cargo, 243 MT a day, sets the pace")
B.save(); print('saved 151c engine')
