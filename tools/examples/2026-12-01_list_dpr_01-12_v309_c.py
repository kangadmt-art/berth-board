#!/usr/bin/env python3
# apply105c — v309 part 3: OIL JETTIES and TUNA — DPR 01.12, list 01.12, HM signal 1 Dec (disp 06:45) and the night sheet of 30 Nov as amended (OJ-4 moves postponed).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 01.12'); q = B.q
s1 = open('/home/claude/berth-board/tools/examples/2026-11-26_list_dpr_programme_27-11_signals_v278_c.py').read()
exec(s1[s1.index('def js(o):'):s1.index('# ---- the wait / eta blocks')])
s2 = open('/home/claude/berth-board/tools/examples/2026-11-27_list_dpr_mihir_answers_v280_c.py').read()
exec(s2[s2.index('def setnow('):s2.index("setprev('OJ-1'")])
def vacate(bid, oldn, out, outBy):
    a, b, d, tail = bline(bid); now = obj(d['now']); assert oldn in now['n'], (oldn, now['n'])
    pv = {k: now[k] for k in ('n', 'c', 'q', 'u', 'ie', 'ag') if k in now}; pv['out'] = js(out); pv['outBy'] = js(outBy)
    d['prev'] = unobj(pv, PREVKEYS); d['now'] = 'null'; bput(a, b, d, tail)
D = 'DPR 01.12'; L = 'LIST 01.12'; S1 = 'HM SIGNAL 1 Dec (disp 06:45)'; SN = 'HM SIGNAL 30 Nov night sheet as amended'
setprev('OJ-1', 'Kruibeke', '12-01 01:35', D + ': propane COMPLETED 13:48, butane 21:24 on 30 Nov, LEFT THE BERTH 01:35 on 1 Dec — 20,999 MT')
setnow('OJ-1', 'YC Azalea', D + ': at OTB 01:36, RE-MADE FAST 04:18, resumed 06:12 on 1 Dec — 16,438 MT off, 3,562 left at 07:00. ' + L + ': at OJ-1 · CPO 7,477 MT (her balance) · norm 415 · ETC 2 DEC 04:19', f='12-01 04:18', est=False, nm='415', etc='12-02 04:19')
setprev('OJ-2', 'Bow Tribute', '11-30 12:35', D + ': COMPLETED 10:00, LEFT THE BERTH 12:35 on 30 Nov — 18,319 MT')
setnow('OJ-2', 'Nobler', D + ': MADE FAST 13:30, COMMENCED 15:40 on 30 Nov — 6,952 MT off by 07:00; 1,372 left. ' + L + ': in brackets at [2] · norm 360 · ETC 1 DEC 16:37 → GC ARGON is printed at OJ-2 "B\'TODAY"', f='11-30 13:30', est=False, nm='360', etc='12-01 16:37')
setprev('OJ-3', 'YC Azalea', '11-30 17:25', D + ': WORK STOPPED 16:30, LEFT THE BERTH 17:25 on 30 Nov — shifted to OTB with 7,477 MT left')
setnow('OJ-3', 'Lyng Trader', D + ': MADE FAST 21:00, COMMENCED 23:55 on 30 Nov — 3,954 MT off by 07:00; 3,971 left. ' + L + ': norm 360 · ETC 1 DEC 23:00', f='11-30 21:00', est=False, nm='360', etc='12-01 23:00')
setprev('OJ-4', 'No 5 Ocean Pioneer', '12-01 10:00', S1 + ': OUT 10:00 on 1 Dec · Capt Pankaj + Nayan. ' + SN + ': her 06:00 sailing was POSTPONED "by traffic due to delay in cargo ops" — ' + D + ': made fast 08:45, commenced 11:20 on 30 Nov, work stopped 20:30, resumed 01:30; 5,397 MT off, 817 left at 07:00')
setnow('OJ-4', 'Ishaan', S1 + ': IN on completion · Capt Omesh, after taking Sura out of OJ-6 at 08:45 — and once No.5 Ocean Pioneer has left OJ-4 (10:00) → alongside about 11:30 on 1 Dec, est. ' + SN + ': her berthing in the night was POSTPONED "due to berth not vacant". ' + L + ': at OJ-4 "B\'TODAY" · HSD 35,000 MT · norm 550', f='12-01 11:30', est=True, nm='550')
setnow('OJ-5', 'Stolt Lind', D + ': 19,665 MT in 24 h — 29,165 off, 1,817 left at 07:00. ' + L + ': in brackets at [5] → ZAHRA is printed at OJ-5 "B\'TODAY" (chemicals 3,702 MT)')
vacate('OJ-6', 'Sura', '12-01 08:45', S1 + ': RT OUT 08:45 on 1 Dec · Capt Omesh · OJ-6 → OTB — ' + D + ': commenced 07:12 on 30 Nov, COMPLETED 05:12 on 1 Dec, 29,347 MT · ' + L + ': OJ-6 VACANT')
setnow('OJ-7', 'Theresa', D + ': commenced 08:06 on 30 Nov — 7,686 MT off, 10,714 left. ' + L + ': norm 475 · ETC 2 Dec 01:38')
B.rep("const LIQ={prog:'", "const LIQ={prog:'LIST 01.12 + SIGNAL 1 Dec (disp 06:45) — OJ-2 Nobler out about 16:37 → GC ARGON · OJ-4 No.5 Ocean Pioneer OUT 10:00 → ISHAAN · OJ-5 Stolt Lind out 13:00 → ZAHRA · OJ-6 vacant since 08:45 (Sura) · ")
# ---------------- TUNA ----------------
def tnote(prefix, add):
    a, b = B.line_of(prefix); ln = B.s[a:b]; i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(add + ' ') + ln[i:] + B.s[b:]
tnote("  {b:'TT-2',n:'Agia Fotini',", D + ": 5,634 MT in 24 h — 7,285 off, 8,908 left → about 2 Dec 21:00 at this rate.")
tnote("  {b:'TT-3',n:'Sakizaya Star',", D + ": 25,920 MT in 24 h — 75,410 off, 4,600 left → done about 11:15 on 1 Dec. " + L + ": in brackets at [3] → RB LEAH is printed at TT-3 \"B'TODAY\".")
m = re.search(r"const TUNA=\{src:'[^']*',", B.s)
B.s = B.s[:m.start()] + "const TUNA={src:'DPR 01.12 · DPA berthing list 01.12.26 · programme 01.12 · TT-1 vacant · TT-2 Agia Fotini 8,908 MT left · TT-3 Sakizaya Star 4,600 MT left, out 1 Dec 17:30 → RB Leah · TT-4 vacant'," + B.s[m.end():]
B.save(); print('saved 105c')
