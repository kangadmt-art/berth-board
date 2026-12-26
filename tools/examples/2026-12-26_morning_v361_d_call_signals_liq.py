#!/usr/bin/env python3
# apply158d — v361 part 4: the FIRM CALL for the meeting of 26 Dec (sent 11:07 on 26 Dec) with the engine's own call; waiting-board notes; the signal sheets; timber; oil jetties; Tuna.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 26.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
D = 'DPR 26.12'; L = 'LIST 26.12'; P = 'PROGRAMME 26.12'; SE = 'HM SIGNAL 25 Dec evening sheet, last issue (disp 17:20, 21:00, 21:15; signed 03:20 on 26 Dec)'; SD = 'HM SIGNAL 26 Dec day sheet (disp 08:48, amended 10:35)'

# ---------------- meeting log: the firm call replaces the advance call ----------------
ML = {'d': '12-26', 'at': '12-26 11:07', 'basis': 'FIRM CALL — list 26.12 + DPR 26.12 + the day sheet of 26 Dec (disp 08:48, amended 10:35) + the last issue of the evening sheet of 25 Dec; the papers came at 10:59, before the meeting. Sent to Mihir at 11:07 on 26 Dec (the message says 11:10, written ahead of the clock). It replaces the advance call sent at 23:10 on 25 Dec (Royal Chiba CJ-16 · Saturn J CJ-2 — the same two the engine named then)', 'prog': '',
      'call': [['Saturn J', '2'], ['Royal Chiba', '16'], ['JSW Manikgad', '4']], 'eng': [['Royal Chiba', '16'], ['Saturn J', '2'], ['Tan Binh 267', '13']], 'engAt': '12-26 11:06', 'got': [],
      'note': "FIRM CALL SENT 11:07 on 26 Dec — three berths, with the odds told to Mihir: "
              "(1) SATURN J → CJ-2 behind True Mariner — about 65 %. Saturn J is GEN 1 on list 26.12; True Mariner had 2,387 MT left at 07:00 and her list ETC is 14:48 on 26 Dec. The engine names her too (it has her at 12:00 on 27 Dec, behind the coastal tug it wrongly sends to CJ-2). "
              "(2) ROYAL CHIBA → CJ-16 behind El Matador — about 40 %. El Matador had 3,717 MT left at 07:00 at 5,978 a day → done about 22:00 on 26 Dec. The engine names her too, as a 30K / 25K quote in the vacant Govt place. THE RISK, told to Mihir: Tug Bourbon Liberty 239 + barge Globo 1801 (CSTL 1, ready from 11:00 on 26 Dec, remark \"CJ-16. 2 PKGS.\") can take CJ-16 first — the engine does not read a single berth named in a remark and sends the tug to CJ-2. "
              "(3) JSW MANIKGAD → CJ-4 behind Rova, on space account — about 40 %, only if Rova (1,500 MT, not commenced at 07:00) is declared at this meeting. Her remark is \"SPACE A/C. REQUIRE SHORE CRANES BERTH.\"; yesterday the same gap went space-account to Rova. The engine has her at CJ-4 too, but only on 28 Dec. "
              "THE ENGINE'S THIRD NAME, NOT TAKEN: TAN BINH 267 → CJ-13 behind Nesreena (a quote vessel in the Govt place). Left out because she is only on the expected sheet (ETA and readiness 11:00 on 26 Dec) and ball clay goes to CJ-4, 5, 7, 8 unless the agent asks for the clean side (team, 23 Dec); the board expects Tug Dimitra + barge AF 281 (STL 1) at CJ-13 — tug-and-barge calls are not counted. "
              "DECLARE: True Mariner, El Matador, Nesreena; perhaps Rova and Rider (1,920 MT left, about 14:45 on 27 Dec). NOT Haj Ali (2,440 a day, about 29 Dec) and not Ri Yun (list ETC 16:46 on 27 Dec at a norm of 20,000; 300 MT in her first two hours). "
              "HP BID: Kypros Bravery (HP 1), Aquavita Air (HP 2) — no HP berth opens in the window: CJ-8 is CSSC Cape Town's to about 21:20 on 28 Dec, CJ-7 Eva Shanghai's. 30K / 25K QUOTES: Royal Chiba, Kypros Bravery, Aquavita Air, Safesea Neha, Tan Binh 267; Leya is under court arrest. To be scored against programme 27.12."}
k = "\n {d:'12-26',at:'12-25 23:10',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); B.s = B.s[:a] + " " + js(ML) + "," + B.s[e:]
B.wrow('Saturn J', q('FIRM CALL for the meeting of 26 Dec (sent 11:07): CJ-2 behind True Mariner — about 65 %'))
B.wrow('Royal Chiba', q('FIRM CALL for the meeting of 26 Dec (sent 11:07): CJ-16 behind El Matador — about 40 %; the coastal tug Bourbon Liberty (remark "CJ-16") can go first'))
B.wrow('JSW Manikgad', q('FIRM CALL for the meeting of 26 Dec (sent 11:07): CJ-4 behind Rova on space account — about 40 %, only if Rova is declared'))
B.wrow('Tan Binh 267', q('NOT in the firm call for 26 Dec — the engine names her for CJ-13 behind Nesreena; the board leaves her out: she is only on the expected sheet, and ball clay goes to CJ-4, 5, 7, 8 unless the agent asks for the clean side'))
B.wrow('Tug Bourbon Liberty 239 + barge Globo 1801', q('Firm call for 26 Dec: the board expects her at CJ-16 behind El Matador, as her remark asks (the engine sends her to CJ-2 — it does not read a single berth named in a remark). Tug-and-barge calls are not counted'))
B.wrow('Tug Dimitra + barge AF 281', q('Firm call for 26 Dec: the board expects her at CJ-13 behind Nesreena (STL 1). Tug-and-barge calls are not counted'))
B.wrow('Kypros Bravery', q('NOT in the firm call for 26 Dec: no HP berth opens — CJ-8 is CSSC Cape Town\'s to about 21:20 on 28 Dec, CJ-7 Eva Shanghai\'s, CJ-9 Ri Yun\'s'))
B.wrow('Aquavita Air', q('NOT in the firm call for 26 Dec: no berth takes her 229 m and 14.5 m in the window'))
B.wrow('Bell Bay', q('NOT in the firm call for 26 Dec: both SAAGAR places are taken, and Haj Ali (CJ-3) is not expected to be declared — 2,440 MT a day, about 29 Dec'))

# ---------------- signal sheet page ----------------
k = "\n ['HM SIGNAL 25 Dec evening sheet (disp 17:20) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a)
E25 = ['HM SIGNAL 25 Dec evening sheet, last issue (disp 17:20, 21:00, 21:15; signed 03:20 on 26 Dec) — LANNA NAREE OUT and SAROCHA NAREE IN at CJ-5, on no programme; Manami Coral out, ROVA in at CJ-4; Predator out, RI YUN in at CJ-9; tankers. Hours as DPR 26.12 records them where it does', [
  ['19:30', 'OUT', 'Bow Neon', 'OJ-4 → OTB', 'Yadav', '12-25 19:25', 'chemicals · DPR: left the berth 19:25'],
  ['21:30', 'OUT', 'Manami Coral', 'CJ-4 · 24–29¼ → OTB', 'G. Raj', '12-25 21:40', 'steel coils · DPR: completed 19:25, left the berth 21:40 · programme 26.12 had 00:00 on 26 Dec'],
  ['o/c', 'IN', 'Aurelian', 'OTB → OJ-4', 'Yadav', '12-25 22:54', 'chemicals for export · DPR: made fast 22:54'],
  ['o/c', 'IN', 'Rova', 'OTB → CJ-4 · 23¾–27¾', 'G. Raj', '12-25 23:00', 'guar meal · "SPACE A/C" · DPR: made fast 23:00'],
  ['22:00', 'OUT', 'Seaconger', 'OJ-7 → OTB', 'Yadav', '12-25 23:30', 'CPO · written "SEA CONGER" · pilot changed from Verma · DPR: left the berth 23:30'],
  ['o/c', 'OUT', 'Predator', 'CJ-9 · 69–76½ → OTB', 'G. Raj', '12-25 23:45', 'rice bags · DPR: completed 17:30, left the berth 23:45'],
  ['00:01', 'OUT', 'Lanna Naree', 'CJ-5 · 31–39 → OTB', 'Verma', '12-26 00:20', '"RT" · the hour written in on the last issue · on no programme · DPR: completed 19:40 on 25 Dec, left the berth 00:20'],
  ['o/c', 'IN', 'Ri Yun', 'OTB → CJ-9 · 69–76½', 'Yadav', '12-26 02:42', 'scrap · DPR: made fast 02:42'],
  ['o/c', 'IN', 'Sarocha Naree', 'OTB → CJ-5 · 29¾–38½', 'Verma', '12-26 02:50', 'pine logs · SGR 1 · on no programme · DPR: made fast 02:50, commenced 04:50'],
  ['o/c', 'IN', 'Esteem Houston', 'OTB → OJ-7', 'G. Raj', '12-26 03:12', 'CPO · "FLOOD" · DPR: made fast 03:12'],
  ['04:00', 'OUT', 'Culture', 'OJ-6 → OTB', 'Verma', '12-26 04:10', 'VLSFO for export · "RT" · 06:00 with pilot Deepak on the first issue · DPR: completed 02:10, left the berth 04:10'],
  ['05:30', 'OUT', 'Lady Yasso', 'OJ-5 → OTB', 'Verma', '12-26 06:25', 'CSFO / CDSBO for export · "RT" · 23:00 on the first issue · DPR: completed 23:50 on 25 Dec, left the berth 06:25'],
  ['o/c', 'IN', 'Vari Trader', 'OTB → OJ-5', 'Deepak', '12-26 08:30', 'chemicals · first written behind Lady Yasso at 23:00, struck: "will decide in morning — require flood tide"; written again at the foot, "any side" · about 08:30, est'],
  ['09:00', 'OUT', 'Xena', 'OJ-1 → OTB', 'Deepak', '12-26 09:00', 'CDSBO · "RT" · DPR: completed 04:00'],
  ['o/c', 'IN', 'Bristol Trader', 'OTB → OJ-1', 'Deepak', '12-26 11:15', 'CDSBO · "FLOOD" · behind Xena · est']]]
B.s = B.s[:a] + " " + js(E25) + "," + B.s[e:]
E26 = ['HM SIGNAL 26 Dec day sheet (disp 08:48, amended 10:35) — Vishva Vijay out, CSSC CAPE TOWN in at CJ-8; Darya Tiana out, EVA SHANGHAI in at CJ-7; Haje Nafela warps. The first issue (08:48) had the warping alone. Planned hours', [
  ['10:30', 'WARP', 'Haje Nafela', 'CJ-6 · 40½–48 → 39½–47', 'Sachin', '12-26 10:30', 'rice bags · to make room for Eva Shanghai and CSSC Cape Town'],
  ['12:30', 'IN', 'Eva Shanghai', 'OTB → CJ-7 · 48–55½', 'Karan', '12-26 14:45', 'rice bags · "SR NO.7" on programme 26.12 · 12:30 is the pilot\'s hour; Darya Tiana leaves the berth at 13:30 → alongside about 14:45, est'],
  ['13:00', 'OUT', 'Vishva Vijay', 'CJ-8 · 58–67¾ → OTB', 'Bali', '12-26 13:00', 'steam coal · "RT" · programme 26.12 had 14:00'],
  ['13:30', 'OUT', 'Darya Tiana', 'CJ-7 · 50–57 → OTB', 'Sandeep', '12-26 13:30', 'millscale · programme 26.12 had 15:00'],
  ['o/c', 'IN', 'CSSC Cape Town', 'OTB → CJ-8 · 56¾–67¼', 'Bali', '12-26 15:15', 'US steam coal · "HP (49.5K)" on programme 26.12 · written "CSCC CAPETOWN" · alongside about 15:15, est'],
  ['o/c', 'IN', 'Muara', 'OTB → CJ-12 · 102–109½', 'Sandeep', '12-26 15:45', 'container · "FLOOD" · est']]]
B.s = B.s[:a] + " " + js(E26) + ",\n" + B.s[a:]

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Spica Eternity', [("comm:'12-21 23:15',", "comm:'12-21 23:15',done:'12-25 09:40',")], D + ": COMPLETED 09:40, LEFT THE BERTH 12:50 on 25 Dec — 249,742 pcs / 35,980 CBM")
tl('Sarocha Naree', [("etb:'12-26',", "etb:'12-26',comm:'12-26 04:50',")], D + ": MADE FAST 02:50, commenced 04:50 on 26 Dec at CJ-5 (29¾–38½) · 1,001 pcs / 248 CBM off by 07:00 on 8 hooks; 40,111 CBM left · stevedore Mihir & Co. · " + L + ": SAAGAR · norm 4,000 · ETC 5 Jan 06:59")
tl('Singan', [("etb:'12-25',", "etb:'12-25',comm:'12-25 17:50',")], D + ": MADE FAST 15:24, commenced 17:50 on 25 Dec at CJ-15A · 19,641 pcs / 2,107 CBM off by 07:00 on 26 Dec on 8 hooks; 30,552 CBM left · " + L + ": SAAGAR · norm 4,000 · ETC 2 Jan 21:21")
tl('Orient Glory', [], D + ": 18,530 pcs / 5,892 CBM in 24 h on 12 hooks; 15,449 CBM off in all (berth and barge), 16,706 left → about 03:05 on 29 Dec at this rate · " + L + ": ETC 28 Dec 16:34")
tl('Bell Bay', [], L + ": NOW SGR 1 · GEN 4 · \"SR NO.7\" — the only log vessel waiting and ready; both SAAGAR places are taken (Sarocha Naree CJ-5 to 5 Jan, Singan CJ-15A to 2 Jan). Not in the firm call for 26 Dec")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 26.12 (no DPR came for 25.12), the signal sheets to the day sheet of 26 Dec (disp 10:35), list 26.12 and programme 26.12',", ln); assert 'list 26.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg158_liq.py').read())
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
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
TN = ' · DPA TRADE NOTICE 3246 of 24.12.2026: OJ-3 IS WITHDRAWN FROM 28 TO 30 DEC for Phase-II pipeline revamping, after the working vessel sails'
BER = [
 {'b': 'OJ-1', 'prev': prev('Xena', 'CDSBO', 18500, 'Interocean', '12-26 09:00', D + ': COMPLETED 04:00 on 26 Dec — 18,500 MT, 4,160 of it in the last day; no leaving hour printed · ' + SE + ': OUT 09:00 · "RT" · pilot Deepak — the signal hour'),
  'now': now('Bristol Trader', 'CDSBO', 10420, 179.5, '12-26 11:15', 'Interocean', SE + ': IN on completion · OTB → OJ-1 · "FLOOD" · pilot Deepak — behind Xena (out 09:00), alongside about 11:15 on 26 Dec, est · ' + L + ': "B\'TODAY" at OJ-1 · reported 14 Dec, ready from 15 Dec', est=True)},
 {'b': 'OJ-2', 'prev': prev('Bow Lynx', 'Chemicals', 2990, 'GAC Shg', '12-25 03:00', 'HM SIGNAL 24 Dec evening amendment, last issue: OUT 03:00 on 25 Dec · pilot G. Raj — the signal hour (no DPR came for 25 Dec)'),
  'now': now('Bangkok Chemi', 'Benzene (export) + chemicals (import)', 7779, 134.16, '12-25 05:30', 'GAC Shg', D + ': export benzene 4,848 MT — commenced 08:30 on 25 Dec, COMPLETED 03:00 on 26 Dec · import chemicals: commenced 04:15 on 26 Dec, 760 MT off by 07:00, 2,171 left · ' + L + ': MADE FAST 05:30 on 25 Dec · import 2,931 MT · norm 225 · ETC 26 Dec 19:55', '225', '12-26 19:55')},
 {'b': 'OJ-3', 'prev': prev('Stolt Breland', 'Chemicals (export)', 7070, 'JM Baxi', '12-25 15:40', D + ': COMPLETED 12:50, left the berth 15:40 on 25 Dec — 7,070 MT loaded', ie='EXP'),
  'now': now('Mistral Wind', 'Chemicals', 7000, 179.99, '12-25 17:24', 'JM Baxi', D + ': MADE FAST 17:24, commenced 19:24 on 25 Dec · 5,358 MT off by 07:00 on 26 Dec; 1,642 left · ' + L + ': norm 360 · ETC 26 Dec 16:50' + TN, '360', '12-26 16:50')},
 {'b': 'OJ-4', 'prev': prev('Bow Neon', 'Chemicals', 11373, 'GAC Shg', '12-25 19:25', D + ': COMPLETED 17:18, left the berth 19:25 on 25 Dec — 11,373 MT'),
  'now': now('Aurelian', 'Chemicals (export)', 19000, 145.53, '12-25 22:54', 'Atlantic Shg', D + ': MADE FAST 22:54 on 25 Dec, commenced 01:45 on 26 Dec · 2,116 MT loaded by 07:00; 16,884 to load · ' + L + ': norm 475 · ETC 27 Dec 18:54', '475', '12-27 18:54', ie='EXP')},
 {'b': 'OJ-5', 'prev': prev('Lady Yasso', 'CSFO / CDSBO (export)', 7994, 'Interocean', '12-26 06:25', D + ': COMPLETED 23:50 on 25 Dec, left the berth 06:25 on 26 Dec — 7,994 MT loaded · ' + SE + ': OUT re-timed from 23:00 to 05:30, pilot Verma', ie='EXP'),
  'now': now('Vari Trader', 'Chemicals', 2829, 145.53, '12-26 08:30', 'GAC Shg', SE + ': IN on completion · OTB → OJ-5 · pilot Deepak · "any side" — first written behind Lady Yasso at 23:00 and struck ("will decide in morning — require flood tide"), then written again at the foot of the sheet; alongside about 08:30 on 26 Dec, est · ' + D + ': "BERTHING TODAY" · ' + L + ': "B\'TODAY" at OJ-5 · "OJ 2,3,4 PROV 5"', est=True)},
 {'b': 'OJ-6', 'prev': prev('Culture', 'VLSFO (export)', 30000, 'Malara', '12-26 04:10', D + ': COMPLETED 02:10, left the berth 04:10 on 26 Dec — 30,000 MT loaded, 12,709 of it in the last day', ie='EXP'), 'now': None},
 {'b': 'OJ-7', 'prev': prev('Seaconger', 'CPO', 30000, 'James Mackintosh', '12-25 23:30', D + ': COMPLETED 20:48, left the berth 23:30 on 25 Dec — 30,000 MT'),
  'now': now('Esteem Houston', 'CPO', 40012, 183.06, '12-26 03:12', 'Marine Links', D + ': MADE FAST 03:12 on 26 Dec, not commenced by 07:00 · 40,012 MT to discharge · ' + L + ': norm 650 · ETC 28 Dec 22:45', '650', '12-28 22:45')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("LIST 26.12, DPR 26.12 and the signal sheets: OJ-1 Xena completed 04:00, OUT 09:00 → BRISTOL TRADER (alongside about 11:15, est) · OJ-5 Lady Yasso left 06:25 → VARI TRADER (\"berthing today\"; she waited for the flood tide) · OJ-6 Culture left 04:10 — VACANT, nobody named · OJ-7 Seaconger left 23:30 on 25 Dec → ESTEEM HOUSTON made fast 03:12 · OJ-4 Bow Neon left 19:25 on 25 Dec → AURELIAN made fast 22:54 · OJ-3 Stolt Breland left 15:40 on 25 Dec → MISTRAL WIND made fast 17:24, ETC 16:50 on 26 Dec · TRADE NOTICE 3246: OJ-3 WITHDRAWN 28 to 30 DEC (Phase-II pipeline revamping), after the working vessel sails")
  + "',src:'DPA berthing list 26.12.26 · DPR 26.12 (0700) · HM signal 25 Dec evening sheet (last issue) and 26 Dec day sheet · programme 26.12',asOf:'12-26 10:59',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL' and "B'TODAY" not in r[21].upper() and not r[0].startswith('*')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT') if not r[0].startswith('*')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
TB = [
 "{b:'TT-1',n:'Mandarin Kaohsiung',c:'Sugar in bulk',q:78210,u:'MT',ie:'IMP',loa:229,f:'12-25 03:18',ag:'Gautam Freight',prev:'vacant before her',next:'nobody named',note:'" + q(D + ": MADE FAST 03:18, commenced 10:15 on 25 Dec · 6,750 MT off by 07:00 on 26 Dec; 71,460 left. " + L + ": at TT-1.") + "'}",
 "{b:'TT-3',n:'Star Altair',c:'Coal',q:78611,u:'MT',ie:'IMP',loa:229,f:'12-23 13:30',ag:'Taurus',prev:'Marina (coal 82,762 MT) — completed 05:00, left TT-3 at 11:16 on 23 Dec',next:'Pan Bicorn — waiting and ready from 20:30 on 25 Dec, remark \"TT-03\"',note:'" + q(D + ": 21,094 MT in 24 h; 57,900 off, 20,711 left → done about 06:35 on 27 Dec at this rate.") + "'}",
]
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 26.12.26 and DPR 26.12: MANDARIN KAOHSIUNG (sugar in bulk 78,210 MT) at TT-1 since 03:18 on 25 Dec, 71,460 MT left · STAR ALTAIR (coal 78,611 MT) at TT-3, 20,711 MT left — about 06:35 on 27 Dec at her rate · STAR NORITA (petcoke 55,947 MT) completed 19:00 on 25 Dec and left TT-4 at 03:15 on 26 Dec — TT-4 and TT-2 vacant · waiting: PAN BICORN (coal 77,425 MT, 14.48 m) reported and ready 20:30 on 25 Dec, \"TT-03\" · due: DL Dahlia (sugar in bulk, 28 Dec 05:00), Chang Chang Dong Hai (DAP, 30 Dec), NVL Jupiter (coal, 31 Dec)") + "',\n berths:[\n  "
  + ",\n  ".join(TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
for o, n in (("'Dl Dahlia'", "'DL Dahlia'"), ("'Sk Catalonia'", "'SK Catalonia'"), ("'Jbu Opal'", "'JBU Opal'")):
    assert B.s.count(o) >= 1, o; B.s = B.s.replace(o, n)
B.save(); print('saved 158d')
