#!/usr/bin/env python3
# apply127c — v331 part 3: oil jetties and Tuna rebuilt from list 14.12 (revised) / DPR 14.12 / programme 15.12 / HM sheets of 14 Dec.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 14.12 (revised)'; D = 'DPR 14.12'; P = 'PROGRAMME 15.12'; S1 = 'HM SIGNAL 14 Dec day sheet (disp 04:46)'; S3 = 'HM SIGNAL 14 Dec night sheet (disp 16:10)'
exec(open('/home/claude/work/seg127_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Bochem Shanghai', 'CPO', 24000, 'Interocean', '12-14 12:00', S1 + ': RT OUT 12:00 on 14 Dec · Capt Sandeep (first written 13:00) · ' + D + ': back from OTB, re-made fast 13:12 on 13 Dec; 23,791 MT off, 209 left at 07:00'),
  'now': now('Chase Ocean', 'CDSBO', 21350, 183.2, '12-14 13:30', 'JM Baxi', S1 + ': IN 11:15 · Capt Madaan · on the flood · OTB → OJ-1, behind Bochem Shanghai — alongside about 13:30 on 14 Dec, est · ' + L + ': "B\'TODAY" · waiting since 25 Nov', est=True)},
 {'b': 'OJ-2', 'prev': prev('Marina Arung', 'Chemicals', 13772, 'Nexwave', '12-14 02:40', D + ': COMPLETED 00:12, left the berth 02:40 on 14 Dec — 13,772 MT'),
  'now': dict(now('Chemroute Pegasus', 'Chemicals', 21595, 159.03, '12-14 03:00', 'JM Baxi', L + ': MADE FAST 14 Dec 03:00, commenced 04:50 · norm 250 · ETC 17 Dec 21:22 · ' + D + ': 577 MT loaded by 07:00; 21,018 left', '250', '12-17 21:22'), ie='EXP')},
 {'b': 'OJ-3', 'prev': dict(prev('Ocean Charites', 'Chemicals', 18250.46, 'GAC Shg', '12-14 16:00', S1 + ': RT OUT 16:00 on 14 Dec · Capt Sachin · ' + D + ': 8,465 MT in 24 h; 16,515 loaded, 1,735 left at 07:00'), ie='EXP'),
  'now': now('Bochem Marengo', 'Methanol', 12000, 158.9, '12-14 17:30', 'GAC Shg', S1 + ': IN on completion · Capt Sachin · OTB → OJ-3, behind Ocean Charites — alongside about 17:30 on 14 Dec, est · ' + L + ': "B\'TODAY" · waiting since 11 Dec', est=True),
  'out': '12-15 17:45', 'outBy': P + ': OUT 15 DEC 17:45 · draft 6.9 m → ORIENTAL TULIP',
  'next': {'n': 'Oriental Tulip', 'rank': '1O', 'c': 'Castor oil', 'q': 12070, 'u': 'MT', 'ag': 'Allied Shg', 'how': P + ' · EXP · waiting since 11 Dec · "OJ-2,3"'}},
 {'b': 'OJ-4', 'prev': prev('Winter 79', 'Chemicals', 8895, 'Nexwave', '12-14 08:00', S1 + ': OUT 08:00 on 14 Dec · Capt Omesh · ' + D + ': COMPLETED 05:00 on 14 Dec — 8,895 MT'),
  'now': now('Ishaan', 'HSD + MS', 34910.71, 183, '12-14 09:30', 'Victory Shg', S1 + ': IN on completion · Capt Verma · OTB → OJ-4, behind Winter 79 — alongside about 09:30 on 14 Dec, est · ' + L + ': "OJ-04 B\'TODAY" · waiting since 5 Dec', est=True)},
 {'b': 'OJ-5', 'prev': prev('Cara', 'Chemicals', 5000, 'Victory Shg', '12-14 10:30', S1 + ': RT SHIFT 10:30 on 14 Dec · Capt Verma · OJ-5 → OTB · ' + D + ': made fast 14:00 on 13 Dec, COMPLETED 06:00 on 14 Dec — 5,000 MT'),
  'now': now('Stolt Breland', 'Phosphoric acid + chemicals', 34695, 182.72, '12-14 14:00', 'JM Baxi', S1 + ': IN 12:30 · Capt Pathak · on the flood · OTB → OJ-5 — alongside about 14:00 on 14 Dec, est · ' + L + ': "B\'TODAY"', est=True)},
 {'b': 'OJ-6', 'prev': prev('Wyralon', 'Naphtha', 29999.61, 'V Ocean', '12-13 18:40', D + ': COMPLETED 14:18, left the berth 18:40 on 13 Dec — 29,999 MT'), 'now': None,
  'next': {'n': 'Avantika', 'rank': '', 'c': 'VLSFO', 'q': 22000, 'u': 'MT', 'ag': 'Malara', 'how': S3 + ': IN 23:15 on 14 Dec · Capt Pankaj · on the flood · ' + P + ': night, starboard · "ready from 15/12/2026 01:00 hrs" · EXP'}},
 {'b': 'OJ-7', 'prev': prev('Winner', 'CPO', 15481.93, 'JM Baxi', '12-13 13:00', D + ': COMPLETED 10:00, left the berth 13:00 on 13 Dec — 15,481 MT'),
  'now': now('Stolt Endurance', 'CPO', 29997.93, 174.38, '12-13 16:18', 'JM Baxi', L + ': MADE FAST 13 Dec 16:18, commenced 19:30 · norm 650 · ETC 15 Dec 20:27 · ' + D + ': 6,814 MT off in her first night; 23,183 left', '650', '12-15 20:27')},
]
names = {b['now']['n'] for b in BER if b['now']} | {'Bochem Marengo', 'Chase Ocean', 'Ishaan'}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
print('OJ wait after', [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 15.12: OJ-3 Bochem Morengo OUT 15 Dec 17:45 (draft 6.9 m) → ORIENTAL TULIP · OJ-6 AVANTIKA — night, starboard, ready from 01:00 on 15 Dec (HM night sheet: IN 23:15 on 14 Dec) · 14 Dec, by the HM day sheet: OJ-4 Winter 79 out 08:00 → ISHAAN · OJ-5 Cara out 10:30 → STOLT BRELAND · OJ-1 Bochem Shanghai out 12:00 → CHASE OCEAN · OJ-3 Ocean Charites out 16:00 → BOCHEM MORENGO · rebuilt from list 14.12 (revised), DPR 14.12 and the HM sheets of 14 Dec")
  + "',src:'DPR 14.12 (0700) · DPA berthing list 14.12.26, revised · programme 15.12 · HM signal sheets of 14 Dec (disp 0446, 1400, 1610)',asOf:'12-14 21:33',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [
 {'b': 'TT-2', 'n': 'Nani K', 'c': 'Chick peas in bulk', 'q': 35950, 'u': 'MT', 'ie': 'IMP', 'loa': 180, 'f': '12-09 15:18', 'ag': 'Interocean', 'prev': 'HPC Horizon (wheat 34,168 MT) — out 8 Dec 18:00 (programme 09.12)', 'next': 'nobody named', 'note': D + ': 7,400 MT in 24 h — 22,450 off, 13,500 left → about 16 Dec 02:45 at this rate.'},
 {'b': 'TT-3', 'n': 'Phoenix', 'c': 'Coal', 'q': 75658, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-11 04:30', 'ag': 'Taurus', 'prev': 'HL Balikpapan (steam coal 107,250 MT) — completed 16:00, left 21:18 on 10 Dec (DPR 11.12)', 'next': 'nobody named', 'note': D + ': 23,730 MT in 24 h — 75,188 off, 470 MT left at 07:00 on 14 Dec: finishing on the morning of 14 Dec. ' + L + ' still prints her at TT-3; no sailing hour on a paper yet.'},
]
tn = {x['n'] for x in TB}; tw = [x for x in tw if x['n'] not in tn]; te = [x for x in te if x['n'] not in tn]
print('TT wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 14.12 · DPA berthing list 14.12.26, revised · TT-1 vacant — YM Theresa completed 14:00, left 22:00 on 13 Dec (sugar 76,531 MT) · TT-2 Nani K (chick peas) 13,500 left · TT-3 Phoenix (coal) 470 MT left at 07:00, finishing · TT-4 vacant") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 127c')
