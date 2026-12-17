#!/usr/bin/env python3
# apply135a — v339 (Mihir 17 Dec 20:34, no text): HM DAY SIGNAL 17 Dec (disp 10:21, 15:49) + HM NIGHT SIGNAL 17 Dec (disp 19:10, 19:55).
# Sent with them and found IDENTICAL to what is on the board: list 17.12 (the revised one, saved 13:46) and programme 18.12 (re-saved copies, same cells), and the one-page CJ-9/10 norms paper twice (same file as 16:22).
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='HM SIGNAL 17 Dec'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
SD = 'HM SIGNAL 17 Dec day sheet (disp 10:21, 15:49)'; SN = 'HM SIGNAL 17 Dec night sheet (disp 19:10, 19:55)'
P = 'PROGRAMME 18.12'; P7 = 'PROGRAMME 17.12'; L = 'LIST 17.12 (revised)'; D = 'DPR 17.12'; S0 = 'HM SIGNAL 17 Dec amendment (disp 03:25)'
def line(prefix, nth):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1): idx = B.s.index(k, idx + 1)
    a = idx + 1; return a, B.s.index("\n", a)
def vrow(prefix, nth, subs, note, must=None):
    a, b = line(prefix, nth); ln = B.s[a:b]
    if must and must not in ln: B.die('VROW %s[%d]: not the row expected (%s)' % (prefix, nth, must))
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vrow("{b:'15',n:'Elim Inspire',", 0, [("t:'12-17 23:30',lt:'12-18 09:44',", "t:'12-18 04:30',lt:'12-18 09:44',")],
     SN + ": OUT 04:30 ON 18 DEC · 142½–155½ → OTB · pilot Verma — five hours after the programme hour (23:30 on 17 Dec).", must="f:'12-16 05:00'")
vrow("{b:'15',n:'SN Opal',", 0, [("f:'12-18 01:30',t:'12-19 01:30',est:1,", "f:'12-18 05:30',t:'12-19 05:30',est:1,")],
     SN + ": IN · OTB → 143–155 · pilot Deepak, 03:00 — the pilot's hour; Elim Inspire leaves these panels at 04:30, so she is alongside about 05:30 on 18 Dec, est. Her 24 hours then run to about 05:30 on 19 Dec.", must="cat:'24H'")
vrow("{b:'8',n:'Yasa Uranus',", 0, [("t:'12-18 03:00',lt:'12-18 08:32',", "t:'12-18 05:30',lt:'12-18 08:32',")],
     SN + ": RT OUT 05:30 ON 18 DEC · 59¼–68 → OTB · pilot G. Raj — the programme had 03:00, and programme 17.12 had 17:30 on 17 Dec.", must="f:'12-15 21:54'")
vrow("{b:'8',n:'El Matador',", 0, [("f:'12-18 05:00',t:'12-31 03:00',est:1,", "f:'12-18 08:30',t:'12-31 06:30',est:1,")],
     SN + ": IN on completion · OTB → 59¼–68 · pilot Verma (his second job, after Elim Inspire out at 04:30) — behind Yasa Uranus, out 05:30 → alongside about 08:30 on 18 Dec, est.", must="cat:'GEN'")

# ---------------- the two sheets ----------------
MV1 = [SN + ' — the early morning of 18 Dec: SN Opal and El Matador in, four tanker moves', [
 ['02:30', 'SHIFT', 'Diwakar', 'OJ-6 → OTB', 'Omesh', '12-18 02:30', '"Agent A/C" — the programme had 02:00, on the agent\'s request'],
 ['o/c', 'IN', 'ES Peace (LPG/C)', 'OTB → OJ-7', 'Omesh', '12-18 07:00', 'flood · LPG, priority · after Western Carnation leaves OJ-7 at 05:00 — est'],
 ['03:00', 'IN', 'SN Opal', 'OTB → CJ-15 · 143–155', 'Deepak', '12-18 05:30', 'salt · 24H · behind Elim Inspire, out 04:30 — est'],
 ['05:30', 'OUT', 'Yasa Uranus', 'CJ-8 · 59¼–68 → OTB', 'G. Raj', '12-18 05:30', 'RT · the programme had 03:00'],
 ['04:30', 'OUT', 'Elim Inspire', 'CJ-15 · 142½–155½ → OTB', 'Verma', '12-18 04:30', 'the programme had 23:30 on 17 Dec'],
 ['o/c', 'IN', 'El Matador', 'OTB → CJ-8 · 59¼–68', 'Verma', '12-18 08:30', 'rice in bags · GEN · behind Yasa Uranus — est'],
 ['05:00', 'SHIFT', 'Western Carnation', 'OJ-7 → OJ-3', 'Pankaj', '12-18 05:00', '"ON INTEROCEAN A/C" — on the account of the agent of ES Peace'],
 ['o/c', 'OUT', 'Nymph Thetis', 'OJ-2 → OTB', 'Pankaj', '12-18 06:30', 'the programme had 06:00 — est'],
 ['05:30', 'OUT', 'Oriental Tulip', 'OJ-3 → OTB', 'Deepak', '12-18 05:30', 'RT'],
 ['o/c', 'IN', 'Sky Winner', 'OTB → OJ-2', 'G. Raj', '12-18 09:30', 'behind Nymph Thetis — est'],
 ['07:20', 'SHIFT', 'Alor 2', 'CJ-12 · 100–109½ → OTB', 'Verma', '12-18 07:20', 'container · "Agent A/C"']]]
MV0 = [SD + ' — the afternoon of 17 Dec: OJ-7 and OJ-5 turn over, two container vessels in', [
 ['13:30', 'OUT', 'Asia Unity', 'OJ-7 → OTB', 'Nanda', '12-17 13:30', 'RT · programme 17.12 had 07:30'],
 ['o/c', 'IN', 'Western Carnation', 'OTB → OJ-7', 'Nanda', '12-17 15:30', 'flood · behind Asia Unity — est'],
 ['o/c', 'IN', 'Alor 2', 'OTB → CJ-12 · 100–109½', 'Nanda', '12-17 19:30', 'container · flood · behind Grand Mariner, out 17:30 — est'],
 ['17:30', 'OUT', 'Grand Mariner', 'CJ-12 · 100½–108 → OTB', 'Mittal', '12-17 17:30', 'container'],
 ['o/c', 'IN', 'Rawan', 'OTB → OJ-5', 'Mittal', '12-17 21:30', 'flood · behind Volga, out 17:30 — est'],
 ['17:30', 'OUT', 'Volga', 'OJ-5 → OTB', 'Sud', '12-17 17:30', 'programme 18.12 had 23:45'],
 ['o/c', 'IN', 'DP World Godavari', 'OTB → CJ-11 · 87½–98', 'Sud', '12-17 19:30', 'container · flood — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MV1) + ",\n " + js(MV0) + ",\n")

# ---------------- meeting log: the advance call stands ----------------
k = "\n {d:'12-18',at:'12-17 14:35',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
o = "note:'ADVANCE CALL SENT 14:35 on 17 Dec:"; assert ln.count(o) == 1
ln = ln.replace(o, "note:'" + q("HM SIGNALS OF 17 DEC CAME AT 20:34 (day sheet, night sheet): Elim Inspire OUT 04:30 on 18 Dec (programme: 23:30 on 17 Dec), SN Opal alongside about 05:30 — her 24 hours now end about 05:30 on 19 Dec, still inside the window; Yasa Uranus OUT 05:30, El Matador in about 08:30. Nothing on CJ-2 or CJ-13. THE ADVANCE CALL STANDS (Marina L CJ-2, Topaz Tobol CJ-13). ") + "ADVANCE CALL SENT 14:35 on 17 Dec:")
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties and Tuna ----------------
exec(open('/home/claude/work/seg133_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
def nxt(name, how):
    for x in ow + oe:
        if x['n'].upper().replace(' (LPG/C)', '') == name.upper(): return {'n': x['n'], 'rank': x.get('rank', ''), 'c': x['c'], 'q': x['q'], 'u': 'MT', 'ag': x['ag'], 'how': how + ' · ' + x['rem']}
    B.die('next vessel not on the list: ' + name)
BER = [
 {'b': 'OJ-1', 'prev': prev('Chase Ocean', 'CDSBO', 21350, 'JM Baxi', '12-16 08:30', D + ' (sailing table): left OJ-1 08:30 on 16 Dec — 21,350 MT'),
  'now': now('Inspire', 'CDSBO', 15740, 183, '12-16 15:00', 'Interocean', L + ': norm 300 · ETC 19 Dec 01:28 · ' + D + ': MADE FAST 15:00, commenced 18:00 on 16 Dec · 5,740 MT off by 07:00 on 17 Dec; 10,000 left', '300', '12-19 01:28')},
 {'b': 'OJ-2', 'prev': prev('Chemroute Pegasus', 'Chemicals', 21595, 'JM Baxi', '12-15 16:20', 'DPR 16.12: COMPLETED 12:50, left the berth 16:20 on 15 Dec — 21,595 MT', ie='EXP'),
  'now': now('Nymph Thetis', 'Sulphuric acid', 16700, 139.7, '12-15 18:48', 'Atlantic Shg', D + ': 8,508 MT in 24 h — 11,617 loaded, 5,083 left · ' + L + ': norm 250 · ETC 18 Dec 17:36', '250', '12-18 17:36', ie='EXP'),
  'out': '12-18 06:30', 'outBy': SN + ': OUT on completion · pilot Pankaj, after his 05:00 shift — about 06:30 on 18 Dec, est (' + P + ': 06:00) → SKY WINNER', 'next': nxt('Sky Winner', SN + ': IN on completion · pilot G. Raj')},
 {'b': 'OJ-3', 'prev': prev('Bochem Marengo', 'Methanol', 12034, 'GAC Shg', '12-15 22:30', 'DPR 16.12: COMPLETED 20:42, left the berth 22:30 on 15 Dec — 12,034 MT'),
  'now': now('Oriental Tulip', 'Castor oil', 12070, 137, '12-16 01:00', 'Allied Shg', D + ': 6,850 MT in 24 h — 7,700 loaded, 4,370 left · ' + L + ': norm 250 · ETC 18 Dec 05:16', '250', '12-18 05:16', ie='EXP'),
  'out': '12-18 05:30', 'outBy': SN + ': RT OUT 05:30 ON 18 DEC · pilot Deepak → WESTERN CARNATION, shifting from OJ-7',
  'next': {'n': 'Western Carnation', 'rank': '', 'c': 'CPO', 'q': 17500.75, 'u': 'MT', 'ag': 'JM Baxi', 'how': SN + ': SHIFT 05:00 on 18 Dec · OJ-7 → OJ-3 · pilot Pankaj · "ON INTEROCEAN A/C" — moved on the account of Interocean, the agent of the LPG carrier that takes OJ-7'}},
 {'b': 'OJ-4', 'prev': prev('Ishaan', 'HSD + MS', 35000, 'Victory Shg', '12-17 09:00', S0 + ': OUT 09:00 on 17 Dec · Capt G. Raj · ' + D + ': COMPLETED 03:18 on 17 Dec — 35,000 MT'),
  'now': now('Bow Victory', 'Chemicals', 9570.62, 149.03, '12-17 10:30', 'GAC Shg', L + ': "B\'TODAY" at OJ-4 · ' + S0 + ': IN on completion · Capt Pankaj, behind Ishaan — alongside about 10:30 on 17 Dec, est', est=True),
  'out': '12-18 17:30', 'outBy': P + ': OUT 18 DEC 17:30 · draft 5.6 m · "SHIFTING TO OTB. AGENT\'S REQ" → WOOJIN KELLY', 'next': nxt('Woojin Kelly', P)},
 {'b': 'OJ-5', 'prev': prev('Volga', 'Chemicals', 7482.81, 'Victory Shg', '12-17 17:30', SD + ': OUT 17:30 ON 17 DEC · pilot Sud — the programme, issued the same afternoon, had 23:45 · ' + D + ': 3,472 MT left at 07:00 on 17 Dec'),
  'now': None, 'next': nxt('Rawan', SD + ': IN on completion · flood · pilot Mittal, after Grand Mariner out at 17:30 — alongside about 21:30 on 17 Dec, est · ' + P)},
 {'b': 'OJ-6', 'prev': prev('Avantika', 'VLSFO', 19597, 'Malara', '12-16 15:30', D + ': COMPLETED 11:15, left the berth 15:30 on 16 Dec — 19,597 MT loaded', ie='EXP'),
  'now': now('Diwakar', 'HSD + MS', 31877, 179.93, '12-16 18:30', 'Victory Shg', D + ': MADE FAST 18:30, commenced 21:30 on 16 Dec · 11,570 MT off by 07:00 on 17 Dec; 20,307 left'),
  'out': '12-18 02:30', 'outBy': SN + ': SHIFT 02:30 ON 18 DEC · OJ-6 → OTB · pilot Omesh · "Agent A/C" (' + P + ': 02:00, on the agent\'s request) — nobody printed behind her'},
 {'b': 'OJ-7', 'prev': prev('Asia Unity', 'CDSBO', 6930, 'Interocean', '12-17 13:30', SD + ': RT OUT 13:30 ON 17 DEC · pilot Nanda — six hours after the programme hour (07:30) · ' + D + ': 70 MT left at 07:00 on 17 Dec'),
  'now': now('Western Carnation', 'CPO', 17500.75, 149.8, '12-17 15:30', 'JM Baxi', SD + ': IN on completion · flood · pilot Nanda, behind Asia Unity (out 13:30) — alongside about 15:30 on 17 Dec, est · ' + L + ': "B\'TODAY" at OJ-7', est=True),
  'out': '12-18 05:00', 'outBy': SN + ': SHIFT 05:00 ON 18 DEC · OJ-7 → OJ-3 · pilot Pankaj · "ON INTEROCEAN A/C" → ES PEACE (LPG, priority)',
  'next': nxt('ES Peace', SN + ': IN on completion · flood · pilot Omesh — about 07:00 on 18 Dec, est · ' + P + ' "PRIO"')},
]
names = {b['now']['n'] for b in BER if b['now']}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("HM SIGNALS OF 17 DEC over PROGRAMME 18.12 — 17 Dec: OJ-7 Asia Unity OUT 13:30, Western Carnation in on the flood · OJ-5 Volga OUT 17:30 (programme: 23:45) → RAWAN on the flood. 18 Dec: OJ-6 Diwakar to OTB 02:30 (agent's account) · OJ-7 Western Carnation shifts to OJ-3 at 05:00 (on Interocean's account) → ES PEACE (LPG, priority) into OJ-7 on the flood · OJ-3 Oriental Tulip OUT 05:30 · OJ-2 Nymph Thetis OUT on completion → SKY WINNER · OJ-4 Bow Victory to OTB 17:30 (programme) → WOOJIN KELLY · made-fast hours behind an \"on completion\" move are estimates")
  + "',src:'HM signal 17 Dec night sheet (disp 1910, 1955) and day sheet (disp 1021, 1549) · programme 18.12 · DPA berthing list 17.12.26, revised · DPR 17.12 (0700)',asOf:'12-17 20:34',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-17 14:25');", "const NOW=h('12-17 20:34');")
B.rep("const HZ=h('12-21 02:00'); let HZRUN=HZ; const OPT_HZ=h('12-28 14:00');", "const HZ=h('12-21 08:30'); let HZRUN=HZ; const OPT_HZ=h('12-28 20:30');")
B.rep('<i>Signals to</i><b>17 Dec amendment (disp 0325)</b>', '<i>Signals to</i><b>17 Dec night (disp 1910, 1955)</b>')
# the line under "Sources & tide" had stood at the DPR and signal sheets of 29 Nov since then — brought to the papers really on the board
B.rep("programme 18.12 · DPR 29.11 (position 07:00) · HM signal sheets to the sheet of 29 Nov (disp 07:00, 09:10, 11:05) · timber desk sheet 24 Nov 12:00", "programme 18.12 · DPR 17.12 (position 07:00) · HM signal sheets to the night sheet of 17 Dec (disp 19:10, 19:55) · timber desk sheet 24 Nov 12:00")
B.rep("const BOARD_SRC='programme 18.12 (meeting of 17 Dec)", "const BOARD_SRC='HM signal 17 Dec night sheet (disp 1910, 1955) and day sheet (disp 1021, 1549) · programme 18.12 (meeting of 17 Dec)")
B.rep("const UPDATED='17 Dec 2026 · 16:28 IST';", "const UPDATED='17 Dec 2026 · 20:39 IST';")
B.save(); print('saved 135a')
