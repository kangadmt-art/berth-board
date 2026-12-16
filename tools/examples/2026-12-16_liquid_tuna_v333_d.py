#!/usr/bin/env python3
# apply129d — v333 part 4: oil jetties and Tuna rebuilt again with list 16.12 (as at 07:00) — ETCs and norms of Nymph Thetis and Oriental Tulip, the waiting and expected lines.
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
L = 'LIST 16.12'; D = 'DPR 16.12'; P = 'PROGRAMME 16.12'; S5N = 'HM SIGNAL 15 Dec night sheet (disp 17:28 / 17:45)'; S6N = 'HM SIGNAL 16 Dec night signal (disp 01:35 / 07:01)'; S6A = 'HM SIGNAL 16 Dec amendment (disp 07:25)'
exec(open('/home/claude/work/seg129_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chase Ocean', 'CDSBO', 21350, 'JM Baxi', '12-16 08:00', S6A + ': RT OUT 08:00 on 16 Dec · Capt G. Raj · ' + D + ': made fast 14:20 on 14 Dec, COMPLETED 06:36 on 16 Dec — 21,350 MT'), 'now': None,
  'next': {'n': 'Inspire', 'rank': '2E', 'c': 'CDSBO', 'q': 15740, 'u': 'MT', 'ag': 'Interocean', 'how': S6A + ': IN 11:45 on 16 Dec · Capt Mittal · on the flood · ' + P + ': starboard · ready since 5 Dec · "OJ-01,3,7"'}},
 {'b': 'OJ-2', 'prev': prev('Chemroute Pegasus', 'Chemicals', 21595, 'JM Baxi', '12-15 16:20', D + ': COMPLETED 12:50, left the berth 16:20 on 15 Dec — 21,595 MT (list ETC was 17 Dec 21:22)', ie='EXP'),
  'now': now('Nymph Thetis', 'Sulphuric acid', 16700, 139.7, '12-15 18:48', 'Atlantic Shg', D + ': MADE FAST 18:48, commenced 22:00 on 15 Dec · 3,109 MT loaded by 07:00; 13,591 left (agent printed Allied Shg on the DPR) · ' + L + ': rank 1C · ready since 11 Dec · "OJ - 2,3,4" · she is on no programme sheet the board holds · norm 250 · ETC 18 Dec 17:36', '250', '12-18 17:36', ie='EXP')},
 {'b': 'OJ-3', 'prev': prev('Bochem Marengo', 'Methanol', 12034, 'GAC Shg', '12-15 22:30', D + ': COMPLETED 20:42, left the berth 22:30 on 15 Dec — 12,034 MT · ' + S5N + ': OUT 22:30 · Capt Sud'),
  'now': now('Oriental Tulip', 'Castor oil', 12070, 137, '12-16 01:00', 'Allied Shg', D + ': MADE FAST 01:00, commenced 03:48 on 16 Dec · 850 MT loaded by 07:00; 11,220 left · ' + P + ': printed against "OJ-2" — she berthed at OJ-3 as programme 15.12 had said · ' + L + ': ready since 11 Dec · "OJ-2,3" · norm 475 · ETC 17 Dec 06:24', '475', '12-17 06:24', ie='EXP')},
 {'b': 'OJ-4', 'prev': prev('Winter 79', 'Chemicals', 8895, 'Nexwave', '12-14 08:00', 'HM SIGNAL 14 Dec day sheet: OUT 08:00 on 14 Dec · Capt Omesh · DPR 14.12: COMPLETED 05:00 on 14 Dec — 8,895 MT'),
  'now': now('Ishaan', 'HSD + MS', 34910.71, 183, '12-14 10:42', 'Victory Shg', D + ': 16,852 MT in 24 h — 27,751 off, 7,159 left → done about 17:00 on 16 Dec at this rate · ' + L + ': made fast 14 Dec 10:42, commenced 12:36 · norm 550 · ETC 17 Dec 08:10', '550', '12-17 08:10')},
 {'b': 'OJ-5', 'prev': prev('Cara', 'Chemicals', 5000, 'Victory Shg', '12-14 10:30', 'HM SIGNAL 14 Dec day sheet: RT SHIFT 10:30 on 14 Dec · Capt Verma · OJ-5 → OTB · DPR 14.12: COMPLETED 06:00 on 14 Dec — 5,000 MT'),
  'now': now('Stolt Breland', 'Phosphoric acid + chemicals', 34695, 182.72, '12-14 15:40', 'JM Baxi', D + ': phosphoric acid 17,399 MT in 24 h — 28,497 off, 201 left; chemicals 5,997 MT COMPLETED 20:25 on 15 Dec · ' + L + ': made fast 14 Dec 15:40, commenced 18:10 · norm 200 · ETC still printed 22 Dec 01:08', '200', '12-22 01:08'),
  'out': '12-16 12:00', 'outBy': S6A + ': RT OUT 12:00 on 16 Dec · Capt Madaan (' + P + ' printed 09:00 · draft 7.0 m) → VOLGA',
  'next': {'n': 'Volga', 'rank': '5C', 'c': 'Chemicals', 'q': 7482.81, 'u': 'MT', 'ag': 'Victory Shg', 'how': S6A + ': IN on completion · Capt Madaan · on the flood · ' + P + ': starboard · ready since 14 Dec · "OJ-2,3,4,5"'}},
 {'b': 'OJ-6', 'prev': prev('Wyralon', 'Naphtha', 29999.61, 'V Ocean', '12-13 18:40', 'DPR 14.12: COMPLETED 14:18, left the berth 18:40 on 13 Dec — 29,999 MT'),
  'now': now('Avantika', 'VLSFO', 22000, 184, '12-15 02:06', 'Malara', D + ': 16,932 MT in 24 h — 17,400 loaded, 4,600 left · DPR 15.12: MADE FAST 02:06, commenced 04:54 on 15 Dec', ie='EXP'),
  'out': '12-16 13:30', 'outBy': S6A + ': OUT on completion · Capt Mittal, after Inspire\'s berthing at 11:45 (the night signal and ' + P + ' had 09:00) → DIWAKAR — about 13:30, est',
  'next': {'n': 'Diwakar', 'rank': '', 'c': 'HSD + MS', 'q': 31877, 'u': 'MT', 'ag': 'Victory Shg', 'how': S6A + ': IN on completion · Capt Mittal · on the flood · ' + P + ': starboard · reported 12 Dec · "OJ-6"'}},
 {'b': 'OJ-7', 'prev': prev('Stolt Endurance', 'CPO', 29997.93, 'JM Baxi', '12-16 05:40', D + ': COMPLETED 00:18, left the berth 05:40 on 16 Dec — 29,997 MT · ' + S6N + ': OUT 05:30 · Capt G. Raj'),
  'now': now('Asia Unity', 'CDSBO', 6930, 177, '12-16 07:00', 'Interocean', S6N + ': IN 04:00 · Capt Verma · on the flood · OTB → OJ-7, behind Stolt Endurance (left 05:40) — alongside about 07:00 on 16 Dec, est · ' + D + ': "BERTHING TODAY" · ' + L + ': rank 1E · ready since 4 Dec · "OJ-01,3,7"', est=True)},
]
names = {b['now']['n'] for b in BER if b['now']}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 16.12: OJ-1 Chase Ocean OUT 16 Dec 08:00 → INSPIRE (HM amendment: IN 11:45) · OJ-5 Stolt Breland OUT 09:00 → VOLGA (HM amendment: RT OUT 12:00) · OJ-6 Avantika OUT 09:00 → DIWAKAR (HM amendment: on completion) · OJ-7 Stolt Endurance OUT 15 Dec 21:00 → ASIA UNITY (left 05:40 on 16 Dec) · \"OJ-2\" Bochem Morengo OUT 15 Dec 22:00 → ORIENTAL TULIP (really OJ-3; made fast 01:00 on 16 Dec) · OJ-2 itself: Chemroute Pegasus left 16:20 on 15 Dec → NYMPH THETIS made fast 18:48 · rebuilt from list 16.12, DPR 16.12 and the HM sheets to 07:25 on 16 Dec")
  + "',src:'DPR 16.12 (0700) · DPA berthing list 16.12.26 · programme 16.12 · HM signal sheets of 15 Dec (disp 0645, 1728) and 16 Dec (disp 0135 / 0701, amendment 0725)',asOf:'12-16 11:09',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [{'b': 'TT-2', 'n': 'Nani K', 'c': 'Chick peas in bulk', 'q': 35950, 'u': 'MT', 'ie': 'IMP', 'loa': 180, 'f': '12-09 15:18', 'ag': 'Interocean', 'prev': 'HPC Horizon (wheat 34,168 MT) — out 8 Dec 18:00 (programme 09.12)', 'next': 'nobody named', 'note': D + ': COMPLETED 05:00 on 16 Dec — 35,950 MT (5,020 in the last 24 h); the DPR prints "LB…" — not yet left at 07:00. ' + P + ': OUT 16 Dec 06:00 · draft 6.9 m · nobody behind her.'}]
print('TT wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 16.12 · DPA berthing list 16.12.26 · programme 16.12 · TT-2 Nani K COMPLETED 05:00 on 16 Dec (chick peas 35,950 MT) and is leaving — programme: OUT 06:00 · TT-1, TT-3 and TT-4 vacant (Phoenix left TT-3 17:30 on 14 Dec, coal 75,658 MT; YM Theresa left TT-1 22:00 on 13 Dec) · next expected: Zhongyu 28, 16 Dec") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 129d')
