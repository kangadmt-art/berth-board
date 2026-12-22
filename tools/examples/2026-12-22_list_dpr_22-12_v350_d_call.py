#!/usr/bin/env python3
# apply147d — v350 part 4: the FIRM CALL for the meeting of 22 Dec (sent to Mihir at 10:08 on 22 Dec, before the meeting), W notes, the signal sheets
# (21 Dec evening sheet, later issues; 22 Dec day sheet), timber notes, oil jetties and Tuna from list 22.12 / DPR 22.12.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 22.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 22.12'; D = 'DPR 22.12'; P = 'PROGRAMME 22.12'; SE = 'HM SIGNAL 21 Dec evening sheet (disp 16:50, 19:50)'; SD = 'HM SIGNAL 22 Dec day sheet (disp 06:40)'

# ---------------- meeting log: the firm call replaces the advance call ----------------
ML = {'d': '12-22', 'at': '12-22 10:08', 'basis': 'FIRM CALL — list 22.12 + DPR 22.12 + the signal sheets to the day sheet of 22 Dec (disp 06:40); sent to Mihir at 10:08 on 22 Dec, before the meeting. The board\'s judgment on top of the engine. It replaces the advance call sent at 18:04 on 21 Dec', 'prog': '',
      'call': [['Vishva Vijay', '8'], ['Orient Glory', '15']], 'got': [],
      'note': "FIRM CALL SENT 10:08 on 22 Dec — two berths: (1) VISHVA VIJAY → CJ-8 on HP (41.5K) behind Alisios (list ETC 03:14, DPR rate about 09:35 on 23 Dec) — steam coal 73,494 MT, 13.9 m, reported and ready 01:00 on 22 Dec; the ONLY vessel with an HP rank on list 22.12 (HP 1) — CSSC Cape Town's HP mark is gone (SGR 6 · GEN 10). "
              "(2) ORIENT GLORY → CJ-15 behind Bos Costa (DPR rate about 08:30, list ETC 13:46 on 23 Dec) — logs 32,155 CBM, 8K/6.5K rank 1, arrived 21:57 on 21 Dec; the 6.5K place is held by Zhe Hai 1, so she comes through the vacant Bitumen place (Circular 5237: the senior break-bulk vessel of the 6.5K line), which stands above General and Sr. No. 7. "
              "THE ENGINE gives THE SAME TWO BERTHS once its length check is put right: Vishva Vijay at CJ-8 as a 30K/25K quote in the vacant Coastal place (it never names the winner of an HP bid, rule 36), Orient Glory at CJ-15 through the Bitumen place. Whether she is printed \"HP (41.5K)\" or a 30K/25K quote, the berth is the same. "
              "A MISTAKE OF THE BOARD, CORRECTED AT 10:12: the first run had Orient Glory at CJ-8 and Sarocha Naree at CJ-15, because the board measured the clear run at CJ-8 as too short for a 229 m vessel — although Alisios, 229.2 m, lies there now. That was told to Mihir at 10:08 as \"the engine's version\" and corrected in a second message; the tolerance on the measured run is now 1.20 (was 1.10). "
              "NOT IN THE CALL: Nesreena → CJ-13 — only if Topaz Tobol is declared (406 MT left at 07:00; at the DPR pace about 23:00 on 23 Dec); CJ-5 — Lanna Naree has 1,810 MT of project cargo left (list ETC 19:50 on 23 Dec, after 18:00); CJ-3 — the gap Kadhim leaves (5 panels) is too short for Haj Ali (113 m, \"2SC\"). "
              "DECLARE: Alisios, Bos Costa. NOT: Lanna Naree, Topaz Tobol, Marina L, Zhe Hai 1, Spica Eternity, Amalfi, Yasa Mimosa, El Matador, Predator, Rider. TB Pisces is already printed out at 17:00 on 22 Dec; Kadhim goes to the anchorage on her agent's account. "
              "HP: Vishva Vijay alone. 30K/25K OR NORM + 15 %: Vishva Vijay, Sarocha Naree, Eva Shanghai, Nesreena, Singan, Bell Bay, Orient Glory. DECLINE: none expected. "
              "THE ADVANCE CALL (sent 18:04 on 21 Dec) was Vishva Vijay CJ-8 · Orient Glory CJ-5 · Sarocha Naree CJ-15 · Nesreena CJ-13. Three changes: CJ-5 fell out (Lanna Naree's project cargo); Sarocha Naree fell out (with HP at CJ-8, the 6.5K line takes CJ-15 ahead of Sr. No. 7); Nesreena went down to \"only if\". To be scored against programme 23.12."}
k = "\n {d:'12-22',at:'12-21 18:04',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); B.s = B.s[:a] + " " + js(ML) + "," + B.s[e:]
B.wrow('Vishva Vijay', q('FIRM CALL for the meeting of 22 Dec (sent 10:08): CJ-8 behind Alisios, 23 Dec — on HP (41.5K), or as a 30K/25K quote in the vacant Coastal place; the berth is the same'))
B.wrow('Orient Glory', q('FIRM CALL for the meeting of 22 Dec (sent 10:08): CJ-15 behind Bos Costa, 23 Dec — 6.5K line through the vacant Bitumen place'))
B.wrow('Sarocha Naree', q('NOT in the firm call of 22 Dec: CJ-8 is called for Vishva Vijay (HP or a quote) and the 6.5K line (Orient Glory) takes CJ-15 ahead of Sr. No. 7. Only if Vishva Vijay is not berthed at all does a berth come to her in this window'))
B.wrow('Nesreena', q('NOT in the firm call of 22 Dec: CJ-13 only if Topaz Tobol is declared'))

# ---------------- signal sheets ----------------
k = "\n ['HM SIGNAL 21 Dec evening sheet (disp 16:50) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a)
EV = ['HM SIGNAL 21 Dec evening sheet (disp 16:50, amended 19:50) — the berths of programme 22.12: Manali out, Amalfi in at CJ-7, Yasa Mimosa in at CJ-6; Pioneer Harmony out and Spica Eternity in at CJ-15A; V Pacific and Lanna Naree warped. The later issues change pilots and add Diwakar out and Kashi in at OJ-6. Real hours from DPR 22.12', [
  ['19:00', 'OUT', 'Pioneer Harmony', 'CJ-15A · 162½–171¼ → OTB', 'G. Raj', '12-21 19:10', 'clay & feldspar · "RT" · DPR 22.12: completed 13:30, left 19:10'],
  ['o/c', 'IN', 'Spica Eternity', 'OTB → CJ-15A · 161¾–171¾', 'G. Raj', '12-21 21:24', 'pine logs · SAAGAR · DPR 22.12: made fast 21:24, commenced 23:15'],
  ['22:30', 'IN', 'Blue Aster', 'OTB → CJ-11 · 88–94¼', 'G. Raj', '12-22 00:55', 'container · "SPEED 7.0 KTS" · "STBD SIDE ANCHOR MISSING, SUB TO APPROVAL" · "FLOOD" · pilot launch 00:05 · DPR 22.12: made fast 00:55'],
  ['17:45', 'WARP', 'V Pacific', 'CJ-4 · 22¼–30½ → 21¾–30', 'Sachin', '12-21 17:45', 'rice in bags · "RT" · programme 22.12: night warping at panels'],
  ['o/c', 'WARP', 'Lanna Naree', 'CJ-5 · 31½–39½ → 31–39', 'Sachin', '12-21 18:30', 'rice in bags · programme 22.12: night warping at panels — est'],
  ['23:53', 'OUT', 'UAFL Liberty', 'CJ-11 · 87–95 → OTB', 'Karan', '12-22 00:08', 'container · "STBD SIDE GYRO REPEATER NOT WORKING" · pilot first Karan, then Verma, then Karan · DPR 22.12: completed 23:32, left 00:08'],
  ['23:15', 'IN', 'Amalfi', 'OTB → CJ-7 · 49–57', 'Karan', '12-22 01:45', 'coal · "SGR" on programme 22.12 · first "o/c", then 23:00, then 23:15 · DPR 22.12: made fast 01:45, commenced 02:40'],
  ['23:50', 'OUT', 'Manali', 'CJ-7 · 51¼–57 → OTB', 'Mittal', '12-22 01:05', 'sulphur · "RT" · pilot Verma struck out · DPR 22.12: completed 22:45 on 21 Dec, left 01:05'],
  ['o/c', 'IN', 'Yasa Mimosa', 'OTB → CJ-6 · 40–48', 'Verma', '12-22 02:15', 'urea + ammonium sulphate · "ETA" · "GOVT" on programme 22.12 · DPR 22.12: made fast 02:15, commenced 06:45'],
  ['06:00', 'OUT', 'Diwakar', 'OJ-6 → OTB', 'Mittal', '12-22 06:35', 'HSD / MS · "RT" · added on the later issue · DPR 22.12: completed 01:06, left 06:35'],
  ['o/c', 'IN', 'Kashi', 'OTB → OJ-6', 'Mittal', '12-22 08:45', 'MS 21,000 MT · "FLOOD" · added on the later issue · behind Diwakar — est']]]
DY = [SD + ' — oil jetties and the container berth only: Risen out and FAREEDA 5 in at OJ-5 (the list prints Lady Yasso there), No.3 Ocean Pioneer out and Hanyu Freesia in at OJ-2, Blue Aster out. No cargo-jetty movement yet: TB Pisces\' sailing, V Pacific\'s shift to CJ-14 and Darya Tiana\'s berthing at CJ-4 will come on a later sheet', [
  ['08:00', 'IN', 'Fareeda 5', 'OTB → OJ-5', 'Deepak', '12-22 11:30', 'chemicals 6,221 MT · "6.0 KNOT SPEED" · "FLOOD" · behind Risen — est'],
  ['11:30', 'OUT', 'Blue Aster', 'CJ-11 · 88–94¼ → OTB', 'Deepak', '12-22 11:30', 'container · "STBD ANCHOR MISSING" · "7.5 KNOT SPEED" · DPR 22.12: completed 07:14'],
  ['09:30', 'OUT', 'Risen', 'OJ-5 → OTB', 'Bali', '12-22 09:30', 'chemicals · "6.0 KNOT SPEED" · DPR 22.12: completed 06:00'],
  ['o/c', 'IN', 'Hanyu Freesia', 'OTB → OJ-2', 'Bali', '12-22 13:15', 'chemicals 4,620 MT · behind No.3 Ocean Pioneer (out 11:00) — est'],
  ['11:00', 'OUT', 'No.3 Ocean Pioneer', 'OJ-2 → OTB', 'Omesh', '12-22 11:00', 'chemicals · DPR 22.12: completed 06:15']]]
B.s = B.s[:a] + " " + js(DY) + ",\n " + js(EV) + "," + B.s[e:]

# ---------------- timber ----------------
def trow(prefix):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); return a, b
def tl(prefix, subs, note):
    a, b = trow(prefix); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Spica Eternity', [("etb:'12-21',", "etb:'12-21',comm:'12-21 23:15',")], D + ": AT CJ-15A — at OTB 18:18, made fast 21:24, commenced 23:15 on 21 Dec · 9,866 pcs / 1,420 CBM off at the berth by 07:00 on 22 Dec (under eight hours, 4 hooks); with 20,840 CBM done at midstream, 22,260 CBM are off and 13,720 CBM (90,626 pcs) left · " + L + ": SAAGAR · 15,140 CBM for the berth · norm 4,000 · ETC 25 Dec 18:14")
tl('Zhe Hai 1', [], D + ": 2,725 pcs / 6,517 CBM in 24 h on 12 hooks; 3,937 pcs / 9,415 CBM off, 8,070 pcs / 19,301 CBM left → about 06:05 on 25 Dec at this rate · " + L + ": ETC 25 Dec 18:51")
tl('Orient Glory', [("eta:'12-22 01:00',", "eta:'12-21 21:57',")], L + ": ARRIVED — reported and ready 21:57 on 21 Dec · SGR 4 · 8K/6.5K 1 · GEN 8 · \"SR NO.7\" · FIRM CALL for the meeting of 22 Dec (sent 10:08): CJ-15 behind Bos Costa on 23 Dec, 6.5K line through the vacant Bitumen place")
tl('Bell Bay', [("eta:'12-21 21:00',", "eta:'12-21 19:06',")], L + ": ARRIVED — reported and ready 19:06 on 21 Dec · SGR 3 · GEN 7 · \"SR NO.7\"")
tl('Sarocha Naree', [], L + ": SGR 1 · GEN 3 · \"SR NO 7\" · NOT in the firm call of 22 Dec — both SAAGAR places are held till 25 Dec; CJ-8 is called for a coal vessel (Vishva Vijay, HP or a quote) and the 6.5K line (Orient Glory) takes CJ-15 ahead of Sr. No. 7")
tl('Singan', [], L + ": SGR 2 · GEN 6 · \"SR NO.7\" · nothing for her in today's window — Lanna Naree (CJ-5) has project cargo left and is not expected to be declared")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 22.12 and DPR 21.12, the signal sheets to the day sheet of 22 Dec, list 22.12 and programme 22.12',", ln); assert 'DPR 22.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg147_liq.py').read())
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
def nxt(name, how):
    x = part(name); return {'n': x['n'], 'rank': x.get('rank', ''), 'c': x['c'], 'q': x['q'], 'u': 'MT', 'ag': x['ag'], 'how': how + ' · ' + x['rem']}
for x in ow:
    if x['n'].upper() == 'LADY YASSO': x['rem'] += ' · the at-berth sheet prints her "B\'TODAY" at OJ-5, but the day sheet of 22 Dec gives OJ-5 to Fareeda 5 — she waits'
fa = part('Fareeda 5'); ka = part('Kashi')
BER = [
 {'b': 'OJ-1', 'prev': prev('Kruibeke (LPG/C)', 'Propane & butane', 21181.73, 'Atlantic Shg', '12-20 06:05', 'DPR 20.12: COMPLETED 01:42, left the berth 06:05 on 20 Dec'),
  'now': now('Chem Star', 'CPO', 10500, 117.2, '12-20 09:12', 'Scorpio', D + ': 3,490 MT in 24 h; 6,590 off, 3,910 left → about 09:55 on 23 Dec at this rate · ' + L + ': norm 150 · ETC 23 Dec 13:12', '150', '12-23 13:12')},
 {'b': 'OJ-2', 'prev': prev('T Procyon', 'Castor oil', 2100, 'Atlantic Shg', '12-20 19:45', 'DPR 21.12: COMPLETED 18:00, left the berth 19:45 on 20 Dec — 2,100 MT', ie='EXP'),
  'now': now('No.3 Ocean Pioneer', 'Chemicals', 18447, 146.19, '12-20 22:30', 'Atlantic Shg', D + ': COMPLETED 06:15 on 22 Dec — 18,447 MT, 15,847 of it in the last 24 h · ' + L + ': berth printed "[2]" · ETC 22 Dec 17:20', '475', '12-22 17:20'),
  'out': '12-22 11:00', 'outBy': SD + ': OUT 11:00 · pilot Omesh (programme 22.12 had 11:00)', 'next': nxt('Hanyu Freesia', SD + ': IN on completion · pilot Bali — alongside about 13:15, est · ' + L + ': "B\'TODAY" at OJ-2')},
 {'b': 'OJ-3', 'prev': prev('Niseko Galaxy', 'CPO / PFAD', 20203, 'Atlantic Shg', '12-21 07:30', 'DPR 21.12: COMPLETED 06:50, left the berth 07:30 on 21 Dec — 20,203 MT'),
  'now': now('Rigel', 'CDSBO', 44000, 182.9, '12-21 11:20', 'Interocean', D + ': from OJ-7 — RE-MADE FAST 11:20, re-commenced 13:24 on 21 Dec · 14,152 MT in 24 h; 38,152 off, 5,848 left → about 17:00 on 22 Dec at this rate · ' + L + ': "S1 EX OJ-7" · norm 650 · ETC 22 Dec 23:21', '650', '12-22 23:21')},
 {'b': 'OJ-4', 'prev': prev('DS Rosa', 'Chemicals', 6904, 'Nexwave', '12-21 08:10', D + ' (sailing table): left OJ-4 at 08:10 on 21 Dec · DPR 21.12: COMPLETED 05:45 — 6,904 MT'),
  'now': now('SK Catalonia', 'Chemicals', 16433, 151.48, '12-21 13:00', 'GAC Shg', D + ': MADE FAST 13:00, commenced 16:36 on 21 Dec · 4,691 MT off by 07:00 on 22 Dec; 11,742 left · ' + L + ': norm 475 · ETC 23 Dec 03:35', '475', '12-23 03:35')},
 {'b': 'OJ-5', 'prev': prev('Risen', 'Chemicals', 6165, 'Scorpio', '12-22 09:30', D + ': COMPLETED 06:00 on 22 Dec — 6,165 MT · ' + SD + ': OUT 09:30 · pilot Bali (the signal hour; the real hour comes with the next DPR)'),
  'now': now(fa['n'], fa['c'], fa['q'], fa.get('loa'), '12-22 11:30', fa['ag'], SD + ': IN 08:00 · OTB → OJ-5 · pilot Deepak · "FLOOD" — behind Risen (out 09:30), alongside about 11:30 on 22 Dec, est. THE LIST prints Lady Yasso "B\'TODAY" at OJ-5; programme 22.12 said "Lady Yasoo if ready", else Fareeda 5 — the signal gives the berth to Fareeda 5 · ' + fa['rem'], est=True)},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31846, 'Victory Shg', '12-22 06:35', D + ': COMPLETED 01:06, left the berth 06:35 on 22 Dec — 31,846 MT · ' + SE + ': OUT 06:00 "RT" · pilot Mittal'),
  'now': now(ka['n'], 'MS', 21000, 183, '12-22 08:45', 'Atlantic Shg', SE + ': IN on completion · OTB → OJ-6 · pilot Mittal · "FLOOD" — behind Diwakar (left 06:35), alongside about 08:45 on 22 Dec, est · ' + L + ': "B\'TODAY" at OJ-6 · no hours printed yet · ' + ka['rem'], est=True)},
 {'b': 'OJ-7', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-21 10:05', D + ': work stopped 07:48, left OJ-7 at 10:05 on 21 Dec — shifted to OJ-3'),
  'now': now('Elora 1', 'CPO', 24999, 176, '12-21 11:48', 'Atlantic Shg', D + ': MADE FAST 11:48, commenced 14:42 on 21 Dec · 10,599 MT off by 07:00 on 22 Dec; 14,400 left · ' + L + ': norm 650 · ETC 23 Dec 08:15', '650', '12-23 08:15')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("Morning of 22 Dec (list 22.12, DPR 22.12, day sheet disp 06:40): OJ-2 No.3 Ocean Pioneer OUT 11:00 → HANYU FREESIA · OJ-5 Risen OUT 09:30 → FAREEDA 5 (not Lady Yasso) · OJ-6 Diwakar left 06:35 → KASHI · OJ-1 Chem Star, OJ-3 Rigel, OJ-4 SK Catalonia and OJ-7 Elora 1 working")
  + "',src:'DPA berthing list 22.12.26 · DPR 22.12 (0700) · HM signal sheets to the day sheet of 22 Dec (disp 0640) · programme 22.12',asOf:'12-22 09:58',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [{'b': 'TT-1', 'n': 'Castillo de Malpica', 'c': 'Coal', 'q': 66000, 'u': 'MT', 'ie': 'IMP', 'loa': 258.9, 'f': '12-18 22:06', 'ag': 'Atlantic Shg', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': 16,000 MT in 24 h; 56,000 off — the DPR, which counts her cargo as 50,000 MT, prints a balance of minus 6,000; on the list quantity of 66,000 MT, 10,000 are left → done about 22:00 on 22 Dec at this rate.'},
      {'b': 'TT-3', 'n': 'Marina', 'c': 'Coal', 'q': 82762, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-19 23:18', 'ag': 'Seascape', 'prev': 'vacant before her', 'next': 'Star Altair asks for TT-03 (list remark)', 'note': D + ': 25,500 MT in 24 h; 57,500 off, 25,262 left → done about 06:45 on 23 Dec at this rate.'},
      {'b': 'TT-4', 'n': 'Star Norita', 'c': 'Petcoke', 'q': 55947, 'u': 'MT', 'ie': 'IMP', 'loa': 189.99, 'f': '12-22 00:18', 'ag': 'Benline', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': MADE FAST 00:18, commenced 04:40 on 22 Dec · 1,480 MT off by 07:00; 54,467 left · programme 22.12: IN at TT-04, night berthing.'}]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 22.12.26 and DPR 22.12: CASTILLO DE MALPICA (coal) at TT-1, about 10,000 MT left · MARINA (coal) at TT-3, 25,262 left · STAR NORITA (petcoke 55,947 MT) at TT-4 since 00:18 on 22 Dec · TT-2 vacant · waiting: Star Altair (coal 78,611 MT, asks TT-03) · due: Mandarin Kaohsiung (sugar in bulk, 24 Dec), Pan Bicorn (coal, 25 Dec)") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
B.save(); print('saved 147d')
