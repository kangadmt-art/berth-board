#!/usr/bin/env python3
# apply156b — v359 part 2: the FIRM CALL for the meeting of 25 Dec (sent 13:29 on 25 Dec) with the engine's own call beside it; the score of 24 Dec corrected for the cancelled berthing;
# timber; oil jetty OJ-2; an open question on panels 157–160 at CJ-15A.
import sys, re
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
SL = 'HM SIGNAL 24 Dec evening amendment, last issue (disp 21:15 on 24 Dec; signed again 05:30 on 25 Dec)'

# ---------------- meeting log ----------------
ML = {'d': '12-25', 'at': '12-25 13:29', 'basis': 'FIRM CALL — the advance call (programme 25.12 + list 24.12 revised + DPR 24.12) + the evening signal sheets of 24 Dec to their last issue; no list and no DPR came for 25 Dec (Christmas Day). Sent to Mihir at 13:29 on 25 Dec (the message says 13:35, written ahead of the clock) — the meeting may already have been held. It replaces the advance call sent at 15:44 on 24 Dec and revised at 23:57 (Royal Chiba CJ-9 · Saturn J CJ-2)', 'prog': '',
      'call': [['Saturn J', '2'], ['Royal Chiba', '9'], ['Sarocha Naree', '5']], 'eng': [['Royal Chiba', '5'], ['Saturn J', '2']], 'engAt': '12-25 13:28', 'got': [],
      'note': "FIRM CALL SENT 13:29 on 25 Dec — three berths, with the odds told to Mihir: "
              "(1) SATURN J → CJ-2 behind True Mariner (in from Mooring 3 at 09:00 on 25 Dec with little cargo left) — about 40 %. The engine says the same. "
              "(2) ROYAL CHIBA → CJ-9 behind Predator (5,801 MT left at 07:00 on 24 Dec, about 19:05 on 25 Dec at her rate) — about 45 %. THE ENGINE puts her at CJ-5 instead, as a quote vessel in the vacant Govt place; the board differs because her remark names \"CJ-09\" — a thing the engine does not read. "
              "(3) SAROCHA NAREE → CJ-5 behind Lanna Naree AGAIN — about 40 %, and only if Lanna Naree's cargo is complete before 18:00 on 26 Dec. The last issue of the signal sheet cancelled Lanna Naree's sailing at 11:00 on 25 Dec \"due to non completion cargo\" and with it Sarocha Naree's berthing; programme 25.12 had paired the two, and the board expects the port to pair them again. The engine does not have her in this window. "
              "CJ-15A IS NOT AN ANSWER FOR HER while El Matador lies at CJ-16 — worked out for Mihir's team on 25 Dec from where vessels have lain: a 200 m vessel needs 160½–171¾ there (Belmoira, Meghna Prestige, Star New London, Katerina K); since 9 Dec no vessel at CJ-15A has started below 161½ (the team speaks of panels 157–160 under maintenance), and from 161½ she would reach 173 (as African Pheasant, 199 m, did when the CJ-16 vessel started at 175) — half a panel from El Matador's 173½. That is why Singan (180 m, SGR 2) has CJ-15A although Sarocha Naree is SGR 1. "
              "NOT EXPECTED: CSSC Cape Town, Kypros Bravery, Aquavita Air — no deep berth opens before CJ-7 and CJ-8, about 27 Dec. DECLARE: True Mariner, Predator; perhaps Lanna Naree; perhaps El Matador. To be scored against programme 26.12."}
k = "\n {d:'12-25',at:'12-24 15:44',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); B.s = B.s[:a] + " " + js(ML) + "," + B.s[e:]
def mrow(key, subs):
    k = "\n " + key; assert B.s.count(k) == 1, key
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    for o, n in subs:
        assert ln.count(o) == 1, (key, o[:50], ln.count(o)); ln = ln.replace(o, n)
    B.s = B.s[:a] + ln + B.s[e:]
mrow("{d:'12-24',at:'12-24 11:49',", [
  ("['Manami Coral','4'],['Sarocha Naree','5'],['Haje Nafela','6'],", "['Manami Coral','4'],['Haje Nafela','6'],"),
  ("note:'ADDED 23:57 on 24 Dec:", "note:'" + q("CORRECTED 13:29 on 25 Dec: SAROCHA NAREE DID NOT BERTH. The programme had her at CJ-5 behind Lanna Naree; the last issue of the signal sheet cancelled Lanna Naree's sailing \"due to non completion cargo\" and her berthing with it. She is taken out of the berthed list, so the firm call of 24 Dec now stands at 1 OF 3 BERTHED (Haj Ali, at CJ-3) and the engine's own list at 3 of 6. The board had said Lanna Naree would not go — on that one point it was right, and the programme was not. ") + "ADDED 23:57 on 24 Dec:")])
B.wrow('Sarocha Naree', q('FIRM CALL for the meeting of 25 Dec (sent 13:29): CJ-5 behind Lanna Naree again — about 40 %, only if Lanna Naree\'s cargo is complete before 18:00 on 26 Dec. CJ-15A does not take her 199.9 m while El Matador lies at CJ-16 and panels 157–160 are out of use'))
B.wrow('Saturn J', q('FIRM CALL for the meeting of 25 Dec (sent 13:29): CJ-2 behind True Mariner — about 40 %'))
B.wrow('Royal Chiba', q('FIRM CALL for the meeting of 25 Dec (sent 13:29): CJ-9 behind Predator — about 45 %. The engine has her at CJ-5 in the vacant Govt place; it does not read the "CJ-09" of her remark'))

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Sarocha Naree', [("etb:'12-25',", "etb:null,")], SL + ": HER BERTHING AT CJ-5 IS CANCELLED — Lanna Naree's sailing at 11:00 on 25 Dec was cancelled \"due to non completion cargo\"; she is back in the queue. CJ-15A, behind Spica Eternity, does not take her 199.9 m while El Matador lies at CJ-16 from 173½ and nothing at CJ-15A starts below 161½: she would need 160½–171¾. FIRM CALL for 25 Dec: CJ-5 behind Lanna Naree again, about 40 %")
tl('Zhe Hai 1', [], SL + ": the move at 20:30 on 24 Dec is re-written from SHIFT to OUT")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 24.12 and DPR 23.12, the signal sheets to the last issue of the evening amendment of 24 Dec (disp 21:15; signed 05:30 on 25 Dec), list 24.12 (revised) and programme 25.12',", ln); assert 'signed 05:30' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetty OJ-2 ----------------
o = "{b:'OJ-2',prev:{n:'Stolt Sequoia',"; assert B.s.count(o) == 1
a = B.s.index(o); e = B.s.index("\n", a); old = B.s[a:e]
m = re.search(r"next:\{n:'Bangkok Chemi',rank:'([^']*)',c:'([^']*)',q:([0-9.]+),u:'MT',ag:'([^']*)'", old); assert m, old[:300]
new = {'b': 'OJ-2', 'prev': {'n': 'Bow Lynx', 'c': 'Chemicals', 'q': 2990, 'u': 'MT', 'ie': 'IMP', 'ag': 'GAC Shg', 'out': '12-25 03:00', 'outBy': SL + ': OUT 03:00 on 25 Dec · pilot G. Raj (07:10 on the earlier issue and on programme 25.12) — the signal hour'},
       'now': {'n': 'Bangkok Chemi', 'c': m.group(2), 'q': float(m.group(3)) if '.' in m.group(3) else int(m.group(3)), 'u': 'MT', 'ie': 'IMP', 'loa': None, 'f': '12-25 05:00', 'est': 1, 'nm': '', 'rank': m.group(1), 'ag': m.group(4), 'note': SL + ': IN on completion · OTB → OJ-2 · pilot G. Raj — behind Bow Lynx (out 03:00), alongside about 05:00 on 25 Dec, est · PROGRAMME 25.12: IN at OJ-2'}}
B.s = B.s[:a] + js(new) + ("," if old.rstrip().endswith(",") else "") + B.s[e:]

# ---------------- open question for the team ----------------
def row(d, ask, v, exp, act, why, fix):
    return "{d:'" + q(d) + "',ask:'" + q(ask) + "',who:'the team',v:'" + q(v) + "',exp:'" + q(exp) + "',act:'" + q(act) + "',why:'" + q(why) + "',fix:'" + q(fix) + "',st:'open'},"
N = row("25 Dec · CJ-15A: panels 157 to 160", "Are panels 157 to 160 (between CJ-15 and CJ-15A) out of use — for maintenance or anything else? From which date, to which date, and which panel numbers exactly?",
        "Which vessel lengths CJ-15A can take.",
        "The board counts the whole stretch between the CJ-15 vessel and the CJ-16 vessel as free, so it gives CJ-15A to a 200 m vessel.",
        "Since 9 Dec no vessel at CJ-15A has started below 161½: 161½, 161¾, 162¼, 162½, 163, 164¼. Before 9 Dec four 200 m vessels lay at 160½–171¾ and others started at 156¼ to 160. With El Matador at CJ-16 from 173½, a start at 161½ leaves room for about 180 m (Spica Eternity, Singan) and not for Sarocha Naree's 199.9 m.",
        "Mihir's team asked the board on 25 Dec to try Sarocha Naree at CJ-15A with panels 157–160 taken out.",
        "Until answered: the engine is unchanged; the board checks every CJ-15A call by hand against a start no lower than 161½ and says so in the call.")
B.rep("const LEARN=[\n", "const LEARN=[\n " + N + "\n")
B.save(); print('saved 156b')
