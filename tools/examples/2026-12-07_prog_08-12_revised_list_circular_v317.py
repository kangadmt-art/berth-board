#!/usr/bin/env python3
# apply113a — v317 (Mihir 7 Dec 13:52, no text): PROGRAMME 08.12 (meeting of 7 Dec — the call of 10:15 scored) + LIST 07.12 "_1" (revised after the meeting) + DC circular MR/SH/1120/2026 dt 4.12.2026 (permissible draught Jan–Mar 2027). On the untrimmed v316.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 08.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 08.12'; L = 'LIST 07.12 (revised)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'4',n:'Glimlit',", [("t:'12-08 04:09',lt:'12-08 04:09',", "t:'12-08 13:00',lt:'12-08 04:09',")], P + ": OUT 8 DEC 13:00 · draft 10.15 m → LEM GLADIOLUS, CSTL(30K) — nine hours past her list ETC (the special-case extension the team described; 11,993 MT were left at 07:00 on 7 Dec, about 9 Dec 15:00 at her rate, so she leaves with a balance).")
vedit("{b:'7',n:'Magda P',", [("t:'12-08 12:30',", "t:'12-08 17:30',lt:'12-08 12:30',")], P + ": OUT 8 DEC 17:30 · draft 9.8 m → KEREM, 24 HRS.")
vedit("{b:'9',n:'Blue Cecil',", [("t:'12-07 16:00',est:1,", "t:'12-07 23:30',")], P + ": OUT 7 DEC 23:30 · draft 6.5 m · night sailing → CLEANTEC (ours), night berthing.")
vedit("{b:'15',n:'Boa',", [("t:'12-08 02:10',", "t:'12-08 07:00',lt:'12-08 02:10',")], P + ": OUT 8 DEC 07:00 · draft 13.3 m → CENTURY ZHENGZHOU, GOVT(30K). " + L + ": now printed under SR. NO. 07, not under GOV.")
vedit("{b:'1',n:'Fortunelit',", [("nm:4025,", "nm:2847,"), ("t:'12-09 06:30',", "t:'12-10 08:46',")], L + ": norm now 2,847 · ETC 10 DEC 08:46 (the morning list had 4,025 and 9 Dec 06:30).")
vedit("{b:'8',n:'Eternal Stars',", [], P + ": NOT DECLARED OUT — but a remark on the CJ-07 row reads \"SHIFTING FROM CJ-08 TO TT-04. AGENT'S REQ.\", which can only be her (to top up at Tuna; her loaded draft is 12.59 m and CJ-8 allows 12.0 m). No hour is given; her list ETC stays 8 Dec 16:02.")
# CJ-13: the programme was right — HTK Fortune, not African Tiger
a, b = B.line_of(" {b:'13',n:'African Tiger',"); B.s = B.s[:a] + B.s[b + 1:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',est:1,note:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, q(note))
NEWV = [
 V('13', 'HTK Fortune', (112.5, 124.25), 'Salt in bulk', 32050, 'MT', 'SAAGAR', '12-07 19:15', '12-09 02:00', L + ": OURS (agent MIHIR) · SAAGAR · at CJ-13 \"B'TODAY\" · 112½–124¼ · salt 32,050 MT EXP · 177 m — the revised list now agrees with programme 07.12 (the morning list had printed African Tiger here; the board followed it and was wrong — THE PROGRAMME STANDS OVER THE LIST). She was SGR 8: the SAAGAR place CD Glory leaves is the BULK place while break bulk (Dariya Priya) is alongside, and she was the only ready SAAGAR bulk vessel. Alongside about 19:15 on 7 Dec behind CD Glory (OUT 17:45), est; no norm printed — about 9 Dec 02:00 at 25,000 a day, est.", via='SAAGAR bulk — behind CD Glory'),
 V('10', 'Seagautam', (79.5, 84.5), 'Steam coal in bulk', 6200, 'MT', 'COASTAL', '12-07 15:00', '12-08 15:00', L + ": at CJ-10 \"B'TODAY\" · 79½–84½ · steam coal 6,200 MT IMP · 109.8 m · CSTL X on the waiting sheet · agent Gautam Freight — the GFPL berth. Not on programme 07.12 or 08.12; hours are the board's estimate."),
 V('4', 'Lem Gladiolus', (22.25, 31), 'Ball clay', 50000, 'MT', 'COASTAL', '12-08 14:30', '12-10 08:30', P + ": IN at CJ-4 · 22¼–31 · \"CSTL(30K)\" · behind Glimlit (OUT 8 Dec 13:00) · sailing draft 11.97 m (CJ-4 allows 10.5 m on the new draught circular — she will need the tide or a shift to finish). THE VACANT COASTAL PLACE SOLD ON THE 30K LINE, the way the Govt place is. The board had called her for CJ-8 on an HP bid. Alongside about 14:30 on 8 Dec, est; at 30,000 a day → about 10 Dec 08:30, est.", nm=30000, via='30k/25k quote (Sr No 7) — vacant Coastal place'),
 V('7', 'Kerem', (51.25, 57), 'Manganese ore', 28824, 'MT', '24H', '12-08 19:00', '12-09 19:00', P + ": IN at CJ-7 · 51¼–57 · 24 HRS · behind Magda P (OUT 8 Dec 17:30). The board had called her for CJ-4. Alongside about 19:00 on 8 Dec, est; 24 hours.", ),
 V('9', 'Cleantec', (69, 76.75), 'Pine logs', 28866, 'CBM', 'PPP', '12-08 01:00', '12-11 01:00', P + ": OURS · IN at CJ-9 · 69–76¾ · no category · behind Blue Cecil (OUT 7 Dec 23:30) · night berthing — THE GFPL BERTH, outside the priority lines: she was SGR 7 with six log vessels ahead and berths four days after reporting, the way Blue Cecil did. Alongside about 01:00 on 8 Dec, est; Blue Cecil did about 11,000 CBM a day here → about three days, est."),
 V('15', 'Century Zhengzhou', (141.5, 155.25), 'Salt in bulk', 61320, 'MT', 'GOV', '12-08 08:30', '12-10 09:30', P + ": IN at CJ-15 · 141½–155¼ · GOVT(30K) · behind Boa (OUT 8 Dec 07:00) · sailing draft 13.7 m — AS THE BOARD CALLED. Alongside about 08:30 on 8 Dec, est; at 30,000 a day → about 10 Dec 09:30, est.", nm=30000, via='30k/25k quote (Sr No 7)'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ['HTK Fortune', 'Seagautam', 'Lem Gladiolus', 'Kerem', 'Cleantec', 'Century Zhengzhou']: B.wdel(n)
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
NW = " ['African Tiger','Pine logs',36328,'CBM',180,10.8,'11-18 11:00',{SAAGAR:1,'8K':1},'" + q(L + ": BACK ON THE WAITING SHEET — SGR 1 · 6.5K/8K 1 · no General number · \"SR,NO 07\" · agent Synergy. The morning list had printed her at CJ-13 \"B'TODAY\"; the berth is HTK Fortune's. The revised list prints 1 for both her and Paiwan Ace in the SAAGAR and 6.5K columns; she is the senior (ready 18 Nov against 22 Nov).") + "'],"
B.s = B.s[:e] + (',' if B.s[e - 1] == ']' else '') + "\n" + NW + B.s[e:]
B.rep("['Sarocha Naree','Pine logs',40360,'CBM',199,null,null,{},'", "['Sarocha Naree','Pine logs',40360,'CBM',199.9,10.65,'12-07 01:12',{HP:98,SAAGAR:98,'8K':98},'" + q(L + " (ETA sheet, \"V-2\"): ARRIVED — ETA / readiness 7 Dec 01:12 · HP Y · SGR Y · 8K Y · \"SR NO 7\" · 40,359 CBM · draft 10.65 m · "))
B.rep("['PVT Aroma','Salt in bulk',26000,'MT',165.5,6.1,'12-08 00:00',{SAAGAR:98,'24H':98},'", "['PVT Aroma','Salt in bulk',26000,'MT',165.5,6.1,'12-08 08:00',{SAAGAR:98,'24H':98},'" + q(L + ": ETA / readiness now 8 Dec 08:00 · "))
a = B.s.index("Object.assign(LOA,{'African Tiger':180,'HTK Fortune':177});"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'Seagautam':109.8,'Lem Gladiolus':199.9,'Kerem':171.45,'Cleantec':179.9,'Century Zhengzhou':199.85}); // programme 08.12" + B.s[b:]
B.rep("const PROG_SAIL=new Set(['Zheng Hui (pellets, next call)',", "const PROG_SAIL=new Set(['Glimlit','Magda P','Blue Cecil','Boa','Zheng Hui (pellets, next call)',")
# ---- the call of 7 Dec, scored
ML = {'d': '12-07', 'at': '12-07 10:15', 'basis': 'list 07.12 + DPR 07.12 + HM signal 7 Dec (amended 07:44) — sent to Mihir at 10:15, before the meeting; the board\'s judgment on top of the engine', 'prog': '08.12',
      'call': [['Century Zhengzhou', '15'], ['Lem Gladiolus', '8'], ['Kerem', '4'], ['Paiwan Ace', '7']],
      'got': [['Lem Gladiolus', '4'], ['Kerem', '7'], ['Cleantec', '9'], ['Century Zhengzhou', '15']],
      'note': "ONE OF FOUR RIGHT WITH THE BERTH — Century Zhengzhou at CJ-15, GOVT(30K), behind Boa. THREE OF THE FOUR VESSELS CALLED DID GET A BERTH, but two on the other berth and under another head: Lem Gladiolus at CJ-4 as CSTL(30K) (called CJ-8 on an HP bid) and Kerem at CJ-7, 24 hrs (called CJ-4) — the board had the two berths crossed. Wrong: Paiwan Ace — the Bitumen place was not given to the 6.5K line; CJ-4 went to the vacant COASTAL place on the 30K line instead. Missed: Cleantec at CJ-9 (the GFPL berth, which the board does not project). "
              "DECLARATIONS: three of four right — Boa (out 8 Dec 07:00), Magda P (17:30), Glimlit (13:00, nine hours past her ETC — an extension, then out with a balance). Eternal Stars was called and is NOT declared; she shifts to Tuna (TT-04) at the agent's request instead. Dariya Priya not declared, as called. HP BID: none was made (Lem Gladiolus took 30K under Coastal) — called wrong. DECLINE: none, as called. "
              "Also: on the morning list the board put African Tiger at CJ-13 against programme 07.12; the revised list restores HTK Fortune — the programme stands over the list."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.rep("got:[['Sohar','7'],['Eternal Stars','8'],['HTK Fortune','13'],['Yangtze Alpha','14']],/* list 07.12 prints African Tiger at CJ-13, not HTK Fortune */", "got:[['Sohar','7'],['Eternal Stars','8'],['HTK Fortune','13'],['Yangtze Alpha','14']],")
# ---- our vessels
a = B.s.index(" 'HTK Fortune':{fixed:[],"); e = B.s.index("]}};", a)
B.s = B.s[:a].rstrip().rstrip(',') + "};" + B.s[e + 4:]
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:'" + exp + "',b:'" + b + "',slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '7 Dec 13:55 · programme 08.12 + revised list 07.12 (board v317)'
add('HTK Fortune', T, '12-07 19:15', '13', 'PROGRAMMED — CJ-13 · SAAGAR · behind CD Glory this evening', 'The revised list 07.12 prints her at CJ-13 "B\'TODAY" under SAAGAR, as programme 07.12 did. The board\'s morning entry (African Tiger there, HTK Fortune waiting) followed the first list of the day and was wrong. She got the SAAGAR bulk place although SGR 8 — the log vessels ahead of her are break bulk and that place is held by Dariya Priya.')
add('Cleantec', T, '12-08 01:00', '9', 'PROGRAMMED — CJ-9 (GFPL berth) · behind Blue Cecil, tonight', 'Programme 08.12: Blue Cecil out 7 Dec 23:30, Cleantec in, night berthing. Outside the priority lines — she was SGR 7. The board did not call it: it does not project the GFPL berths.')
add('Paiwan Ace', T, '12-09 01:00', '16', 'NOT PROGRAMMED — the call for CJ-7 was wrong · next: Dariya Priya\'s SAAGAR place, behind African Tiger', 'Programme 08.12 gave CJ-4 to Lem Gladiolus under CSTL(30K) and CJ-7 to Kerem (24 hrs); the Bitumen place was not offered to the 6.5K line. On the revised list African Tiger is back on the waiting sheet as SGR 1 / 6.5K 1 and is senior to her. The SAAGAR break-bulk place opens when Dariya Priya finishes at CJ-16 (about 8 Dec 22:30 on her DPR pace) — that one is African Tiger\'s. Paiwan Ace needs a second opening: the 6.5K line, or the GFPL berth the way Blue Cecil and Cleantec went. The hour shown is the earliest the SAAGAR place opens, not her date.')
k = "\n {n:'Cleantec',"; a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q(P + ": IN AT CJ-9 (GFPL berth) behind Blue Cecil (out 7 Dec 23:30) — tonight · ") + ln[i:] + B.s[b:]
k = "\n {n:'Blue Cecil',"; a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q(P + ": OUT 7 Dec 23:30 → Cleantec · ") + ln[i:] + B.s[b:]
k = "\n {n:'African Tiger',"; a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q(L + ": STILL WAITING — SGR 1 · 6.5K/8K 1; CJ-13 went to HTK Fortune (salt, SAAGAR bulk) · ") + ln[i:] + B.s[b:]
k = "\n {n:'Sarocha Naree',"; a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; assert ln.count("eta:'12-11',") == 1; ln = ln.replace("eta:'12-11',", "eta:'12-07 01:12',"); i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q(L + ": ARRIVED 7 Dec 01:12 · ready · HP Y · SGR Y · 8K Y · ") + ln[i:] + B.s[b:]
B.rep("upto:'7 Dec 1800 — programme 07.12; berth facts from list 07.12 and DPR 07.12',", "upto:'8 Dec 1800 — programme 08.12; berth facts from list 07.12 (revised) and DPR 07.12',")
# ---- circular
N = {'d': '7 Dec', 'src': 'Mihir (chat)', 'ref': 'MR/SH/1120/2026', 'rd': '04.12.2026', 'iso': '2026-12-04', 'kind': 'Reference', 't': 'Permissible draught for ships and tankers, January to March 2027 (Deputy Conservator circular)',
     's': 'High-water times and maximum permissible channel draught for every tide of January, February and March 2027 (range about 13.45 m to 15.66 m). Conditions: large container vessels up to 350 m subject to tide; vessels slower than 8 knots move in dark hours with one more tug, chargeable (not tugs or barges); berthing at buoy moorings in daylight only; no anchoring at the Kandla Creek inner anchorage except in emergency. Oil jetties: OJ-1 10.6 m / 185 m / 65,000 DWT · OJ-2 10.3 m / 183 m / 52,000 · OJ-3 10.6 m / 213.4 m / 40,000 (183 m if a 213 m tanker is at OJ-2) · OJ-4 10.70 m / 216 m / 56,000 · IFFCO 9.5 m (up to 10.7 m on the tide) / 216 m / 45,000 · OJ-6 10.1 m / 216 m / 45,000 · OJ-7 13.0 m / 230 m / 65,000 · OJ-8 8.5 m / 220.8 m. CARGO BERTHS: I to V 10.5 m · VI to X 12.0 m · XI 14.0 m · XII 14.5 m · XIII 13.5 m · XIV to XVI 14.5 m; tidal benefit over these on the agent\'s undertaking to come back to the permissible draught before the next low water, and beyond 14.5 m case by case. AKBTPL: berths 1 and 3 300 m / 15.0 m, berth 2 230 m / 13.0 m, berth 4 190 m / 13.0 m. Moorings: No II 8.4 m / 180 m, No III 8.9 m / 190 m. Signed by the Deputy Conservator. 5 pages.',
     'eff': 'Replaces the Oct–Dec table from 1 January: the draught checks, the 14 m tide rule and the high-water line in the header must use these tides from 1 Jan 2027. Berth draughts as printed: CJ-1 to 5 take 10.5 m, CJ-6 to 10 take 12.0 m, CJ-13 13.5 m, CJ-14 to 16 14.5 m — a loaded salt or pellet vessel above 12 m finishes at CJ-13 to 16 or on the tide.', 'st': 'in force', 'file': 'circ/2026-12-04_permissible-draught-jan-mar-2027.pdf', 'pg': 5}
B.rep("const NOTICES=[\n", "const NOTICES=[\n", ) if False else None
a = B.s.index("\n {d:'3 Dec',src:'Mihir (chat)',ref:'Traffic/RP-WB/5876',"); B.s = B.s[:a] + "\n " + js(N) + "," + B.s[a:]
B.rep("t:'High water times, channel draught and berth-wise permissible draught (DC circular)',", "t:'High water times, channel draught and berth-wise permissible draught, October to December 2026 (DC circular)',")
# ---- LIQ programme line
a = B.s.index("const LIQ={prog:'"); B.s = B.s[:a] + "const LIQ={prog:'" + q(P + ": OJ-1 Southern Anoa OUT 8 Dec 05:53 → LPG/C JAG VIKRAM · OJ-3 CT Bright OUT 8 Dec 08:30 → ORIENTAL TULIP (ETA 04:00) or LUBNA (ETA 10:00), whichever comes first · OJ-5 Nymph Thetis shifts to OTB 8 Dec 03:00 · OJ-6 Dawn Mansarovar OUT 7 Dec 23:30 · \"OJ-08\": MV ARRABBIATA (a rice vessel — as printed) · " + L + ": OJ-4 WILLOWS \"B'TODAY\" behind Maritime Guardian · ") + B.s[a + len("const LIQ={prog:'"):]
# ---- header
B.rep("const NOW=h('12-07 10:11');", "const NOW=h('12-07 13:52');")
B.rep("const PROG_END=h('12-07 18:00'); // programme 07.12 (meeting of 6 Dec)", "const PROG_END=h('12-08 18:00'); // programme 08.12 (meeting of 7 Dec)")
B.rep("const HZ=h('12-10 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-18 10:00');", "const HZ=h('12-11 02:00'); let HZRUN=HZ; const OPT_HZ=h('12-18 14:00');")
B.rep('<i>List</i><b>07.12</b>', '<i>List</i><b>07.12 (revised)</b>'); B.rep('<i>Programme</i><b>07.12</b>', '<i>Programme</i><b>08.12</b>')
B.rep("berthing list 07.12 (no list came for 22.11, 24.11 or 06.12) · programme 07.12 ·", "berthing list 07.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 08.12 ·")
B.rep("const BOARD_SRC='list 07.12 · DPR 07.12 (0700) · ", "const BOARD_SRC='programme 08.12 (meeting of 7 Dec) · list 07.12 as revised after the meeting · DPR 07.12 (0700) · ")
B.save(); print('saved 113a')
