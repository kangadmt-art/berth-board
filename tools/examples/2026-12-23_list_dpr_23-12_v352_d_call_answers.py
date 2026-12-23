#!/usr/bin/env python3
# apply149d — v352 part 4: the FIRM CALL for the meeting of 23 Dec (sent to Mihir at 12:33 on 23 Dec), W notes, the signal sheets (22 Dec evening + night amendment; 23 Dec day),
# timber notes, oil jetties and Tuna from list 23.12 / DPR 23.12, and the team's four answers of 23 Dec in the open questions.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 23.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 23.12'; D = 'DPR 23.12'; P = 'PROGRAMME 23.12'; SE = 'HM SIGNAL 22 Dec evening sheet (disp 16:18)'; SN = 'HM SIGNAL 22 Dec night amendment sheet (disp 21:30)'; SD = 'HM SIGNAL 23 Dec day sheet (disp 06:30 to 10:55)'

# ---------------- meeting log: the firm call replaces the advance call ----------------
ML = {'d': '12-23', 'at': '12-23 12:33', 'basis': 'FIRM CALL — list 23.12 + DPR 23.12 + the signal sheets to the day sheet of 23 Dec (disp 10:55) + the team\'s answers of 23 Dec; sent to Mihir at 12:33 on 23 Dec. The papers came at 12:25, so the meeting may already have been held — the call uses nothing but the 07:00 papers. It replaces the advance call sent at 15:10 on 22 Dec', 'prog': '',
      'call': [['Haj Ali', '2'], ['Sarocha Naree', '5']], 'got': [],
      'note': "FIRM CALL SENT 12:33 on 23 Dec — two berths: (1) HAJ ALI → CJ-2 behind Marina L (3,787 MT left at 07:00; done about 23:20 on 23 Dec at her rate; list ETC 09:21 on 24 Dec) — GEN 1, \"2SC\". The sure one. "
              "(2) SAROCHA NAREE → CJ-5 behind Lanna Naree — GEN 3, SGR 1. THE TEAM'S ANSWER OF 23 DEC (\"Yes, port is giving\": a log vessel 10 to 15 cm over 10.5 m is berthed at CJ-1 to 5 on tidal benefit and the agent's undertaking) takes away the draught bar, so she stands before Singan (GEN 6), whom the advance call had named. ON A CONDITION, TOLD TO MIHIR: Lanna Naree must be declared — and DPR 23.12 leaves her 1,950 MT of rice and 1,775 MT of project cargo; the board put it at about 40 %. "
              "IF LANNA NAREE IS NOT DECLARED, told to Mihir: Sarocha Naree's other chance is CJ-6 on Sr. No. 7, if Yasa Mimosa is declared (14,957 MT in her first full day → about 15:00 on 24 Dec; list ETC 26 Dec). "
              "NOT IN THE CALL: Manami Coral → CJ-3 (steel coils, due 13:00 on 23 Dec, \"Not responded\") — the engine has her there at 08:00 on 24 Dec; the board is not sure of it. "
              "THE ENGINE: Haj Ali CJ-2, Sarocha Naree CJ-5, Manami Coral CJ-3. "
              "DECLARE: Marina L. MAY: Yasa Mimosa, Amalfi (27,367 MT in her first full day → about 18:30 on 24 Dec, at the edge), Lanna Naree. NOT: Zhe Hai 1 (about 22:55 on 24 Dec), Spica Eternity, El Matador, Predator, Rider, V Pacific, Darya Tiana, Nesreena. "
              "HP / QUOTE: CSSC Cape Town is HP 1 (\"30K,25K,SR NO7.\", 254 m); Kypros Bravery (HP Y) is due 20:00 on 23 Dec — a berth for them only if CJ-6 or CJ-7 opens, and 254 m does not fit one place alone. NORM + 15 %: Sarocha Naree, Eva Shanghai (8K rank 1 now), Singan, Bell Bay. "
              "THE ADVANCE CALL (sent 15:10 on 22 Dec) was Haj Ali CJ-2 · Singan CJ-5. One change: at CJ-5 Sarocha Naree for Singan. To be scored against programme 24.12."}
k = "\n {d:'12-23',at:'12-22 15:10',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); B.s = B.s[:a] + " " + js(ML) + "," + B.s[e:]
B.wrow('Haj Ali', q('FIRM CALL for the meeting of 23 Dec (sent 12:33): CJ-2 behind Marina L, early on 24 Dec'))
B.wrow('Sarocha Naree', q('FIRM CALL for the meeting of 23 Dec (sent 12:33): CJ-5 behind Lanna Naree, IF Lanna Naree is declared (about 40 %); else CJ-6 on Sr. No. 7 if Yasa Mimosa is declared'))
B.wrow('Singan', q('NOT in the firm call of 23 Dec: at CJ-5 Sarocha Naree now stands before her (the team\'s answer on tidal benefit at CJ-1 to 5)'))
B.wrow('Manami Coral', q('NOT in the firm call of 23 Dec: the engine has her at CJ-3 at 08:00 on 24 Dec'))

# ---------------- signal sheets ----------------
k = "\n ['HM SIGNAL 22 Dec day sheet (disp 06:40) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a)
D22 = ['HM SIGNAL 22 Dec day sheet (disp 06:40) — oil jetties and the container berth only: Risen out and FAREEDA 5 in at OJ-5, No.3 Ocean Pioneer out and Hanyu Freesia in at OJ-2, Blue Aster out. Real hours from DPR 23.12', [
  ['08:00', 'IN', 'Fareeda 5', 'OTB → OJ-5', 'Deepak', '12-22 11:00', 'chemicals 6,221 MT · "6.0 KNOT SPEED" · "FLOOD" · DPR 23.12: made fast 11:00, commenced 13:36'],
  ['11:30', 'OUT', 'Blue Aster', 'CJ-11 · 88–94¼ → OTB', 'Deepak', '12-22 12:00', 'container · "STBD ANCHOR MISSING" · "7.5 KNOT SPEED" · DPR 23.12 (sailing table): 12:00'],
  ['09:30', 'OUT', 'Risen', 'OJ-5 → OTB', 'Bali', '12-22 09:40', 'chemicals · "6.0 KNOT SPEED" · DPR 23.12 (sailing table, printed "RESIN"): 09:40'],
  ['o/c', 'IN', 'Hanyu Freesia', 'OTB → OJ-2', 'Bali', '12-22 12:45', 'chemicals 4,620 MT · DPR 23.12: made fast 12:45, commenced 14:50'],
  ['11:00', 'OUT', 'No.3 Ocean Pioneer', 'OJ-2 → OTB', 'Omesh', '12-22 11:00', 'chemicals · DPR 23.12 (sailing table): 11:00']]]
N22 = [SN + ' — the evening sheet (disp 16:18) re-issued: TB Pisces out, V Pacific to CJ-14, Darya Tiana in at CJ-4, Kadhim to the anchorage, Topaz Tobol out and Nesreena in at CJ-13 (both added on this issue), Rider turned round. Real hours from DPR 23.12', [
  ['22:15', 'SHIFT', 'V Pacific', 'CJ-4 · 21¾–30 → CJ-14 · 125¾–140¾', 'G. Raj', '12-22 22:30', 'rice in bags · Sr. No. 7 · DPR 23.12: work stopped 20:00, left CJ-4 22:30, re-made fast at CJ-14 23:30'],
  ['o/c', 'SHIFT', 'Kadhim', 'CJ-3 · 17¼–20¾ → OTB', 'G. Raj', '12-22 23:50', 'rice in bags · "RT" · DPR 23.12: completed 21:30, left 23:50 — 2,131 MT'],
  ['22:45', 'OUT', 'TB Pisces', 'CJ-14 · 125¾–140 → OTB', 'Karan', '12-22 22:50', 'salt · HP · DPR 23.12: completed 20:00, left 22:50 — 54,200 MT'],
  ['o/c', 'IN', 'Darya Tiana', 'OTB → CJ-4 · 21¼–30', 'Karan', '12-23 01:30', 'millscale · "GOVT (25K)" · "FLOOD" · DPR 23.12: made fast 01:30, commenced 03:30'],
  ['01:30', 'TURN', 'Rider', 'CJ-10 · 79½–84½ → 79½–84½', 'Karan', '12-23 01:30', 'rice & sugar in bags · "TURN AROUND" · "EBB" · added on this issue'],
  ['04:15', 'IN', 'Marvels', 'OTB → OJ-4', 'Karan', '12-23 08:15', 'MS / HSD 30,000 MT · 02:00 on the 16:18 sheet · behind SK Catalonia · DPR 23.12: "berthing today" — est'],
  ['23:00', 'SHIFT', 'Rigel', 'OJ-3 → OTB', 'Sachin', '12-22 23:15', 'CDSBO · to the anchorage on her agent\'s request · 05:30 "RT" (pilot Yadav) on the 16:18 sheet · DPR 23.12: completed 19:24, left 23:15'],
  ['o/c', 'IN', 'Golden Cygnus', 'OTB → OJ-3', 'Sachin', '12-23 02:36', 'NLDFA 6,644 MT · DPR 23.12: made fast 02:36, commenced 05:06'],
  ['22:45', 'IN', 'TCI Express', 'OTB → CJ-11 · 87–95', 'Verma', '12-23 00:40', 'container · "ETA" · "FLOOD" · 23:00 (pilot Sachin) on the 16:18 sheet · DPR 23.12: made fast 00:40'],
  ['o/c', 'OUT', 'Topaz Tobol', 'CJ-13 · 113–121 → OTB', 'Verma', '12-23 00:55', 'project cargo · added on this issue · DPR 23.12: completed 16:50 on 22 Dec, left 00:55'],
  ['o/c', 'IN', 'Nesreena', 'OTB → CJ-13 · 113–124¾', 'Verma', '12-23 03:06', 'steel pipes · "STL/PROJ" on programme 23.12 · added on this issue · DPR 23.12: made fast 03:06, commenced 06:00'],
  ['06:00', 'OUT', 'SK Catalonia', 'OJ-4 → OTB', 'Sachin', '12-23 06:00', 'chemicals · 03:30 on the 16:18 sheet · pilot Yadav struck out · DPR 23.12: work stopped 06:00, 500 MT left on board']]]
D23 = [SD + ' — oil jetties and the container berth only: Hanyu Freesia out and Stolt Sequoia in at OJ-2, Chem Star out and Xena in at OJ-1, Elora 1 out and Seaconger in at OJ-7, Fareeda 5 out; Tava 4 out and SCI Mumbai in at CJ-12. No cargo-jetty movement yet: Bos Costa, Alisios, Orient Glory and Vishva Vijay come on the evening sheet', [
  ['08:00', 'OUT', 'Hanyu Freesia', 'OJ-2 → OTB', 'Yadav', '12-23 08:00', 'chemicals · "RT" · a second pilot (Nayan) written in · first put on the night sheet of 22 Dec · DPR 23.12: completed 03:45'],
  ['o/c', 'IN', 'Stolt Sequoia', 'OTB → OJ-2', 'Yadav', '12-23 10:15', 'chemicals 8,071 MT · behind Hanyu Freesia — est'],
  ['11:00', 'IN', 'SCI Mumbai', 'OTB → CJ-12 · 98–110', 'Yadav', '12-23 14:30', 'container · "FLOOD" · behind Tava 4 (out 12:27) — est'],
  ['10:00', 'IN', 'Seaconger', 'OTB → OJ-7', 'Bali', '12-23 14:00', 'CPO 30,000 MT · "FLOOD" · first 09:45, pilot Deepak · behind Elora 1 (out 12:00) — est'],
  ['11:00', 'OUT', 'Chem Star', 'OJ-1 → OTB', 'Pathak', '12-23 11:00', 'CPO · first "o/c" · DPR 23.12: completed 07:24'],
  ['12:00', 'OUT', 'Elora 1', 'OJ-7 → OTB', 'Omesh', '12-23 12:00', 'CPO · pilot Pathak struck out · DPR 23.12: 7,700 MT still on board at 07:00'],
  ['12:27', 'OUT', 'Tava 4', 'CJ-12 · 96½–110 → OTB', 'Deepak', '12-23 12:27', 'container · pilot Omesh struck out'],
  ['09:00', 'IN', 'Xena', 'OTB → OJ-1', 'Deepak', '12-23 12:45', 'CDSBO 18,500 MT · "FLOOD" · added at 07:18 · behind Chem Star (out 11:00) — est'],
  ['14:00', 'OUT', 'Fareeda 5', 'OJ-5 → OTB', 'Bali', '12-23 14:00', 'chemicals · "RT" · "SPEED 6.0 KTS" · added at 10:55']]]
B.s = B.s[:a] + " " + js(D23) + ",\n " + js(N22) + ",\n " + js(D22) + "," + B.s[e:]

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Orient Glory', [("{n:'Orient Glory',cbm:32155,", "{n:'Orient Glory',cbm:32155,brgFrom:'12-22 13:30',")], D + ": WORKING AT MIDSTREAM since 13:30 on 22 Dec — 4,600 pcs / 1,465 CBM off by 07:00 on 23 Dec on 3 hooks; 96,330 pcs / 30,690 CBM left · " + L + ": BITUMEN · CJ-15 · \"B'TODAY\" — she berths behind Bos Costa this evening")
tl('Spica Eternity', [], D + ": 24,933 pcs / 3,964 CBM in her first full day at the berth on 12 hooks; 26,224 CBM off, 65,693 pcs / 9,756 CBM left → about 18:05 on 25 Dec at this rate · " + L + ": 16,021 CBM for the berth · ETC 25 Dec 23:31")
tl('Zhe Hai 1', [], D + ": 3,029 pcs / 7,244 CBM in 24 h on 12 hooks; 6,966 pcs / 16,659 CBM off, 5,041 pcs / 12,057 CBM left → about 22:55 on 24 Dec at this rate · " + L + ": norm 6,500 · ETC 25 Dec 05:01")
tl('Sarocha Naree', [], "THE TEAM (23 Dec): the port berths an incoming log vessel at CJ-1 to 5 when she is 10 to 15 cm over 10.5 m, on tidal benefit and the agent's undertaking — her 10.65 m no longer bars CJ-1 to 5 · FIRM CALL for the meeting of 23 Dec (sent 12:33): CJ-5 behind Lanna Naree if Lanna Naree is declared; else CJ-6 on Sr. No. 7 if Yasa Mimosa is declared")
tl('Singan', [], "NOT in the firm call of 23 Dec — at CJ-5 Sarocha Naree stands before her now; her next chance is a SAAGAR place, about 25 Dec")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 23.12 and DPR 22.12, the signal sheets to the day sheet of 23 Dec, list 23.12 and programme 23.12',", ln); assert 'DPR 23.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg149_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chem Star', 'CPO', 10500, 'Scorpio', '12-23 11:00', D + ': COMPLETED 07:24 on 23 Dec — 10,500 MT · ' + SD + ': OUT 11:00 · pilot Pathak (the signal hour)'),
  'now': now('Xena', 'CDSBO', 18500, 144.09, '12-23 12:45', 'Interocean', SD + ': IN 09:00 · OTB → OJ-1 · pilot Deepak · "FLOOD" — behind Chem Star (out 11:00), alongside about 12:45 on 23 Dec, est · ' + L + ': "B\'TODAY" at OJ-1 · norm 300 · programme 23.12: "STARBOARD"', '300', est=True)},
 {'b': 'OJ-2', 'prev': prev('Hanyu Freesia', 'Chemicals', 4620, 'GAC Shg', '12-23 08:00', D + ': made fast 12:45, commenced 14:50 on 22 Dec, COMPLETED 03:45 on 23 Dec — 4,620 MT · ' + SD + ': OUT 08:00 "RT" · pilot Yadav (the signal hour)'),
  'now': now('Stolt Sequoia', 'Chemicals', 8071, 183.1, '12-23 10:15', 'JM Baxi', SD + ': IN on completion · OTB → OJ-2 · pilot Yadav — behind Hanyu Freesia (out 08:00), alongside about 10:15 on 23 Dec, est · ' + L + ': "B\'TODAY" at OJ-2 · norm 360', '360', est=True)},
 {'b': 'OJ-3', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-22 23:15', D + ': COMPLETED 19:24, left the berth 23:15 on 22 Dec — 44,000 MT; to the anchorage on her agent\'s request'),
  'now': now('Golden Cygnus', 'NLDFA', 6644, 120, '12-23 02:36', 'Dirgh', D + ': MADE FAST 02:36, commenced 05:06 on 23 Dec · 250 MT off by 07:00; 6,394 left · ' + L + ': norm 225 · ETC 24 Dec 12:07', '225', '12-24 12:07')},
 {'b': 'OJ-4', 'prev': prev('SK Catalonia', 'Chemicals', 16433, 'GAC Shg', '12-23 06:00', D + ': work stopped 06:00 on 23 Dec — 15,933 MT off, 500 MT left on board · ' + SN + ': OUT 06:00 · pilot Sachin (the signal hour)'),
  'now': now('Marvels', 'MS / HSD', 30000, 179.9, '12-23 08:15', 'Atlantic Shg', SN + ': IN 04:15 · OTB → OJ-4 · pilot Karan — behind SK Catalonia (out 06:00), alongside about 08:15 on 23 Dec, est · ' + D + ': "BERTHING TODAY" · ' + L + ': "B\'TODAY" at OJ-4', est=True)},
 {'b': 'OJ-5', 'prev': prev('Risen', 'Chemicals', 6165, 'Scorpio', '12-22 09:40', D + ' (sailing table, printed "RESIN"): left OJ-5 at 09:40 on 22 Dec'),
  'now': now('Fareeda 5', 'Chemicals', 6221, 114, '12-22 11:00', 'V-Ocean', D + ': MADE FAST 11:00, commenced 13:36 on 22 Dec · 5,020 MT off by 07:00 on 23 Dec; 3,201 left → about 12:15 at this rate · ' + L + ': norm 200 · ETC 23 Dec 22:06', '200', '12-23 22:06'),
  'out': '12-23 14:00', 'outBy': SD + ': OUT 14:00 "RT" · pilot Bali · "SPEED 6.0 KTS"'},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31846, 'Victory Shg', '12-22 06:35', 'DPR 22.12: COMPLETED 01:06, left the berth 06:35 on 22 Dec — 31,846 MT'),
  'now': now('Kashi', 'MS', 21000, 183, '12-22 10:00', 'Atlantic Shg', D + ': MADE FAST 10:00, commenced 12:00 on 22 Dec · 12,674 MT off by 07:00 on 23 Dec; 8,326 left → about 19:30 on 23 Dec at this rate · ' + L + ': no ETC printed')},
 {'b': 'OJ-7', 'prev': prev('Elora 1', 'CPO', 24999, 'Atlantic Shg', '12-23 12:00', D + ': 6,700 MT in 24 h; 17,299 off, 7,700 MT still on board at 07:00 on 23 Dec · ' + SD + ': OUT 12:00 · pilot Omesh (the signal hour; programme 23.12 had 12:00)'),
  'now': now('Seaconger', 'CPO', 30000, 177.75, '12-23 14:00', 'James Mackintosh', SD + ': IN 10:00 · OTB → OJ-7 · pilot Bali · "FLOOD" — behind Elora 1 (out 12:00), alongside about 14:00 on 23 Dec, est · ' + L + ': "B\'TODAY" at OJ-7 · norm 650 · waiting since 27 Nov', '650', est=True)},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("Morning of 23 Dec (list 23.12, DPR 23.12, day sheet disp 06:30 to 10:55): OJ-1 Chem Star OUT 11:00 → XENA · OJ-2 Hanyu Freesia OUT 08:00 → STOLT SEQUOIA · OJ-3 GOLDEN CYGNUS since 02:36 · OJ-4 SK Catalonia OUT 06:00 → MARVELS · OJ-5 Fareeda 5 OUT 14:00 · OJ-6 Kashi working · OJ-7 Elora 1 OUT 12:00 → SEACONGER")
  + "',src:'DPA berthing list 23.12.26 · DPR 23.12 (0700) · HM signal sheets of 22 Dec (evening, night amendment) and 23 Dec (day, to disp 1055) · programme 23.12',asOf:'12-23 12:25',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL' and "B'TODAY" not in r[21].upper() and not r[0].startswith('*')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [{'b': 'TT-3', 'n': 'Star Altair', 'c': 'Coal', 'q': 78611, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-23 09:00', 'est': 1, 'ag': 'Taurus', 'prev': 'Marina (coal 82,762 MT) — DPR 23.12: completed 05:00 on 23 Dec', 'next': 'nobody named', 'note': L + ': "B\'TODAY" at TT-3 — behind Marina, who completed at 05:00 on 23 Dec; no hours printed yet, the morning of 23 Dec is the board\'s guess · waiting since 19:10 on 20 Dec, 14.5 m.'},
      {'b': 'TT-4', 'n': 'Star Norita', 'c': 'Petcoke', 'q': 55947, 'u': 'MT', 'ie': 'IMP', 'loa': 189.99, 'f': '12-22 00:18', 'ag': 'Benline', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': 15,600 MT in her first full day; 17,080 off, 38,867 left → done about 18:45 on 25 Dec at this rate.'}]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 23.12.26 and DPR 23.12: CASTILLO DE MALPICA completed 02:00 and left TT-1 at 07:15 on 23 Dec (66,000 MT) · MARINA completed at TT-3 at 05:00 on 23 Dec (82,762 MT) and STAR ALTAIR (coal 78,611 MT) berths there today · STAR NORITA (petcoke) at TT-4, 38,867 MT left · TT-1 and TT-2 vacant · due: Mandarin Kaohsiung (sugar in bulk, 24 Dec), Pan Bicorn (coal, 25 Dec), DL Dahlia (sugar in bulk, 28 Dec)") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])

# ---------------- the team's answers of 23 Dec: three open questions closed, one new row adopted ----------------
def close(dkey, add):
    k = "\n {d:'" + dkey; assert B.s.count(k) == 1, (dkey, B.s.count(k))
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    assert ln.count("st:'open'") == 1 and ln.count("fix:'") == 1, dkey
    ln = ln.replace("fix:'", "fix:'" + q(add + ' — EARLIER: ')).replace("st:'open'", "st:'adopted'")
    B.s = B.s[:a] + ln + B.s[e:]
close("21 Dec · Darya Tiana at CJ-4", "ANSWERED BY THE TEAM (23 Dec): \"She will load as per the permissible draft at berth and balance cargo she will load from CJ 7 to 8.\" So an export vessel CAN be put at a berth shallower than her sailing draught: she loads to the berth's draught and shifts to CJ-7 or 8 for the rest. Written into the rule book (0H). The board shows Darya Tiana at CJ-4 with that note; the engine's loaded-draught step is NOT changed yet — it still keeps other deep-loading export vessels out of the 10.5 m berths")
close("21 Dec · Ball clay", "ANSWERED BY THE TEAM (23 Dec): \"On special requirements agent ask for CJ 13 to 16 for Clay otherwise Ball clay vessel berth from CJ 4,5,7 & 8.\" That is what the engine does: ball clay at CJ-4, 5, 7, 8, and a berth range in the vessel's own remark (\"CJ-13 TO 16\") replaces it")
close("18 Dec · Sr. No. 7", "ANSWERED BY THE TEAM (23 Dec): \"Yes that is right. Yes agent can add sr no 7 at the meeting.\" The board's reading stands; and a vessel that does not carry the remark on the morning list can still come in on Sr. No. 7 at the meeting — the call cannot see that")
NEW = ("{d:'21 Dec · a log vessel 10 to 15 cm over 10.5 m at CJ-1 to 5',ask:'" + q("Does the port berth an incoming log vessel at CJ-1 to 5 when she is 10 to 15 cm over 10.5 m, on tidal benefit and the agent's undertaking? (Asked of the team on 21 Dec, after the question why the board put Singan and not Sarocha Naree at CJ-5.)")
       + "',who:'the team',v:'" + q("Whether seniority or draught decides a 10.5 m berth for a log vessel a little over it.") + "',exp:'" + q("Mihir, 31 Oct: tidal benefit is given only at CJ-6 to 10 — so the board kept Sarocha Naree (10.65 m) out of CJ-1 to 5 and passed the berth to Singan (10.35 m).") + "',act:'" + q("The team, 23 Dec: \"Yes, port is giving.\"")
       + "',why:'" + q("Sarocha Naree, GEN 3 and SGR 1, waiting since 7 Dec, was being passed at every 10.5 m berth by junior log vessels on the board.") + "',fix:'" + q("ENGINE (v352): an import log vessel drawing more than 10.5 m and not more than 10.65 m is counted at 10.5 m in the berth check; the card says she comes on tidal benefit with the agent's undertaking. Other cargoes and deeper vessels are not touched.") + "',st:'adopted'},")
B.rep("const LEARN=[\n", "const LEARN=[\n " + NEW + "\n")
B.rep("'Dl Dahlia'", "'DL Dahlia'")
B.save(); print('saved 149d')
