#!/usr/bin/env python3
# apply151d — v354 part 4: the FIRM CALL for the meeting of 24 Dec (sent to Mihir at 11:49 on 24 Dec), W notes, timber, oil jetties and Tuna from list 24.12 and DPR 24.12.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 24.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 24.12'; D = 'DPR 24.12'; P = 'PROGRAMME 24.12'; SD = 'HM SIGNAL 24 Dec day sheet (disp 06:40, amended 08:35)'; SE = 'HM SIGNAL 23 Dec evening sheet (as re-issued)'

# ---------------- meeting log: the firm call replaces the advance row ----------------
ML = {'d': '12-24', 'at': '12-24 11:49', 'basis': 'FIRM CALL — list 24.12 + DPR 24.12 + the day sheets of 24 Dec (disp 06:40, amended 08:35) + the later issues of the evening sheet of 23 Dec; sent to Mihir at 11:49 on 24 Dec (the message itself says 11:55, written ahead of the clock) — the meeting may already have been on. It replaces the advance call sent at 18:29 on 23 Dec, which named the same three berths.', 'prog': '',
      'call': [['Haj Ali', '2'], ['CSSC Cape Town', '7'], ['Sarocha Naree', '1']], 'got': [],
      'note': "FIRM CALL SENT 11:49 on 24 Dec — three berths, with the odds told to Mihir: "
              "(1) HAJ ALI → CJ-2 behind Marina L — about 90 %. Marina L had 421 MT left at 07:00 on 24 Dec. "
              "(2) CSSC CAPE TOWN → CJ-6 and CJ-7 TOGETHER (counted right at either number) — about 60 %. 254 m, so two berths side by side; HP 1 · SGR 4 · \"30K,25K,SR NO7.\"; the list prints HP: NIL at the berths. Yasa Mimosa had 3,192 MT left (done about 11:35 on 24 Dec), Amalfi 14,091 MT (about 19:50 on 24 Dec). "
              "(3) SAROCHA NAREE → CJ-1 behind Zhe Hai 1 (3,377 CBM left, done about 16:20 on 24 Dec) — about 50 %; if not CJ-1, then CJ-15A behind Spica Eternity (5,204 CBM left, about 10:25 on 25 Dec). A berth at one of the two: about 75 %. Counted right only at CJ-1. "
              "NOT IN THE CALL, told to Mihir as things to watch: DARYA TIANA — 20,740 MT loaded by 07:00 at 19,205 a day, below her 25,000; the board puts her draught limit at CJ-4 about midday on 25 Dec, so her shift to CJ-7 is not needed on 24 Dec — that is why CSSC Cape Town's odds went up; if her agent asks for the shift at this meeting, call (2) can fail. "
              "EVA SHANGHAI (8K 1) — the 6.5K / 8K place opens with Zhe Hai 1; CJ-1 or CJ-15A, whichever Sarocha Naree does not get. SINGAN → CJ-15A if Sarocha Naree takes CJ-1 and Spica Eternity is declared. "
              "SATURN J — numbered GEN 3, as the board had counted her; but no General place opens: Lanna Naree has 1,532 MT of project cargo left at 243 a day. KYPROS BRAVERY (HP 2) — CJ-7 only if CSSC Cape Town does not get two berths. "
              "THE ENGINE: Haj Ali CJ-2 · Manami Coral CJ-6 · Sarocha Naree CJ-1 (Sr. No. 7) · Kypros Bravery CJ-7 · Eva Shanghai CJ-15A (25 Dec 14:26) · Singan CJ-4 (25 Dec 15:34, when Darya Tiana's list ETC runs out). It differs at CJ-6 / 7 because it does not plan a two-berth call; Manami Coral (\"Not responded\") at CJ-6 is not believed. "
              "DECLARE: Marina L, Yasa Mimosa, Zhe Hai 1, Amalfi, Spica Eternity. NOT: Lanna Naree, Darya Tiana at CJ-4, Predator (about 19:05 on 25 Dec — past the window), Nesreena, V Pacific, El Matador, Orient Glory, Vishva Vijay, Rider. "
              "HP BID: CSSC Cape Town (HP 1), Kypros Bravery (HP 2); Leya (HP Y) is due 12:00 on 24 Dec and not ready. 30K / 25K: the same two, and Royal Chiba for CJ-9. NORM + 15 %: Sarocha Naree, Eva Shanghai, Singan, Bell Bay, Ri Yun. MAY SAY NO: Manami Coral (\"Not responded\"). To be scored against programme 25.12."}
k = "\n {d:'12-24',at:'12-23 18:29',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); B.s = B.s[:a] + " " + js(ML) + "," + B.s[e:]
B.wrow('Haj Ali', q('FIRM CALL for the meeting of 24 Dec (sent 11:49): CJ-2 behind Marina L, who had 421 MT left at 07:00 — about 90 %'))
B.wrow('CSSC Cape Town', q('FIRM CALL for the meeting of 24 Dec (sent 11:49): CJ-6 and CJ-7 together, behind Yasa Mimosa (3,192 MT left at 07:00) and Amalfi (14,091 MT left) — about 60 %. The engine does not seat her: it does not plan a two-berth call'))
B.wrow('Sarocha Naree', q('FIRM CALL for the meeting of 24 Dec (sent 11:49): CJ-1 behind Zhe Hai 1 (3,377 CBM left at 07:00) — about 50 %; if not, CJ-15A behind Spica Eternity. A berth at one of the two: about 75 %'))
B.wrow('Kypros Bravery', q('NOT in the firm call of 24 Dec: CJ-7 is hers only if CSSC Cape Town does not get two berths — the engine has her at CJ-7'))
B.wrow('Eva Shanghai', q('NOT in the firm call of 24 Dec: the 6.5K / 8K place opens with Zhe Hai 1 — CJ-1 or CJ-15A, whichever Sarocha Naree does not get; the engine has her at CJ-15A on 25 Dec'))
B.wrow('Singan', q('NOT in the firm call of 24 Dec: CJ-15A if Sarocha Naree takes CJ-1 and Spica Eternity is declared; the engine has her at CJ-4 when Darya Tiana\'s list ETC runs out'))
B.wrow('Saturn J', q('NOT in the firm call of 24 Dec: no General place opens — Lanna Naree is not expected to be declared'))
B.wrow('Manami Coral', q('NOT in the firm call of 24 Dec: the engine has her at CJ-6 at 20:00 on 24 Dec in the vacant HP place — not believed'))

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Zhe Hai 1', [], D + ": 3,629 pcs / 8,680 CBM in 24 h on 12 hooks; 10,595 pcs / 25,339 CBM off, 1,412 pcs / 3,377 CBM left → done about 16:20 on 24 Dec at this rate · " + L + ": ETC 25 Dec 05:01 · on neither day sheet of 24 Dec")
tl('Spica Eternity', [], D + ": 28,633 pcs / 4,552 CBM in 24 h on 12 hooks; 30,776 CBM off, 37,060 pcs / 5,204 CBM left → about 10:25 on 25 Dec at this rate · " + L + ": ETC 25 Dec 23:31")
tl('Orient Glory', [("brgFrom:'12-22 13:30',", "brg:1911,brgFrom:'12-22 13:30',brgTo:'12-23 14:45',"), ("etb:'12-23',", "etb:'12-23',comm:'12-24 00:20',")], D + ": work at midstream stopped 14:45 on 23 Dec — 6,000 pcs / 1,911 CBM discharged there; at OTB 21:35, MADE FAST 22:54 on 23 Dec, commenced 00:20 on 24 Dec · 5,216 pcs / 1,661 CBM off at the berth by 07:00 on 4 hooks; 89,714 pcs / 28,583 CBM left · " + L + ": BITUMEN · CJ-15 · 143–155¼ · 30,244 CBM for the berth · norm 6,500 · ETC 28 Dec 16:34")
tl('Sarocha Naree', [], "FIRM CALL for the meeting of 24 Dec (sent 11:49): CJ-1 behind Zhe Hai 1 — about 50 %; if not, CJ-15A behind Spica Eternity · " + L + ": SGR 1 · GEN 4 · \"SR NO 7\"")
tl('Singan', [], L + ": SGR 2 · GEN 7 · \"SR NO.7\" · not in the firm call of 24 Dec — CJ-15A if Sarocha Naree takes CJ-1 and Spica Eternity is declared")
tl('Bell Bay', [], L + ": SGR 3 · GEN 9 · \"SR NO.7\"")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 24.12 and DPR 23.12, the signal sheets to the day sheet of 24 Dec (amended 08:35), list 24.12 and programme 24.12',", ln); assert 'list 24.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg151_liq.py').read())
for x in oe:
    if x.get('eta') and x['eta'].startswith('01-'): x['rem'] += ' · her ETA is 1 Jan 2027 — shown here at the end of 31 Dec, because the board\'s clock carries no year'; x['eta'] = '12-31 23:59'   # January 2027 — h('MM-DD HH:MM') carries no year
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
def nx(n, c, qty, ag, how): return {'n': n, 'rank': '', 'c': c, 'q': qty, 'u': 'MT', 'ag': ag, 'how': how}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chem Star', 'CPO', 10500, 'Scorpio', '12-23 10:55', D + ' (sailing table): left OJ-1 at 10:55 on 23 Dec — 10,500 MT'),
  'now': now('Xena', 'CDSBO', 18500, 144.09, '12-23 12:20', 'Interocean', D + ': MADE FAST 12:20, commenced 15:06 on 23 Dec · 5,259 MT off by 07:00 on 24 Dec; 13,241 left · ' + L + ': norm 300 · ETC 26 Dec 08:00', '300', '12-26 08:00')},
 {'b': 'OJ-2', 'prev': prev('Hanyu Freesia', 'Chemicals', 4620, 'GAC Shg', '12-23 08:10', D + ' (sailing table): left OJ-2 at 08:10 on 23 Dec — 4,620 MT'),
  'now': now('Stolt Sequoia', 'Chemicals', 8071, 183.1, '12-23 10:55', 'JM Baxi', D + ': MADE FAST 10:55, commenced 14:20 on 23 Dec · 7,820 MT off by 07:00 on 24 Dec; 251 left · ' + L + ': norm 360 · ETC 24 Dec 13:20', '360', '12-24 13:20'),
  'out': '12-24 11:00', 'outBy': SD + ': OUT 11:00 on the 08:35 amendment · pilot Pathak (14:00 on the 06:40 issue and on programme 24.12)', 'next': nx('Bow Lynx', 'Chemicals', 2990, 'GAC Shg', SD + ': IN on completion · OTB → OJ-2 · pilot Pathak · ' + L + ': "B\'TODAY" at OJ-2 (the list spells her "BOW LYXN")')},
 {'b': 'OJ-3', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-22 23:15', 'DPR 23.12: COMPLETED 19:24, left the berth 23:15 on 22 Dec — 44,000 MT; to the anchorage on her agent\'s request'),
  'now': now('Golden Cygnus', 'NLDFA', 6644, 120, '12-23 02:36', 'Dirgh', D + ': 6,144 MT in 24 h; 6,394 off, 250 MT left at 07:00 on 24 Dec · ' + L + ': norm 225 · ETC 24 Dec 12:07', '225', '12-24 12:07'),
  'out': '12-24 11:00', 'outBy': SD + ': SHIFT to OTB 11:00 on the 08:35 amendment · pilot Sandeep (13:00 on the 06:40 issue and on programme 24.12)', 'next': nx('Stolt Breland', 'Chemicals (export)', 7070, 'JM Baxi', SD + ': IN 10:15 · OTB → OJ-3 · pilot Deepak · ' + L + ': "B\'TODAY" at OJ-3')},
 {'b': 'OJ-4', 'prev': prev('SK Catalonia', 'Chemicals', 16433, 'GAC Shg', '12-23 06:30', D + ' (sailing table): left OJ-4 at 06:30 on 23 Dec with 500 MT still on board — she is back on the waiting list for it (rank 3C)'),
  'now': now('Marvels', 'MS / HSD', 30000, 179.9, '12-23 07:48', 'Atlantic Shg', D + ': MADE FAST 07:48, commenced 09:48 on 23 Dec · 11,161 MT off by 07:00 on 24 Dec; 18,839 left · ' + L + ': norm 550 · ETC 25 Dec 18:20', '550', '12-25 18:20'),
  'out': '12-24 14:48', 'outBy': SD + ': OUT 14:48 · pilot Deepak — to OTB on her agent\'s account, with most of her cargo on board (programme 24.12: "SHIFTING TO OTB ON AGENT REQ.")', 'next': nx('Bow Neon', 'Chemicals', 11373.19, 'GAC Shg', SD + ': IN on completion · OTB → OJ-4 · pilot Karan · ' + L + ': "B\'TODAY" at OJ-4')},
 {'b': 'OJ-5', 'prev': prev('Fareeda 5', 'Chemicals', 6221, 'V-Ocean', '12-23 13:45', D + ': COMPLETED 12:24, left the berth 13:45 on 23 Dec — 6,221 MT'),
  'now': now('Elora 1', 'CPO', 24999, 176, '12-23 15:18', 'Atlantic Shg', D + ': SHIFTED FROM OJ-7 — work stopped 10:00, left OJ-7 at 12:10, RE-MADE FAST at OJ-5 15:18, re-commenced 16:48 on 23 Dec · 6,404 MT in the day; 23,703 off, 1,296 MT left at 07:00 on 24 Dec · ' + L + ': "SHIFTED FROM OJ-7" · norm 650. (The board had guessed Lady Yasso here from the "B\'TODAY" of the revised list of 23 Dec — wrong; she is still waiting for OJ-5.)', '650')},
 {'b': 'OJ-6', 'prev': prev('Kashi', 'MS', 21000, 'Atlantic Shg', '12-24 01:05', D + ': COMPLETED 22:24 on 23 Dec, left the berth 01:05 on 24 Dec — 21,000 MT'),
  'now': now('Culture', 'VLSFO', 30000, 179.99, '12-24 03:24', 'Malara', D + ': MADE FAST 03:24, commenced 06:00 on 24 Dec · 280 MT loaded by 07:00; 29,720 to load · export · ' + L + ': no norm or ETC printed', ie='EXP')},
 {'b': 'OJ-7', 'prev': prev('Elora 1', 'CPO', 24999, 'Atlantic Shg', '12-23 12:10', D + ': work stopped 10:00, left OJ-7 at 12:10 on 23 Dec with 7,700 MT on board — shifted to OJ-5 to finish'),
  'now': now('Seaconger', 'CPO', 30000, 177.75, '12-23 13:06', 'James Mackintosh', D + ': MADE FAST 13:06, commenced 16:00 on 23 Dec · 6,559 MT off by 07:00 on 24 Dec; 23,441 left · ' + L + ': norm 650 · ETC 25 Dec 17:15', '650', '12-25 17:15')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')} | {'BOW LYXN'}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("DAY SHEET 24 Dec (amended 08:35): OJ-2 Stolt Sequoia OUT 11:00 → BOW LYNX · OJ-3 Golden Cygnus to OTB 11:00 → STOLT BRELAND · OJ-4 Marvels OUT 14:48 (to OTB on agent's account) → BOW NEON · OJ-6 Kashi left 01:05 → CULTURE made fast 03:24 on 24 Dec · OJ-5 ELORA 1, shifted from OJ-7 on 23 Dec to finish · OJ-1 Xena and OJ-7 Seaconger stay · waiting and expected lines from list 24.12")
  + "',src:'DPA berthing list 24.12.26 · DPR 24.12 (0700) · HM signal 24 Dec day sheet (disp 0640, amended 0835) · programme 24.12',asOf:'12-24 11:46',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL' and "B'TODAY" not in r[21].upper() and not r[0].startswith('*')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT') if not r[0].startswith('*')]
TB = [
 {'b': 'TT-3', 'n': 'Star Altair', 'c': 'Coal', 'q': 78611, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-23 13:30', 'ag': 'Taurus', 'prev': 'Marina (coal 82,762 MT) — completed 05:00, left TT-3 at 11:16 on 23 Dec', 'next': 'nobody named',
  'note': D + ': MADE FAST 13:30, commenced 17:00 on 23 Dec · 13,520 MT off by 07:00 on 24 Dec; 65,091 left.'},
 {'b': 'TT-4', 'n': 'Star Norita', 'c': 'Petcoke', 'q': 55947, 'u': 'MT', 'ie': 'IMP', 'loa': 189.99, 'f': '12-22 00:18', 'ag': 'Benline', 'prev': 'vacant before her', 'next': 'nobody named',
  'note': D + ': 17,185 MT in 24 h; 34,265 off, 21,682 left → done about 13:15 on 25 Dec at this rate.'}]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 24.12.26 and DPR 24.12: MANDARIN KAOHSIUNG (sugar in bulk 78,210 MT, 14.38 m) is printed \"B'TODAY\" at TT-1 — programme 24.12 has her in on arrival, ETA 12:00 on 24 Dec; no hours yet · STAR ALTAIR (coal 78,611 MT) made fast at TT-3 at 13:30 on 23 Dec, 65,091 MT left · STAR NORITA (petcoke) at TT-4, 21,682 MT left · TT-2 vacant · due: Pan Bicorn (coal 77,425 MT, 25 Dec 23:00), DL Dahlia (sugar in bulk, 28 Dec 05:00)") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
B.s = B.s.replace("'Dl Dahlia'", "'DL Dahlia'")
B.save(); print('saved 151d')
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 24.12')
for o, n in (("'Sk Catalonia'", "'SK Catalonia'"), ("'Jbu Opal'", "'JBU Opal'")):
    assert B.s.count(o) >= 1, o; B.s = B.s.replace(o, n)
B.save(); print('saved 151d names')
