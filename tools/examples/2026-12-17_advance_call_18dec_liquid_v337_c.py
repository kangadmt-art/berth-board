#!/usr/bin/env python3
# apply133c — v337 part 3: the ADVANCE CALL for the meeting of 18 Dec (sent to Mihir at 14:35 on 17 Dec), open questions, oil jetties and Tuna from programme 18.12 / list 17.12 revised.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 18.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
ML = {'d': '12-18', 'at': '12-17 14:35', 'basis': 'ADVANCE CALL — programme 18.12 + list 17.12 (revised) + DPR 17.12; sent to Mihir at 14:35 on 17 Dec, the afternoon before the meeting. It cannot see vessels that report or are made ready on 18 Dec (rule 28 a). To be made firm with the list and DPR of 18 Dec. The board\'s judgment on top of the engine', 'prog': '',
      'call': [['Marina L', '2'], ['Topaz Tobol', '13']], 'got': [],
      'note': "ADVANCE CALL SENT 14:35 on 17 Dec: MARINA L → CJ-2 behind Royal O, General 1 (Royal O was not declared on 17 Dec; 4,607 MT left at 07:00 on 17 Dec at some 3,270 a day → done about 17:00–19:40 on 18 Dec, so she is declared at the meeting of 18 Dec; with Horizon Chaser out of CJ-3 at 10:00 on 18 Dec the run is 7¼–21¾, some 330 m — 169 m fits). With Royal O out the General places are Lanna Naree, El Matador and one vacant. "
              "TOPAZ TOBOL → CJ-13 behind Al Jimi, STL 1 (Al Jimi 6,980 MT left at 07:00 on 17 Dec at 3,996 a day → done about 01:00 on 19 Dec, list ETC 20 Dec 07:58; 123 m in the 197 m run — fits; she asks \"CJ 13 TO 16, 2 HMC\"). "
              "TWO CONDITIONS TOLD TO MIHIR: (1) Topaz Tobol is printed \"DOC NR\" — if list 18.12 still prints it, the call becomes NESREENA → CJ-13 (STL 2, steel pipes, \"CJ 13-16\"). (2) Marina L — El Matador, GEN 3, was berthed past her on 17 Dec and the revised list wrote a berth ask against True Mariner (\"CJ 1-4, 13-16\") but nothing against her; if she cannot take a shore berth (\"LP: KARACHI - PAKISTAN\", trade notice 128 of 09.05.2025) CJ-2 goes to TRUE MARINER (GEN 2). Mihir asked again, 14:35. "
              "DECLARE: Royal O (evening of 18 Dec), Al Jimi (about 01:00–06:00 on 19 Dec), SN Opal (24 hours — about 01:30 on 19 Dec, later if Elim Inspire's sailing slips as Yasa Uranus's did). At the edge of the window, not counted: Coral Bay (GFPL, about 17:30 on 19 Dec), Yangtze Impression (about 20:00 on 19 Dec). Star Unity will not be declared (12,702 MT left at 3,367 a day → about 21 Dec; list ETC 19 Dec 15:04). "
              "NOT IN THE CALL: CJ-15 behind SN Opal — no 24-hours vessel is ready (Manali, sulphur, 24H Y, now due 00:00 on 19 Dec — the meeting of 19 Dec), no quote vessel is ready (Adam A N/A), both SAAGAR places are held (Erna Oldendorff, Team Bravo) and the third General place goes to CJ-2. It can go to a vessel that reports or is made ready on the morning of 18 Dec. CJ-3 falls empty at 10:00 on 18 Dec (6¼ panels — a small vessel only). HP: no bidder. Decline seen: True Mariner (GEN 2) kept to CJ 1-4, 13-16 when CJ-8 was offered. "
              "The engine alone names Marina L CJ-2, Topaz Tobol CJ-13, Nesreena CJ-15 (steel in a vacant HP place — not seen at this port since 13 Dec, left out) and Spica Eternity CJ-13 at 18:55 on 19 Dec (outside the window, left out). To be scored against programme 19.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Marina L', q('ADVANCE CALL for the meeting of 18 Dec (sent 14:35 on 17 Dec): CJ-2 behind Royal O, General 1 — if she cannot take a shore berth, True Mariner'))
B.wrow('Topaz Tobol', q('ADVANCE CALL for the meeting of 18 Dec (sent 14:35 on 17 Dec): CJ-13 behind Al Jimi, STL 1 — if list 18.12 still prints "DOC NR", Nesreena'))
B.wrow('Nesreena', q('the alternate for CJ-13 behind Al Jimi (STL 2) if Topaz Tobol is still "DOC NR" on list 18.12'))

# ---------------- open questions ----------------
k = "\n {d:'14 Dec · Marina L — does \"LP: Karachi – Pakistan\" keep her off the berths?',"; assert B.s.count(k) == 1, B.s.count(k)
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
o = "act:'"; assert ln.count(o) == 1
ln = ln.replace(o, o + q("Programme 18.12 (meeting of 17 Dec): El Matador, GEN 3, is berthed at CJ-8 past her (GEN 1) and True Mariner (GEN 2). The revised list wrote a berth ask against True Mariner (\"CJ 1-4, 13-16\") and nothing against her. CJ-8 is not a bag berth by the team's table, so this is still not proof — but she is now the only senior General vessel passed with no reason printed. Asked Mihir again at 14:35 on 17 Dec. "))
B.s = B.s[:a] + ln + B.s[e:]
NEWQ = {'d': '17 Dec · Bag vessels at CJ-7 / CJ-8 — El Matador (rice in bags) is given CJ-8',
        'ask': 'El Matador (rice in bags, 52,000 MT, GEN 3) is programmed at CJ-8 on programme 18.12, and Lanna Naree (rice) was given CJ-7 on programme 16.12. The team\'s table keeps bag vessels to CJ-1 to 5 and CJ-13 to 16. Do bag vessels now go to CJ-7 / 8 when those berths have no other taker — or only a big one that needs the depth (she sails at 12.2 m)?',
        'who': 'Mihir', 'v': 'Whether a free CJ-7 / CJ-8 is offered down the General line to bag vessels.',
        'exp': 'On 17 Dec the board told Mihir that CJ-8 could lie empty behind Yasa Uranus.',
        'act': 'Programme 18.12: El Matador IN at CJ-8 · 59¼–68 · "GEN" · sailing draft 12.2 m — though her own list remark asks "1 to 5". Marina L (GEN 1) and True Mariner (GEN 2), both loading at moorings, were passed.',
        'why': 'With CJ-6 to 8 closed to bags the engine sees no General taker for those berths and reads them as empty (or makes a shift of its own).',
        'fix': 'MIHIR TO SAY. Till then the engine keeps the team\'s table, and the board\'s call will flag a free CJ-7 / 8 with no priority taker as open to the General line.', 'st': 'open'}
B.rep("const LEARN=[\n", "const LEARN=[\n " + js(NEWQ) + ",\n")

# ---------------- oil jetties and Tuna ----------------
L = 'LIST 17.12 (revised)'; D = 'DPR 17.12'; P = 'PROGRAMME 18.12'; P7 = 'PROGRAMME 17.12'; S = 'HM SIGNAL 17 Dec amendment (disp 03:25)'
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
  'out': '12-18 06:00', 'outBy': P + ': OUT 18 DEC 06:00 · draft 9.4 m → SKY WINNER', 'next': nxt('Sky Winner', P)},
 {'b': 'OJ-3', 'prev': prev('Bochem Marengo', 'Methanol', 12034, 'GAC Shg', '12-15 22:30', 'DPR 16.12: COMPLETED 20:42, left the berth 22:30 on 15 Dec — 12,034 MT'),
  'now': now('Oriental Tulip', 'Castor oil', 12070, 137, '12-16 01:00', 'Allied Shg', D + ': 6,850 MT in 24 h — 7,700 loaded, 4,370 left · ' + L + ': norm 250 · ETC 18 Dec 05:16', '250', '12-18 05:16', ie='EXP'),
  'out': '12-18 05:30', 'outBy': P + ': OUT 18 DEC 05:30 · draft 9.2 m · night sailing → WESTERN CARNATION, shifting from OJ-7',
  'next': {'n': 'Western Carnation', 'rank': '', 'c': 'CPO', 'q': 17500.75, 'u': 'MT', 'ag': 'JM Baxi', 'how': P + ' · "NIGHT SHIFTING EX OJ-7. A/C, M/S INTEROCEAN" — she is moved from OJ-7 on the account of Interocean, the agent of the LPG carrier that takes OJ-7'}},
 {'b': 'OJ-4', 'prev': prev('Ishaan', 'HSD + MS', 35000, 'Victory Shg', '12-17 09:00', S + ': OUT 09:00 on 17 Dec · Capt G. Raj · ' + D + ': COMPLETED 03:18 on 17 Dec — 35,000 MT'),
  'now': now('Bow Victory', 'Chemicals', 9570.62, 149.03, '12-17 10:30', 'GAC Shg', L + ': "B\'TODAY" at OJ-4 · ' + S + ': IN on completion · Capt Pankaj, behind Ishaan — alongside about 10:30 on 17 Dec, est', est=True),
  'out': '12-18 17:30', 'outBy': P + ': OUT 18 DEC 17:30 · draft 5.6 m · "SHIFTING TO OTB. AGENT\'S REQ" → WOOJIN KELLY', 'next': nxt('Woojin Kelly', P)},
 {'b': 'OJ-5', 'prev': prev('Stolt Breland', 'Phosphoric acid + chemicals', 34695, 'JM Baxi', '12-16 12:20', D + ': COMPLETED 08:20, left the berth 12:20 on 16 Dec — phosphoric acid 28,698 + chemicals 5,997 MT'),
  'now': now('Volga', 'Chemicals', 7482.81, 105.83, '12-16 15:40', 'Victory Shg', L + ': norm now 200 (360 on the morning list) · ETC 18 Dec 09:04 · ' + D + ': MADE FAST 15:40, commenced 18:18 on 16 Dec · 4,010 MT off by 07:00 on 17 Dec; 3,472 left', '200', '12-18 09:04'),
  'out': '12-17 23:45', 'outBy': P + ': OUT 17 DEC 23:45 · draft 5.5 m · night sailing → RAWAN (night, starboard)', 'next': nxt('Rawan', P)},
 {'b': 'OJ-6', 'prev': prev('Avantika', 'VLSFO', 19597, 'Malara', '12-16 15:30', D + ': COMPLETED 11:15, left the berth 15:30 on 16 Dec — 19,597 MT loaded', ie='EXP'),
  'now': now('Diwakar', 'HSD + MS', 31877, 179.93, '12-16 18:30', 'Victory Shg', D + ': MADE FAST 18:30, commenced 21:30 on 16 Dec · 11,570 MT off by 07:00 on 17 Dec; 20,307 left'),
  'out': '12-18 02:00', 'outBy': P + ': 18 DEC 02:00 · draft 8.0 m · "NIGHT SHIFTING TO OTB ON AGENT\'S REQ" — nobody printed behind her'},
 {'b': 'OJ-7', 'prev': prev('Asia Unity', 'CDSBO', 6930, 'Interocean', '12-17 07:30', P7 + ': OUT 17 DEC 07:30 · draft 7.9 m · ' + L + ': printed in brackets (outgoing) · ' + D + ': 70 MT left at 07:00 on 17 Dec'),
  'now': now('Western Carnation', 'CPO', 17500.75, 149.8, '12-17 09:30', 'JM Baxi', L + ': "B\'TODAY" at OJ-7 · ' + P7 + ': IN behind Asia Unity, starboard — alongside about 09:30 on 17 Dec, est', est=True),
  'out': '12-18 05:30', 'outBy': P + ': NIGHT SHIFTING EX OJ-7 to OJ-3, behind Oriental Tulip (OUT 18 Dec 05:30) · "A/C, M/S INTEROCEAN" → ES PEACE (LPG, priority)',
  'next': nxt('ES Peace', P + ' · "PRIO" · ETA 17 Dec 12:30 · starboard · arrival draft 10.20 m')},
]
names = {b['now']['n'] for b in BER if b['now']}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 18.12: OJ-5 Volga OUT 17 Dec 23:45 → RAWAN · OJ-6 Diwakar shifts to OTB 18 Dec 02:00 (agent's request) · OJ-3 Oriental Tulip OUT 18 Dec 05:30 → WESTERN CARNATION (shifting from OJ-7 on Interocean's account) · OJ-7 → ES PEACE (LPG, priority) · OJ-2 Nymph Thetis OUT 18 Dec 06:00 → SKY WINNER · OJ-4 Bow Victory to OTB 18 Dec 17:30 (agent's request) → WOOJIN KELLY · rebuilt from programme 18.12 and list 17.12 (revised); made-fast hours of 17 Dec are estimates")
  + "',src:'programme 18.12 · DPA berthing list 17.12.26, revised · DPR 17.12 (0700) · HM signal 17 Dec amendment (disp 0325)',asOf:'12-17 14:25',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 17.12.26, revised · programme 18.12 (no Tuna movement) · DPR 17.12 · ALL FOUR BERTHS VACANT — Castillo de Malpica (coal 50,000 MT) is now due 19:00 on 18 Dec, \"TT03\"") + "',\n berths:[\n  "
  + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.rep("const UPDATED='17 Dec 2026 · 10:36 IST';", "const UPDATED='17 Dec 2026 · 14:37 IST';")
B.save(); print('saved 133c')
