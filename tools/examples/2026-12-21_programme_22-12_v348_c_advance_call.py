#!/usr/bin/env python3
# apply145c — v348 part 3: the ADVANCE CALL for the meeting of 22 Dec (sent to Mihir at 18:04 on 21 Dec with the score), the evening signal sheet of 21 Dec,
# timber notes, an open question (Darya Tiana's sailing draught at CJ-4), oil jetties and Tuna from programme 22.12 and the revised list.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 22.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 21.12 (revised)'; D = 'DPR 21.12'; P = 'PROGRAMME 22.12'; SE = 'HM SIGNAL 21 Dec evening sheet (disp 16:50)'; S4 = 'HM SIGNAL 21 Dec day sheet (disp 06:25)'

# ---------------- meeting log: the advance call for the meeting of 22 Dec ----------------
ML = {'d': '12-22', 'at': '12-21 18:04', 'basis': 'ADVANCE CALL — programme 22.12 + list 21.12 as revised after the meeting + DPR 21.12 + the evening signal sheet of 21 Dec; sent to Mihir at 18:04 on 21 Dec with the score of the firm call. It cannot see who is made ready or what is bid on 22 Dec. To be made firm with the DPR and list of 22 Dec. The board\'s judgment on top of the engine', 'prog': '',
      'call': [['Vishva Vijay', '8'], ['Orient Glory', '5'], ['Sarocha Naree', '15'], ['Nesreena', '13']], 'got': [],
      'note': "ADVANCE CALL SENT 18:04 on 21 Dec — four berths: (1) VISHVA VIJAY → CJ-8 behind Alisios (list ETC 03:14 on 23 Dec), on HP or on a quote — coal 73,494 MT, 13.9 m, HP Y, \"30K,25K,8K\", ready since 21 Dec. Both HP places come open (TB Pisces sails 17:00 on 22 Dec, Alisios early on 23 Dec) and one coal berth. TOLD TO MIHIR: CSSC Cape Town (coal 111,605 MT, 14.12 m, due and ready 06:00 on 22 Dec) may bid up to 60,000 against Vishva Vijay's 50,000 — if she arrives and bids higher, CJ-8 is hers. "
              "(2) ORIENT GLORY → CJ-5 behind Lanna Naree — logs 32,155 CBM, 6.5K/8K Y, through the vacant Bitumen place (rule 31); she must arrive (ETA 01:00 on 22 Dec) and Lanna Naree must clear. "
              "(3) SAROCHA NAREE → CJ-15 behind Bos Costa (DPR rate: about 14:15 on 23 Dec), Sr. No. 7 — the senior ready vessel with that remark; both SAAGAR places are held (Spica Eternity, Amalfi). "
              "(4) NESREENA → CJ-13 behind Topaz Tobol, STL 1 — only if Topaz Tobol is declared; called twice already and wrong twice. "
              "THE ENGINE: Orient Glory CJ-5 the same; SAROCHA NAREE AT CJ-8 through her General rank and EVA SHANGHAI AT CJ-15 on Sr. No. 7; Nesreena CJ-13 two hours past the window. The engine never names the winner of an HP bid (rule 36), so it leaves CJ-8 to the lines below; the board puts an HP coal vessel there — told to Mihir. "
              "DECLARE: Alisios (about 03:00 on 23 Dec), Bos Costa (about 14:00), Lanna Naree, Topaz Tobol. TB Pisces is already printed out at 17:00 on 22 Dec. NOT: Marina L, Zhe Hai 1, Spica Eternity, Predator, El Matador, Amalfi, Yasa Mimosa, Darya Tiana. "
              "HP: Vishva Vijay, CSSC Cape Town. NORM + 15 %: Sarocha Naree, Singan, Nesreena, Eva Shanghai, Bell Bay, Orient Glory. To be scored against programme 23.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Vishva Vijay', q('ADVANCE CALL for the meeting of 22 Dec (sent 18:04 on 21 Dec): CJ-8 behind Alisios, on HP or a quote — CSSC Cape Town can out-bid her'))
B.wrow('Orient Glory', q('ADVANCE CALL for the meeting of 22 Dec (sent 18:04 on 21 Dec): CJ-5 behind Lanna Naree, 6.5K line through the vacant Bitumen place'))
B.wrow('Sarocha Naree', q('ADVANCE CALL for the meeting of 22 Dec (sent 18:04 on 21 Dec): CJ-15 behind Bos Costa on Sr. No. 7 — the engine has her at CJ-8 through her General rank'))
B.wrow('Nesreena', q('ADVANCE CALL for the meeting of 22 Dec (sent 18:04 on 21 Dec): CJ-13 behind Topaz Tobol — only if Topaz Tobol is declared'))

# ---------------- open question ----------------
NEW = ("{d:'21 Dec · Darya Tiana at CJ-4 — sailing draught 13.53 m printed against a 10.5 m berth',ask:'" + q("Programme 22.12 gives Darya Tiana (millscale 59,500 MT for export, \"GOVT (25K)\") CJ-4, panels 21¼–30, and prints a sailing draught of 13.53 m. The port's draught circular gives CJ-4 as 10.5 m, and Mihir said on 31 Oct that tidal benefit is given only at CJ-6 to 10. Does she load part of the cargo at CJ-4 and shift to a deep berth to finish, or is the draught at CJ-4 more than the circular says?")
       + "',who:'Mihir',v:'" + q("What a berth of 10.5 m means for an export vessel that sails at 13 m or more.") + "',exp:'" + q("The board's loaded-draught rule: an export vessel is not put at a berth she would have to leave before she is full (12.5 m for 40,000 MT and above). By it CJ-4 was not open to her, and the call put her at CJ-14.") + "',act:'" + q("Programme 22.12: Darya Tiana → CJ-4 \"GOVT (25K)\"; her remark on the revised list: \"[DEP DR:13.10M]. 30K/25K,8K. CJ-01 TO 08\". Sea Postman loaded 40,015 MT of clay at CJ-4 earlier (rule book).")
       + "',why:'" + q("If CJ-1 to 5 are open to deep-loading export vessels, the loaded-draught step of the engine is wrong for them, and quote vessels have five more berths than the board counts.") + "',fix:'" + q("MIHIR / TEAM TO SAY. Till then the engine keeps its loaded-draught step, and a berth range named in the vessel's own remark (here \"CJ-01 TO 08\") replaces it.") + "',st:'open'},")
B.rep("const LEARN=[\n", "const LEARN=[\n " + NEW + "\n")

# ---------------- signal sheet ----------------
MVN = [SE + ' — the berths of programme 22.12: Manali out, Amalfi in at CJ-7, Yasa Mimosa in at CJ-6; Pioneer Harmony out and Spica Eternity in at CJ-15A (both also on the sheet of 13:45, with 19:45); V Pacific and Lanna Naree warped', [
  ['19:00', 'OUT', 'Pioneer Harmony', 'CJ-15A · 162½–171¼ → OTB', 'G. Raj', '12-21 19:00', 'clay & feldspar · "RT" · 19:45 on the sheet of 13:45 · programme 21.12 had 17:30'],
  ['o/c', 'IN', 'Spica Eternity', 'OTB → CJ-15A · 161¾–171¾', 'G. Raj', '12-21 21:00', 'pine logs · SAAGAR — est'],
  ['22:30', 'IN', 'Blue Aster', 'OTB → CJ-11 · 88–94¼', 'G. Raj', '12-22 01:30', 'container · "SPEED 7.0 KTS" · "STBD SIDE ANCHOR MISSING, SUB TO APPROVAL" · "FLOOD" · behind UAFL Liberty — est'],
  ['17:45', 'WARP', 'V Pacific', 'CJ-4 · 22¼–30½ → 21¾–30', 'Sachin', '12-21 17:45', 'rice in bags · "RT" · programme 22.12: night warping at panels'],
  ['o/c', 'WARP', 'Lanna Naree', 'CJ-5 · 31½–39½ → 31–39', 'Sachin', '12-21 18:30', 'rice in bags · programme 22.12: night warping at panels — est'],
  ['23:52', 'OUT', 'UAFL Liberty', 'CJ-11 · 87–95 → OTB', 'Karan', '12-21 23:52', 'container · "STBD SIDE GYRO REPEATER NOT WORKING"'],
  ['o/c', 'IN', 'Amalfi', 'OTB → CJ-7 · 49–57', 'Karan', '12-22 01:45', 'coal · "SGR" on programme 22.12 — est'],
  ['23:50', 'OUT', 'Manali', 'CJ-7 · 51¼–57 → OTB', 'Verma', '12-21 23:50', 'sulphur · "RT" · the end of her 24 hours'],
  ['o/c', 'IN', 'Yasa Mimosa', 'OTB → CJ-6 · 40–48', 'Verma', '12-22 02:15', 'urea + ammonium sulphate · "ETA" · "GOVT" on programme 22.12 — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Spica Eternity', [], SE + ": IN on completion at CJ-15A behind Pioneer Harmony (OUT 19:00 on 21 Dec) — about 21:00 tonight, est")
tl('Sarocha Naree', [], P + ": NOT berthed — the second SAAGAR place went to Amalfi (coal), the bulk place · ADVANCE CALL for the meeting of 22 Dec: CJ-15 behind Bos Costa on Sr. No. 7, 23 Dec")
tl('Singan', [], P + ": NOT berthed — Lanna Naree was not declared and the second SAAGAR place went to Amalfi (bulk); she now waits for Spica Eternity's place, about 24 Dec")
tl('Orient Glory', [("eta:'12-22 00:00',", "eta:'12-22 01:00',")], L + ": ETA and readiness now 01:00 on 22 Dec · ADVANCE CALL for the meeting of 22 Dec: CJ-5 behind Lanna Naree, 6.5K line through the vacant Bitumen place")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 21.12 and DPR 20.12, the signal sheets to the evening sheet of 21 Dec, list 21.12 (revised) and programme 22.12',", ln); assert 'programme 22.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg145_liq.py').read())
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
S1 = 'HM SIGNAL 20 Dec day sheet'; S3 = 'HM SIGNAL 20 Dec evening sheet'
BER = [
 {'b': 'OJ-1', 'prev': prev('Kruibeke (LPG/C)', 'Propane & butane', 21181.73, 'Atlantic Shg', '12-20 06:05', 'DPR 20.12: COMPLETED 01:42, left the berth 06:05 on 20 Dec'),
  'now': now('Chem Star', 'CPO', 10500, 117.2, '12-20 09:12', 'Scorpio', D + ': made fast 09:12, commenced 12:18 on 20 Dec · 3,100 MT off by 07:00 on 21 Dec; 7,400 left · ' + L + ': norm now printed 150 (was 300) · ETC 23 Dec 13:12 (was 22 Dec 02:12)', '150', '12-23 13:12')},
 {'b': 'OJ-2', 'prev': prev('T Procyon', 'Castor oil', 2100, 'Atlantic Shg', '12-20 19:45', D + ': COMPLETED 18:00, left the berth 19:45 on 20 Dec — 2,100 MT', ie='EXP'),
  'now': now('No.3 Ocean Pioneer', 'Chemicals', 18447, 146.19, '12-20 22:30', 'Atlantic Shg', D + ': made fast 22:30 on 20 Dec · 2,600 MT off by 07:00 on 21 Dec; 15,847 left · ' + L + ': norm 475 · ETC 22 Dec 17:20', '475', '12-22 17:20'),
  'out': '12-22 11:00', 'outBy': P + ': OUT 22 Dec 11:00 · draft 5.5 m', 'next': nxt('Hanyu Freesia', P + ': IN at OJ-2 behind No.3 Ocean Pioneer')},
 {'b': 'OJ-3', 'prev': prev('Niseko Galaxy', 'CPO / PFAD', 20203, 'Atlantic Shg', '12-21 07:30', D + ': COMPLETED 06:50, left the berth 07:30 on 21 Dec — 20,203 MT'),
  'now': now('Rigel', 'CDSBO', 44000, 182.9, '12-21 11:15', 'Interocean', S4 + ': SHIFT 10:00 · OJ-7 → OJ-3 · pilot Pathak — alongside about 11:15 on 21 Dec, est · ' + L + ': at OJ-3 "S1 EX OJ-7" · norm 650 · ETC 22 Dec 23:21 · ' + D + ': 8,500 off, 19,000 left on the DPR (the list prints 44,000 MT) · ' + P + ': not printed outward', '650', '12-22 23:21', est=True)},
 {'b': 'OJ-4', 'prev': prev('DS Rosa', 'Chemicals', 6904, 'Nexwave', '12-21 08:00', S4 + ': OUT 08:00 "RT" · ' + D + ': COMPLETED 05:45 on 21 Dec — 6,904 MT'),
  'now': now('SK Catalonia', 'Chemicals', 16433, 151.48, '12-21 10:15', 'GAC Shg', S4 + ': IN on completion · pilot Omesh, behind DS Rosa (out 08:00) — alongside about 10:15 on 21 Dec, est · ' + L + ': "B\'TODAY" at OJ-4 · no hours printed yet', est=True)},
 {'b': 'OJ-5', 'prev': prev('Rawan', 'Chemicals', 23990, 'Nexwave', '12-20 09:45', D + ' (sailing table): left OJ-5 at 09:45 on 20 Dec', ie='EXP'),
  'now': now('Risen', 'Chemicals', 6165, 117, '12-21 00:50', 'Scorpio', D + ': made fast 00:50, commenced 03:40 on 21 Dec · 550 MT off by 07:00; 5,615 left · ' + L + ': norm 200 · ETC 22 Dec 11:39', '200', '12-22 11:39'),
  'out': '12-22 11:40', 'outBy': P + ': OUT 22 Dec 11:40 · draft 4.6 m', 'next': nxt('Lady Yasso', P + ': IN at OJ-5 behind Risen — printed "MT LADY YASOO / MT FAREEDA 5 · LADY YASOO IF READY. STARBOARD": if she is not ready, Fareeda 5 (chemicals 6,221 MT, rank 3C, ready 11:00 on 21 Dec, "OJ-5") takes the berth')},
 {'b': 'OJ-6', 'prev': prev('Dawn Madurai', 'Naphtha + ATF', 10419, 'Malara', '12-20 17:35', D + ': COMPLETED 16:30, left the berth 17:35 on 20 Dec', ie='I/E'),
  'now': now('Diwakar', 'HSD + MS', 32000, 179.93, '12-20 22:50', 'Victory Shg', D + ': made fast 22:50 on 20 Dec, commenced 01:48 on 21 Dec · 4,633 MT off by 07:00; 29,367 left on the DPR'),
  'out': '12-22 10:00', 'outBy': P + ': OUT 22 Dec 10:00 · draft 7.5 m', 'next': nxt('Kashi', P + ': IN at OJ-6 behind Diwakar · "STARBOARD"')},
 {'b': 'OJ-7', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-21 10:00', S4 + ': SHIFT 10:00 on 21 Dec to OJ-3 · pilot Pathak'),
  'now': now('Elora 1', 'CPO', 24999, 176, '12-21 12:30', 'Atlantic Shg', S4 + ': IN on completion · pilot Bali · "FLOOD" — behind Rigel\'s shift, alongside about 12:30 on 21 Dec, est · ' + L + ': "B\'TODAY" at OJ-7 · no hours printed yet · programme 21.12: "STARBOARD"', est=True)},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 22.12: OJ-2 No.3 Ocean Pioneer OUT 11:00 → HANYU FREESIA · OJ-5 Risen OUT 11:40 → LADY YASSO if ready, else FAREEDA 5 · OJ-6 Diwakar OUT 10:00 → KASHI · OJ-1 Chem Star, OJ-3 Rigel, OJ-4 SK Catalonia and OJ-7 Elora 1 stay · waiting and expected lines from list 21.12 as revised")
  + "',src:'programme 22.12 · DPA berthing list 21.12.26 (revised) · DPR 21.12 (0700) · HM signal sheets of 21 Dec to the evening sheet (disp 1650)',asOf:'12-21 17:59',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
for x in te:
    if x['n'] == 'Star Norita': x['rem'] = P + ': IN at TT-04 · "NIGHT BERTHING" · ' + x['rem']
TB = [{'b': 'TT-1', 'n': 'Castillo de Malpica', 'c': 'Coal', 'q': 50000, 'u': 'MT', 'ie': 'IMP', 'loa': 258.9, 'f': '12-18 22:06', 'ag': 'Atlantic Shg', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': 15,000 MT in 24 h; 40,000 off, 10,000 left → done about 23:00 on 21 Dec at this rate (the list prints 66,000 MT) · ' + P + ': not printed outward.'},
      {'b': 'TT-3', 'n': 'Marina', 'c': 'Coal', 'q': 82762, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-19 23:18', 'ag': 'Seascape', 'prev': 'vacant before her', 'next': 'Star Altair asks for TT-03 (list remark)', 'note': D + ': 27,200 MT in 24 h; 32,000 off, 50,762 left → done about 03:45 on 23 Dec at this rate.'}]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("Programme 22.12, DPA berthing list 21.12.26 (revised) and DPR 21.12: CASTILLO DE MALPICA (coal) at TT-1, 10,000 MT left at 07:00 on 21 Dec · MARINA (coal) at TT-3 · STAR NORITA (petcoke 55,947 MT) is printed IN at TT-04 on programme 22.12, night berthing · TT-2 vacant · waiting: Star Altair (coal, asks TT-03) · due: Pan Bicorn (coal, 25 Dec)") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
B.rep("const UPDATED='21 Dec 2026 · 12:08 IST';", "const UPDATED='21 Dec 2026 · 18:10 IST';")
B.save(); print('saved 145c')
