#!/usr/bin/env python3
# apply95c — v299 part 3: oil jetties, Tuna, timber notes — DPR 29.11 and the HM signal sheets of 28 Nov (amendment) and 29 Nov.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 29.11'); q = B.q
D = 'DPR 29.11'; S28 = 'HM SIGNAL 28 Nov amendment sheet (disp 19:10, run to 01:35)'; S29 = 'HM SIGNAL 29 Nov sheet (disp 07:00, 09:10)'
EX = '/home/claude/berth-board/tools/examples/'
src = open(EX + '2026-11-26_list_dpr_programme_27-11_signals_v278_c.py', encoding='utf-8').read()
exec(src[src.index("def js(o):"):src.index("# ---- the wait / eta blocks")])
s76 = open(EX + '2026-11-27_list_dpr_mihir_answers_v280_c.py', encoding='utf-8').read()
exec(s76[s76.index("def setnow("):s76.index("setprev('OJ-1'")])
setnow('OJ-1', 'Lumis', D + ': 10,612 MT in 24 h — 29,055 off, 1,550 left on the DPR → about 10:30 on 29 Nov at this rate · programme 29.11: OUT 29 Nov 15:30')
turn('OJ-2', 'Bow Saturn', '11-29 03:10', D + ': COMPLETED 23:42 on 28 Nov, LEFT THE BERTH 03:10 on 29 Nov — 8,199 MT · ' + S28 + ': OUT 03:00 (the 05:00 struck) · Capt Bali',
     'Bow Tribute', '11-29 06:42', False, D + ': MADE FAST 06:42 on 29 Nov, not commenced by 07:00 · 18,319 MT · ' + S28 + ': IN behind Bow Saturn')
old = turn('OJ-3', 'SC Draco', '11-28 18:50', D + ': commenced 08:50, WORK STOPPED 17:00, LEFT OJ-3 18:50 on 28 Nov — SHIFTED TO OJ-4, as programme 29.11 had it',
     'YC Azalea', '11-28 21:48', False, D + ': MADE FAST 21:48 on 28 Nov, COMMENCED 01:06 on 29 Nov · 1,710 MT off by 07:00, 18,290 left')
a, b, d, tail = bline('OJ-4'); now = obj(d['now']); assert 'Chemroad Quest' in now['n'], now['n']
pv = {k: now[k] for k in ('n', 'c', 'q', 'u', 'ie', 'ag') if k in now}; pv['out'] = js('11-28 18:20'); pv['outBy'] = js(D + ': COMPLETED 15:25, LEFT THE BERTH 18:20 on 28 Nov — 4,956 MT (programme 29.11: OUT 18:30)')
nw = {k: old[k] for k in ('n', 'c', 'q', 'u', 'ie', 'loa', 'ag') if k in old}; nw['f'] = js('11-28 19:48'); nw['nm'] = js('550'); nw['etc'] = js('11-30 00:47')
nw['note'] = js(D + ': SHIFTED FROM OJ-3 — re-made fast at OJ-4 19:48, resumed 20:25 on 28 Nov · 17,129 MT off in the day, 4,207 left → about 13:00 on 29 Nov at this rate · list ETC 30 Nov 00:47 (list 28.11)')
d['prev'] = unobj(pv, PREVKEYS); d['now'] = unobj(nw, NOWKEYS); bput(a, b, d, tail)
turn('OJ-5', 'Volga', '11-29 00:40', D + ': COMPLETED 17:20 on 28 Nov, LEFT THE BERTH 00:40 on 29 Nov — 7,477 MT · ' + S28 + ': OUT 23:45 (the 05:00 struck) · Capt Verma',
     'Stolt Lind', '11-29 15:30', True, D + ': "BERTHING TODAY" at OJ-5 — phosphoric acid, 30,982 MT on the DPR (12,982 on the list) · programme 29.11: IN behind Volga, ETA 29 Nov 15:30 → about 15:30 on 29 Nov, est')
setnow('OJ-6', 'Maria Glory', D + ': 19,468 MT in 24 h — 20,318 off, 9,780 left → about 19:00 on 29 Nov at this rate')
setprev('OJ-7', 'Peonia', '11-28 09:40', D + ' (sailing list): left OJ-7 at 09:40 on 28 Nov')
setnow('OJ-7', 'Camelia', D + ': MADE FAST 13:15, COMMENCED 14:42 on 28 Nov · 6,880 MT off by 07:00 on 29 Nov, 4,110 left → about 21:20 on 29 Nov at this rate', f='11-28 13:15', est=False)
B.s, k = re.subn(r"const LIQ=\{prog:'((?:[^'\\]|\\.)*)',src:'(?:[^'\\]|\\.)*',asOf:'11-28 14:24',",
    lambda m: "const LIQ={prog:'" + q("DPR 29.11 + SIGNALS 28 / 29 Nov — OJ-2 Bow Saturn left 03:10 → BOW TRIBUTE made fast 06:42 · OJ-3 SC Draco shifted to OJ-4 (re-made fast 19:48) → YC AZALEA made fast 21:48 · OJ-4 Chemroad Quest left 18:20 · OJ-5 Volga left 00:40 → STOLT LIND berthing today (ETA 15:30) · OJ-7 Camelia made fast 13:15 · OJ-1 Lumis 1,550 MT left, OUT 15:30 → LPG/C KRUIBEKE · OJ-6 Maria Glory 9,780 left · ") + m.group(1)
    + "',src:'DPR 29.11 (0700) · HM signals to the sheet of 29 Nov (disp 0910) · programme 29.11 · DPA berthing list 28.11.26',asOf:'11-29 10:41',", B.s, count=1)
if k != 1: B.die('LIQ head')
LQD = ['DPR 29.11 and HM signals of 28 Nov (amendment) and 29 Nov — actual hours at the oil jetties, 28 / 29 Nov', [
 ['09:40', 'OUT', 'Peonia', 'OJ-7 → OTB', '—', '11-28 09:40', 'DPR sailing list'],
 ['13:15', 'IN', 'Camelia', 'OTB → OJ-7', '—', '11-28 13:15', 'made fast 13:15, commenced 14:42'],
 ['18:20', 'OUT', 'Chemroad Quest', 'OJ-4 → OTB', '—', '11-28 18:20', 'completed 15:25, left the berth 18:20'],
 ['18:50', 'SHIFT', 'SC Draco', 'OJ-3 → OJ-4', '—', '11-28 19:48', 'work stopped 17:00, left 18:50, re-made fast 19:48, resumed 20:25'],
 ['21:48', 'IN', 'YC Azalea', 'OTB → OJ-3', '—', '11-28 21:48', 'made fast 21:48, commenced 01:06'],
 ['23:45', 'OUT', 'Volga', 'OJ-5 → OTB', 'Verma', '11-29 00:40', 'completed 17:20, left the berth 00:40 — signal 23:45, programme 05:00'],
 ['03:00', 'OUT', 'Bow Saturn', 'OJ-2 → OTB', 'Bali', '11-29 03:10', 'completed 23:42, left the berth 03:10 — programme 05:00'],
 ['p/c', 'IN', 'Bow Tribute', 'OTB → OJ-2', 'Bali', '11-29 06:42', 'made fast 06:42'],
 ['06:00', 'IN', 'Star Unity', 'OTB → "OJ-08"', 'Karan', '11-29 06:00', 'as written — a rice-bag vessel, not a tanker'],
 ['o/c', 'IN', 'Stolt Lind', 'OTB → OJ-5', '—', '11-29 15:30', 'DPR: berthing today · ETA 15:30 — est']]]
B.rep(" moves:[\n", " moves:[\n  " + js(LQD) + ",\n")
# ================= TUNA =================
B.s, k = re.subn(r"const TUNA=\{src:'(?:[^'\\]|\\.)*',", lambda m: "const TUNA={src:'" + q("DPR 29.11 · DPA berthing list 28.11.26 · TT-1 Blue Ionian 2,179 MT left · TT-3 Sakizaya Star commenced 08:35 on 28 Nov, 54,810 MT left · TT-2 and TT-4 vacant") + "',", B.s, count=1)
if k != 1: B.die('TUNA head')
def tnote_tt(bid, text):
    a, b = B.line_of("  {b:'%s',n:" % bid); i = B.s.index("note:'", a) + 6; assert i < b; B.s = B.s[:i] + q(text + ' ') + B.s[i:]
tnote_tt('TT-1', D + ': 8,821 MT in 24 h — 71,176 off, 2,179 left → about 13:00 on 29 Nov at this rate.')
tnote_tt('TT-3', D + ': COMMENCED 08:35 on 28 Nov — 25,200 MT off by 07:00 on 29 Nov; 54,810 left → about 1 Dec 11:00 at this rate.')
# ================= TIMBER =================
def tnote(name, text, tag=D):
    k_ = "{n:'%s',cbm:" % name
    if B.s.count(k_) != 1: B.die('TIMBER anchor: ' + name)
    a = B.s.index(k_); i = B.s.index("note:'", a) + 6; B.s = B.s[:i] + q(tag + ": " + text + " · ") + B.s[i:]
tnote('AG Varvara', "SHIFTED TO CJ-5 — left CJ-13 22:15 on 28 Nov, re-made fast 00:12, resumed 01:50 on 29 Nov · 25,900 pcs / 3,522 CBM in the day of the shift; 16,017 CBM off, 23,095 left → about 4 Dec 18:00 at 4,231 a day; list ETC 5 Dec 08:52")
tnote('Dariya Priya', "at midstream 6,700 pcs / 1,873 CBM in 24 h on 6 hooks — 12,622 CBM off, 32,346 left; 11,944 CBM landed at OP so far")
B.save(); print('saved 95c')
