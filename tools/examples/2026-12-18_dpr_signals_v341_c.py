#!/usr/bin/env python3
# apply137c — v341 part 3: the FIRM CALL for the meeting of 18 Dec (sent 11:19), the signal sheets of 18 Dec, real hours from DPR 18.12 on the sheets of 17 Dec, timber, oil jetties, Tuna, header.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 18.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
D = 'DPR 18.12'; SN = 'HM SIGNAL 18 Dec night sheet (disp 23:15 on 17 Dec)'; SM = 'HM SIGNAL 18 Dec morning sheet (disp 07:46)'; SD = 'HM SIGNAL 18 Dec day sheet (disp 11:05)'
P = 'PROGRAMME 18.12'; L = 'LIST 17.12 (revised)'

# ---------------- meeting log: the firm call replaces the advance call ----------------
k = "\n {d:'12-18',at:'12-17 14:35',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
m = re.search(r"basis:'((?:[^'\\]|\\.)*)'", ln); assert m
ln = ln.replace(m.group(0), "basis:'" + q("FIRM CALL — DPR 18.12 (0700) + the signal sheets of 18 Dec + programme 18.12 + list 17.12 (revised); sent to Mihir at 11:19 on 18 Dec, before the meeting. LIST 18.12 HAD NOT COME (the file sent was the morning list of 17.12 again). The engine was run on DPR 18.12 first (rule 28 h). The board's judgment on top of the engine") + "'")
ln = ln.replace("{d:'12-18',at:'12-17 14:35',", "{d:'12-18',at:'12-18 11:19',")
o = "note:'HM SIGNALS OF 17 DEC CAME AT 20:34"; assert ln.count(o) == 1
ln = ln.replace(o, "note:'" + q("FIRM CALL SENT 11:19 on 18 Dec — the same two names as the advance call: MARINA L → CJ-2, General 1, behind Royal O (DPR 18.12: 2,700 MT in 24 h, 1,907 left → done about midnight of 18 / 19 Dec; the engine seats her at 01:57 on 19 Dec; with CJ-3 empty since 09:45 the run is 7¼–21¾). TOPAZ TOBOL → CJ-13, STL 1, behind Al Jimi (DPR 18.12: 4,374 MT in 24 h, 2,606 left → done about 21:20 on 18 Dec; the engine seats her at 23:17). "
   "DECLARE: Royal O, Al Jimi, SN Opal (made fast 05:48 on 18 Dec, 24 hours → about 06:00 on 19 Dec). NOT declared: African Pheasant (10,509 CBM left → about 22:10 on 19 Dec) and Yangtze Impression (40,000 MT left → about 21:25 on 19 Dec at her quote) — both four hours past the window; Star Unity (about 21 Dec). "
   "TOLD TO MIHIR: (1) list 18.12 has not come, so Topaz Tobol's \"DOC NR\" could not be checked — if it still stands CJ-13 goes to Nesreena (STL 2); (2) Marina L is called with more ground than on 17 Dec — the board's own record has the harbour master's sheet of 10 Dec 20:35 shifting her to CJ-15A (the 23:30 sheet gave that berth to African Pheasant), so \"LP: KARACHI - PAKISTAN\" has not kept her off a berth, and every General berth given since went to a vessel senior to her (only CJ-8, not a bag berth, went past her). "
   "NOT IN THE CALL: CJ-15 behind SN Opal — no 24-hours or quote vessel is seen ready (Manali is due 00:00 on 19 Dec, after the first high water of the window, 21:43 on 18 Dec); the engine's third name, Nesreena → CJ-13 at 15:17 on 19 Dec behind Topaz Tobol, is a berth behind a vessel not yet berthed — left out. HP: no bidder seen. To be scored against programme 19.12. EARLIER — ") + "HM SIGNALS OF 17 DEC CAME AT 20:34")
B.s = B.s[:a] + ln + B.s[e:]
B.wrow('Marina L', q('FIRM CALL for the meeting of 18 Dec (sent 11:19): CJ-2 behind Royal O, General 1 · DPR 18.12: at mooring 2 — 800 MT in 24 h, 7,560 loaded, 18,440 left (1 gang)'))
B.wrow('Topaz Tobol', q('FIRM CALL for the meeting of 18 Dec (sent 11:19): CJ-13 behind Al Jimi, STL 1 — list 18.12 not seen; if "DOC NR" still stands, Nesreena'))
B.wrow('True Mariner', q('DPR 18.12: at mooring 3 — 1,360 MT in 24 h, 15,118 loaded, 14,882 left (2 gangs)'))

# ---------------- open question: Marina L ----------------
k = "\n {d:'14 Dec · Marina L — does \"LP: Karachi – Pakistan\" keep her off the berths?',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
o = "act:'"; assert ln.count(o) == 1
ln = ln.replace(o, o + q("18 Dec — THE BOARD'S OWN RECORD LARGELY ANSWERS THIS: the harbour master's sheet of 10 Dec 20:35 had her shifting to CJ-15A (the 23:30 sheet gave the berth to African Pheasant), so the port was ready to berth her; and since she became General 1 (list 16.12) no bag berth has been given at all. Called for CJ-2 on 18 Dec with that ground. Programme 19.12 will close this either way. "))
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- signal sheets ----------------
# the night sheet: one set of movements, issued 19:10 / 19:55 / 20:55 on 17 Dec and re-issued 23:15 (dated 18 Dec) with the pilots changed — the earlier sheet on the board is replaced by the last issue, with the hours DPR 18.12 gives
a = B.s.index("['HM SIGNAL 17 Dec night sheet (disp 19:10, 19:55, 20:55) — the early morning of 18 Dec"); e = B.s.index("]]]", a) + 3
MVN = ['HM SIGNAL 17 / 18 Dec night sheet (issued 19:10, 19:55, 20:55 on 17 Dec; re-issued 23:15 with the pilots changed) — the early morning of 18 Dec, hours as DPR 18.12 gives them', [
 ['02:30', 'IN', 'ES Peace (LPG/C)', 'OTB → OJ-7', 'Omesh', '12-18 06:12', 'flood · LPG, priority · DPR: made fast 06:12'],
 ['03:00', 'OUT', 'Diwakar', 'OJ-6 → OTB', 'Deepak', '12-18 03:30', 'DPR: completed 23:30 on 17 Dec, left 03:30 · the first issue had it as a shift at 02:30, "Agent A/C"'],
 ['o/c', 'IN', 'SN Opal', 'OTB → CJ-15 · 143–155', 'Deepak', '12-18 05:48', 'salt · 24H · DPR: made fast 05:48, commenced 06:50'],
 ['06:00', 'OUT', 'Yasa Uranus', 'CJ-8 · 59¼–68 → OTB', 'Deepak', '12-18 05:40', 'RT · DPR: completed 20:30 on 17 Dec, left 05:40'],
 ['03:45', 'SHIFT', 'Western Carnation', 'OJ-7 → OJ-3', 'Verma', '12-18 06:36', 'the first issue: 05:00, "ON INTEROCEAN A/C" · DPR: work stopped 02:00, left OJ-7 04:30, re-made fast at OJ-3 06:36'],
 ['o/c', 'OUT', 'Nymph Thetis', 'OJ-2 → OTB', 'Verma', '12-18 06:30', 'DPR: completed 00:30, left 06:30'],
 ['o/c', 'IN', 'El Matador', 'OTB → CJ-8 · 59¼–68', 'Verma', '12-18 08:30', 'rice in bags · GEN · DPR at 07:00: "berthing today" — est'],
 ['04:30', 'OUT', 'Elim Inspire', 'CJ-15 · 142½–155 → OTB', 'Pankaj', '12-18 04:45', 'DPR: completed 23:40 on 17 Dec, left 04:45'],
 ['o/c', 'IN', 'Sky Winner', 'OTB → OJ-2', 'Pankaj', '12-18 06:58', 'DPR: made fast 06:58'],
 ['07:20', 'SHIFT', 'Alor 2', 'CJ-12 · 100–109½ → OTB', 'Pankaj', '12-18 07:40', 'container · DPR: completed 00:18, left 07:40'],
 ['04:30', 'OUT', 'Oriental Tulip', 'OJ-3 → OTB', 'G. Raj', '12-18 04:55', 'RT · DPR: completed 02:30, left 04:55'],
 ['o/c', 'IN', 'TCI Anand', 'OTB → CJ-12 · 101–109½', 'G. Raj', '12-18 10:00', 'container · flood · behind Alor 2 — est']]]
B.s = B.s[:a] + js(MVN) + B.s[e:]
# the day sheet of 17 Dec: real hours from DPR 18.12
for o, n in [("['o/c','IN','Western Carnation','OTB → OJ-7','Nanda','12-17 15:30','flood · behind Asia Unity — est']", "['o/c','IN','Western Carnation','OTB → OJ-7','Nanda','12-17 16:48','flood · behind Asia Unity · DPR 18.12: made fast 16:48, commenced 19:06']"),
             ("['o/c','IN','Alor 2','OTB → CJ-12 · 100–109½','Nanda','12-17 19:30','container · flood · behind Grand Mariner, out 17:30 — est']", "['o/c','IN','Alor 2','OTB → CJ-12 · 100–109½','Nanda','12-17 18:25','container · flood · DPR 18.12: made fast 18:25']"),
             ("['17:30','OUT','Grand Mariner','CJ-12 · 100½–108 → OTB','Mittal','12-17 17:30','container']", "['17:30','OUT','Grand Mariner','CJ-12 · 100½–108 → OTB','Mittal','12-17 17:35','container · DPR 18.12: completed 16:18, left 17:35']"),
             ("['o/c','IN','Rawan','OTB → OJ-5','Mittal','12-17 21:30','flood · behind Volga, out 17:30 — est']", "['o/c','IN','Rawan','OTB → OJ-5','Mittal','12-17 21:00','flood · behind Volga · DPR 18.12: made fast 21:00, commenced 02:12']"),
             ("['17:30','OUT','Volga','OJ-5 → OTB','Sud','12-17 17:30','programme 18.12 had 23:45']", "['17:30','OUT','Volga','OJ-5 → OTB','Sud','12-17 17:40','programme 18.12 had 23:45 · DPR 18.12: completed 15:12, left 17:40']"),
             ("['o/c','IN','DP World Godavari','OTB → CJ-11 · 87½–98','Sud','12-17 19:30','container · flood — est']", "['o/c','IN','DP World Godavari','OTB → CJ-11 · 87½–98','Sud','12-17 20:10','container · flood · DPR 18.12: made fast 20:10']")]:
    if B.s.count(o) != 1: B.die('day sheet row: %d x %s' % (B.s.count(o), o[:60]))
    B.s = B.s.replace(o, n)
MVD = [SD + ' — the GFPL berth turns over', [
 ['16:00', 'OUT', 'TB Pisces', 'CJ-9 · 69–77¼ → OTB', 'Mittal', '12-18 16:00', 'GFPL · steam coal · the programme had 17:45'],
 ['o/c', 'IN', 'Predator', 'OTB → CJ-9 · 69–76½', 'Mittal', '12-18 18:00', 'GFPL · rice bags · "At the time of berthing, restricted engine" — est']]]
MVM = [SM + ' — CJ-3 falls empty, OJ-4 turns over', [
 ['09:45', 'OUT', 'Horizon Chaser', 'CJ-3 · 16½–20¾ → OTB', 'Madaan', '12-18 09:45', 'bitumen tanker · DPR: completed 06:54'],
 ['o/c', 'IN', 'Woojin Kelly', 'OTB → OJ-4', 'Madaan', '12-18 13:00', 'behind Bow Victory, out 11:00 — est'],
 ['11:00', 'OUT', 'Bow Victory', 'OJ-4 → OTB', 'Pathak', '12-18 11:00', 'DPR: completed 07:48 · the programme had 17:30, shifting to OTB on the agent\'s request']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVD) + ",\n " + js(MVM) + ",\n")

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Erna Oldendorff', [], D + ": 5,438 CBM in 24 h (38,843 pcs); 23,531 off, 10,893 left → about 20 Dec 07:05 at this rate")
tl('African Pheasant', [], D + ": 6,441 CBM in 24 h (22,227 pcs); 34,791 off, 10,509 left → about 19 Dec 22:10 at this rate · re-made fast at CJ-15A 07:36, re-commenced 09:40 on 17 Dec")
tl('Team Bravo', [("etb:'12-17',", "etb:'12-17',comm:'12-17 11:25',")], D + ": MADE FAST 10:12, COMMENCED 11:25 on 17 Dec · 5,002 CBM (5,754 pcs) off in her first 19½ hours; 15,720 left → about 20 Dec 20:40 at this rate")
tl('Spica Eternity', [], D + ": at the barges — 3,245 CBM in 24 h (27,150 pcs, 1 gang); 20,840 CBM off so far, 15,140 left · still no berth: both SAAGAR places are held till about 20 Dec")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 18.12, the signal sheets of 17 and 18 Dec, list 17.12 (revised) and programme 18.12',", ln); assert 'DPR 18.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties and Tuna ----------------
exec(open('/home/claude/work/seg133_liq.py').read())
def part(name):
    for x in ow + oe:
        if x['n'].upper().replace(' (LPG/C)', '') == name.upper(): return x
    B.die('not on the list: ' + name)
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def nowp(name, f, note, est=False):
    x = part(name); return now(x['n'], x['c'], x['q'], x.get('loa', ''), f, x['ag'], note + ' · ' + x['rem'], est=est, ie=x.get('ie', 'IMP'))
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
def nxt(name, how):
    x = part(name); return {'n': x['n'], 'rank': x.get('rank', ''), 'c': x['c'], 'q': x['q'], 'u': 'MT', 'ag': x['ag'], 'how': how + ' · ' + x['rem']}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chase Ocean', 'CDSBO', 21350, 'JM Baxi', '12-16 08:30', 'DPR 17.12 (sailing table): left OJ-1 08:30 on 16 Dec — 21,350 MT'),
  'now': now('Inspire', 'CDSBO', 15740, 183, '12-16 15:00', 'Interocean', D + ': 5,560 MT in 24 h — 11,300 off, 4,440 left → about 02:10 on 19 Dec at this rate · ' + L + ': norm 300 · ETC 19 Dec 01:28', '300', '12-19 01:28')},
 {'b': 'OJ-2', 'prev': prev('Nymph Thetis', 'Sulphuric acid', 16700, 'Atlantic Shg', '12-18 06:30', D + ': COMPLETED 00:30, left the berth 06:30 on 18 Dec — 16,700 MT loaded', ie='EXP'),
  'now': nowp('Sky Winner', '12-18 06:58', D + ': MADE FAST 06:58 on 18 Dec · nothing worked at 07:00 · ' + SN + ': IN on completion, pilot Pankaj')},
 {'b': 'OJ-3', 'prev': prev('Oriental Tulip', 'Castor oil', 12070, 'Allied Shg', '12-18 04:55', D + ': COMPLETED 02:30, left the berth 04:55 on 18 Dec — 12,070 MT loaded', ie='EXP'),
  'now': now('Western Carnation', 'CPO', 17500.75, 149.8, '12-18 06:36', 'JM Baxi', D + ': SHIFTED FROM OJ-7 — made fast there 16:48 and commenced 19:06 on 17 Dec, work stopped 02:00, left 04:30, RE-MADE FAST AT OJ-3 06:36 on 18 Dec · 5,611 MT off, 11,889 left · ' + SN + ': SHIFT 03:45, pilot Verma (the first issue: "ON INTEROCEAN A/C")')},
 {'b': 'OJ-4', 'prev': prev('Bow Victory', 'Chemicals', 9570.62, 'GAC Shg', '12-18 11:00', SM + ': OUT 11:00 ON 18 DEC · pilot Pathak (' + P + ': 17:30, shifting to OTB on the agent\'s request) · ' + D + ': made fast 11:48, commenced 13:48 on 17 Dec, COMPLETED 07:48 on 18 Dec — 9,571 MT'),
  'now': None, 'next': nxt('Woojin Kelly', SM + ': IN on completion · pilot Madaan, after Horizon Chaser out at 09:45 — alongside about 13:00 on 18 Dec, est · ' + P)},
 {'b': 'OJ-5', 'prev': prev('Volga', 'Chemicals', 7482.81, 'Victory Shg', '12-17 17:40', D + ': COMPLETED 15:12, left the berth 17:40 on 17 Dec — 7,482 MT'),
  'now': nowp('Rawan', '12-17 21:00', D + ': MADE FAST 21:00 on 17 Dec, commenced 02:12 on 18 Dec · 1,339 MT loaded by 07:00; 22,651 left')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31877, 'Victory Shg', '12-18 03:30', D + ': COMPLETED 23:30 on 17 Dec, left the berth 03:30 on 18 Dec — 31,877 MT · ' + SN + ': OUT 03:00, pilot Deepak'),
  'now': None},
 {'b': 'OJ-7', 'prev': prev('Western Carnation', 'CPO', 17500.75, 'JM Baxi', '12-18 04:30', D + ': left OJ-7 04:30 on 18 Dec for OJ-3 (shifted so that the LPG carrier gets OJ-7) — 5,611 MT off here'),
  'now': nowp('ES Peace', '12-18 06:12', D + ': MADE FAST 06:12 on 18 Dec · nothing worked at 07:00 · ' + SN + ': IN 02:30, flood, pilot Omesh · ' + P + ' "PRIO"')},
]
names = {b['now']['n'] for b in BER if b['now']}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("DPR 18.12 and the signal sheets of 18 Dec: OJ-2 Nymph Thetis left 06:30 → SKY WINNER made fast 06:58 · OJ-3 Oriental Tulip left 04:55 → WESTERN CARNATION shifted in from OJ-7, 06:36 · OJ-7 → ES PEACE (LPG, priority) made fast 06:12 · OJ-5 RAWAN since 21:00 on 17 Dec · OJ-6 Diwakar left 03:30, vacant · OJ-4 Bow Victory OUT 11:00 → WOOJIN KELLY on completion · waiting and expected lines are still those of list 17.12 (revised) — list 18.12 has not come")
  + "',src:'DPR 18.12 (0700) · HM signal sheets of 18 Dec (night disp 2315 on 17 Dec, morning disp 0746, day disp 1105) · programme 18.12 · DPA berthing list 17.12.26, revised',asOf:'12-18 11:14',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
a = B.s.index("const TUNA={src:'"); e = B.s.index("',", a)
B.s = B.s[:a] + "const TUNA={src:'" + q("DPR 18.12 (0700): ALL FOUR BERTHS VACANT · DPA berthing list 17.12.26, revised · programme 18.12 (no Tuna movement) — Castillo de Malpica (coal 50,000 MT) is due 19:00 on 18 Dec, \"TT03\"") + B.s[e:]

# ---------------- header ----------------
B.rep('<i>Signals to</i><b>17 Dec night (disp 1910, 1955, 2055)</b>', '<i>Signals to</i><b>18 Dec day (disp 1105)</b>')
B.rep("programme 18.12 · DPR 17.12 (position 07:00) · HM signal sheets to the night sheet of 17 Dec (disp 19:10, 19:55, 20:55) · timber desk sheet", "programme 18.12 · DPR 18.12 (position 07:00) · HM signal sheets to the day sheet of 18 Dec (disp 11:05) · timber desk sheet")
B.rep("const BOARD_SRC='HM signal 17 Dec night sheet (disp 1910, 1955, 2055) and day sheet (disp 1021, 1549)", "const BOARD_SRC='DPR 18.12 (0700) · HM signal 18 Dec night sheet (disp 2315 on 17 Dec), morning sheet (disp 0746) and day sheet (disp 1105) · HM signal 17 Dec night sheet (disp 1910, 1955, 2055) and day sheet (disp 1021, 1549)")
B.rep("const UPDATED='17 Dec 2026 · 23:18 IST';", "const UPDATED='18 Dec 2026 · 11:22 IST';")
B.save(); print('saved 137c')
