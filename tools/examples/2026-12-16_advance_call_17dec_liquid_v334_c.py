#!/usr/bin/env python3
# apply130c — v334 part 3: Lanna Naree's note corrected, the ADVANCE CALL for the meeting of 17 Dec (sent with the reply of 16 Dec 23:4x), oil jetties from programme 17.12 / list 16.12 revised.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 17.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
# the board's own panel table makes 51–57¼ at CJ-7 213 m of quay — the earlier note ("6¼ panels for a 181 m vessel; she needs about 8") was wrong
B.rep(q("The panels are as printed — 6¼ panels for a 181 m vessel; she needs about 8, so the north end will be nearer 49¼: to be read off the harbour master's sheet. "), q("The panels as printed (51–57¼) are 213 m of quay by the board's panel table — she fits. "))
ML = {'d': '12-17', 'at': '12-16 23:42', 'basis': 'ADVANCE CALL — programme 17.12 + list 16.12 (revised) + DPR 16.12; sent to Mihir at 23:42 on 16 Dec, the evening before the meeting. It cannot see vessels that report or are made ready on 17 Dec (rule 28 a). To be made firm with the list and DPR of 17 Dec', 'prog': '',
      'call': [['Marina L', '2']], 'got': [],
      'note': "ADVANCE CALL SENT 23:42 on 16 Dec: MARINA L → CJ-2 behind Royal O, General 1 (Royal O 7,624 MT left at 07:00 on 16 Dec at 3,500–4,000 a day → done between 04:45 and 11:00 on 18 Dec, list ETC 18 Dec 00:45; 169 m in the 212 m run — fits). Doubt carried: the \"LP: KARACHI - PAKISTAN\" remark; if she is not berthed the berth goes to True Mariner (GEN 2). "
              "DECLARE: Royal O (18 Dec, early to mid-morning), Elim Inspire (18 Dec about 09:45 — 25K norm, and Bao Nice ran exactly on it), SN Opal (24 hours, about 14:00 on 18 Dec). Coral Bay (about 22:30 on 18 Dec by her rate) is just outside the window. "
              "NOT IN THE CALL: CJ-15 behind Elim Inspire and CJ-15A behind SN Opal — no vessel now in the line is a sure taker (Topaz Tobol and Nesreena, steel / project, were passed over today with room lying empty; Manali, sulphur, 24H Y, is due 18 Dec); they will most likely go to a vessel that reports on 17 Dec. HORIZON CHASER (bitumen tanker, ready since 17:00 on 16 Dec) is on no programme yet — she lies at CJ-3 only; room opens when Royal O leaves, if the port moves Yara J south into the 4¼ empty panels at CJ-4. "
              "The engine alone names Topaz Tobol CJ-15 and Marina L CJ-2. To be scored against programme 18.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Marina L', q('NOT printed — no General berth came free. ADVANCE CALL for the meeting of 17 Dec: CJ-2 behind Royal O (General 1)'))
B.wrow('Topaz Tobol', q('NOT printed — the board had called her for CJ-15A; the run beside the barge goes to SN Opal (161¾–171¾, "24H"), which leaves 6¼ panels, too short for her'))
B.wrow('Horizon Chaser', q('NOT printed · LIST 16.12 (revised): ready since 17:00 on 16 Dec, no flag. A bitumen tanker lies at CJ-3 only (cargo table); Yara J is at CJ-3 and New Faith holds the Bitumen place'))
B.rep("const UPDATED='16 Dec 2026 · 11:13 IST';", "const UPDATED='16 Dec 2026 · 23:42 IST';")

# ---------------- oil jetties ----------------
L = 'LIST 16.12 (revised)'; D = 'DPR 16.12'; P = 'PROGRAMME 17.12'; S6N = 'HM SIGNAL 16 Dec night signal (disp 01:35 / 07:01)'; S6A = 'HM SIGNAL 16 Dec amendment (disp 07:25)'
exec(open('/home/claude/work/seg130_liq.py').read())
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chase Ocean', 'CDSBO', 21350, 'JM Baxi', '12-16 08:00', S6A + ': RT OUT 08:00 on 16 Dec · Capt G. Raj · ' + D + ': COMPLETED 06:36 on 16 Dec — 21,350 MT'),
  'now': now('Inspire', 'CDSBO', 15740, 183, '12-16 13:15', 'Interocean', S6A + ': IN 11:45 on 16 Dec · Capt Mittal · on the flood — alongside about 13:15, est · ' + L + ': "B\'TODAY" · norm 300', '300', est=True)},
 {'b': 'OJ-2', 'prev': prev('Chemroute Pegasus', 'Chemicals', 21595, 'JM Baxi', '12-15 16:20', D + ': COMPLETED 12:50, left the berth 16:20 on 15 Dec — 21,595 MT', ie='EXP'),
  'now': now('Nymph Thetis', 'Sulphuric acid', 16700, 139.7, '12-15 18:48', 'Atlantic Shg', D + ': MADE FAST 18:48, commenced 22:00 on 15 Dec · 3,109 MT loaded by 07:00 on 16 Dec; 13,591 left · ' + L + ': norm 250 · ETC 18 Dec 17:36', '250', '12-18 17:36', ie='EXP')},
 {'b': 'OJ-3', 'prev': prev('Bochem Marengo', 'Methanol', 12034, 'GAC Shg', '12-15 22:30', D + ': COMPLETED 20:42, left the berth 22:30 on 15 Dec — 12,034 MT'),
  'now': now('Oriental Tulip', 'Castor oil', 12070, 137, '12-16 01:00', 'Allied Shg', D + ': MADE FAST 01:00, commenced 03:48 on 16 Dec · 850 MT loaded by 07:00; 11,220 left · ' + L + ': norm now 250 (475 on the morning list) · ETC 18 Dec 05:16', '250', '12-18 05:16', ie='EXP')},
 {'b': 'OJ-4', 'prev': prev('Winter 79', 'Chemicals', 8895, 'Nexwave', '12-14 08:00', 'HM SIGNAL 14 Dec day sheet: OUT 08:00 on 14 Dec · Capt Omesh · DPR 14.12: COMPLETED 05:00 on 14 Dec — 8,895 MT'),
  'now': now('Ishaan', 'HSD + MS', 34910.71, 183, '12-14 10:42', 'Victory Shg', D + ': 16,852 MT in 24 h — 27,751 off, 7,159 left at 07:00 on 16 Dec · ' + L + ': norm 550 · ETC 17 Dec 08:10', '550', '12-17 08:10'),
  'out': '12-17 09:00', 'outBy': P + ': OUT 17 DEC 09:00 · draft 7.5 m · "SHIFTING FROM OJ-4 TO OTB ON AGENT REQ" → BOW VICTORY',
  'next': {'n': 'Bow Victory', 'rank': '1C', 'c': 'Chemicals', 'q': 9570.62, 'u': 'MT', 'ag': 'GAC Shg', 'how': P + ' · IMP · ready since 13 Dec 02:54'}},
 {'b': 'OJ-5', 'prev': prev('Stolt Breland', 'Phosphoric acid + chemicals', 34695, 'JM Baxi', '12-16 12:00', S6A + ': RT OUT 12:00 on 16 Dec · Capt Madaan · ' + D + ': phosphoric acid 201 MT left at 07:00; chemicals completed 20:25 on 15 Dec'),
  'now': now('Volga', 'Chemicals', 7482.81, 105.83, '12-16 13:30', 'Victory Shg', S6A + ': IN on completion · Capt Madaan · on the flood, behind Stolt Breland — alongside about 13:30 on 16 Dec, est · ' + L + ': "B\'TODAY"', est=True)},
 {'b': 'OJ-6', 'prev': prev('Avantika', 'VLSFO', 22000, 'Malara', '12-16 13:30', S6A + ': OUT on completion · Capt Mittal — about 13:30 on 16 Dec, est · ' + D + ': 17,400 MT loaded, 4,600 left at 07:00', ie='EXP'),
  'now': now('Diwakar', 'HSD + MS', 31877, 179.93, '12-16 15:00', 'Victory Shg', S6A + ': IN on completion · Capt Mittal · on the flood, behind Avantika — alongside about 15:00 on 16 Dec, est · ' + L + ': "OJ-6 B\'TODAY"', est=True)},
 {'b': 'OJ-7', 'prev': prev('Stolt Endurance', 'CPO', 29997.93, 'JM Baxi', '12-16 05:40', D + ': COMPLETED 00:18, left the berth 05:40 on 16 Dec — 29,997 MT'),
  'now': now('Asia Unity', 'CDSBO', 6930, 177, '12-16 07:00', 'Interocean', S6N + ': IN 04:00 · Capt Verma · on the flood, behind Stolt Endurance — alongside about 07:00 on 16 Dec, est · ' + D + ': "BERTHING TODAY"', est=True),
  'out': '12-17 07:30', 'outBy': P + ': OUT 17 DEC 07:30 · draft 7.9 m → WESTERN CARNATION',
  'next': {'n': 'Western Carnation', 'rank': '', 'c': 'CPO', 'q': 17500.75, 'u': 'MT', 'ag': 'JM Baxi', 'how': P + ' · starboard · IMP · waiting since 24 Nov · ' + L + ': E/O Y · "OJ 1, 3 7" (the morning list had her "NR — ullage issue, commercially ready")'}},
]
names = {b['now']['n'] for b in BER if b['now']}
ow = [x for x in ow if x['n'] not in names]; oe = [x for x in oe if x['n'] not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 17.12: OJ-4 Ishaan OUT 17 Dec 09:00 (\"shifting from OJ-4 to OTB on agent req\") → BOW VICTORY · OJ-7 Asia Unity OUT 17 Dec 07:30 → WESTERN CARNATION (starboard) · 16 Dec, by the HM amendment: OJ-1 INSPIRE in 11:45 · OJ-5 Stolt Breland out 12:00 → VOLGA · OJ-6 Avantika out → DIWAKAR — hours after 07:25 on 16 Dec are estimates · rebuilt from list 16.12 (revised) and programme 17.12")
  + "',src:'programme 17.12 · DPA berthing list 16.12.26, revised · DPR 16.12 (0700) · HM signal sheets of 16 Dec (disp 0135 / 0701, amendment 0725)',asOf:'12-16 23:34',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
B.save(); print('saved 130c')
