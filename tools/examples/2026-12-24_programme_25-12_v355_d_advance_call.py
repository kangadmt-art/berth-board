#!/usr/bin/env python3
# apply152d — v355 part 3: the ADVANCE CALL for the meeting of 25 Dec (sent to Mihir at 15:44 on 24 Dec), W notes, timber, oil jetties and Tuna from programme 25.12
# and the revised list, the open question on CJ-6 / 7 closed by the programme.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 25.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 24.12 (revised)'; D = 'DPR 24.12'; P = 'PROGRAMME 25.12'; SD = 'HM SIGNAL 24 Dec day sheet (disp 06:40, amended 08:35)'

# ---------------- meeting log: the advance call for the meeting of 25 Dec ----------------
ML = {'d': '12-25', 'at': '12-24 15:44', 'basis': 'ADVANCE CALL — programme 25.12 + list 24.12 as revised after the meeting + DPR 24.12; sent to Mihir at 15:44 on 24 Dec. To be made firm when the papers of 25 Dec come (Christmas Day — a list may not come).', 'prog': '',
      'call': [['Royal Chiba', '9'], ['Saturn J', '2']], 'got': [],
      'note': "ADVANCE CALL SENT 15:44 on 24 Dec — a light meeting, no deep berth opens in its window (18:00 on 25 Dec to 18:00 on 26 Dec): "
              "(1) ROYAL CHIBA → CJ-9 behind Predator (5,801 MT left at 07:00 on 24 Dec, about 19:05 on 25 Dec at her rate) — coal 38,250 MT, ready 15:00 on 24 Dec, remark \"CJ-09. 30K/25K/10K/8K.\" About 50 %. "
              "(2) SATURN J → CJ-2 behind Marina L, IF Marina L is declared at last — GEN 3; True Mariner (GEN 2) has the first right but is finishing at Mooring 3. About 35 %. "
              "NOT EXPECTED: CSSC Cape Town, Kypros Bravery, Aquavita Air — CJ-7 (Darya Tiana, about 20:00 on 26 Dec to 05:00 on 27 Dec) and CJ-8 (Vishva Vijay, list ETC 27 Dec 02:15) both open about 27 Dec; CSSC Cape Town's two berths side by side are a matter for the meeting of 26 Dec. "
              "THE ENGINE: True Mariner CJ-2 (if Marina L goes) and Royal Chiba CJ-16 behind El Matador at 19:01 on 26 Dec — it does not read \"CJ-09\" in her remark and does not project CJ-9 / 10. "
              "DECLARE: Predator; perhaps Marina L; perhaps El Matador (17,170 MT left at 07:00 on 24 Dec, about 17:00 on 26 Dec at her rate — an export bag vessel, never called sure). NOT: Manami Coral, Haj Ali, Darya Tiana, Vishva Vijay, Nesreena, Orient Glory, V Pacific, Rider and the four berthed by programme 25.12. "
              "HP BID: CSSC Cape Town (HP 1), Kypros Bravery (HP 2), Aquavita Air (HP Y, ready 11:00 on 25 Dec) — no berth for them in this window. NORM + 15 %: Eva Shanghai, Bell Bay, Ri Yun. "
              "WHAT THE CALL CANNOT SEE, told to Mihir: a vessel made ready AT the meeting — Saturn J on 23 Dec, Hasoonlit and Haje Nafela on 24 Dec — and why Marina L stays. To be scored against programme 26.12."}
k = "\n {d:'12-24',at:'12-24 11:49',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; B.s = B.s[:a] + " " + js(ML) + ",\n" + B.s[a:]
B.wrow('Royal Chiba', q('ADVANCE CALL for the meeting of 25 Dec (sent 15:44 on 24 Dec): CJ-9 behind Predator — about 50 %'))
B.wrow('Saturn J', q('ADVANCE CALL for the meeting of 25 Dec (sent 15:44 on 24 Dec): CJ-2 behind Marina L, if Marina L is declared at last — about 35 %; True Mariner (GEN 2) has the first right'))
B.wrow('True Mariner', q('NOT in the advance call for 25 Dec: GEN 2 and first in the General line, but she is finishing at Mooring 3 (5,050 MT left at 07:00 on 24 Dec) — the engine has her at CJ-2 behind Marina L'))
B.wrow('Aquavita Air', q('NOT in the advance call for 25 Dec: no deep berth opens before CJ-7 / CJ-8, about 27 Dec'))

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Sarocha Naree', [("etb:null,", "etb:'12-25',")], P + ": IN at CJ-5 · 31½–40¼ · \"SGR\" — behind Lanna Naree (OUT 10:00 on 25 Dec) → alongside about 12:15 on 25 Dec, est. The board had called CJ-1 (or CJ-15A)")
tl('Singan', [("etb:null,", "etb:'12-25',")], P + ": IN at CJ-15A · 161¾–171¾ · \"SGR\" — behind Spica Eternity (OUT 17:55 on 25 Dec) → alongside about 20:10 on 25 Dec, est")
tl('Zhe Hai 1', [], P + ": OUT 24 DEC 23:00 · draft 6.5 m · night sailing → HASOONLIT (sugar in bags) \"6.5K\"")
tl('Spica Eternity', [], P + ": OUT 25 DEC 17:55 · draft 6.13 m → SINGAN \"SGR\"")
tl('Bell Bay', [], L + ": SGR 3 · GEN 10 · now the senior log vessel waiting — Sarocha Naree and Singan are berthed by programme 25.12; both SAAGAR places are taken again")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 24.12 and DPR 23.12, the signal sheets to the day sheet of 24 Dec (amended 08:35), list 24.12 (revised) and programme 25.12',", ln); assert 'programme 25.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg152_liq.py').read())
for x in oe:
    if x.get('eta') and x['eta'].startswith('01-'): x['rem'] += ' · her ETA is 1 Jan 2027 — shown here at the end of 31 Dec, because the board\'s clock carries no year'; x['eta'] = '12-31 23:59'   # January 2027 — h('MM-DD HH:MM') carries no year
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
def nx(n, c, qty, ag, how): return {'n': n, 'rank': '', 'c': c, 'q': qty, 'u': 'MT', 'ag': ag, 'how': how}
def nxt(name, how, show=None):
    x = part(name); return {'n': show or x['n'], 'rank': x.get('rank', ''), 'c': x['c'], 'q': x['q'], 'u': 'MT', 'ag': x['ag'], 'how': how + ' · ' + x['rem']}
BER = [
 {'b': 'OJ-1', 'prev': prev('Chem Star', 'CPO', 10500, 'Scorpio', '12-23 10:55', D + ' (sailing table): left OJ-1 at 10:55 on 23 Dec — 10,500 MT'),
  'now': now('Xena', 'CDSBO', 18500, 144.09, '12-23 12:20', 'Interocean', D + ': MADE FAST 12:20, commenced 15:06 on 23 Dec · 5,259 MT off by 07:00 on 24 Dec; 13,241 left · ' + L + ': norm 300 · ETC 26 Dec 08:00', '300', '12-26 08:00')},
 {'b': 'OJ-2', 'prev': prev('Stolt Sequoia', 'Chemicals', 8071, 'JM Baxi', '12-24 11:00', D + ': 251 MT left at 07:00 on 24 Dec · ' + SD + ': OUT 11:00 on the 08:35 amendment · pilot Pathak (the signal hour)'),
  'now': now('Bow Lynx', 'Chemicals', 2990, 154, '12-24 13:00', 'GAC Shg', SD + ': IN on completion · OTB → OJ-2 · pilot Pathak — behind Stolt Sequoia (out 11:00), alongside about 13:00 on 24 Dec, est · ' + L + ': "B\'TODAY" at OJ-2 (the list spells her "BOW LYXN")', est=True),
  'out': '12-25 07:10', 'outBy': P + ': OUT 25 Dec 07:10 · draft 6.1 m', 'next': nxt('Bangkok Chemi', P + ': IN at OJ-2 behind Bow Lynx')},
 {'b': 'OJ-3', 'prev': prev('Golden Cygnus', 'NLDFA', 6644, 'Dirgh', '12-24 11:00', D + ': 250 MT left at 07:00 on 24 Dec · ' + SD + ': SHIFT to OTB 11:00 on the 08:35 amendment · pilot Sandeep (the signal hour)'),
  'now': now('Stolt Breland', 'Chemicals (export)', 7070, 182.72, '12-24 13:00', 'JM Baxi', SD + ': IN 10:15 · OTB → OJ-3 · pilot Deepak — behind Golden Cygnus (out 11:00), alongside about 13:00 on 24 Dec, est · ' + L + ': "B\'TODAY" at OJ-3 · export', est=True, ie='EXP')},
 {'b': 'OJ-4', 'prev': prev('SK Catalonia', 'Chemicals', 16433, 'GAC Shg', '12-23 06:30', D + ' (sailing table): left OJ-4 at 06:30 on 23 Dec with 500 MT still on board — she is back on the waiting list for it (rank 3C)'),
  'now': now('Marvels', 'MS / HSD', 30000, 179.9, '12-23 07:48', 'Atlantic Shg', D + ': MADE FAST 07:48, commenced 09:48 on 23 Dec · 11,161 MT off by 07:00 on 24 Dec; 18,839 left · ' + L + ': norm 550 · ETC 25 Dec 18:20', '550', '12-25 18:20'),
  'out': '12-24 14:48', 'outBy': SD + ': OUT 14:48 · pilot Deepak — to OTB on her agent\'s account, with most of her cargo on board (programme 24.12: "SHIFTING TO OTB ON AGENT REQ.")', 'next': nx('Bow Neon', 'Chemicals', 11373.19, 'GAC Shg', SD + ': IN on completion · OTB → OJ-4 · pilot Karan · ' + L + ': "B\'TODAY" at OJ-4')},
 {'b': 'OJ-5', 'prev': prev('Fareeda 5', 'Chemicals', 6221, 'V-Ocean', '12-23 13:45', D + ': COMPLETED 12:24, left the berth 13:45 on 23 Dec — 6,221 MT'),
  'now': now('Elora 1', 'CPO', 24999, 176, '12-23 15:18', 'Atlantic Shg', D + ': SHIFTED FROM OJ-7 — left OJ-7 at 12:10, RE-MADE FAST at OJ-5 15:18, re-commenced 16:48 on 23 Dec · 6,404 MT in the day; 23,703 off, 1,296 MT left at 07:00 on 24 Dec · ' + L + ': "SHIFTED FROM OJ-7" · norm 650', '650')},
 {'b': 'OJ-6', 'prev': prev('Kashi', 'MS', 21000, 'Atlantic Shg', '12-24 01:05', D + ': COMPLETED 22:24 on 23 Dec, left the berth 01:05 on 24 Dec — 21,000 MT'),
  'now': now('Culture', 'VLSFO', 30000, 179.99, '12-24 03:24', 'Malara', D + ': MADE FAST 03:24, commenced 06:00 on 24 Dec · 280 MT loaded by 07:00; 29,720 to load · export · ' + L + ': no norm or ETC printed', ie='EXP')},
 {'b': 'OJ-7', 'prev': prev('Elora 1', 'CPO', 24999, 'Atlantic Shg', '12-23 12:10', D + ': work stopped 10:00, left OJ-7 at 12:10 on 23 Dec with 7,700 MT on board — shifted to OJ-5 to finish'),
  'now': now('Seaconger', 'CPO', 30000, 177.75, '12-23 13:06', 'James Mackintosh', D + ': MADE FAST 13:06, commenced 16:00 on 23 Dec · 6,559 MT off by 07:00 on 24 Dec; 23,441 left · ' + L + ': norm 650 · ETC 25 Dec 17:15', '650', '12-25 17:15'),
  'out': '12-25 17:15', 'outBy': P + ': OUT 25 Dec 17:15 · draft 7.8 m — her list ETC to the minute', 'next': nxt('Bristol Trader', P + ': IN at OJ-7 behind Seaconger · starboard — THE PROGRAMME PRINTS "MT BANGKOK TRADER"; no tanker of that name is on the list, and Bristol Trader (remark "OJ-PROV1,3,7") is the board\'s reading', 'Bangkok Trader (so printed — Bristol Trader?)')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {'BOW LYXN', 'BOW NEON', 'BANGKOK CHEMI'}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 25.12: OJ-2 Bow Lynx OUT 07:10 on 25 Dec → BANGKOK CHEMI · OJ-7 Seaconger OUT 17:15 on 25 Dec → \"BANGKOK TRADER\" (so printed) · DAY SHEET 24 Dec: Stolt Sequoia and Golden Cygnus out at 11:00 → BOW LYNX at OJ-2 and STOLT BRELAND at OJ-3 · OJ-4 Marvels OUT 14:48 (to OTB on agent's account) → BOW NEON · waiting and expected lines from list 24.12 as revised")
  + "',src:'programme 25.12 · DPA berthing list 24.12.26 (revised) · DPR 24.12 (0700) · HM signal 24 Dec day sheet (disp 0640, amended 0835)',asOf:'12-24 15:35',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL' and "B'TODAY" not in r[21].upper() and not r[0].startswith('*')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT') if not r[0].startswith('*')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};"); old = B.s[a:e]
i = old.index("\n berths:["); j = old.index("\n wait:[")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 24.12.26 (revised) and DPR 24.12: MANDARIN KAOHSIUNG (sugar in bulk 78,210 MT, 14.38 m) is printed \"B'TODAY\" at TT-1 — her ETA is now 15:00 on 24 Dec; no hours yet · STAR ALTAIR (coal 78,611 MT) at TT-3 since 13:30 on 23 Dec, 65,091 MT left · STAR NORITA (petcoke) at TT-4, 21,682 MT left · TT-2 vacant · programme 25.12 prints nothing for Tuna · due: Pan Bicorn (coal 77,425 MT, 14.48 m — ETA and readiness now 20:00 on 25 Dec, \"TT-03\"), DL Dahlia (sugar in bulk, 28 Dec 05:00)") + "',"
  + old[i:j] + "\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
for o, n in (("'Dl Dahlia'", "'DL Dahlia'"), ("'Sk Catalonia'", "'SK Catalonia'"), ("'Jbu Opal'", "'JBU Opal'")):
    assert B.s.count(o) >= 1, o; B.s = B.s.replace(o, n)

# ---------------- open questions ----------------
def close(dkey, add):
    k = "\n {d:'" + dkey; assert B.s.count(k) == 1, (dkey, B.s.count(k))
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    assert ln.count("st:'open'") == 1 and ln.count("fix:'") == 1, dkey
    ln = ln.replace("fix:'", "fix:'" + q(add + ' — EARLIER: ')).replace("st:'open'", "st:'adopted'")
    B.s = B.s[:a] + ln + B.s[e:]
close("23 Dec · CJ-6 and CJ-7 on 24 Dec", "ANSWERED BY PROGRAMME 25.12: the shift came first. Darya Tiana left CJ-4 at 18:00 on 24 Dec at 10.5 m and was given CJ-7 behind Amalfi; CJ-6 went under SPACE to Haje Nafela (169.5 m); CSSC Cape Town (254 m, HP 1) was not berthed. So a working vessel's shift for draught is given ahead of a waiting vessel — even an HP 1 that needs the same berth. The board now counts such a shift as the first taker of the next deep berth")
k = "\n {d:'23 Dec · Marina L not declared'"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]; o = "act:'"; assert ln.count(o) == 1
ln = ln.replace(o, "act:'" + q("24 Dec: AGAIN not printed outward on programme 25.12, with 421 MT left at 07:00 on 24 Dec — two meetings now. Haj Ali, called twice for CJ-2 behind her, was berthed at CJ-3 instead. EARLIER: "))
B.s = B.s[:a] + ln + B.s[e:]
B.save(); print('saved 152d')
