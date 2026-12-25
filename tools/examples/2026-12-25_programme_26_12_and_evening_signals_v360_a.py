#!/usr/bin/env python3
# apply157a — v360 part 1 (Mihir 25 Dec 23:01, no text; AFTER the meeting of 25 Dec): PROGRAMME 26.12 (TF/SH/2102 dt 25 Dec; saved 15:38) and the EVENING SIGNAL SHEET of 25 Dec (disp 17:20) into the quay —
# Rova CJ-4 (SPACE A/C) · Ri Yun CJ-9 · CSSC Cape Town CJ-8 (HP 49.5K) · Eva Shanghai CJ-7 (SR NO.7) · Haje Nafela warps · and, by signal only, Lanna Naree out and SAROCHA NAREE in at CJ-5.
# Header; the signal sheet page. No call and no score in this part.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 26.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 26.12'; S = 'HM SIGNAL 25 Dec evening sheet (disp 17:20)'; L = 'LIST 24.12 (revised)'
def find(prefix, must):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    return hits[0]
def vrow(prefix, must, subs, note):
    a, b = find(prefix, must); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' ') + tail[6:] + B.s[b:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None, slot=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%s%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("slot:'%s'," % slot) if slot else '', ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

# ---------------- vessels going out ----------------
vrow("{b:'4',n:'Manami Coral',", "slot:'SPACE'", [("f:'12-24 19:15',t:'12-26 19:15',est:1,", "f:'12-24 19:15',t:'12-25 21:30',est:1,")], S + ": OUT 21:30 on 25 Dec · 24–29¼ → OTB · pilot G. Raj. " + P + ": OUT 26 DEC 00:00 · draft 5.41 m · \"NIGHT SAILING\" → ROVA \"SPACE A/C\" (the programme prints this row against \"CJ-01\" — the panels are CJ-4's). Steel coils 4,945 MT done in about a day; the board had given her two.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("t:'12-25 19:05',lt:'12-22 10:52',est:1,", "t:'12-26 00:00',lt:'12-22 10:52',est:1,")], S + ": OUT on completion · \"RT\" · 69–76½ → OTB · pilot G. Raj, after he takes Manami Coral out at 21:30 and brings Rova in → about midnight, est. " + P + ": OUT 25 DEC 22:30 · draft 9.9 m · night sailing → RI YUN. DECLARED, as called.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-26 11:00',lt:'12-23 19:50',est:1,", "t:'12-26 03:00',lt:'12-23 19:50',est:1,")], S + ": OUT on completion · \"RT\" · 31–39 → OTB · pilot Verma, after Seaconger (22:00) and Ri Yun → about 03:00 on 26 Dec, est. SHE IS ON NO PROGRAMME — programme 26.12 does not print her; the sailing cancelled on the morning of 25 Dec (\"non completion cargo\") comes back on the evening sheet, and SAROCHA NAREE comes in behind her.")
vrow("{b:'7',n:'Darya Tiana',", "f:'12-25 14:15'", [("f:'12-25 14:15',t:'12-27 05:00',est:1,", "f:'12-25 14:15',t:'12-26 15:00',est:1,")], P + ": OUT 26 DEC 15:00 · draft 13.3 m → EVA SHANGHAI \"SR NO.7\". DECLARED — fourteen hours before the board's hour (05:00 on 27 Dec, at the 19,205 a day of 23 Dec); the declared hour is even ahead of her quoted 25,000 a day (about 20:00 on 26 Dec). No DPR came for 25 Dec, so the board had no fresh rate.")
vrow("{b:'8',n:'Vishva Vijay',", "cat:'COASTAL'", [("t:'12-27 02:15',", "t:'12-26 14:00',")], P + ": OUT 26 DEC 14:00 · draft 8.0 m → CSSC CAPE TOWN \"HP (49.5K)\". DECLARED — twelve hours before her list ETC (27 Dec 02:15): 66,084 MT left at 07:00 on 24 Dec, so she is working at about 29,000 a day against her quoted 25,000.")
vrow("{b:'6',n:'Haje Nafela',", "slot:'SPACE'", [("p:[40.5,48],", "p:[39.5,47],")], P + ": WARPS to 39½–47 (\"WARPING AT PANELS\") — one panel towards CJ-5, to make room for Eva Shanghai at 48–55½ and CSSC Cape Town at 56¾–67¼. Her panels are changed here now; the warping itself comes before Eva Shanghai berths on the afternoon of 26 Dec.")
vrow("{b:'2',n:'True Mariner',", "cat:'GEN'", [("f:'12-25 10:30',t:'12-26 02:00',est:1,", "f:'12-25 10:30',t:'12-26 18:00',est:1,")], P + ": NOT PRINTED OUTWARD. She came to CJ-2 on the morning of 25 Dec with little cargo left; the board had expected her declared. Her hour here, the end of the programme day, is a guess — she can also sail on a signal, as Marina L and Lanna Naree did.")
vrow("{b:'16',n:'El Matador',", "cat:'GEN'", [], P + ": NOT PRINTED OUTWARD — the DPR rate of 24 Dec has her done about 17:00 on 26 Dec; her list ETC is 5 Jan. No DPR came for 25 Dec.")

# ---------------- vessels coming in ----------------
NEWV = [
 V('4', 'Rova', (23.75, 27.75), 'Guar meal + project cargo', 1552, 'MT', 'GEN', '12-25 23:00', '12-27 06:00', S + ": IN on completion · OTB → 23¾–27¾ · pilot G. Raj — behind Manami Coral (out 21:30 on 25 Dec) → alongside about 23:00 on 25 Dec, est. " + P + ": IN · 23¾–27¾ · \"SPACE A/C\" · night berthing (printed against \"CJ-01\"; the panels are CJ-4's). Guar meal and project cargo, 1,552 MT — no norm printed; the board gives her a little over a day. " + L + ": GEN 12 · \"CJ-2,3,4 REQUIRE TWO SHORE CRANES / CJ 13-16. REQUIRE HMCS\" · 89 m · 3.6 m · agent Marcons · ready from 09:50 on 23 Dec. NOT IN THE CALL — neither the board nor the engine had her: the 5¼ panels Manami Coral leaves take only a short vessel.", via='space account ("SPACE A/C") — outside the priority lines; the gap Manami Coral leaves fits her 89 m', slot='SPACE'),
 V('5', 'Sarocha Naree', (29.75, 38.5), 'Pine logs', 40360, 'CBM', 'SAAGAR', '12-26 05:15', '01-05 07:25', S + ": IN on completion · OTB → 29¾–38½ · pilot Verma — behind Lanna Naree (out on completion, about 03:00 on 26 Dec) → alongside about 05:15 on 26 Dec, est; 40,360 CBM at 4,000 a day → about 07:25 on 5 Jan, est. SHE IS BERTHED BY SIGNAL — programme 26.12 does not print her. CALLED by the board for CJ-5 behind Lanna Naree (firm call of 25 Dec, about 40 %): right, at the berth named; the engine did not have her. " + L + ": SGR 1 · GEN 5 · \"SR NO 7\" · 199.9 m · 10.65 m · agent Synergy · reported 01:12 on 7 Dec.", nm=4000, via='SGR 1 — by signal, not by programme: the berth her cancelled berthing of 25 Dec had named, behind Lanna Naree'),
 V('7', 'Eva Shanghai', (48, 55.5), 'Rice bags', 50700, 'MT', 'GEN', '12-26 17:15', '01-06 16:00', P + ": IN at CJ-7 · 48–55½ · \"SR NO.7\" — behind Darya Tiana (OUT 15:00 on 26 Dec) → alongside about 17:15 on 26 Dec, est; 50,700 MT at norm + 15 % (4,629 a day) → about 6 Jan, est — the board's sum, no ETC is printed yet. A BAG VESSEL AT CJ-7 again. " + L + ": 8K 1 · GEN 6 · \"SR NO 7.\" · 199.99 m · 7 m · agent BS Shg · reported 04:18 on 10 Dec. NOT IN THE CALL: the board had CJ-7 opening only on 27 Dec. The rule of 19 Dec holds — a berth no line takes goes to the senior-most ready vessel carrying \"SR NO 7\": Sarocha Naree (7 Dec) has CJ-5, Eva Shanghai (10 Dec) is next.", nm=4629, via='Sr. No. 7 — norm + 15 % · the senior-most ready vessel carrying "SR NO 7" once Sarocha Naree has CJ-5 · printed "SR NO.7"', slot='SR7'),
 V('8', 'CSSC Cape Town', (56.75, 67.25), 'US steam coal', 111605, 'MT', 'HP', '12-26 16:15', '12-28 22:20', P + ": IN at CJ-8 · 56¾–67¼ · \"HP (49.5K)\" — behind Vishva Vijay (OUT 14:00 on 26 Dec) → alongside about 16:15 on 26 Dec, est; 111,605 MT at her bid of 49,500 a day → about 22:20 on 28 Dec, est. SHE IS 255 m AND GETS ONE BERTH: 10½ panels, a panel and a quarter into CJ-7, with Eva Shanghai (200 m) at 48–55½ and Haje Nafela warped to 39½–47 — the port made the room by moving the neighbours, not by giving two berths. The programme prints no draught remark (14.12 m on the list). " + L + ": HP 1 · SGR 4 · GEN 11 · \"30K,25K,SR NO7.\" · agent James Mackintosh · ready from 06:18 on 22 Dec. NOT IN THE CALL — the board said no deep berth would open before 27 Dec: Vishva Vijay and Darya Tiana were declared half a day earlier than the board's hours.", nm=49500, via='HP 1 — printed "HP (49.5K)": her bid, 49,500 MT a day'),
 V('9', 'Ri Yun', (69, 76.5), 'Scrap', 30057, 'MT', 'PPP', '12-26 02:15', '12-29 20:30', S + ": IN on completion · OTB → 69–76½ · pilot Verma — behind Predator (out on completion, about midnight) → alongside about 02:15 on 26 Dec, est. " + P + ": IN at CJ-9 · 69–76½ · night berthing · no category printed. Scrap 30,057 MT: at 8,000 a day → about 20:30 on 29 Dec — the board's figure, no norm is printed for her yet. " + L + ": 8K 2 · GEN 13 · \"SR NO.7\" · 171.59 m · 10.5 m · agent Genesis · arrived 18:00 on 23 Dec. NOT IN THE CALL — the board had named ROYAL CHIBA for CJ-9 (her remark asks for it); the berth's operator took Ri Yun.", nm=8000, via='GFPL berth (CJ-9) — no category printed on programme 26.12; 8K 2 · GEN 13 · "SR NO.7" on the list'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ('Rova', 'Sarocha Naree', 'Eva Shanghai', 'CSSC Cape Town', 'Ri Yun'): B.wdel(n)
B.rep("Object.assign(LOA,{'True Mariner':179.97,'Hasoonlit':179.92,", "Object.assign(LOA,{'Rova':89,'Sarocha Naree':199.9,'Eva Shanghai':199.99,'CSSC Cape Town':255,'Ri Yun':171.59,'True Mariner':179.97,'Hasoonlit':179.92,")
B.rep("const PROG_SAIL=new Set(['Marina L','Zhe Hai 1',", "const PROG_SAIL=new Set(['Manami Coral','Predator','Darya Tiana','Vishva Vijay','Marina L','Zhe Hai 1',")

# ---------------- header ----------------
B.rep("const NOW=h('12-25 13:24');", "const NOW=h('12-25 23:01');")
B.rep("const PROG_END=h('12-25 18:00'); // programme 25.12 (meeting of 24 Dec)", "const PROG_END=h('12-26 18:00'); // programme 26.12 (meeting of 25 Dec)")
B.rep("const HZ=h('12-28 00:00'); let HZRUN=HZ;", "const HZ=h('12-29 00:00'); let HZRUN=HZ;")
B.rep('<i>Programme</i><b>25.12</b>', '<i>Programme</i><b>26.12</b>')
B.rep('<i>Signals to</i><b>24 Dec evening, last issue (disp 2115)</b>', '<i>Signals to</i><b>25 Dec evening (disp 1720)</b>')
B.rep("· programme 25.12 · DPR 24.12 (position 07:00) · HM signal sheets to the last issue of the evening amendment of 24 Dec (disp 21:15; signed again 05:30 on 25 Dec) ·", "· programme 26.12 · DPR 24.12 (position 07:00; no list and no DPR came for 25.12) · HM signal sheets to the evening sheet of 25 Dec (disp 17:20) ·")
B.rep("const BOARD_SRC='HM signal 24 Dec evening amendment, last issue", "const BOARD_SRC='HM signal 25 Dec evening sheet (disp 1720) · programme 26.12 (meeting of 25 Dec; saved 15:38 on 25 Dec) · HM signal 24 Dec evening amendment, last issue")

# ---------------- signal sheet page ----------------
k = "\n ['HM SIGNAL 24 Dec evening sheet (disp 15:25) with its amendment (disp 18:40, 20:15, 20:30, 21:15;"; assert B.s.count(k) == 1
a = B.s.index(k) + 1
E25 = ['HM SIGNAL 25 Dec evening sheet (disp 17:20) — LANNA NAREE OUT and SAROCHA NAREE IN at CJ-5, on no programme; Manami Coral out, ROVA in at CJ-4; Predator out, RI YUN in at CJ-9; five tanker movements. Planned hours and the board\'s estimates; the real ones come with the DPRs', [
  ['19:30', 'OUT', 'Bow Neon', 'OJ-4 → OTB', 'Yadav', '12-25 19:30', 'chemicals · the programme hour'],
  ['o/c', 'IN', 'Aurelian', 'OTB → OJ-4', 'Yadav', '12-25 21:30', 'chemicals for export · behind Bow Neon · alongside about 21:30, est'],
  ['21:30', 'OUT', 'Manami Coral', 'CJ-4 · 24–29¼ → OTB', 'G. Raj', '12-25 21:30', 'steel coils · programme 26.12 had 00:00 on 26 Dec'],
  ['22:00', 'OUT', 'Seaconger', 'OJ-7 → OTB', 'Verma', '12-25 22:00', 'CPO · written "SEA CONGER" · the programme hour'],
  ['23:00', 'OUT', 'Lady Yasso', 'OJ-5 → OTB', 'Yadav', '12-25 23:00', 'CSFO / CDSBO for export · written "LADY YASOO" · programme 26.12 had 05:30 on 26 Dec'],
  ['o/c', 'IN', 'Rova', 'OTB → CJ-4 · 23¾–27¾', 'G. Raj', '12-25 23:00', 'guar meal and project cargo · "SPACE A/C" on programme 26.12 · alongside about 23:00, est'],
  ['o/c', 'OUT', 'Predator', 'CJ-9 · 69–76½ → OTB', 'G. Raj', '12-26 00:00', 'rice bags · "RT" · programme 26.12 had 22:30 on 25 Dec · about midnight, est'],
  ['o/c', 'IN', 'Vari Trader', 'OTB → OJ-5', 'Yadav', '12-26 01:00', 'chemicals · "FLOOD" · the name is hard to read on the sheet; programme 26.12 has "PRELUDE / VARI TRADER, whichever is ready" · est'],
  ['o/c', 'IN', 'Esteem Houston', 'OTB → OJ-7', 'G. Raj', '12-26 02:15', 'CPO · "FLOOD" · behind Seaconger · est'],
  ['o/c', 'IN', 'Ri Yun', 'OTB → CJ-9 · 69–76½', 'Verma', '12-26 02:15', 'scrap · behind Predator · alongside about 02:15, est'],
  ['o/c', 'OUT', 'Lanna Naree', 'CJ-5 · 31–39 → OTB', 'Verma', '12-26 03:00', '"RT" · ON NO PROGRAMME — the sailing cancelled on 25 Dec for non-completion of cargo comes back on this sheet · about 03:00, est'],
  ['o/c', 'IN', 'Sarocha Naree', 'OTB → CJ-5 · 29¾–38½', 'Verma', '12-26 05:15', 'pine logs · SGR 1 · on no programme · alongside about 05:15, est'],
  ['06:00', 'OUT', 'Culture', 'OJ-6 → OTB', 'Deepak', '12-26 06:00', 'VLSFO for export · "RT" · programme 26.12 had 04:00'],
  ['09:00', 'OUT', 'Xena', 'OJ-1 → OTB', 'Deepak', '12-26 09:00', 'CDSBO · "RT" · the programme hour'],
  ['o/c', 'IN', 'Bristol Trader', 'OTB → OJ-1', 'Deepak', '12-26 11:00', 'CDSBO · "FLOOD" · behind Xena · est']]]
B.s = B.s[:a] + " " + js(E25) + ",\n" + B.s[a:]
B.save(); print('saved 157a')
