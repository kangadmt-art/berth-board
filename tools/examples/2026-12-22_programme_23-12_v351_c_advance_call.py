#!/usr/bin/env python3
# apply148c — v351 part 3: the ADVANCE CALL for the meeting of 23 Dec (sent to Mihir at 15:10 on 22 Dec with the score), W notes, timber, oil jetties and Tuna from programme 23.12 and the revised list.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 23.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 22.12 (revised)'; D = 'DPR 22.12'; P = 'PROGRAMME 23.12'; SD = 'HM SIGNAL 22 Dec day sheet (disp 06:40)'; SE = 'HM SIGNAL 21 Dec evening sheet (disp 16:50, 19:50)'

ML = {'d': '12-23', 'at': '12-22 15:10', 'basis': 'ADVANCE CALL — programme 23.12 + list 22.12 as revised after the meeting + DPR 22.12; sent to Mihir at 15:10 on 22 Dec with the score of the firm call. It cannot see who is made ready or what is quoted on 23 Dec. To be made firm with the DPR and list of 23 Dec. The engine\'s two berths inside the window, with the board\'s doubts said', 'prog': '',
      'call': [['Haj Ali', '2'], ['Singan', '5']], 'got': [],
      'note': "ADVANCE CALL SENT 15:10 on 22 Dec — two berths: (1) HAJ ALI → CJ-2 behind Marina L (list ETC 09:21, DPR rate about 13:20 on 24 Dec) — rice bags 10,000 MT, GEN 1, \"2SC\": only CJ-2 / 3 (rule 76). The strong one. "
              "(2) SINGAN → CJ-5 behind Lanna Naree (list ETC 19:50 on 23 Dec), if Lanna Naree is declared — logs 32,659 CBM, 10.35 m, GEN 6. THE WEAK ONE, TOLD TO MIHIR: Sarocha Naree (GEN 3) and Eva Shanghai (GEN 4) are senior; the board keeps them out of CJ-5 on draught — Sarocha Naree draws 10.65 m against the berth's 10.5 m (Mihir, 31 Oct: tidal benefit only at CJ-6 to 10), Eva Shanghai on the loaded draught of 50,700 MT of rice. If the port does not hold to draught, the berth goes to one of them. "
              "NOT IN THE CALL: Manami Coral → CJ-3 (steel coils 4,945 MT, STL Y, due 13:00 on 23 Dec, \"not responded\") — the engine has her there at 20:00 on 24 Dec, after the window, once Kadhim has gone and Marina L has left. "
              "DECLARE: Marina L, Lanna Naree (her project cargo decides). NOT: Zhe Hai 1 (about 05:00 on 25 Dec), Amalfi, Spica Eternity, Yasa Mimosa, Darya Tiana, El Matador, V Pacific, Predator, Rider. "
              "HP / QUOTE: CSSC Cape Town is back on the HP column (HP 2 · \"30K,25K,8K. SR NO7 CJ 06 TO 8\"); Kypros Bravery (HP Y, \"CJ 07 TO 09\") is due 20:00 on 23 Dec; Leya (HP Y) on 24 Dec — no place at CJ-6 to 8 before 25 Dec. "
              "NORM + 15 %: Sarocha Naree, Eva Shanghai, Singan, Bell Bay, Lolo Gate. SAROCHA NAREE: nothing seen for her on 23 Dec either; her next chance is a SAAGAR place about 25 Dec. To be scored against programme 24.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Haj Ali', q('ADVANCE CALL for the meeting of 23 Dec (sent 15:10 on 22 Dec): CJ-2 behind Marina L, 24 Dec — GEN 1, "2SC"'))
B.wrow('Singan', q('ADVANCE CALL for the meeting of 23 Dec (sent 15:10 on 22 Dec): CJ-5 behind Lanna Naree, if she is declared — the weak one: Sarocha Naree and Eva Shanghai are senior and are kept out of CJ-5 only on draught'))
B.wrow('Sarocha Naree', q('NOT in the advance call for 23 Dec: 10.65 m against CJ-5\'s 10.5 m — if the port gives tidal benefit there, CJ-5 is hers before Singan'))
B.wrow('Manami Coral', q('NOT in the advance call for 23 Dec: the engine has her at CJ-3 at 20:00 on 24 Dec, after the window'))

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Orient Glory', [("etb:null,", "etb:'12-23',")], P + ": BERTH GIVEN — CJ-15 · 143–155¼ · \"BIT (6.5K)\" · behind Bos Costa (OUT 16:00 on 23 Dec) — alongside about 18:15 on 23 Dec, est · the vacant Bitumen place, as the senior break-bulk vessel of the 6.5K line · norm 6,500 CBM a day")
tl('Zhe Hai 1', [], L + ": norm now 6,500 (was 5,750) · ETC 25 Dec 05:01 (was 18:51)")
tl('Sarocha Naree', [], P + ": NOT berthed — CJ-8 went to a coal vessel on a 25K quote, CJ-15 to Orient Glory (6.5K line), CJ-13 to Nesreena (steel) · her next chance is a SAAGAR place, about 25 Dec")
tl('Singan', [], P + ": not berthed · ADVANCE CALL for the meeting of 23 Dec: CJ-5 behind Lanna Naree, if she is declared — a weak call (Sarocha Naree and Eva Shanghai are senior)")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 22.12 and DPR 21.12, the signal sheets to the day sheet of 22 Dec, list 22.12 (revised) and programme 23.12',", ln); assert 'programme 23.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg148_liq.py').read())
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
fa = part('Fareeda 5'); ka = part('Kashi'); hf = part('Hanyu Freesia')
BER = [
 {'b': 'OJ-1', 'prev': prev('Kruibeke (LPG/C)', 'Propane & butane', 21181.73, 'Atlantic Shg', '12-20 06:05', 'DPR 20.12: COMPLETED 01:42, left the berth 06:05 on 20 Dec'),
  'now': now('Chem Star', 'CPO', 10500, 117.2, '12-20 09:12', 'Scorpio', D + ': 3,490 MT in 24 h; 6,590 off, 3,910 left → about 09:55 on 23 Dec at this rate · ' + L + ': norm 150 · ETC 23 Dec 13:12', '150', '12-23 13:12'),
  'out': '12-23 13:12', 'outBy': P + ': OUT 23 Dec 13:12 · draft 5.5 m', 'next': nxt('Xena', P + ': IN at OJ-1 behind Chem Star · "STARBOARD"')},
 {'b': 'OJ-2', 'prev': prev('No.3 Ocean Pioneer', 'Chemicals', 18447, 'Atlantic Shg', '12-22 11:00', D + ': COMPLETED 06:15 on 22 Dec — 18,447 MT · ' + SD + ': OUT 11:00 · pilot Omesh (the signal hour)'),
  'now': now(hf['n'], hf['c'], hf['q'], 126, '12-22 13:15', hf['ag'], SD + ': IN on completion · pilot Bali — behind No.3 Ocean Pioneer (out 11:00), alongside about 13:15 on 22 Dec, est · ' + L + ': "B\'TODAY" at OJ-2 · no hours printed yet', est=True),
  'out': '12-23 13:00', 'outBy': P + ': OUT 23 Dec 13:00 · draft 4.5 m', 'next': nxt('Stolt Sequoia', P + ': IN at OJ-2 behind Hanyu Freesia')},
 {'b': 'OJ-3', 'prev': prev('Niseko Galaxy', 'CPO / PFAD', 20203, 'Atlantic Shg', '12-21 07:30', 'DPR 21.12: COMPLETED 06:50, left the berth 07:30 on 21 Dec — 20,203 MT'),
  'now': now('Rigel', 'CDSBO', 44000, 182.9, '12-21 11:20', 'Interocean', D + ': from OJ-7 — RE-MADE FAST 11:20, re-commenced 13:24 on 21 Dec · 14,152 MT in 24 h; 38,152 off, 5,848 left → about 17:00 on 22 Dec at this rate · ' + L + ': "S1 EX OJ-7" · norm 650 · ETC 22 Dec 23:21', '650', '12-22 23:21'),
  'out': '12-23 05:30', 'outBy': P + ': OUT 23 Dec 05:30 · draft 7.5 m · "NIGHT SHIFTING TO OTB ON AGENT REQ."', 'next': nxt('Golden Cygnus', P + ': IN at OJ-3 behind Rigel · "NIGHT BERTHING"')},
 {'b': 'OJ-4', 'prev': prev('DS Rosa', 'Chemicals', 6904, 'Nexwave', '12-21 08:10', D + ' (sailing table): left OJ-4 at 08:10 on 21 Dec · DPR 21.12: COMPLETED 05:45 — 6,904 MT'),
  'now': now('SK Catalonia', 'Chemicals', 16433, 151.48, '12-21 13:00', 'GAC Shg', D + ': MADE FAST 13:00, commenced 16:36 on 21 Dec · 4,691 MT off by 07:00 on 22 Dec; 11,742 left · ' + L + ': norm 475 · ETC 23 Dec 03:35', '475', '12-23 03:35'),
  'out': '12-23 03:30', 'outBy': P + ': OUT 23 Dec 03:30 (printed "MT SKY CATALONIA") · draft 6 m · "NIGHT SAILING"', 'next': nxt('Marvels', P + ': IN at OJ-4 behind SK Catalonia · "NIGHT BERTHING"')},
 {'b': 'OJ-5', 'prev': prev('Risen', 'Chemicals', 6165, 'Scorpio', '12-22 09:30', D + ': COMPLETED 06:00 on 22 Dec — 6,165 MT · ' + SD + ': OUT 09:30 · pilot Bali (the signal hour; the real hour comes with the next DPR)'),
  'now': now(fa['n'], fa['c'], fa['q'], 114, '12-22 11:30', fa['ag'], SD + ': IN 08:00 · OTB → OJ-5 · pilot Deepak · "FLOOD" — behind Risen (out 09:30), alongside about 11:30 on 22 Dec, est · ' + L + ': now printed "B\'TODAY" at OJ-5 in place of Lady Yasso · norm 200 · not on programme 23.12', '200', est=True)},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31846, 'Victory Shg', '12-22 06:35', D + ': COMPLETED 01:06, left the berth 06:35 on 22 Dec — 31,846 MT · ' + SE + ': OUT 06:00 "RT" · pilot Mittal'),
  'now': now(ka['n'], 'MS', 21000, 183, '12-22 08:45', 'Atlantic Shg', SE + ': IN on completion · OTB → OJ-6 · pilot Mittal · "FLOOD" — behind Diwakar (left 06:35), alongside about 08:45 on 22 Dec, est · ' + L + ': "B\'TODAY" at OJ-6 · no hours printed yet · not on programme 23.12', est=True)},
 {'b': 'OJ-7', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-21 10:05', D + ': work stopped 07:48, left OJ-7 at 10:05 on 21 Dec — shifted to OJ-3'),
  'now': now('Elora 1', 'CPO', 24999, 176, '12-21 11:48', 'Atlantic Shg', D + ': MADE FAST 11:48, commenced 14:42 on 21 Dec · 10,599 MT off by 07:00 on 22 Dec; 14,400 left · ' + L + ': norm 650 · ETC 23 Dec 08:15', '650', '12-23 08:15'),
  'out': '12-23 12:00', 'outBy': P + ': OUT 23 Dec 12:00 · draft 8.5 m', 'next': nxt('Seaconger', P + ': IN at OJ-7 behind Elora 1 · "STARBOARD"')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 23.12: OJ-4 SK Catalonia OUT 03:30 → MARVELS · OJ-3 Rigel OUT 05:30 (to OTB on agent's request) → GOLDEN CYGNUS · OJ-7 Elora 1 OUT 12:00 → SEACONGER · OJ-2 Hanyu Freesia OUT 13:00 → STOLT SEQUOIA · OJ-1 Chem Star OUT 13:12 → XENA · OJ-5 Fareeda 5 and OJ-6 Kashi stay · waiting and expected lines from list 22.12 as revised")
  + "',src:'programme 23.12 · DPA berthing list 22.12.26 (revised) · DPR 22.12 (0700) · HM signal sheets to the day sheet of 22 Dec (disp 0640)',asOf:'12-22 15:04',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};"); old = B.s[a:e]
i = old.index("\n wait:[")
B.s = B.s[:a] + old[:i] + "\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};" + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
B.save(); print('saved 148c')
