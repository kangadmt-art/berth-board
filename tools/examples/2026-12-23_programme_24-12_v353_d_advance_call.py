#!/usr/bin/env python3
# apply150d — v353 part 4: the ADVANCE CALL for the meeting of 24 Dec (sent to Mihir at 18:29 on 23 Dec), W notes, the evening signal sheet of 23 Dec (disp 14:08),
# timber notes, oil jetties and Tuna from programme 24.12 and the revised list, two new open questions.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 24.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 23.12 (revised)'; D = 'DPR 23.12'; P = 'PROGRAMME 24.12'; SE = 'HM SIGNAL 23 Dec evening sheet (disp 14:08)'; SD = 'HM SIGNAL 23 Dec day sheet (disp 06:30 to 10:55)'

# ---------------- meeting log: the advance call for the meeting of 24 Dec ----------------
ML = {'d': '12-24', 'at': '12-23 18:29', 'basis': 'ADVANCE CALL — programme 24.12 + list 23.12 as revised after the meeting + the evening signal sheet of 23 Dec (disp 14:08) + DPR 23.12; sent to Mihir at 18:29 on 23 Dec. To be made firm when list 24.12 and DPR 24.12 come.', 'prog': '',
      'call': [['Haj Ali', '2'], ['CSSC Cape Town', '7'], ['Sarocha Naree', '1']], 'got': [],
      'note': "ADVANCE CALL SENT 18:29 on 23 Dec — three berths, with the odds told to Mihir: "
              "(1) HAJ ALI → CJ-2 behind Marina L — GEN 1, \"2SC\". About 75 %. Marina L had 3,787 MT left at 07:00 on 23 Dec; she was not declared on 23 Dec, so this is called likely, not sure. "
              "(2) CSSC CAPE TOWN → CJ-6 and CJ-7 TOGETHER (counted right at either number) — 254 m, so she needs two berths side by side; HP 1 · SGR 4 · \"30K,25K,SR NO7.\"; her remark on the revised list of 22 Dec read \"CJ 06 TO 8\". Both berths must come free: Yasa Mimosa (about 15:00 on 24 Dec at her rate; list ETC 26 Dec 12:35) and Amalfi (about 18:30 on 24 Dec at her rate; list ETC 25 Dec 09:12). About 50 %. IF ONLY CJ-7 COMES FREE: Kypros Bravery (225 m, HP Y, \"30K/25K/8K.SR NO.7.CJ 07 TO 09\", due 22:00 on 23 Dec). "
              "(3) SAROCHA NAREE → CJ-1 behind Zhe Hai 1, IF Zhe Hai 1 is declared (about 22:55 on 24 Dec at her rate; list ETC 25 Dec 05:01) — SGR 1 · \"SR NO 7\"; on tidal benefit (the team, 23 Dec). About 40 %. The 6.5K / 8K line stands at that berth too: Eva Shanghai (rank 1, rice bags 50,700 MT for export, 200 m) and Ri Yun (Y, scrap, due 22:00 on 23 Dec). "
              "THE KNOT, told to Mihir: Darya Tiana cannot finish at CJ-4 (sailing draught 13.53 m; the team: the balance is loaded at CJ-7 or 8). At 25,000 a day she may reach the berth's draught on the night of 24 Dec, and her shift to CJ-7 would collide with CSSC Cape Town or Kypros Bravery. The papers do not show whom the port puts first. "
              "CJ-5: not called. If Lanna Naree is declared it goes to SATURN J (rice 32,500 MT, reported 23 Nov, made ready at the meeting of 23 Dec — she stands before Sarocha Naree on the General line), not to Sarocha Naree. "
              "THE ENGINE: Haj Ali CJ-2 · Saturn J CJ-5 · Manami Coral CJ-6 · Kypros Bravery CJ-7 · Sarocha Naree CJ-1. It differs at CJ-6 / 7 because it does not plan a two-berth call for a vessel over 235 m; Manami Coral (\"Not responded\") at CJ-6 is not believed. "
              "DECLARE: Marina L, Yasa Mimosa, Amalfi, Zhe Hai 1. MAY: Lanna Naree (rice 1,950 MT and project cargo 1,775 MT left at 07:00 on 23 Dec). NOT: Spica Eternity (about 18:05 on 25 Dec, the window's end), Predator, Darya Tiana at CJ-4, El Matador, V Pacific, Nesreena, Rider, Orient Glory, Vishva Vijay. "
              "HP BID: CSSC Cape Town (HP 1) and Kypros Bravery — no HP vessel is alongside since Alisios left at 17:45 on 23 Dec. 30K / 25K: the same two. NORM + 15 %: Sarocha Naree, Eva Shanghai, Singan, Bell Bay, Ri Yun, Lolo Gate (at midstream). MAY SAY NO: Manami Coral (\"Not responded\"). To be scored against programme 25.12."}
k = "\n {d:'12-23',at:'12-23 12:33',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; B.s = B.s[:a] + " " + js(ML) + ",\n" + B.s[a:]
B.wrow('Haj Ali', q('ADVANCE CALL for the meeting of 24 Dec (sent 18:29 on 23 Dec): CJ-2 behind Marina L — about 75 %'))
B.wrow('CSSC Cape Town', q('ADVANCE CALL for the meeting of 24 Dec (sent 18:29 on 23 Dec): CJ-6 and CJ-7 together, behind Yasa Mimosa and Amalfi — 254 m needs two berths side by side; about 50 %. THE ENGINE DOES NOT SEAT HER: it does not plan a two-berth call'))
B.wrow('Kypros Bravery', q('NOT in the advance call for 24 Dec: CJ-7 is hers only if CJ-6 does not come free with it (then CSSC Cape Town, 254 m, cannot fit) — the engine has her at CJ-7'))
B.wrow('Sarocha Naree', q('ADVANCE CALL for the meeting of 24 Dec (sent 18:29 on 23 Dec): CJ-1 behind Zhe Hai 1, IF Zhe Hai 1 is declared — about 40 %. CJ-5 is no longer called for her: Saturn J, reported 23 Nov and made ready on 23 Dec, stands before her on the General line'))
B.wrow('Eva Shanghai', q('NOT in the advance call for 24 Dec: 6.5K / 8K rank 1, and the 6.5K place opens when Zhe Hai 1 leaves CJ-1 — but the board is not sure a 200 m vessel loading 50,700 MT takes a 10.5 m berth'))
B.wrow('Manami Coral', q('NOT in the advance call for 24 Dec: the engine has her at CJ-6 at 20:00 on 24 Dec in the vacant HP place — not believed; "Not responded"'))
B.wrow('Singan', q('NOT in the advance call for 24 Dec: Sarocha Naree, SGR 1, stands before her at every log berth now'))

# ---------------- signal sheet ----------------
k = "\n ['HM SIGNAL 23 Dec day sheet (disp 06:30 to 10:55) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1
E23 = [SE + ' — Alisios out and VISHVA VIJAY in at CJ-8, Bos Costa out and ORIENT GLORY in at CJ-15, TCI Express out. Planned hours; the real ones come with DPR 24.12', [
  ['17:45', 'OUT', 'Alisios', 'CJ-8 · 58–67¾ → OTB', 'G. Raj', '12-23 17:45', 'coal · HP · the programme hour · the sheet writes her panels "58–61¾"'],
  ['20:30', 'OUT', 'Bos Costa', 'CJ-15 · 143–155¼ → OTB', 'G. Raj', '12-23 20:30', 'rice in bags · programme 23.12 had 16:00'],
  ['o/c', 'IN', 'Orient Glory', 'OTB → CJ-15 · 143–155¼', 'G. Raj', '12-23 22:45', 'JAS pine logs · "BIT (6.5K)" on programme 23.12 · behind Bos Costa (out 20:30) — est'],
  ['23:15', 'IN', 'Vishva Vijay', 'OTB → CJ-8 · 58–67¾', 'Verma', '12-24 01:30', 'steam coal · "CSTL (25K)" on programme 23.12 · alongside about 01:30 on 24 Dec — est'],
  ['01:30', 'OUT', 'TCI Express', 'CJ-11 · 87–95 → OTB', 'Sachin', '12-24 01:30', 'container · the hour of programme 24.12 ("NIGHT SAILING")']]]
B.s = B.s[:a] + " " + js(E23) + ",\n" + B.s[a:]

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Orient Glory', [], SE + ": IN on completion · OTB → CJ-15 · 143–155¼ · behind Bos Costa, who goes out at 20:30 → alongside about 22:45 on 23 Dec, est")
tl('Sarocha Naree', [], "ADVANCE CALL for the meeting of 24 Dec (sent 18:29 on 23 Dec): CJ-1 behind Zhe Hai 1 if Zhe Hai 1 is declared — about 40 % · " + P + ": not berthed — the programme prints no cargo-jetty movement")
tl('Singan', [], P + ": not berthed — the programme prints no cargo-jetty movement · not in the advance call for 24 Dec")
tl('Zhe Hai 1', [], P + ": not printed outward — expected to be declared at the meeting of 24 Dec (about 22:55 on 24 Dec at her rate; list ETC 25 Dec 05:01)")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 23.12 and DPR 22.12, the signal sheets to the evening sheet of 23 Dec, list 23.12 (revised) and programme 24.12',", ln); assert 'programme 24.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg150_liq.py').read())
def part(name):
    for x in ow + oe:
        if x['n'].upper().replace(' (LPG/C)', '') == name.upper(): return x
    B.die('not on the list: ' + name + ' — ' + ', '.join(x['n'] for x in ow[:40]))
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
def nxt(name, how, show=None):
    x = part(name); return {'n': show or x['n'], 'rank': x.get('rank', ''), 'c': x['c'], 'q': x['q'], 'u': 'MT', 'ag': x['ag'], 'how': how + ' · ' + x['rem']}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chem Star', 'CPO', 10500, 'Scorpio', '12-23 11:00', D + ': COMPLETED 07:24 on 23 Dec — 10,500 MT · ' + SD + ': OUT 11:00 · pilot Pathak (the signal hour)'),
  'now': now('Xena', 'CDSBO', 18500, 144.09, '12-23 12:45', 'Interocean', SD + ': IN 09:00 · OTB → OJ-1 · pilot Deepak · "FLOOD" — behind Chem Star (out 11:00), alongside about 12:45 on 23 Dec, est · ' + L + ': "B\'TODAY" at OJ-1 · norm 300', '300', est=True)},
 {'b': 'OJ-2', 'prev': prev('Hanyu Freesia', 'Chemicals', 4620, 'GAC Shg', '12-23 08:00', D + ': made fast 12:45, commenced 14:50 on 22 Dec, COMPLETED 03:45 on 23 Dec — 4,620 MT · ' + SD + ': OUT 08:00 "RT" · pilot Yadav (the signal hour)'),
  'now': now('Stolt Sequoia', 'Chemicals', 8071, 183.1, '12-23 10:15', 'JM Baxi', SD + ': IN on completion · OTB → OJ-2 · pilot Yadav — behind Hanyu Freesia (out 08:00), alongside about 10:15 on 23 Dec, est · ' + L + ': "B\'TODAY" at OJ-2 · norm 360', '360', est=True),
  'out': '12-24 14:00', 'outBy': P + ': OUT 24 Dec 14:00 · draft 6.9 m', 'next': nxt('Bow Lyxn', P + ': IN at OJ-2 behind Stolt Sequoia (the list spells her "BOW LYXN")', 'Bow Lynx')},
 {'b': 'OJ-3', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-22 23:15', D + ': COMPLETED 19:24, left the berth 23:15 on 22 Dec — 44,000 MT; to the anchorage on her agent\'s request'),
  'now': now('Golden Cygnus', 'NLDFA', 6644, 120, '12-23 02:36', 'Dirgh', D + ': MADE FAST 02:36, commenced 05:06 on 23 Dec · 250 MT off by 07:00; 6,394 left · ' + L + ': norm 225 · ETC 24 Dec 12:07', '225', '12-24 12:07'),
  'out': '12-24 13:00', 'outBy': P + ': OUT 24 Dec 13:00 · draft 4.8 m', 'next': nxt('Stolt Breland', P + ': IN at OJ-3 behind Golden Cygnus')},
 {'b': 'OJ-4', 'prev': prev('SK Catalonia', 'Chemicals', 16433, 'GAC Shg', '12-23 06:00', D + ': work stopped 06:00 on 23 Dec — 15,933 MT off, 500 MT left on board · HM SIGNAL 22 Dec night amendment sheet (disp 21:30): OUT 06:00 · pilot Sachin (the signal hour)'),
  'now': now('Marvels', 'MS / HSD', 30000, 179.9, '12-23 07:48', 'Atlantic Shg', L + ': MADE FAST 07:48 on 23 Dec · norm 550 · ETC 25 Dec 18:20 (the morning list had no hours; the board had put about 08:15)', '550', '12-25 18:20'),
  'out': '12-24 14:48', 'outBy': P + ': OUT 24 Dec 14:48 · draft 9.3 m · "SHIFTING TO OTB ON AGENT REQ." — a day before her list ETC', 'next': nxt('Bow Neon', P + ': IN at OJ-4 behind Marvels')},
 {'b': 'OJ-5', 'prev': prev('Fareeda 5', 'Chemicals', 6221, 'V-Ocean', '12-23 14:00', D + ': made fast 11:00, commenced 13:36 on 22 Dec; 3,201 MT left at 07:00 on 23 Dec · ' + SD + ': OUT 14:00 "RT" · pilot Bali (the signal hour)'),
  'now': now('Lady Yasso', 'CSFO / CDSBO', 8020, 127.2, '12-23 18:00', 'Interocean', L + ': "OJ 5 (FOR EXPORT) B\'TODAY" — behind Fareeda 5 (out 14:00 on 23 Dec); no hour is printed and she is on no signal sheet yet, so the evening of 23 Dec is the board\'s guess · export · reported 08:42 on 17 Dec · rank 3E', est=True, ie='EXP')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31846, 'Victory Shg', '12-22 06:35', 'DPR 22.12: COMPLETED 01:06, left the berth 06:35 on 22 Dec — 31,846 MT'),
  'now': now('Kashi', 'MS', 21000, 183, '12-22 10:00', 'Atlantic Shg', D + ': MADE FAST 10:00, commenced 12:00 on 22 Dec · 12,674 MT off by 07:00 on 23 Dec; 8,326 left → about 19:30 on 23 Dec at this rate · ' + L + ': no ETC printed'),
  'out': '12-24 03:00', 'outBy': P + ': OUT 24 Dec 03:00 · draft 9 m · "NIGHT SAILING"', 'next': nxt('Culture', P + ': IN at OJ-6 behind Kashi · "NIGHT STARBOARD"')},
 {'b': 'OJ-7', 'prev': prev('Elora 1', 'CPO', 24999, 'Atlantic Shg', '12-23 12:00', D + ': 6,700 MT in 24 h; 17,299 off, 7,700 MT still on board at 07:00 on 23 Dec · ' + SD + ': OUT 12:00 · pilot Omesh (the signal hour)'),
  'now': now('Seaconger', 'CPO', 30000, 177.75, '12-23 14:00', 'James Mackintosh', SD + ': IN 10:00 · OTB → OJ-7 · pilot Bali · "FLOOD" — behind Elora 1 (out 12:00), alongside about 14:00 on 23 Dec, est · ' + L + ': "B\'TODAY" at OJ-7 · norm 650 · waiting since 27 Nov', '650', est=True)},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')} | {'BOW LYXN'}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 24.12: OJ-6 Kashi OUT 03:00 → CULTURE · OJ-3 Golden Cygnus OUT 13:00 → STOLT BRELAND · OJ-2 Stolt Sequoia OUT 14:00 → BOW LYNX · OJ-4 Marvels OUT 14:48 (to OTB on agent's request) → BOW NEON · OJ-5 Fareeda 5 left at 14:00 on 23 Dec → LADY YASSO (\"B'TODAY\", no hour yet) · OJ-1 Xena and OJ-7 Seaconger stay · waiting and expected lines from list 23.12 as revised")
  + "',src:'programme 24.12 · DPA berthing list 23.12.26 (revised) · DPR 23.12 (0700) · HM signal sheets to the evening sheet of 23 Dec (disp 1408)',asOf:'12-23 18:16',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL' and "B'TODAY" not in r[21].upper() and not r[0].startswith('*')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};"); old = B.s[a:e]
i = old.index("\n berths:["); j = old.index("\n wait:[")
B.s = B.s[:a] + ("const TUNA={src:'" + q("PROGRAMME 24.12: MANDARIN KAOHSIUNG (sugar in bulk 78,210 MT) to TT-1 on arrival — ETA 12:00 on 24 Dec, arrival draft 14.10 m · list 23.12 (revised) and DPR 23.12: STAR ALTAIR (coal 78,611 MT) berths at TT-3 today behind Marina · STAR NORITA (petcoke) at TT-4, 38,867 MT left at 07:00 on 23 Dec · TT-1 and TT-2 vacant · due after her: Pan Bicorn (coal, now 77,425 MT, 25 Dec), DL Dahlia (sugar in bulk, 28 Dec)") + "',"
  + old[i:j] + "\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
B.s = B.s.replace("'Dl Dahlia'", "'DL Dahlia'")

# ---------------- two new open questions ----------------
def row(d, ask, v, exp, act, why, fix):
    return "{d:'" + q(d) + "',ask:'" + q(ask) + "',who:'the team',v:'" + q(v) + "',exp:'" + q(exp) + "',act:'" + q(act) + "',why:'" + q(why) + "',fix:'" + q(fix) + "',st:'open'},"
N1 = row("23 Dec · Marina L not declared", "Marina L (CJ-2, rice bags) had 3,787 MT left at 07:00 on 23 Dec and a list ETC of 09:21 on 24 Dec, yet programme 24.12 does not print her outward. Why was she not declared at the meeting of 23 Dec — cargo not yet at the berth, documents, or does an export bag vessel declare only when loading is over?",
         "Whether a vessel with under a day's work left can be counted on to be declared.",
         "The board called her declared and Haj Ali at CJ-2 behind her — \"the sure one\" of the firm call of 23 Dec.",
         "Programme 24.12 prints no cargo-jetty movement at all; the firm call scored 0 of 2.",
         "Lanna Naree, the other export rice vessel, has also stayed past her list ETC at meeting after meeting.",
         "Until answered: a berth that hangs on an export bag vessel being declared is called \"likely\", never \"sure\".")
N2 = row("23 Dec · CJ-6 and CJ-7 on 24 Dec: CSSC Cape Town or Darya Tiana's shift", "When CJ-6 and CJ-7 fall vacant together (Yasa Mimosa and Amalfi), who gets them: CSSC Cape Town (254 m, HP 1 · SGR 4 · \"30K,25K\"), who needs two berths side by side, or Darya Tiana, who must shift from CJ-4 to CJ-7 or 8 for her balance? Is a shift for draught given ahead of a waiting vessel?",
         "The order between a working vessel's shift for draught and a waiting vessel's turn.",
         "The board calls CSSC Cape Town at CJ-6 / 7 for the meeting of 24 Dec, at about 50 %.",
         "Not known yet — programme 25.12 will show.",
         "Darya Tiana cannot finish at CJ-4 (sailing draught 13.53 m); CJ-8 is taken by Vishva Vijay to about 27 Dec.",
         "The engine does not plan a two-berth call for a vessel over 235 m, and does not plan Darya Tiana's shift. Both are called by hand until the rule is known.")
B.rep("const LEARN=[\n", "const LEARN=[\n " + N1 + "\n " + N2 + "\n")
B.save(); print('saved 150d')
