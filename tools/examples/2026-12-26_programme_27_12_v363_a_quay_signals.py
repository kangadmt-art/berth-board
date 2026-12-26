#!/usr/bin/env python3
# apply160a — v363 part 1 (Mihir 26 Dec 16:56, no text; AFTER the meeting of 26 Dec): PROGRAMME 27.12 (TF/SH/2102 dt 26 Dec; saved 15:05) and the later issues of the day signal sheet of 26 Dec
# (disp 11:59, 12:59, 16:20) into the quay — El Matador out, BOTH tug-and-barge calls in at CJ-16; Nesreena out, ROVA shifts from CJ-4 to CJ-13 "24H"; Rider out. Header; the signal sheet page.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 27.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 27.12'; S = 'HM SIGNAL 26 Dec day sheet, last issue (disp 08:48, 10:35, 11:59, 12:59, 16:20)'; L = 'LIST 26.12 (revised)'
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

vrow("{b:'10',n:'Rider',", "cat:'PPP'", [("t:'12-27 14:45',lt:'12-22 05:31',est:1,", "t:'12-27 17:30',lt:'12-22 05:31',")], P + ": OUT 27 DEC 17:30 · draft 9 m — DECLARED; nobody is printed behind her. The firm call had her as \"perhaps\".")
vrow("{b:'13',n:'Nesreena',", "cat:'STL'", [], P + ": OUT 27 DEC 10:00 · draft 8.2 m → ROVA shifts in from CJ-4, \"24H\". DECLARED, as called.")
vrow("{b:'16',n:'El Matador',", "f:'12-21 00:18'", [("t:'12-26 21:55',lt:'01-05 13:10',est:1,", "t:'12-27 11:00',lt:'01-05 13:10',")], P + ": OUT 27 DEC 11:00 · draft 11.65 m → TUG BOURBON LIBERTY 239 + barge (\"CSTL\", 183¼–188) AND TUG DIMITRA + barge AF 281 (\"PROJ\", 174½–181). DECLARED, as called — thirteen hours after the DPR rate has her done.")
vrow("{b:'2',n:'True Mariner',", "cat:'GEN'", [("t:'12-27 06:25',lt:'12-26 14:48',est:1,", "t:'12-27 06:25',lt:'12-26 18:58',est:1,")], P + ": NOT PRINTED OUTWARD — for the second day. " + L + ": norm now printed 3,450, ETC 26 DEC 18:58. She had 2,387 MT left at 07:00 on 26 Dec. Not on the signal sheet either (to 16:20). She can still sail on a signal, as Marina L did from this berth.")
vrow("{b:'4',n:'Rova',", "slot:'SPACE'", [("f:'12-25 23:00',t:'12-27 12:00',est:1,", "f:'12-25 23:00',t:'12-27 10:30',est:1,")], P + ": SHIFTS TO CJ-13 · 113–119 · \"24H\" — \"SHIFTING FROM CJ-04 ON AGENT REQ. ARRIVAL DRAFT-05.10M. EXPECTED READINESS 17:30 HRS.\", behind Nesreena (OUT 10:00 on 27 Dec). The board takes it that she is ready from 17:30 on 26 Dec and moves when Nesreena has left: off CJ-4 about 10:30 on 27 Dec, est. (If 17:30 is the hour of 27 Dec, she leaves CJ-4 seven hours later.) Nobody is printed into the gap she leaves at CJ-4.")
vrow("{b:'7',n:'Eva Shanghai',", "slot:'SR7'", [], S + ": IN 12:30 — ticked as done.")
vrow("{b:'8',n:'CSSC Cape Town',", "cat:'HP'", [], S + ": IN on completion behind Vishva Vijay (OUT 13:00) — ticked as done.")
NEWV = [
 V('13', 'Rova', (113, 119), 'Guar meal + project cargo', 1552, 'MT', '24H', '12-27 12:15', '12-28 12:15', P + ": SHIFT from CJ-4 → CJ-13 · 113–119 · \"24H\" — on her agent's request, behind Nesreena (OUT 10:00 on 27 Dec) → alongside about 12:15 on 27 Dec, est; under the 24-hour category she is to be done within a day → about 12:15 on 28 Dec, est. Arrival draught 5.10 m. " + L + ": at CJ-4 \"SPACE A/C\" · 1,500 MT guar meal + 52 MT project cargo · her waiting-list remark had said \"CJ-2,3,4 REQUIRE TWO SHORE CRANES / CJ 13-16. REQUIRE HMCS\". NOT IN THE CALL: the board had CJ-13 for Tug Dimitra and the engine for Tan Binh 267.", via='24H — printed "24H": the 24-hour place, vacant; a shift on the agent\'s request from a space-account berth'),
 V('16', 'Tug Bourbon Liberty 239 + barge Globo 1801', (183.25, 188), 'Project cargo', 380, 'MT', 'COASTAL', '12-27 13:15', '12-28 01:00', P + ": IN at CJ-16 · 183¼–188 · \"CSTL\" — behind El Matador (OUT 11:00 on 27 Dec) → alongside about 13:15 on 27 Dec, est; two packages, 380 MT — the board gives her half a day, a guess. " + L + ": CSTL 1 · GEN 4 · \"CJ-16. 2 PKGS.\" · 59.78 m · agent Shantilal · ready from 11:00 on 26 Dec. THE FIRM CALL had named Royal Chiba for CJ-16 and said this tug could go first — she does. The engine, which fills the vacant Govt place ahead of the Coastal line, was wrong on the order.", via='CSTL 1 — printed "CSTL": the Coastal place, vacant since Vishva Vijay sailed; her remark asks for CJ-16'),
 V('16', 'Tug Dimitra + barge AF 281', (174.5, 181), 'Project cargo', 1049, 'MT', 'STL', '12-27 13:45', '12-28 13:45', P + ": IN at CJ-16 · 174½–181 · \"PROJ\" — behind El Matador (OUT 11:00 on 27 Dec), beside the other tug-and-barge → alongside about 13:45 on 27 Dec, est; project cargo 1,049 MT — the board gives her a day, a guess. " + L + ": STL 1 · GEN 3 · \"CJ-13 TO 16\" · 82.57 m · agent Mystic Shg · ready from 11:00 on 23 Dec. The board had expected her at CJ-13 behind Nesreena; the port put her at CJ-16 and gave CJ-13 to Rova.", via='STL 1 — printed "PROJ": the steel / project place Nesreena leaves'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.wdel('Tug Bourbon Liberty 239 + barge Globo 1801'); B.wdel('Tug Dimitra + barge AF 281')
B.rep("Object.assign(LOA,{'Rova':89,", "Object.assign(LOA,{'Tug Bourbon Liberty 239 + barge Globo 1801':59.78,'Tug Dimitra + barge AF 281':82.57,'Rova':89,")
B.rep("const PROG_SAIL=new Set(['Manami Coral','Predator',", "const PROG_SAIL=new Set(['Rider','Nesreena','El Matador','Rova','Manami Coral','Predator',")

# ---------------- header ----------------
B.rep("const NOW=h('12-26 10:59');", "const NOW=h('12-26 16:56');")
B.rep("const PROG_END=h('12-26 18:00'); // programme 26.12 (meeting of 25 Dec)", "const PROG_END=h('12-27 18:00'); // programme 27.12 (meeting of 26 Dec)")
B.rep('<i>Programme</i><b>26.12</b>', '<i>Programme</i><b>27.12</b>')
B.rep('<i>List</i><b>26.12</b>', '<i>List</i><b>26.12 (revised)</b>')
B.rep('<i>Signals to</i><b>26 Dec day (disp 1035)</b>', '<i>Signals to</i><b>26 Dec day (disp 1620)</b>')
B.rep("berthing list 26.12 (no list came for 22.11, 24.11, 06.12, 13.12, 20.12 or 25.12) · programme 26.12 · DPR 26.12 (position 07:00; no DPR came for 25.12) · HM signal sheets to the day sheet of 26 Dec (disp 08:48, amended 10:35) ·", "berthing list 26.12, revised (no list came for 22.11, 24.11, 06.12, 13.12, 20.12 or 25.12) · programme 27.12 · DPR 26.12 (position 07:00; no DPR came for 25.12) · HM signal sheets to the last issue of the day sheet of 26 Dec (disp 16:20) ·")
B.rep("const BOARD_SRC='HM signal 26 Dec day sheet (disp 0848, amended 1035) · berthing list 26.12 (0700) ·", "const BOARD_SRC='programme 27.12 (meeting of 26 Dec; saved 15:05 on 26 Dec) · berthing list 26.12 as revised after the meeting · HM signal 26 Dec day sheet, last issue (disp 0848, 1035, 1159, 1259, 1620) · berthing list 26.12 (0700) ·")

# ---------------- signal sheet page: the day sheet replaced by its last issue ----------------
k = "\n ['HM SIGNAL 26 Dec day sheet (disp 08:48, amended 10:35) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a)
E26 = ['HM SIGNAL 26 Dec day sheet, last issue (disp 08:48, 10:35, 11:59, 12:59, 16:20) — Vishva Vijay out, CSSC CAPE TOWN in at CJ-8; Darya Tiana out, EVA SHANGHAI in at CJ-7; Haje Nafela warps; Hermeez out of Bandar Basin; tankers at OJ-2 and OJ-3. Rows ticked on the sheet are marked done; hours are the sheet\'s', [
  ['10:30', 'WARP', 'Haje Nafela', 'CJ-6 · 40½–48 → 39½–47', 'Sachin', '12-26 10:30', 'rice bags · ticked as done'],
  ['12:30', 'IN', 'Eva Shanghai', 'OTB → CJ-7 · 48–55½', 'Karan', '12-26 14:45', 'rice bags · "SR NO.7" · ticked as done · 12:30 is the pilot\'s hour; alongside about 14:45, est'],
  ['13:00', 'OUT', 'Vishva Vijay', 'CJ-8 · 58–67¾ → OTB', 'Bali', '12-26 13:00', 'steam coal · "RT" · ticked as done'],
  ['13:30', 'OUT', 'Darya Tiana', 'CJ-7 · 50–57 → OTB', 'Sandeep', '12-26 13:30', 'millscale · ticked as done'],
  ['14:00', 'SHIFT', 'Sepelu', 'CJ-12 · 102–109½ → OTB', 'Pathak', '12-26 14:00', 'container · 15:00 on the 11:59 issue · ticked as done'],
  ['15:00', 'OUT', 'Hermeez', 'Bandar Basin → OTB', 'Sachin', '12-26 15:00', 'steel plates · written "HARMEEZ" · the programme hour'],
  ['o/c', 'IN', 'CSSC Cape Town', 'OTB → CJ-8 · 56¾–67¼', 'Bali', '12-26 15:15', 'US steam coal · "HP (49.5K)" · written "CSCC CAPETOWN" · ticked as done · alongside about 15:15, est'],
  ['o/c', 'IN', 'Muara', 'OTB → CJ-12 · 102–109½', 'Sandeep', '12-26 15:45', 'container · "FLOOD" · ticked as done · est'],
  ['17:00', 'OUT', 'Bangkok Chemi', 'OJ-2 → OTB', 'Bali', '12-26 17:00', 'chemicals · 18:30 on the 11:59 issue'],
  ['17:30', 'OUT', 'Mistral Wind', 'OJ-3 → OTB', 'Karan', '12-26 17:30', 'chemicals'],
  ['o/c', 'IN', 'SK Catalonia', 'OTB → OJ-2', 'Karan', '12-26 19:15', 'chemicals · behind Bangkok Chemi · pilot changed from Bali · est'],
  ['o/c', 'IN', 'Saehan Kostar', 'OTB → OJ-3', 'Bali', '12-26 19:45', 'chemicals · behind Mistral Wind · pilot changed from Karan · est']]]
B.s = B.s[:a] + " " + js(E26) + "," + B.s[e:]
B.save(); print('saved 160a')
