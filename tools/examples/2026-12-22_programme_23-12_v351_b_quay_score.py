#!/usr/bin/env python3
# apply148b — v351 part 2 (Mihir 22 Dec 15:04, no text, AFTER the meeting of 22 Dec): PROGRAMME 23.12 into the quay; the firm call of 22 Dec scored (2 of 2 with the berth); header.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 23.12'); q = B.q
P = 'PROGRAMME 23.12'; L = 'LIST 22.12 (revised)'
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

vrow("{b:'8',n:'Alisios',", "cat:'HP'", [("t:'12-23 09:35',lt:'12-23 03:14',est:1,", "t:'12-23 17:45',lt:'12-23 03:14',")], P + ": OUT 23 DEC 17:45 · draft 7.6 m → VISHVA VIJAY \"CSTL (25K)\". DECLARED, as called — at the very edge of the window, fifteen minutes before 18:00; the DPR rate said about 09:35 and the list ETC 03:14.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [("t:'12-23 08:30',lt:'12-23 13:46',est:1,", "t:'12-23 16:00',lt:'12-23 13:46',")], P + ": OUT 23 DEC 16:00 · draft 7.4 m → ORIENT GLORY \"BIT (6.5K)\". DECLARED, as called; the declared hour is later than the DPR rate (about 08:30) and the list ETC (13:46).")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", [("t:'12-23 23:00',est:1,", "t:'12-23 16:30',")], P + ": OUT 23 DEC 16:30 (printed \"TOPAZ TOBAL\") · draft 4 m → NESREENA \"STL/PROJ\". DECLARED on the fourth day — the board had said NOT (406 MT left; 244 MT in the last 24 h pointed to about 23:00 on 23 Dec): wrong.")
vrow("{b:'4',n:'Darya Tiana',", "cat:'GOV'", [("q:59500,", "q:60500,")], L + ": quantity now 60,500 MT (was 59,500).")
vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [("nm:5750,", "nm:6500,"), ("lt:'12-25 18:51',", "lt:'12-25 05:01',")], L + ": norm now 6,500 (was 5,750) · ETC 25 Dec 05:01 (was 18:51) — the norm of the 6.5K line; the board's hour from the DPR rate (about 06:05 on 25 Dec) stands.")
NEWV = [
 V('8', 'Vishva Vijay', (58, 67.75), 'Steam coal', 73494, 'MT', 'COASTAL', '12-23 20:00', '12-26 20:00', P + ": IN at CJ-8 · 58–67¾ · \"CSTL (25K)\" — behind Alisios (OUT 17:45 on 23 Dec) → alongside about 20:00 on 23 Dec, est; 73,494 MT at 25,000 a day → about 20:00 on 26 Dec, est (less whatever she lightens at midstream before she berths). " + L + ": reported and ready 01:00 on 22 Dec · HP 1 · SGR 5 · GEN 9 · \"30K,25K,8K. SR NO7\" · 13.9 m · 229 m · agent Dariya Shg. CALLED by the board for CJ-8 — right vessel and berth. The first message (10:08) said \"HP (41.5K)\"; the second (10:12) \"HP, or a 30K/25K quote in the vacant Coastal place\" — the port printed the quote in the Coastal place.", nm=25000, via='A 25K quote in the vacant Coastal place — "CSTL (25K)" on programme 23.12; HP 1 on the list'),
 V('15', 'Orient Glory', (143, 155.25), 'JAS pine logs', 32155, 'CBM', 'BIT', '12-23 18:15', '12-28 19:00', P + ": IN at CJ-15 · 143–155¼ · \"BIT (6.5K)\" — behind Bos Costa (OUT 16:00 on 23 Dec) → alongside about 18:15 on 23 Dec, est; 32,155 CBM at 6,500 a day → about 19:00 on 28 Dec, est. " + L + ": reported and ready 21:57 on 21 Dec · SGR 4 · 8K/6.5K 1 · GEN 8 · \"SR NO.7\" · 10.2 m · 177 m · agent DBC. The 6.5K place itself is held by Zhe Hai 1; she takes the vacant Bitumen place as the senior break-bulk vessel of that line (Circular 5237). CALLED by the board for CJ-15 on this line — right.", nm=6500, via='6.5K line · vacant Bitumen place · break bulk — "BIT (6.5K)" on programme 23.12'),
 V('13', 'Nesreena', (113, 124.75), 'Steel pipes', 12088.5, 'MT', 'STL', '12-23 18:45', '12-28 02:00', P + ": IN at CJ-13 · 113–124¾ · \"STL/PROJ\" — behind Topaz Tobol (OUT 16:30 on 23 Dec) → alongside about 18:45 on 23 Dec, est. No norm is printed; about four and a quarter days is the board's figure. " + L + ": ready 11:00 on 15 Dec · STL 1 · GEN 5 · \"CJ 13-16, SR NO 7\" · 179.9 m · agent AML. NOT IN THE CALL: the board gave her only as \"if Topaz Tobol is declared\" and said Topaz Tobol would not be — she was.", via='STL 1 — "STL/PROJ" on programme 23.12'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Amalfi':225,'Yasa Mimosa':179.9,'Darya Tiana':199.8,", "Object.assign(LOA,{'Vishva Vijay':229,'Orient Glory':177,'Nesreena':179.9,'Amalfi':225,'Yasa Mimosa':179.9,'Darya Tiana':199.8,")
B.rep("const PROG_SAIL=new Set(['Manali','TB Pisces (salt, next call)',", "const PROG_SAIL=new Set(['Alisios','Bos Costa','Topaz Tobol','Manali','TB Pisces (salt, next call)',")
k = "Object.assign(AG,{'Yasa Mimosa':'Alap Carriers','Darya Tiana':'Rajvi Logitrade','Amalfi':'Dariya Shg'});"; assert B.s.count(k) == 1
B.s = B.s.replace(k, "Object.assign(AG,{'Vishva Vijay':'Dariya Shg','Orient Glory':'DBC','Nesreena':'AML'});Object.assign(IE,{'Vishva Vijay':'IMP','Orient Glory':'IMP','Nesreena':'EXP'}); // programme 23.12\n" + k)

# ---------------- meeting log: the firm call of 22 Dec scored ----------------
k = "\n {d:'12-22',at:'12-22 10:08',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 23.12 — 2 OF 2 WITH THE BERTH; the port berthed three vessels and the board had named two — the third (Nesreena) it had given only as a condition. "
      "The programme: Alisios OUT 17:45 → VISHVA VIJAY at CJ-8 \"CSTL (25K)\" · Bos Costa OUT 16:00 → ORIENT GLORY at CJ-15 \"BIT (6.5K)\" · Topaz Tobol OUT 16:30 → NESREENA at CJ-13 \"STL/PROJ\". "
      "(1) VISHVA VIJAY CJ-8 — RIGHT. Not on HP, as the first message said, but a 25K quote in the vacant Coastal place — what the engine gave once its length check was corrected, and what the second message (10:12) told Mihir. "
      "(2) ORIENT GLORY CJ-15 — RIGHT, and on the line the board named: the vacant Bitumen place for the 6.5K line. "
      "MISSED: NESREENA CJ-13 — the board said \"only if Topaz Tobol is declared\" and said she would not be; she was, on the fourth day, for 16:30 on 23 Dec with 406 MT left at 07:00 on 22 Dec. "
      "COMPLETIONS — both named were right (Alisios, Bos Costa), Lanna Naree was rightly left out, Topaz Tobol was wrongly left out: 3 of 4. All three declared hours (16:00, 16:30, 17:45) lie in the last two hours before 18:00 — later than the DPR rate and the list ETC. "
      "SAROCHA NAREE, SGR 1 and the senior Sr. No. 7 vessel, got nothing — as the corrected call said. ")
for o, n in [("prog:'',", "prog:'23.12',"), ("got:[],", "got:[['Vishva Vijay','8'],['Nesreena','13'],['Orient Glory','15']],"), ("note:'FIRM CALL SENT 10:08 on 22 Dec", "note:'" + q(SC) + "FIRM CALL SENT 10:08 on 22 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-22 09:58');", "const NOW=h('12-22 15:04');")
B.rep("const PROG_END=h('12-22 18:00'); // programme 22.12 (meeting of 21 Dec)", "const PROG_END=h('12-23 18:00'); // programme 23.12 (meeting of 22 Dec)")
B.rep("const HZ=h('12-26 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');", "const HZ=h('12-26 12:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');")
B.rep('<i>List</i><b>22.12</b>', '<i>List</i><b>22.12 (revised)</b>')
B.rep('<i>Programme</i><b>22.12</b>', '<i>Programme</i><b>23.12</b>')
B.rep("berthing list 22.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 22.12 · DPR 22.12 (position 07:00) ·", "berthing list 22.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 23.12 · DPR 22.12 (position 07:00) ·")
B.rep("const BOARD_SRC='berthing list 22.12 (as at 0700) · DPR 22.12 (0700) ·", "const BOARD_SRC='programme 23.12 (meeting of 22 Dec) · berthing list 22.12 revised after the meeting (saved 14:30 on 22 Dec) · berthing list 22.12 (as at 0700) · DPR 22.12 (0700) ·")
B.save(); print('saved 148b')
