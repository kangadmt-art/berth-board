#!/usr/bin/env python3
# apply119c — v323 part 3: oil jetties and Tuna rebuilt from list 11.12 (revised) / DPR 11.12 / programme 12.12 / HM sheets.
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
L = 'LIST 11.12 (revised)'; D = 'DPR 11.12'; P = 'PROGRAMME 12.12'; S1 = 'HM SIGNAL 10 Dec (disp 23:30)'; S2 = 'HM SIGNAL 11 Dec (disp 11:15)'
exec(open('/home/claude/work/seg119_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Jag Vikram (LPG/C)', 'LPG', 9019, '', '12-09 09:15', 'DPR 10.12 (sailing table): left OJ-1 09:15 on 9 Dec — 9,019 MT'),
  'now': now('YC Pansy', 'CPO', 18998.95, 145.53, '12-09 11:20', 'JM Baxi', P + ': OUT 12 DEC 09:00 → LPG/C WAASMUNSTER, "priority berthing", starboard · ' + L + ': norm 300 · ETC 12 Dec 08:39 · ' + D + ': 5,736 MT in 24 h; 14,336 off, 4,662 left', '300', '12-12 08:39')},
 {'b': 'OJ-2', 'prev': prev('Eva Bergen', 'Chemicals', 2690.54, 'GAC Shg', '12-10 06:55', 'DPR 10.12: completed 04:00, left the berth 06:55 on 10 Dec — 2,690 MT'),
  'now': dict(now('Mulan', 'Chemicals', 17722.24, 145.53, '12-10 09:42', 'Nexwave', P + ': OUT 12 DEC 17:45 → MARINA ARUNG · ' + L + ': made fast 10 Dec 09:42, commenced 12:12 · norm 250 · ETC 13 Dec 12:35 · ' + D + ': 9,961 MT loaded; 7,761 left', '250', '12-13 12:35'), ie='EXP')},
 {'b': 'OJ-3', 'prev': dict(prev('CT Bright', 'Chemicals', 5614, 'Nexwave', '12-11 17:05', S2 + ': OUT 17:05 on 11 Dec · Capt Rawat · ' + D + ': came back to OJ-3 behind Lubna (left 02:10) — re-made fast 04:45, recommenced 07:40; 3,802 MT loaded, 1,812 left · list ETC 11 Dec 17:05'), ie='EXP'),
  'now': dict(now('Ocean Charites', 'Chemicals', 18250.46, 145.3, '12-11 18:30', 'GAC Shg', L + ': at OJ-3 "B\'TODAY" · chemicals 18,250.457 MT EXP · waiting since 6 Dec · ' + S2 + ': IN · Capt Pankaj · OTB → OJ-3 (the hour reads 15:30; CT Bright leaves the jetty at 17:05) — alongside about 18:30 on 11 Dec, est', est=True), ie='EXP')},
 {'b': 'OJ-4', 'prev': prev('Willows', 'HSD', 35000, 'Atlantic Shg', '12-10 09:40', D + ' (sailing table): left OJ-4 09:40 on 10 Dec'),
  'now': dict(now('Vast Coral', 'Chemicals', 11000, 141, '12-10 12:18', 'JM Baxi', P + ': OUT 12 DEC 08:00 → SUN KRONOS · ' + L + ': made fast 10 Dec 12:18, commenced 14:40 · norm 250 · ETC 12 Dec 12:18 · ' + D + ': 7,970 MT loaded; 3,530 left', '250', '12-12 12:18'), ie='EXP')},
 {'b': 'OJ-5', 'prev': prev('Farsana', 'Chemicals', 6000, 'V Ocean', '12-10 15:15', D + ': COMPLETED 12:42, left the berth 15:15 on 10 Dec — 6,000 MT'),
  'now': now('TG Taurus', 'Phosphoric acid', 23995.05, 159.03, '12-11 11:30', 'GAC Shg', S1 + ': IN 10:15 on 11 Dec · Capt Sandeep · on the flood · OTB → OJ-5 · ' + L + ': "B\'TODAY" · phosphoric acid 23,995 MT · norm 200 — alongside about 11:30 on 11 Dec, est', '200', est=True)},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD / MS', 31858.44, 'Victory Shg', '12-10 10:20', D + ' (sailing table): left OJ-6 10:20 on 10 Dec'),
  'now': now('Wyralon', 'Naphtha', 29999.61, 189.02, '12-10 14:36', 'V Ocean', L + ': made fast 10 Dec 14:36, commenced 19:36 · no ETC printed · ' + D + ': 4,775 MT off in her first 11 hours; 25,224 left')},
 {'b': 'OJ-7', 'prev': prev('Sundo Horn', 'CDSBO', 18095.09, 'GAC Shg', '12-11 05:55', D + ': 10,044 MT in her last day — COMPLETED 03:36, left the berth 05:55 on 11 Dec · 18,095 MT'),
  'now': now('Winner', 'CPO', 15481.93, 144.71, '12-11 10:30', 'JM Baxi', S1 + ': IN 09:30 on 11 Dec · Capt Karan · OTB → OJ-7 · ' + L + ': "B\'TODAY" · CPO 15,481.927 MT · norm 525 · waiting since 2 Dec — alongside about 10:30 on 11 Dec, est', '525', est=True)},
]
names = {b['now']['n'] for b in BER}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q(P + ": OJ-1 YC Pansy OUT 09:00 → LPG/C WAASMUNSTER (priority berthing) · OJ-2 Mulan OUT 17:45 → MARINA ARUNG · OJ-4 Vast Coral OUT 08:00 → SUN KRONOS — all on 12 Dec · 11 Dec: OJ-3 CT Bright out 17:05 → OCEAN CHARITES · OJ-5 TG TAURUS in · OJ-7 WINNER in · rebuilt from list 11.12 (revised), DPR 11.12 and the HM sheets") + "',src:'DPR 11.12 (0700) · DPA berthing list 11.12.26 (revised) · programme 12.12 · HM signals 10 Dec 2330 and 11 Dec 1115',asOf:'12-11 17:01',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [
 {'b': 'TT-1', 'n': 'YM Theresa', 'c': 'Sugar in bulk', 'q': 76531, 'u': 'MT', 'ie': 'IMP', 'loa': 228.99, 'f': '12-06 01:00', 'ag': 'Interocean', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': 10,130 MT in 24 h — 53,777 off, 22,754 left → about 13 Dec 12:55 at this rate.'},
 {'b': 'TT-2', 'n': 'Nani K', 'c': 'Chick peas in bulk', 'q': 35950, 'u': 'MT', 'ie': 'IMP', 'loa': 180, 'f': '12-09 15:18', 'ag': 'Interocean', 'prev': 'HPC Horizon (wheat 34,168 MT) — out 8 Dec 18:00 (programme 09.12)', 'next': 'nobody named', 'note': D + ': 4,045 MT in 24 h — 4,920 off, 31,030 left → about 18 Dec 23:00 at this rate.'},
 {'b': 'TT-3', 'n': 'Phoenix', 'c': 'Coal', 'q': 75658, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-11 04:30', 'ag': 'Taurus', 'prev': 'HL Balikpapan (steam coal 107,250 MT) — completed 16:00, left 21:18 on 10 Dec (DPR 11.12)', 'next': 'nobody named', 'note': L + ' / ' + D + ': MADE FAST 11 Dec 04:30, commenced 07:45 · 75,658 MT to discharge.'},
 {'b': 'TT-4', 'n': 'Magda P', 'c': 'DAP', 'q': 26986, 'u': 'MT', 'ie': 'IMP', 'loa': 189.99, 'f': '12-09 03:30', 'ag': 'Cross Trade', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': 8,450 MT in 24 h — 16,619 off, 10,367 left → about 12 Dec 12:25 at this rate.'},
]
tn = {x['n'] for x in TB}; tw = [x for x in tw if x['n'] not in tn]; te = [x for x in te if x['n'] not in tn]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 11.12 · DPA berthing list 11.12.26 (revised) · TT-1 YM Theresa 22,754 MT left · TT-2 Nani K (chick peas) 31,030 left · TT-3 PHOENIX (coal) made fast 11 Dec 04:30 behind HL Balikpapan · TT-4 Magda P (DAP) 10,367 MT left") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 119c')
