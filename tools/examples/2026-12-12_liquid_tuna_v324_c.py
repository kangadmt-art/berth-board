#!/usr/bin/env python3
# apply120c — v324 part 3: oil jetties and Tuna rebuilt from list 11.12 (revised) / DPR 11.12 / programme 12.12 / HM sheets.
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
L = 'LIST 12.12'; D = 'DPR 12.12'; P = 'PROGRAMME 12.12'; S1 = 'HM MORNING SIGNAL for 12 Dec (disp 22:00 on 11 Dec)'
exec(open('/home/claude/work/seg120_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('YC Pansy', 'CPO', 18998.95, 'JM Baxi', '12-12 09:20', D + ': COMPLETED 05:20 on 12 Dec — 18,998 MT · ' + S1 + ': RT OUT 09:20 · Capt Nandy'),
  'now': now('LPG/C Waasmunster', 'Propane / butane', 11508.33, 174, '12-12 10:45', 'Atlantic Shg', S1 + ': IN on completion · Capt Nandy · on the flood · OTB → OJ-1 · ' + P + ': "priority berthing", starboard · ' + L + ': "B\'TODAY" · waiting since 8 Dec — alongside about 10:45 on 12 Dec, est', est=True)},
 {'b': 'OJ-2', 'prev': prev('Eva Bergen', 'Chemicals', 2690.54, 'GAC Shg', '12-10 06:55', 'DPR 10.12: completed 04:00, left the berth 06:55 on 10 Dec — 2,690 MT'),
  'now': dict(now('Mulan', 'Chemicals', 17722.24, 145.53, '12-10 09:42', 'Nexwave', P + ': OUT 12 DEC 17:45 → MARINA ARUNG (1C) · ' + L + ': norm 250 · ETC 13 Dec 12:35 · ' + D + ': 6,402 MT in 24 h; 16,363 loaded, 1,359 left', '250', '12-13 12:35'), ie='EXP')},
 {'b': 'OJ-3', 'prev': dict(prev('CT Bright', 'Chemicals', 5614, 'Nexwave', '12-11 17:50', D + ': COMPLETED 16:20, left the berth 17:50 on 11 Dec — 5,614 MT'), ie='EXP'),
  'now': dict(now('Ocean Charites', 'Chemicals', 18250.46, 145.3, '12-11 18:54', 'GAC Shg', L + ': MADE FAST 11 Dec 18:54, commenced 22:12 · norm 250 · ETC 14 Dec 23:54 · ' + D + ': 2,150 MT in her first night; 15,645 left', '250', '12-14 23:54'), ie='EXP')},
 {'b': 'OJ-4', 'prev': dict(prev('Vast Coral', 'Chemicals', 11500, 'JM Baxi', '12-12 03:25', D + ': COMPLETED 21:30 on 11 Dec, left the berth 03:25 on 12 Dec — 11,500 MT'), ie='EXP'),
  'now': now('Sun Kronos', 'Chemicals', 6600, 127.02, '12-12 04:55', 'Wilhelmsen', L + ': MADE FAST 12 Dec 04:55 · norm 360 · ETC 13 Dec 03:15 · chemicals 6,600 MT', '360', '12-13 03:15')},
 {'b': 'OJ-5', 'prev': prev('Farsana', 'Chemicals', 6000, 'V Ocean', '12-10 15:15', 'DPR 11.12: COMPLETED 12:42, left the berth 15:15 on 10 Dec — 6,000 MT'),
  'now': now('TG Taurus', 'Phosphoric acid', 23995.05, 159.03, '12-11 13:12', 'GAC Shg', L + ': MADE FAST 11 Dec 13:12, commenced 16:18 · norm 200 · ETC 16 Dec 17:10 · ' + D + ': 9,142 MT off; 14,853 left', '200', '12-16 17:10')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD / MS', 31858.44, 'Victory Shg', '12-10 10:20', 'DPR 11.12 (sailing table): left OJ-6 10:20 on 10 Dec'),
  'now': now('Wyralon', 'Naphtha', 29999.61, 189.02, '12-10 14:36', 'V Ocean', L + ': no ETC printed · ' + D + ': 12,502 MT in 24 h; 17,277 off, 12,722 left')},
 {'b': 'OJ-7', 'prev': prev('Sundo Horn', 'CDSBO', 18095.09, 'GAC Shg', '12-11 05:55', 'DPR 11.12: COMPLETED 03:36, left the berth 05:55 on 11 Dec · 18,095 MT'),
  'now': now('Winner', 'CPO', 15481.93, 144.71, '12-11 12:25', 'JM Baxi', L + ': MADE FAST 11 Dec 12:25, commenced 15:20 · norm 525 · ETC 12 Dec 23:54 · ' + D + ': 5,569 MT off; 9,912 left', '525', '12-12 23:54')},
]
names = {b['now']['n'] for b in BER}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("12 Dec: OJ-1 YC Pansy out 09:20 → LPG/C WAASMUNSTER (priority berthing) · OJ-4 Vast Coral left 03:25 → SUN KRONOS made fast 04:55 · OJ-2 Mulan OUT 17:45 → MARINA ARUNG (programme 12.12) · rebuilt from list 12.12, DPR 12.12 and the HM morning signal") + "',src:'DPR 12.12 (0700) · DPA berthing list 12.12.26 · programme 12.12 · HM morning signal for 12 Dec (disp 2200 on 11 Dec)',asOf:'12-12 11:24',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [
 {'b': 'TT-1', 'n': 'YM Theresa', 'c': 'Sugar in bulk', 'q': 76531, 'u': 'MT', 'ie': 'IMP', 'loa': 228.99, 'f': '12-06 01:00', 'ag': 'Interocean', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': 9,118 MT in 24 h — 62,895 off, 13,636 left → about 13 Dec 18:55 at this rate.'},
 {'b': 'TT-2', 'n': 'Nani K', 'c': 'Chick peas in bulk', 'q': 35950, 'u': 'MT', 'ie': 'IMP', 'loa': 180, 'f': '12-09 15:18', 'ag': 'Interocean', 'prev': 'HPC Horizon (wheat 34,168 MT) — out 8 Dec 18:00 (programme 09.12)', 'next': 'nobody named', 'note': D + ': 6,000 MT in 24 h — 10,920 off, 25,030 left → about 16 Dec 11:00 at this rate.'},
 {'b': 'TT-3', 'n': 'Phoenix', 'c': 'Coal', 'q': 75658, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-11 04:30', 'ag': 'Taurus', 'prev': 'HL Balikpapan (steam coal 107,250 MT) — completed 16:00, left 21:18 on 10 Dec (DPR 11.12)', 'next': 'nobody named', 'note': D + ': 25,244 MT in her first day — 50,414 left → about 14 Dec 07:00 at this rate.'},
 {'b': 'TT-4', 'n': 'Magda P', 'c': 'DAP', 'q': 26986, 'u': 'MT', 'ie': 'IMP', 'loa': 189.99, 'f': '12-09 03:30', 'ag': 'Cross Trade', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': 9,749 MT in 24 h — 26,368 off, 618 MT left at 07:00: finishing this morning.'},
]
tn = {x['n'] for x in TB}; tw = [x for x in tw if x['n'] not in tn]; te = [x for x in te if x['n'] not in tn]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 12.12 · DPA berthing list 12.12.26 · TT-1 YM Theresa 13,636 MT left · TT-2 Nani K (chick peas) 25,030 left · TT-3 Phoenix (coal) 50,414 left · TT-4 Magda P (DAP) 618 MT left, finishing") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 120c')
