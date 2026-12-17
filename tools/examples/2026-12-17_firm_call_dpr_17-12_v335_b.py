#!/usr/bin/env python3
# apply131b — v335 part 2: the FIRM CALL for the meeting of 17 Dec (sent 10:18), movements of the 17 Dec amendment sheet, DPR 17.12, timber, oil jetties, Tuna.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 17.12'); q = B.q
BASE = DT.datetime(2026, 12, 17, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, t.strftime('%b'), t.hour, t.minute)
D = 'DPR 17.12'; S = 'HM SIGNAL 17 Dec amendment (disp 03:25)'; P = 'PROGRAMME 17.12'; L = 'LIST 16.12 (revised)'

# ---------------- meeting log: the firm call replaces the advance call ----------------
k = "\n {d:'12-17',at:'12-16 23:42',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
m = re.search(r"basis:'((?:[^'\\]|\\.)*)'", ln); assert m
ln = ln.replace(m.group(0), "basis:'" + q("FIRM CALL — DPR 17.12 + HM amendment signal of 17 Dec (disp 03:25) + programme 17.12 + list 16.12 (revised); sent to Mihir at 10:18 on 17 Dec, before the meeting. No list for 17.12 on hand, so vessels made ready on 17 Dec are not seen. It replaces the advance call of 16 Dec 23:42 (Marina L CJ-2), keeps that name and adds SN Opal. The board's judgment on top of the engine") + "'")
for o, n in [("{d:'12-17',at:'12-16 23:42',", "{d:'12-17',at:'12-17 10:18',"), ("call:[['Marina L','2']],", "call:[['SN Opal','15'],['Marina L','2']],"),
             ("note:'ADVANCE CALL SENT 23:42 on 16 Dec:", "note:'" + q("FIRM CALL SENT 10:18 on 17 Dec: SN OPAL → CJ-15 behind Elim Inspire (salt 21,000 MT, 24H 1; programme 17.12 had given her CJ-15A, but the port shifted African Pheasant onto those panels at 05:30–06:50 for its own convenience; Elim Inspire 26,450 MT left at 07:00 at 24,850 a day → done about 08:30 on 18 Dec; 172 m in a run of 316 m — fits) · MARINA L → CJ-2 behind Royal O, General 1 — WEAKER than last night: Royal O did only 3,017 MT in the day, 4,607 left → done between 17:00 and 19:40 on 18 Dec, at the edge of the window. "
               "DECLARE: Elim Inspire (18 Dec morning), TB Pisces (GFPL, about 12:30 on 18 Dec), Horizon Chaser (bitumen, by noon on 18 Dec), Royal O (evening of 18 Dec, at the edge). "
               "CJ-8 FALLS EMPTY at 17:30 on 17 Dec with nobody printed behind Yasa Uranus (Yangtze Impression took CJ-7 in the morning): told to Mihir as open — Manali (sulphur, 10K/8K, 24H Y, ETA 00:00 on 18 Dec) is the nearest name, Adam A (coal, 25K/10K) if made ready; NOT in the call. HP: no new bidder. Decline: none seen. "
               "The engine alone (before DPR 17.12 was loaded) named SN Opal CJ-14 — by shifting Erna Oldendorff to CJ-8 for the port's convenience — Topaz Tobol CJ-15 and Marina L CJ-2. ") + "EARLIER — ADVANCE CALL SENT 23:42 on 16 Dec:")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]
B.wrow('Marina L', q('1,195 MT in 24 h at mooring MRG-02; 6,760 loaded, 19,240 left. FIRM CALL of 17 Dec keeps her for CJ-2 behind Royal O — weaker, Royal O is slow (4,607 MT left at 07:00 on 17 Dec at 3,017 a day)'))

# ---------------- movements ----------------
MV = [S + ' — the morning of 17 Dec: three shifts to seat Yangtze Impression and Horizon Chaser', [
 ['04:00', 'OUT', 'DP World Thamirabarani', 'CJ-11 · 87–95 → OTB', 'Sachin', '12-17 04:28', 'container · DPR: left 04:28'],
 ['05:30', 'WARP', 'Star Unity', 'CJ-6 · 39¼–47½ → 40½–48¾', 'Verma', '12-17 05:30', 'room for Lanna Naree'],
 ['06:15', 'SHIFT', 'Tug Chandra Neptune + barge Alaacrity 99', 'CJ-15A · 165¾–171 → OTB', 'Verma', '12-17 07:00', 'DPR: completed 01:20, left 07:00'],
 ['o/c', 'IN', 'Team Bravo', 'OTB → CJ-16 · 175–188', 'Verma', '12-17 09:30', 'pine logs · behind Paiwan Wisdom — est'],
 ['09:00', 'SHIFT', 'Yara J (next call)', 'CJ-3 · 16½–25¼ → CJ-4 · 21¾–30½', 'Verma', '12-17 09:00', '"A/C PREETIKA" — on the account of Horizon Chaser\'s agent'],
 ['05:30', 'SHIFT', 'African Pheasant', 'CJ-5 · 29½–38¼ → CJ-15A · 161½–173', 'Pankaj', '12-17 06:50', '"PORT C." · DPR: left 05:35, re-made fast 06:50'],
 ['06:45', 'SHIFT', 'Lanna Naree (reload)', 'CJ-7 · 51–57¼ → CJ-5 · 31½–39½', 'Pankaj', '12-17 07:00', '"A/C AMBICA" — on the account of Yangtze Impression\'s agent · DPR at 07:00: re-made fast'],
 ['08:00', 'OUT', 'Paiwan Wisdom', 'CJ-16 · 175¼–188 → OTB', 'Pankaj', '12-17 08:00', 'RT · timber · DPR: completed 05:00'],
 ['o/c', 'IN', 'Bow Victory', 'OTB → OJ-4', 'Pankaj', '12-17 10:30', 'behind Ishaan — est'],
 ['06:00', 'IN', 'Yangtze Impression', 'OTB → CJ-7 · 51½–58¼', 'G. Raj', '12-17 08:30', 'petcoke · HP (25K) · the programme had CJ-8 — est'],
 ['09:00', 'OUT', 'Ishaan', 'OJ-4 → OTB', 'G. Raj', '12-17 09:00', 'DPR: completed 03:18'],
 ['o/c', 'IN', 'Horizon Chaser', 'OTB → CJ-3 · 16½–20¾', 'G. Raj', '12-17 10:45', 'bitumen tanker · on no programme — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MV) + ",\n")

exec(open('/home/claude/work/seg131_dpr.py').read())

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
ta = B.s.index("const TIMBER={src:")
k = "\n {n:'Paiwan Wisdom',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; b = B.s.index("\n", a); B.s = B.s[:a] + B.s[b + 1:]          # she has sailed — off the working rows
d = B.s.index("\n done:[\n", ta) + len("\n done:[\n")
B.s = B.s[:d] + " {n:'Paiwan Wisdom',cbm:19320,pcs:21463,from:'USA',lp:'Pascagoula',c:'Pine logs',ag:'Synergy',berth:'16',pri:'SAAGAR',nor:'11-28 01:54',mf:'12-14 00:01',comm:'12-14 02:15',done:'12-17 05:00',out:'12-17 08:00',note:'" + q(D + ": COMPLETED 05:00 on 17 Dec — DPA out-turn 21,463 pcs / 19,320 CBM · " + S + ": RT OUT 08:00 · 3 days 5 hours from made fast to completion · two days inside her list ETC (18 Dec 21:56) · Team Bravo follows at CJ-16") + "'},\n" + B.s[d:]
tl('African Pheasant', [], D + ": 6,245 CBM in 24 h (5,421 the day before); 28,350 off, 16,950 left → about " + eta(16950, 6245) + " at this rate · SHIFTED for the port's convenience from CJ-5 to CJ-15A (161½–173): left 05:35, re-made fast 06:50 on 17 Dec")
tl('Erna Oldendorff', [], D + ": 5,036 CBM in 24 h (5,745 the day before); 18,093 off, 16,331 left → about " + eta(16331, 5036) + " at this rate")
tl('Team Bravo', [], S + ": IN on completion · OTB → CJ-16 · 175–188, behind Paiwan Wisdom (RT OUT 08:00) — about 09:30 on 17 Dec, est · " + D + ": \"berthing today\"")
tl('Spica Eternity', [], D + ": 864 CBM by barge at midstream in the day — work stopped 14:40 on 16 Dec · 20,840 CBM by barge so far, 15,140 left on board (bunder: 17,595 CBM landed)")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 17.12, the HM amendment sheet of 17 Dec, list 16.12 (revised) and programme 17.12',", ln); assert 'DPR 17.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties and Tuna ----------------
exec(open('/home/claude/work/seg130_liq.py').read())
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
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 17.12: OJ-4 Ishaan OUT 17 Dec 09:00 → BOW VICTORY (HM amendment: Ishaan out 09:00, Bow Victory in on completion) · OJ-7 Asia Unity OUT 17 Dec 07:30 → WESTERN CARNATION (starboard) · DPR 17.12: OJ-1 Inspire made fast 15:00 on 16 Dec · OJ-5 Volga 15:40 · OJ-6 Diwakar 18:30 · rebuilt from DPR 17.12, the HM amendment sheet of 17 Dec and list 16.12 (revised)")
  + "',src:'DPR 17.12 (0700) · HM signal 17 Dec amendment (disp 0325) · programme 17.12 · DPA berthing list 16.12.26, revised',asOf:'12-17 10:12',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 17.12 · DPA berthing list 16.12.26, revised · ALL FOUR BERTHS VACANT at 07:00 on 17 Dec — Nani K left TT-2 at 12:30 on 16 Dec (chick peas 35,950 MT)") + "',\n berths:[\n  "
  + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.rep("const UPDATED='16 Dec 2026 · 23:42 IST';", "const UPDATED='17 Dec 2026 · 10:20 IST';")
B.save(); print('saved 131b')
