#!/usr/bin/env python3
# apply96 — v300 (Mihir 29 Nov 11:15, no text): HM signal 29 Nov sheet, third dispatch (07:00, 09:10, 11:05). Came AFTER the 11:00 meeting → the call is frozen first, as it stood at 10:57.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='SIGNAL 29 Nov'); q = B.q
EX = '/home/claude/berth-board/tools/examples/'
src = open(EX + '2026-11-26_list_dpr_programme_27-11_signals_v278_c.py', encoding='utf-8').read()
exec(src[src.index("def js(o):"):src.index("# ---- the wait / eta blocks")])
s76 = open(EX + '2026-11-27_list_dpr_mihir_answers_v280_c.py', encoding='utf-8').read()
exec(s76[s76.index("def setnow("):s76.index("setprev('OJ-1'")])
S = 'HM SIGNAL 29 Nov sheet, third dispatch (disp 07:00, 09:10, 11:05)'
B.rep("const CALL_FROZEN=null;", "const CALL_FROZEN={d:'11-29',at:'11-29 10:41',basis:'board v299 — DPR 29.11, HM signals to the 29 Nov sheet (disp 09:10), list 28.11 as revised; sent to Mihir 10:57, before the meeting',call:[['Deniz ID','4'],['Tai Keystone','7'],['Propel Success','8']]};")
a, b = B.line_of(" {b:'15A',n:'Meghna Prestige (salt, next call)',"); ln = B.s[a:b]
for o, n in [("f:'11-29 09:30'", "f:'11-29 10:45'"), ("t:'12-01 14:15'", "t:'12-01 15:30'")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
i = ln.index("note:'") + 6
ln = ln[:i] + q(S + ': IN 10:45 (the "o/c" overwritten) · pilot changed · OTB → 160½–171¾ — an hour and a quarter later than the board had taken; 65,900 MT at 30,000 a day → about 1 Dec 15:30, est. ') + ln[i:]
B.s = B.s[:a] + ln + B.s[b:]
setnow('OJ-1', 'Lumis', S + ': OUT 15:30 · Capt Mittal · OJ-1 → OTB; LPG/C KRUIBEKE is written IN 13:30 · Capt Karan · ETA / OTB → OJ-1 · FLOOD — two hours before Lumis leaves, as written; taken as in behind Lumis')
setnow('OJ-5', 'Stolt Lind', S + ': IN on completion · Capt Mittal · ETA / OTB → OJ-5 · FLOOD — after Lumis is taken out at 15:30')
LQD = [S + ' — oil jetties, 29 Nov afternoon', [
 ['13:30', 'IN', 'Kruibeke (LPG/C)', 'ETA / OTB → OJ-1', 'Karan', '11-29 13:30', 'FLOOD · as written — Lumis leaves OJ-1 at 15:30'],
 ['15:30', 'OUT', 'Lumis', 'OJ-1 → OTB', 'Mittal', '11-29 15:30', ''],
 ['o/c', 'IN', 'Stolt Lind', 'ETA / OTB → OJ-5', 'Mittal', '11-29 17:00', 'FLOOD · behind the Lumis move — est']]]
B.rep(" moves:[\n", " moves:[\n  " + js(LQD) + ",\n")
MVN = [S + ' — cargo berths', [
 ['10:45', 'IN', 'Meghna Prestige', 'OTB → CJ-15A · 160½–171¾', 'Madaan', '11-29 10:45', 'GOVT(30K) · the "o/c" overwritten with 10:45, pilot changed'],
 ['—', '—', 'No other change', 'CJ-1 to 8 and CJ-13 to 16', '—', '11-29 11:05', 'rows 1 to 7 as on the 09:10 dispatch — Pacific Apex still IN on completion behind MSC Magali (OUT 09:00)']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
B.rep("const NOW=h('11-29 10:41');", "const NOW=h('11-29 11:15');")
B.rep("const UPDATED='29 Nov 2026 · 10:57 IST';", "const UPDATED='29 Nov 2026 · 11:20 IST';")
B.rep('<span class="sc"><i>Signals to</i><b>29 Nov sheet (disp 0910)</b></span>', '<span class="sc"><i>Signals to</i><b>29 Nov sheet (disp 1105)</b></span>')
B.rep("HM signal sheets to the sheet of 29 Nov (disp 07:00, 09:10)", "HM signal sheets to the sheet of 29 Nov (disp 07:00, 09:10, 11:05)")
B.rep("const BOARD_SRC='DPR 29.11 (0700, PDF) · HM signal 29 Nov new & amendment sheet (disp 0700, 0910)", "const BOARD_SRC='HM signal 29 Nov sheet, third dispatch (disp 1105) · DPR 29.11 (0700, PDF) · HM signal 29 Nov new & amendment sheet (disp 0700, 0910)")
B.save(); print('saved 96')
