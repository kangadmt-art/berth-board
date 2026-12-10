#!/usr/bin/env python3
# apply117c — v321 part 3: oil jetties and Tuna rebuilt from list 10.12 / DPR 10.12 / programme 10.12.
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
L = 'LIST 10.12'; D = 'DPR 10.12'; P = 'PROGRAMME 10.12'
exec(open('/home/claude/work/seg117_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': 'IMP', 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Jag Vikram (LPG/C)', 'LPG', 9019, '', '12-09 09:15', D + ' (sailing table): left OJ-1 09:15 on 9 Dec — 9,019 MT'),
  'now': now('YC Pansy', 'CPO', 18998.95, 145.53, '12-09 11:20', 'JM Baxi', L + ': made fast 9 Dec 11:20, commenced 14:15 · norm 525 · ETC 11 Dec 05:31 · ' + D + ': 8,600 MT off; 10,398 left', '525', '12-11 05:31')},
 {'b': 'OJ-2', 'prev': prev('Eva Bergen', 'Chemicals', 2690.54, 'GAC Shg', '12-10 06:55', D + ': made fast 15:00 on 9 Dec, completed 04:00, LEFT THE BERTH 06:55 on 10 Dec — 2,690 MT · before her Loyalty Galaxy left 14:10 on 9 Dec'),
  'now': now('Mulan', 'Chemicals', 17722.24, 145.53, '12-10 09:00', 'Nexwave', P + ': IN at OJ-2 behind Eva Bergen · ' + L + ': "B\'TODAY" · chemicals 17,722 MT · norm 250 — alongside about 09:00 on 10 Dec, est', '250', est=True)},
 {'b': 'OJ-3', 'prev': prev('Oriental Tulip', 'Chemicals', 0, '', '12-09 05:00', 'HM SIGNAL 8 Dec night: OUT 05:00 on 9 Dec · Capt Sud'),
  'now': now('Lubna', 'Caustic soda', 15000, 183, '12-09 08:10', 'Atlantic Shg', L + ': made fast 9 Dec 08:10, commenced 11:30 · norm 250 · ETC 12 Dec 00:10 · ' + D + ': 10,396 MT off; 4,604 left', '250', '12-12 00:10')},
 {'b': 'OJ-4', 'prev': prev('Willows', 'HSD', 35000, 'Atlantic Shg', '12-10 09:30', D + ': 14,204 MT in her last day — COMPLETED 05:54 on 10 Dec · 35,000 MT · ' + P + ': shifts to OTB at the agent\'s request, 10 Dec 09:30 (the programme prints the month as November)'),
  'now': now('Vast Coral', 'Chemicals', 11000, 141, '12-10 11:30', 'JM Baxi', L + ': at OJ-4 "B\'TODAY" · chemicals 11,000 MT · PROGRAMME 10.12 HAD SUN KRONOS behind Willows — the list is the later paper here but the programme stands until a signal shows who came in · alongside about 11:30 on 10 Dec, est', est=True)},
 {'b': 'OJ-5', 'prev': prev('Nymph Thetis', 'Dimethylformamide (DMF)', 2001.13, 'Atlantic Shg', '12-08 03:00', 'PROGRAMME 08.12: shifts to OTB 8 Dec 03:00'),
  'now': now('Farsana', 'Chemicals', 6000, 114.5, '12-09 12:16', 'V Ocean', L + ': made fast 9 Dec 12:16, commenced 15:44 · norm 200 · ETC 10 Dec 22:16 · ' + D + ': 4,907 MT off; 1,093 left', '200', '12-10 22:16')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD / MS', 31858.44, 'Victory Shg', '12-10 10:00', D + ': 31,616 MT in her last day — COMPLETED 04:30 on 10 Dec · ' + P + ': OUT 10 Dec 10:00'),
  'now': now('Wyralon', 'Naphtha', 29999.61, 189.02, '12-10 11:30', 'V Ocean', P + ': IN at OJ-6 behind Diwakar · starboard · ' + L + ': "B\'TODAY" · naphtha 29,999.611 MT · waiting since 1 Dec — alongside about 11:30 on 10 Dec, est', est=True)},
 {'b': 'OJ-7', 'prev': prev('Katsuyama', 'Edible oil', 20051, '', '12-09 08:20', D + ' (sailing table): left OJ-7 08:20 on 9 Dec — 20,051 MT'),
  'now': now('Sundo Horn', 'CDSBO', 18095.09, 182.5, '12-09 14:12', 'GAC Shg', L + ': made fast 9 Dec 14:12, commenced 17:06 · norm 415 · ETC 11 Dec 15:48 · ' + D + ': 8,051 MT off; 10,044 left', '415', '12-11 15:48')},
]
names = {b['now']['n'] for b in BER}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q(P + ": OJ-2 Eva Bergen OUT → MULAN · OJ-4 Willows shifts to OTB → SUN KRONOS on the programme (the list prints VAST CORAL) · OJ-6 Diwakar OUT 10:00 → WYRALON · rebuilt from list 10.12 and DPR 10.12; oil jetty 8 took a rice vessel (Arrabbiata) on 8–9 Dec") + "',src:'DPR 10.12 (0700) · DPA berthing list 10.12.26 · programme 10.12',asOf:'12-10 11:46',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [
 {'b': 'TT-1', 'n': 'YM Theresa', 'c': 'Sugar in bulk', 'q': 76531, 'u': 'MT', 'ie': 'IMP', 'loa': 228.99, 'f': '12-06 01:00', 'ag': 'Interocean', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': 11,650 MT in 24 h — 43,647 off, 32,884 left → about 13 Dec 03:00 at this rate.'},
 {'b': 'TT-2', 'n': 'Nani K', 'c': 'Chick peas in bulk', 'q': 35950, 'u': 'MT', 'ie': 'IMP', 'loa': 0, 'f': '12-09 15:18', 'ag': '', 'prev': 'HPC Horizon (wheat 34,168 MT) — out 8 Dec 18:00 (programme 09.12)', 'next': 'nobody named', 'note': L + ' / ' + D + ': MADE FAST 9 Dec 15:18, commenced 00:03 on 10 Dec · 875 MT off; 35,075 left.'},
 {'b': 'TT-3', 'n': 'Phoenix', 'c': 'Coal', 'q': 75658, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-10 14:00', 'est': 1, 'ag': 'Taurus', 'prev': 'HL Balikpapan (steam coal 107,250 MT) — 7,450 MT left at 07:00 on 10 Dec; the list prints her in brackets', 'next': 'nobody named', 'note': L + ': at TT-3 "B\'TODAY" behind HL Balikpapan — alongside about 14:00 on 10 Dec, est.'},
 {'b': 'TT-4', 'n': 'Magda P', 'c': 'DAP', 'q': 26986, 'u': 'MT', 'ie': 'IMP', 'loa': 189.99, 'f': '12-09 03:30', 'ag': 'Cross Trade', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': commenced 07:40 on 9 Dec · 8,169 MT off; 18,817 left → about 12 Dec 14:00 at this rate. She came from CJ-7, where she discharged her other parcel.'},
]
tn = {x['n'] for x in TB}; tw = [x for x in tw if x['n'] not in tn]; te = [x for x in te if x['n'] not in tn]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 10.12 · DPA berthing list 10.12.26 · TT-1 YM Theresa 32,884 MT left · TT-2 Nani K (chick peas) · TT-3 HL Balikpapan finishing → Phoenix (coal) today · TT-4 Magda P (DAP) 18,817 MT left") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 117c')
