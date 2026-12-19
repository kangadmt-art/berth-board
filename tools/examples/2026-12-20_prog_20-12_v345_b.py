#!/usr/bin/env python3
# apply142b — v345 part 2 (Mihir 20 Dec 02:47, no text, AFTER the meeting of 19 Dec): PROGRAMME 20.12 (file "20261219_PROGRAM_FOR_20.12.2026"; its heading still reads TF/SH/2102 dt 18 Dec, "MOVEMENT FOR 19.12.2026")
# + HM NIGHT SHEET of 19 Dec (disp 19:15). The firm call of 19 Dec scored: 0 of 4. On the untrimmed v344 after apply142a (revised list).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 20.12'); q = B.q
P = 'PROGRAMME 20.12'; L = 'LIST 19.12 (revised)'; SN = 'HM SIGNAL 19 Dec night sheet (disp 19:15)'
def vset(prefix, must, note, t=None, est=None, lt=None, subs=()):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VSET %s / %s: %d rows' % (prefix, must, len(hits)))
    a, b = hits[0]; ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('VSET %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    if t:
        m = re.search(r"(?<![a-z])t:'[^']*',", head); assert m, prefix
        rest = re.sub(r"lt:'[^']*',", '', head[m.end():]) if lt is not None else head[m.end():]
        if est is not None: rest = rest.replace('est:1,', '')
        head = head[:m.start()] + "t:'%s'," % t + (("lt:'%s'," % lt) if lt else '') + ('est:1,' if est else '') + rest
    B.s = B.s[:a] + head + "note:'" + q(note + ' ') + tail[6:] + B.s[b:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None, slot=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%s%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("slot:'%s'," % slot) if slot else '', ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

vset("{b:'1',n:'New Faith',", "f:'12-15 15:00'", P + ": OUT 20 DEC 14:00 · draft 10.3 m → TEAM BRAVO, \"SHIFTING FROM CJ-16 ON PORT C[ONVENIENCE]\". DECLARED, as called — the hour is nine hours after the list ETC (05:11) and six after the DPR rate (about 08:00).", t='12-20 14:00', est=False, lt='12-20 05:11')
vset("{b:'16',n:'Team Bravo',", "f:'12-17 10:12'", P + ": SHIFTS to CJ-1 (7¾–N) behind New Faith (OUT 14:00 on 20 Dec) — \"on port convenience\", to clear CJ-16 for Pioneer Harmony \"GOV (25K)\". She leaves CJ-16 about 14:30 on 20 Dec, est; at 6,028 CBM a day some 1,800 CBM will still be on board. Not printed outward — not declared, as the board had left her at the edge.", t='12-20 14:30', est=True)
vset("{b:'4',n:'Yara J (next call)',", "f:'12-17 11:12'", P + ": OUT 20 DEC 12:21 · draft 10.68 m → V PACIFIC, \"SHIFTING FROM CJ-7 ON M/S CROSSTRADE A/C\" (the programme prints the berth as \"CJ-3\"; the panels 21¾–30½ are hers at CJ-4). DECLARED at the list ETC, as called.", t='12-20 12:21', est=False)
vset("{b:'7',n:'V Pacific',", "slot:'SR7'", P + ": SHIFTS to CJ-4 (21¾–30½) behind Yara J (OUT 12:21 on 20 Dec) — \"on M/s Crosstrade a/c\": Crosstrade is Manali's agent, and Manali takes CJ-7 behind her on the 24-hours line. She leaves CJ-7 about 12:45 on 20 Dec, est, after some 17 hours alongside.", t='12-20 12:45', est=True)
vset("{b:'15A',n:'African Pheasant',", "f:'12-17 07:36'", SN + ": OUT 22:00 on 19 Dec · 161½–173 → OTB · pilot Sud. " + P + " prints her outward against \"20 DEC 11:00\" (draft 6.5 m) → SEA GAUTAM \"CSTL\" — the signal hour is taken. DECLARED, as called.", t='12-19 22:00', est=False, lt='12-21 03:20')
vset("{b:'14',n:'Erna Oldendorff',", "f:'12-13 19:30'", P + ": NOT printed outward — NOT DECLARED at the meeting of 19 Dec, though the DPR rate ended her about 02:40 on 20 Dec (4,909 CBM left at 07:00 on 19 Dec). The board had called her declared and Spica Eternity behind her — wrong. " + L + ": ETC still 22 Dec 12:02. Her hour here (the evening of 20 Dec, after the next meeting) is a guess until DPR 20.12.", t='12-20 19:00', est=True)
vset("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", P + ": not printed outward — not declared at the meeting of 19 Dec (she had not berthed yet). Her hour here is a guess until DPR 20.12.", t='12-20 19:00', est=True)

NEWV = [
 V('1', 'Team Bravo', (0, 7.75), 'Pine logs', 20722, 'CBM', 'SAAGAR', '12-20 16:30', '12-21 02:00', P + ": SHIFTS IN from CJ-16 · 7¾–N · behind New Faith (OUT 14:00 on 20 Dec) · \"SAILING. SHIFTING FROM CJ-16 ON PORT C[ONVENIENCE]\" — alongside about 16:30 on 20 Dec, est. DPR 19.12: 9,692 CBM left at 07:00 on 19 Dec at 6,028 a day — some 1,800 CBM to finish here, about 02:00 on 21 Dec with the shift, est. A log vessel at CJ-1, the second on the record (Drake Well).", nm=4000, via="SAAGAR 1 — shifted from CJ-16 for the port's convenience, to clear CJ-16 for a 25K quote vessel"),
 V('4', 'V Pacific', (21.75, 30.5), 'Rice in bags', 42800, 'MT', 'GEN', '12-20 14:45', '12-30 14:00', P + ": SHIFTS IN from CJ-7 · 21¾–30½ · behind Yara J (OUT 12:21 on 20 Dec) · \"SAILING. SHFTING FROM CJ-7 ON M/S CROSSTRADE A/C\" — alongside about 14:45 on 20 Dec, est. " + L + ": \"SR NO 7 CJ-2,3,4\" — CJ-4 is one of the berths she had asked for. No category is printed against the shift; the board keeps her on Sr. No. 7. Some 40,000 MT to load at 4,025 a day → about 30 Dec, est.", via="Sr. No. 7 — shifted from CJ-7 on Crosstrade's account (Manali, 24 hours, takes CJ-7)", slot='SR7'),
 V('7', 'Manali', (52, 57.75), 'Sulphur', 14952, 'MT', '24H', '12-20 15:15', '12-21 15:15', P + ": IN at CJ-7 · 52–57¾ · \"24 H\" · behind V Pacific, who shifts to CJ-4 once Yara J sails (12:21) → alongside about 15:15 on 20 Dec, est; her 24 hours end about 15:15 on 21 Dec. " + L + ": ETA and readiness 20:00 on 19 Dec · 24H Y · sulphur 14,952 MT IMP · 174.7 m · draught 7.5 m · \"10K/8K. REQUIRE HMC. CJ-7,8 (NOT READY TO PAY SHFTING CHARGES\" · agent Crosstrade — the programme has the shift on Crosstrade's account all the same. NOT CALLED: the board had her second for the one 24-hours place, behind Pioneer Harmony — who went to a Govt place on a 25K quote.", via='24 hours — an expected vessel taken on her ETA; the 24-hours place was vacant'),
 V('16', 'Pioneer Harmony', (176.5, 188), 'Clay & feldspar', 25000, 'MT', 'GOV', '12-20 17:00', '12-21 17:00', P + ": IN at CJ-16 · 176½–188 · \"GOV (25K)\" · behind Team Bravo, who shifts to CJ-1 once New Faith sails (14:00) → alongside about 17:00 on 20 Dec, est; at her 25,000 quote done about 17:00 on 21 Dec, est. " + L + ": arrived and ready 08:30 on 19 Dec · 24H Y · clay & feldspar 25,000 MT EXP · 157.03 m · \"SR NO.7, 8K/10K/25K. CJ-13 TO 16\" · agent Crosstrade. CALLED by the board for CJ-15A on the 24-hours line — right vessel, wrong line and berth: her agent quoted 25,000 a day at the meeting, she took one of the two vacant Govt places, and the port cleared CJ-16 for her by shifting Team Bravo.", nm=25000, via='A 25K quote in a vacant Govt place — "GOV (25K)" on the programme; CJ-16 cleared for her by shifting Team Bravo'),
 V('15A', 'Seagautam', (163, 168.5), 'Limestone', 1522, 'MT', 'COASTAL', '12-20 00:30', '12-20 18:00', P + ": IN at CJ-15A · 163–168½ · \"CSTL\" · " + SN + ": IN on completion · ETA → OTB → 163–168½ · \"SPEED 6.5 KTS\" · pilot Sud, behind African Pheasant (out 22:00 on 19 Dec) → alongside about 00:30 on 20 Dec, est. " + L + ": ETA 21:00 on 19 Dec · \"RDY\" · CSTL Y · limestone 1,522 MT EXP · 109 m · \"CJ 13 TO 16\" · agent Gautam Freight. NOT CALLED: the morning list had her N/A with no Coastal mark. She takes 5½ panels of CJ-15A; her hour out is a guess."),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Marina L':169.36,'V Pacific':189.94,", "Object.assign(LOA,{'Manali':174.7,'Pioneer Harmony':157.03,'Marina L':169.36,'V Pacific':189.94,")
B.rep("const PROG_SAIL=new Set(['Royal O',", "const PROG_SAIL=new Set(['New Faith','Yara J (next call)','African Pheasant','Royal O',")
old = re.search(r"\nObject\.assign\(AG,\{'TB Pisces \(salt, next call\)':[^\n]*// list 19\.12", B.s); assert old
B.s = B.s[:old.end()] + "\nObject.assign(AG,{'Manali':'Crosstrade','Pioneer Harmony':'Crosstrade','Seagautam':'Gautam Freight'});Object.assign(IE,{'Manali':'IMP','Pioneer Harmony':'EXP','Seagautam':'EXP'}); // programme 20.12" + B.s[old.end():]

# ---------------- meeting log: the firm call of 19 Dec scored ----------------
k = "\n {d:'12-19',at:'12-19 12:24',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 20.12 — 0 OF 4 WITH THE BERTH. The programme: Pioneer Harmony → CJ-16 \"GOV (25K)\" · Manali → CJ-7 \"24 H\" · Sea Gautam → CJ-15A \"CSTL\" · and two shifts to make room — Team Bravo CJ-16 → CJ-1 behind New Faith (\"on port convenience\") and V Pacific CJ-7 → CJ-4 behind Yara J (\"on M/s Crosstrade a/c\"). No timber vessel was berthed. "
      "WHERE THE CALL WENT WRONG: (1) PIONEER HARMONY — right vessel, wrong line and berth: called CJ-15A on the 24-hours line; her agent quoted 25,000 a day (revised list: \"SR NO.7, 8K/10K/25K. CJ-13 TO 16\"), she took one of the two vacant Govt places, and the port cleared CJ-16 for her by shifting Team Bravo to CJ-1. "
      "(2) SPICA ETERNITY CJ-14 — Erna Oldendorff was NOT declared (not printed outward) though the DPR rate ended her at 02:40 on 20 Dec; no SAAGAR place came free. (3) SINGAN CJ-1 — the berth New Faith leaves (declared, 14:00 on 20 Dec) was used for Team Bravo's shift. "
      "(4) ZHE HAI 1 CJ-4 — the berth Yara J leaves (declared, 12:21) was used for V Pacific's shift; on the revised list Sarocha Naree and Eva Shanghai are off the 6.5K line (\"6.5K WITHDRAWN\") and Zhe Hai 1 is 8K 2 — nobody took the 6.5K place. "
      "NOT SEEN: Manali (24H Y, due 20:00 on 19 Dec) was named only as second for the 24-hours place — she got it, at CJ-7 (\"REQUIRE HMC. CJ-7,8\"), her agent's account bearing V Pacific's shift; Sea Gautam (limestone 1,522 MT) was N/A with no Coastal mark on the morning list — the revised list prints RDY, CSTL Y, \"CJ 13 TO 16\", and she takes 5½ panels of CJ-15A. "
      "COMPLETIONS — 3 OF 4: African Pheasant (signal: out 22:00 on 19 Dec), New Faith (14:00 on 20 Dec) and Yara J (12:21) declared as called; Erna Oldendorff not. Team Bravo and Topaz Tobol, left at the edge, were not declared. "
      "WHAT THE MEETING SHOWED (rule 36): the three vessels that came in on the day under a higher line — a 25K quote, 24 hours, Coastal — took every berth; where the berth they needed was held, the port shifted the working vessel to a berth falling vacant; the Sr. No. 7 and SAAGAR vessels waiting since early December got nothing. ")
for o, n in [("prog:'',", "prog:'20.12',"), ("got:[],", "got:[['Pioneer Harmony','16'],['Manali','7'],['Seagautam','15A']],"), ("note:'FIRM CALL SENT 12:24 on 19 Dec", "note:'" + q(SC) + "FIRM CALL SENT 12:24 on 19 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-19 12:17');", "const NOW=h('12-20 02:47');")
B.rep("const PROG_END=h('12-19 18:00'); // programme 19.12 (meeting of 18 Dec)", "const PROG_END=h('12-20 18:00'); // programme 20.12 (meeting of 19 Dec)")
B.rep("const HZ=h('12-23 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-30 12:00');", "const HZ=h('12-23 14:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 03:00');")
B.rep('<i>List</i><b>19.12</b>', '<i>List</i><b>19.12 (revised)</b>')
B.rep('<i>Programme</i><b>19.12</b>', '<i>Programme</i><b>20.12</b>')
B.rep('<i>Signals to</i><b>19 Dec afternoon (disp 1155)</b>', '<i>Signals to</i><b>19 Dec night (disp 1915)</b>')
B.rep("berthing list 19.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 19.12 · DPR 19.12 (position 07:00) · HM signal sheets to the afternoon sheet of 19 Dec (disp 11:55) ·", "berthing list 19.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 20.12 · DPR 19.12 (position 07:00) · HM signal sheets to the night sheet of 19 Dec (disp 19:15) ·")
B.rep("const BOARD_SRC='berthing list 19.12 (as at 0700; saved 10:33 on 19 Dec) ·", "const BOARD_SRC='programme 20.12 (meeting of 19 Dec) · berthing list 19.12 revised after the meeting (saved 15:55 on 19 Dec) · HM signal 19 Dec night sheet (disp 1915) · berthing list 19.12 (as at 0700) ·")
B.save(); print('saved 142b')
