#!/usr/bin/env python3
# apply132c — v336 part 3: list 17.12 into the meeting log, timber and the oil-jetty / Tuna lines (the berths there are as v335; the waiting and expected lines are from list 17.12).
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 17.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
D = 'DPR 17.12'; S = 'HM SIGNAL 17 Dec amendment (disp 03:25)'; P = 'PROGRAMME 17.12'; L = 'LIST 17.12'
k = "\n {d:'12-17',at:'12-17 10:18',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
o = "EARLIER — ADVANCE CALL SENT 23:42 on 16 Dec:"; assert ln.count(o) == 1
ln = ln.replace(o, q("LIST 17.12 CAME AT 10:33 — the engine was run on it first, then the CALL WAS KEPT and told to Mihir at 10:35: SN Opal is still on the waiting sheet, 24H 1, not marked B'TODAY (no berth after the morning's shifts); Marina L is GEN 1; no ready quote vessel for CJ-8 (Adam A N/A, Manali on the expected sheet); Royal O's ETC still printed 18 Dec 00:45; Yangtze Impression is printed \"GOV (25K)\" at CJ-7, Horizon Chaser under OTHERS at CJ-3. The engine on list 17.12 names SN Opal CJ-14 (Erna Oldendorff shifted to the empty CJ-8 for the port's convenience) and Topaz Tobol CJ-15, and puts Marina L outside the window — told to Mihir as the other way it can go. ") + o)
B.s = B.s[:a] + ln + B.s[e:]
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Spica Eternity', [], L + ": SGR 1 · GEN 5 — first of the SAAGAR line now")
tl('Sarocha Naree', [], L + ": SGR 2 · 6.5K/8K 2 · GEN 6")
tl('Singan', [("eta:'12-16 19:00',", "eta:'12-16 18:30',")], L + ": ON THE WAITING SHEET — reported and ready 16 Dec 18:30 · SGR 3")
tl('Team Bravo', [], L + ": SAAGAR · CJ-16 · 175–188 · \"B'TODAY\"")
tl('African Pheasant', [], L + ": SR. NO. 07 · CJ-15A · 161½–173 · \"shifting from CJ-5 to CJ-15A\" · ETC still 22 Dec 14:47")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 17.12, the HM amendment sheet of 17 Dec, list 17.12 and programme 17.12',", ln); assert 'list 17.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties and Tuna ----------------
exec(open('/home/claude/work/seg132_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chase Ocean', 'CDSBO', 21350, 'JM Baxi', '12-16 08:30', D + ' (sailing table): left OJ-1 08:30 on 16 Dec — 21,350 MT'),
  'now': now('Inspire', 'CDSBO', 15740, 183, '12-16 15:00', 'Interocean', D + ': MADE FAST 15:00, commenced 18:00 on 16 Dec · 5,740 MT off by 07:00 on 17 Dec; 10,000 left · ' + L + ': norm 300', '300')},
 {'b': 'OJ-2', 'prev': prev('Chemroute Pegasus', 'Chemicals', 21595, 'JM Baxi', '12-15 16:20', 'DPR 16.12: COMPLETED 12:50, left the berth 16:20 on 15 Dec — 21,595 MT', ie='EXP'),
  'now': now('Nymph Thetis', 'Sulphuric acid', 16700, 139.7, '12-15 18:48', 'Atlantic Shg', D + ': 8,508 MT in 24 h — 11,617 loaded, 5,083 left → done about 21:20 on 17 Dec at this rate · ' + L + ': norm 250 · ETC 18 Dec 17:36', '250', '12-18 17:36', ie='EXP')},
 {'b': 'OJ-3', 'prev': prev('Bochem Marengo', 'Methanol', 12034, 'GAC Shg', '12-15 22:30', 'DPR 16.12: COMPLETED 20:42, left the berth 22:30 on 15 Dec — 12,034 MT'),
  'now': now('Oriental Tulip', 'Castor oil', 12070, 137, '12-16 01:00', 'Allied Shg', D + ': 6,850 MT in 24 h — 7,700 loaded, 4,370 left → done about 22:20 on 17 Dec at this rate · ' + L + ': norm 250 · ETC 18 Dec 05:16', '250', '12-18 05:16', ie='EXP')},
 {'b': 'OJ-4', 'prev': prev('Ishaan', 'HSD + MS', 35000, 'Victory Shg', '12-17 09:00', S + ': OUT 09:00 on 17 Dec · Capt G. Raj · ' + D + ': COMPLETED 03:18 on 17 Dec — 35,000 MT'), 'now': None,
  'next': {'n': 'Bow Victory', 'rank': '1C', 'c': 'Chemicals', 'q': 9571, 'u': 'MT', 'ag': 'GAC Shg', 'how': S + ': IN on completion · Capt Pankaj, behind Ishaan — about 10:30 on 17 Dec, est · ' + D + ': "berthing today" · ' + P}},
 {'b': 'OJ-5', 'prev': prev('Stolt Breland', 'Phosphoric acid + chemicals', 34695, 'JM Baxi', '12-16 12:20', D + ': COMPLETED 08:20, left the berth 12:20 on 16 Dec — phosphoric acid 28,698 + chemicals 5,997 MT'),
  'now': now('Volga', 'Chemicals', 7482.81, 105.83, '12-16 15:40', 'Victory Shg', D + ': MADE FAST 15:40, commenced 18:18 on 16 Dec · 4,010 MT off by 07:00 on 17 Dec; 3,472 left')},
 {'b': 'OJ-6', 'prev': prev('Avantika', 'VLSFO', 19597, 'Malara', '12-16 15:30', D + ': COMPLETED 11:15, left the berth 15:30 on 16 Dec — 19,597 MT loaded', ie='EXP'),
  'now': now('Diwakar', 'HSD + MS', 31877, 179.93, '12-16 18:30', 'Victory Shg', D + ': MADE FAST 18:30, commenced 21:30 on 16 Dec · 11,570 MT off by 07:00 on 17 Dec; 20,307 left')},
 {'b': 'OJ-7', 'prev': prev('Stolt Endurance', 'CPO', 29997.93, 'JM Baxi', '12-16 05:40', 'DPR 16.12: COMPLETED 00:18, left the berth 05:40 on 16 Dec — 29,997 MT'),
  'now': now('Asia Unity', 'CDSBO', 6930, 177, '12-16 07:20', 'Interocean', D + ': MADE FAST 07:20, commenced 09:30 on 16 Dec · 6,860 MT off by 07:00 on 17 Dec; 70 left'),
  'out': '12-17 07:30', 'outBy': P + ': OUT 17 DEC 07:30 · draft 7.9 m → WESTERN CARNATION — she is not on the HM amendment sheet of 03:25',
  'next': {'n': 'Western Carnation', 'rank': '', 'c': 'CPO', 'q': 17500.75, 'u': 'MT', 'ag': 'JM Baxi', 'how': P + ' · starboard · IMP · waiting since 24 Nov'}},
]
names = {b['now']['n'] for b in BER if b['now']}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 17.12: OJ-4 Ishaan OUT 17 Dec 09:00 → BOW VICTORY (HM amendment: Ishaan out 09:00, Bow Victory in on completion) · OJ-7 Asia Unity OUT 17 Dec 07:30 → WESTERN CARNATION (starboard) · DPR 17.12: OJ-1 Inspire made fast 15:00 on 16 Dec · OJ-5 Volga 15:40 · OJ-6 Diwakar 18:30 · rebuilt from DPR 17.12, the HM amendment sheet of 17 Dec and list 17.12")
  + "',src:'DPR 17.12 (0700) · HM signal 17 Dec amendment (disp 0325) · programme 17.12 · DPA berthing list 17.12.26',asOf:'12-17 10:33',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 17.12 · DPA berthing list 17.12.26 · ALL FOUR BERTHS VACANT at 07:00 on 17 Dec — Nani K left TT-2 at 12:30 on 16 Dec (chick peas 35,950 MT)") + "',\n berths:[\n  "
  + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.rep("const UPDATED='17 Dec 2026 · 10:20 IST';", "const UPDATED='17 Dec 2026 · 10:36 IST';")
B.save(); print('saved 132c')
