#!/usr/bin/env python3
# apply99 — v303 (Mihir 29 Nov 16:54, no text): HM signal 29 Nov amendment sheet (disp 16:00). It settles the CJ-01 remark: Propel Success goes to CJ-7 first, then shifts to CJ-1.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='SIGNAL 29 Nov evening'); q = B.q
def js(o):
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return "'" + q(o) + "'"
S = 'HM SIGNAL 29 Nov amendment sheet (disp 16:00)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'7',n:'Jumbo Kinetic',", [("t:'11-29 20:00'", "t:'11-29 16:45'")], S + ': OUT 16:45 · Capt Deepak · 52–57 → OTB.')
vedit("{b:'1',n:'Propel Success',", [("f:'11-30 16:00'", "f:'11-30 16:30'")], S + ': she goes to CJ-7 FIRST (IN on completion behind Jumbo Kinetic · 50–57) and comes to CJ-1 by the shift the programme prints, after Manta Sena leaves at 14:00 on 30 Nov — the remark "SHIFT FROM CJ-07 TO 01" is hers.')
row = ("{b:'7',n:'Propel Success',p:[50,57],c:'Iron ore pellets',q:54758,u:'MT',cat:'COASTAL',f:'11-29 18:45',t:'11-30 15:00',est:1,note:'"
       + q(S + ': IN on completion · Capt Deepak · OTB → 50–57, behind Jumbo Kinetic (OUT 16:45) — the Coastal place. Alongside about 18:45 on 29 Nov, est. PROGRAMME 30.11: she then SHIFTS FROM CJ-7 TO CJ-1 (a/c Alap Carriers) once Manta Sena leaves CJ-1 at 14:00 on 30 Nov — taken as leaving CJ-7 about 15:00, est — and Princess Manissa (24 hrs, 3 harbour cranes) takes CJ-7.') + "'},")
a, b = B.line_of(" {b:'7',n:'Jumbo Kinetic',"); B.s = B.s[:b + 1] + " " + row + "\n" + B.s[b + 1:]
vedit("{b:'7',n:'Princess Manissa',", [("f:'11-29 22:00',t:'11-30 22:00'", "f:'11-30 17:00',t:'12-01 17:00'")], S + ': CJ-7 goes to Propel Success first; Princess Manissa follows when Propel Success shifts to CJ-1 on 30 Nov → alongside about 17:00 on 30 Nov, 24 hours → about 17:00 on 1 Dec, est.')
MVN = [S + ' — cargo berths', [
 ['16:45', 'OUT', 'Jumbo Kinetic', 'CJ-7 · 52–57 → OTB', 'Deepak', '11-29 16:45', ''],
 ['o/c', 'IN', 'Propel Success', 'OTB → CJ-7 · 50–57', 'Deepak', '11-29 18:45', 'Coastal · she shifts to CJ-1 on 30 Nov (programme 30.11) — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
LQD = [S + ' — oil jetties', [
 ['15:00', 'OUT', 'Lumis', 'OJ-1 → OTB', 'Mittal', '11-29 15:00', 'the 11:05 dispatch had 15:30'],
 ['o/c', 'IN', 'Stolt Lind', 'ETA / OTB → OJ-5', 'Mittal', '11-29 16:30', 'FLOOD — est'],
 ['17:30', 'OUT', 'Camelia', 'OJ-7 → OTB', 'Mittal', '11-29 17:30', 'written "Camela"'],
 ['19:00', 'OUT', 'SC Draco', 'OJ-4 → OTB', 'Deepak', '11-29 19:00', ''],
 ['o/c', 'IN', 'Chemroute Pegasus', 'OTB → OJ-4', 'Deepak', '11-29 20:30', 'est']]]
B.rep(" moves:[\n", " moves:[\n  " + js(LQD) + ",\n")
# the open question is answered by the sheet
a = B.s.index("{d:'29 Nov · programme 30.11 — the remark on the CJ-01 row'"); b = B.s.index("st:'open'}", a)
seg = B.s[a:b + len("st:'open'}")]
seg2 = seg.replace("fix:'MIHIR / TEAM TO SAY which vessel the shift is for.',st:'open'}", "fix:'" + q("ANSWERED by the HM signal of 29 Nov (disp 16:00): Propel Success goes IN at CJ-7 · 50–57 behind Jumbo Kinetic, so the shift from CJ-7 to CJ-1 is hers; Princess Manissa takes CJ-7 after it. Board corrected in v303.") + "',st:'adopted'}")
assert seg2 != seg; B.s = B.s[:a] + seg2 + B.s[b + len("st:'open'}"):]
B.rep("const NOW=h('11-29 16:01');", "const NOW=h('11-29 16:54');")
B.rep("const UPDATED='29 Nov 2026 · 16:20 IST';", "const UPDATED='29 Nov 2026 · 17:00 IST';")
B.rep('<i>Signals to</i><b>29 Nov sheet (disp 1105)</b>', '<i>Signals to</i><b>29 Nov amendment (disp 1600)</b>')
B.rep("const BOARD_SRC='", "const BOARD_SRC='HM signal 29 Nov amendment sheet (disp 1600) · ")
B.save(); print('saved 99')
