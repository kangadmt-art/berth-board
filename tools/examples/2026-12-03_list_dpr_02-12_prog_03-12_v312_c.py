#!/usr/bin/env python3
# apply108c — v312 part 3: declaration rule (a vessel whose DPR pace finishes within 12 h of the window opening is declared, even if her list ETC is later — AG Varvara, 3 Dec) · trade notice 5876 · oil jetties · record.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 02.12'); q = B.q
B.rep("if(e<=S(k)-2)d={T:S(k),k,why:'done'};else if(perm<=S(k)+24-MG)",
      "if(e<=S(k)-2)d={T:S(k),k,why:'done'};else if(e<=S(k)+12)d={T:Math.max(S(k),e+2),k,why:'done'};/* 3 Dec: under a day's work left at the meeting — she is declared though her list ETC is later (AG Varvara: 9,500 CBM left at 5,800 a day, list ETC 5 Dec). Board's judgment, to be checked against programme 04.12 */else if(perm<=S(k)+24-MG)")
s1 = open('/home/claude/berth-board/tools/examples/2026-11-26_list_dpr_programme_27-11_signals_v278_c.py').read()
exec(s1[s1.index('def js(o):'):s1.index('# ---- the wait / eta blocks')])
s2 = open('/home/claude/berth-board/tools/examples/2026-11-27_list_dpr_mihir_answers_v280_c.py').read()
exec(s2[s2.index('def setnow('):s2.index("setprev('OJ-1'")])
D = 'DPR 02.12'; L = 'LIST 02.12'; SE = 'HM SIGNAL 2 Dec evening sheet as amended'
def T(*a, **k):
    try: turn(*a, **k); print('turned', a[0], a[4])
    except SystemExit as e: print('NOT turned', a[0], a[4])
T('OJ-1', 'YC Azalea', '12-01 17:40', D + ': COMPLETED 15:30, LEFT THE BERTH 17:40 on 1 Dec — 18,800 MT', 'Asian Aurora', '12-01 18:42', 0, D + ': MADE FAST 18:42, COMMENCED 21:45 on 1 Dec — 3,980 MT off; 8,020 left. ' + L + ': CPO 12,000 MT · norm 450 · ETC 3 Dec 03:22. ' + SE + ': RT OUT now 07:00 on 3 Dec · Capt Sandeep → LPG/C GREEN BHAVISHYA', nm='450', etc='12-03 07:00')
T('OJ-2', 'Nobler', '12-01 15:25', D + ': COMPLETED 12:00, LEFT THE BERTH 15:25 on 1 Dec — 8,324 MT', 'GC Argon', '12-01 17:24', 0, D + ': MADE FAST 17:24, COMMENCED 20:00 on 1 Dec — 7,167 MT off; 5,774 left. ' + L + ': chemicals 12,941.786 MT · norm 475 · ETC 3 Dec 00:38. ' + SE + ': RT OUT 23:30 on 2 Dec · Capt Sachin → QUSHAN STAR', nm='475', etc='12-02 23:30')
T('OJ-7', 'Theresa', '12-02 07:30', D + ': COMPLETED 06:00, LEFT THE BERTH 07:30 on 2 Dec — 18,400 MT', 'Ahinos', '12-02 09:00', 1, 'HM SIGNAL 2 Dec night sheet as amended: IN on completion · on the flood → alongside about 09:00 on 2 Dec, est. ' + L + ': at OJ-7 "B\'TODAY" · CPO 16,609.193 MT · norm 525', nm='525')
setnow('OJ-4', 'Ishaan', D + ': MADE FAST 12:36, COMMENCED 14:36 on 1 Dec — 7,691 MT off; 27,309 left. ' + L + ': norm 550 · ETC 4 Dec 08:14', f='12-01 12:36', est=False, etc='12-04 08:14')
setnow('OJ-5', 'Zahra', D + ': MADE FAST 17:28, COMMENCED 19:48 on 1 Dec — 1,475 MT off; 2,227 left. ' + SE + ': RT OUT 02:00 on 3 Dec · Capt Mittal → HUANG HUAI IN 03:00', f='12-01 17:28', est=False, etc='12-03 02:00')
B.rep("const LIQ={prog:'", "const LIQ={prog:'PROGRAMME 03.12 + SIGNAL 2 Dec evening — OJ-1 Asian Aurora OUT 3 Dec 07:00 → GREEN BHAVISHYA (LPG/C) · OJ-2 GC Argon OUT 2 Dec 23:30 → QUSHAN STAR · OJ-3 TPT MIND (in 1 Dec 22:00, not yet turned below) OUT 3 Dec 08:00 → HANYU CAMELIA · OJ-5 Zahra OUT 3 Dec 02:00 → HUANG HUAI · OJ-6 SANMAR SANTOOR (in 1 Dec 19:18, not yet turned below) · ")
# ---- trade notice 5876 (no PDF: the notice prints two persons' names and mobile numbers, and the board's mirror is public)
def J(o):
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, int): return str(o)
    return '{' + ','.join(k + ':' + J(v) for k, v in o.items()) + '}'
N = {'d': '3 Dec', 'src': 'Mihir (chat)', 'ref': 'Traffic/RP-WB/5876', 'rd': '02.12.2026', 'iso': '2026-12-02', 'kind': 'Gate',
     't': 'Trade notice — CHAs and transporters to register under the Integrated Gate Automation System (IGAS) at SUGAM Gate, CJ-13 to CJ-16',
     's': 'DPA is bringing in the Integrated Gate Automation System at SUGAM Gate, which serves cargo jetties 13 to 16. All CHAs and transporters, with their personnel, drivers and vehicles, are to be enrolled through the IGAS Enrolment Application (identification through Aadhaar, VAHAN and SARATHI). ENROLMENT 02.12.2026 TO 11.12.2026 at Room 8, Help Desk, DPA Administrative Office Building, Sector 8, Gandhidham; a RailTel helpdesk and a designated e-mail are given on the notice; the user manual and video guide are on deendayalport.gov.in (Port users corner → online gate pass). Signed by the Traffic Manager (I/C). 2 pages.',
     'eff': 'ACTION BY 11 DEC: every CHA and transporter working CJ-13 to 16 for us — and their drivers and vehicles — must be enrolled, or gate-in at SUGAM Gate will be a problem once IGAS is switched on. CD Glory is headed for the old side (CJ-5 / CJ-7), but salt and clean cargo at CJ-13 to 16 use this gate. The PDF is not attached here because the notice prints two persons\' mobile numbers and this board has a public mirror.',
     'st': 'in force', 'pg': 2}
a = B.s.index("const NOTICES=["); i = B.s.index("\n {d:'", a)
B.s = B.s[:i] + "\n " + J(N) + "," + B.s[i:]
ME = {'d': '3 Dec 00:40 · list 02.12 + DPR 02.12 + programme 03.12 + signals of 2 Dec (board v312)', 'exp': '12-04 02:00', 'b': '5',
      'slot': 'SAAGAR (SGR 1) — AG VARVARA IS ALMOST DONE: CJ-5 in the early hours of 4 Dec if her completion is declared at the meeting of 3 Dec · otherwise New Joyful\'s bulk place at CJ-7 about 4 Dec 11:00 (list ETC 4 Dec 09:01) if no SAAGAR bulk vessel is ready',
      'why': 'NOT ON PROGRAMME 03.12. But DPR 02.12 shows AG Varvara at her best day — 5,800 CBM — with 9,500 left at 07:00 on 2 Dec: at that rate she finishes about 22:00 on 3 Dec, a day and a half ahead of her list ETC (5 Dec 08:52). At the meeting of 3 Dec she will have well under a day\'s work left, so the board expects her completion to be declared there and CJ-5 to come to CD Glory in programme 04.12 — alongside between midnight and the morning of 4 Dec. This is the board\'s judgment, not a paper; the list still prints 5 Dec. New Joyful (CJ-7, bulk place) has list ETC 4 Dec 09:01 and is running ahead of it; Patmos John (SAAGAR bulk, expected 2 Dec 15:00) has no readiness printed yet. List 02.12: SGR 1 · 8K 3 · GEN 10.'}
a = B.s.index("\n 'CD Glory':[\n"); e = B.s.index("\n ]", a); B.s = B.s[:e] + ",\n  " + J(ME) + B.s[e:]
a, b = B.line_of(" {n:'AG Varvara',cbm:"); ln = B.s[a:b]; i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q("DPR 02.12: 42,648 pcs / 5,800 CBM in 24 h — 29,612 CBM off, 9,500 left → about 3 Dec 22:20 at this rate; list ETC 5 Dec 08:52 · ") + ln[i:] + B.s[b:]
B.save(); print('saved 108c')

# ---- the projection horizon is a fixed date: rolled forward (it had stood at 4 Dec 00:00 since 30 Nov and was cutting the projection to one berth)
# B.rep("const HZ=h('12-04 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-12 00:00');", "const HZ=h('12-06 12:00'); let HZRUN=HZ; const OPT_HZ=h('12-14 00:00');")  — applied by hand, 3 Dec
