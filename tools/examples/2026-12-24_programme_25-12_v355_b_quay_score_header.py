#!/usr/bin/env python3
# apply152b — v355 part 2 (Mihir 24 Dec 15:35, no text, AFTER the meeting of 24 Dec): PROGRAMME 25.12 into the quay — six vessels in, Darya Tiana's shift from CJ-4 to CJ-7;
# the firm call of 24 Dec scored; header; the engine step put in on the morning of 24 Dec taken out again.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 25.12'); q = B.q
P = 'PROGRAMME 25.12'; L = 'LIST 24.12 (revised)'; D = 'DPR 24.12'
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

vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [("t:'12-24 16:20',lt:'12-25 05:01',est:1,", "t:'12-24 23:00',lt:'12-25 05:01',")], P + ": OUT 24 DEC 23:00 · draft 6.5 m · \"NIGHT SAILING\" → HASOONLIT \"6.5K\" (night, starboard). DECLARED, as called.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [("t:'12-24 18:00',lt:'12-24 09:21',est:1,", "t:'12-25 18:00',lt:'12-24 09:21',est:1,")], P + ": NOT PRINTED OUTWARD — for the second meeting running, with 421 MT left at 07:00 on 24 Dec. THE BOARD HAD CALLED HER DECLARED AGAIN — wrong again. " + L + ": ETC still 24 Dec 09:21. Her hour here, the end of the programme day, is a guess; why she stays is an open question.")
vrow("{b:'4',n:'Darya Tiana',", "cat:'GOV'", [("t:'12-25 13:34',lt:'12-25 13:34',est:1,", "t:'12-24 18:00',lt:'12-25 13:34',")], P + ": OUT OF CJ-4 at 18:00 on 24 DEC · draft 10.5 m · \"NIGHT SHIFTING PORT C.\" — she has reached the berth's draught a day before the board's estimate (about 29,500 MT loaded, not 40,000 to 42,000) → she goes to CJ-7 behind Amalfi (out 12:00 on 25 Dec; \"50 – 57 · sailing draft 13.30 M · STARBOARD\"). Her space at CJ-3 / 4 goes to HAJ ALI (17¾–22¾, GEN) and MANAMI CORAL (24–29¼, \"SPACE A/C\"). " + L + ": remark now \"GOV (25K)\".")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-30 14:00',lt:'12-23 19:50',est:1,", "t:'12-25 10:00',lt:'12-23 19:50',")], P + ": OUT 25 DEC 10:00 · draft 10.44 m → SAROCHA NAREE \"SGR\". DECLARED — THE BOARD HAD SAID NOT (project cargo 1,532 MT left at 243 a day): wrong. Under a day's norm left and two days past her list ETC, she goes.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [("t:'12-24 18:00',lt:'12-26 12:35',est:1,", "t:'12-25 05:00',lt:'12-26 12:35',")], P + ": OUT 25 DEC 05:00 · draft 6.05 m · \"NIGHT SAILING\" → HAJE NAFELA \"SPACE A/C\" (night berthing). DECLARED, as called — but for 05:00 on 25 Dec, seventeen hours after the DPR rate said she would finish (about 11:35 on 24 Dec).")
vrow("{b:'7',n:'Amalfi',", "cat:'SAAGAR'", [("t:'12-24 19:50',lt:'12-25 09:12',est:1,", "t:'12-25 12:00',lt:'12-25 09:12',")], P + ": OUT 25 DEC 12:00 · draft 8 m → DARYA TIANA, shifting from CJ-4. DECLARED, as called — for 12:00 on 25 Dec: sixteen hours after the DPR rate (about 19:50 on 24 Dec), three after her list ETC.")
vrow("{b:'15A',n:'Spica Eternity',", "cat:'SAAGAR'", [("t:'12-25 10:25',lt:'12-25 23:31',est:1,", "t:'12-25 17:55',lt:'12-25 23:31',")], P + ": OUT 25 DEC 17:55 · draft 6.13 m → SINGAN \"SGR\". DECLARED, as called — at the very edge of the window, five minutes before 18:00; the DPR rate said about 10:25.")
NEWV = [
 V('1', 'Hasoonlit', (0, 7.75), 'Sugar in bags', 34616, 'MT', '8K', '12-25 01:15', '12-30 09:00', P + ": IN at CJ-1 · 7¾ – N · \"6.5K\" · night, starboard — behind Zhe Hai 1 (OUT 23:00 on 24 Dec) → alongside about 01:15 on 25 Dec, est; 34,616 MT at 6,500 a day → about 09:00 on 30 Dec, est. " + L + ": MADE READY AT THE MEETING (11:00 on 24 Dec; N/A on the morning list) · reported 16:00 on 3 Dec · 8K Y · GEN 4 · \"WORKING AT MS (50KG BAGS). REQUIRE DRAFT - 10.90M. SR NO 7. BIT (6.5K)\" · 179.92 m · 6.6 m · agent GAC Shg. NOT IN THE CALL — she was not ready on the morning list. By her reporting date she stands before Eva Shanghai (8K 1, reported 10 Dec) on the 6.5K / 8K line.", nm=6500, via='6.5K line — printed "6.5K"; made ready at the meeting of 24 Dec with an 8K "Y", she took the place Zhe Hai 1 left, ahead of Eva Shanghai (8K 1) by her reporting date (3 Dec)'),
 V('3', 'Haj Ali', (17.75, 22.75), 'Rice bags', 10000, 'MT', 'GEN', '12-24 21:30', '12-27 09:00', P + ": IN at CJ-3 · 17¾–22¾ · \"GEN\" · night berthing — into the space Darya Tiana leaves at 18:00 on 24 Dec → alongside about 21:30 on 24 Dec, est; 10,000 MT at 4,025 a day → about 09:00 on 27 Dec, est. " + L + ": GEN 1 · \"2SC\" · 113.22 m · agent DBC. CALLED by the board for CJ-2 behind Marina L — she is berthed, but at CJ-3: Marina L is still not printed outward.", nm=4025, via='GEN 1 — printed "GEN"'),
 V('4', 'Manami Coral', (24, 29.25), 'Steel coils', 4945, 'MT', 'STL', '12-24 20:30', '12-26 20:30', P + ": IN at CJ-4 · 24–29¼ · \"SPACE A/C\" · \"NIGHT SHIFTING PORT C. NIGHT BERTHING\" — into the rest of Darya Tiana's space → alongside about 20:30 on 24 Dec, est. No norm is printed (\"Cargo in two holds. Pro-rata\"); two days is the board's figure. " + L + ": STL 2 · GEN 14 · \"Not responded.(Cargo in two holds. Pro-rata)\" · 119.93 m · agent Seaworld. NOT IN THE CALL — the engine had her berthed at this meeting and the board said twice \"not believed\": wrong. The gap of 5¼ panels takes only a vessel of her length.", via='space account ("SPACE A/C") — outside the priority lines; the gap of 5¼ panels fits her 120 m and no senior vessel', slot='SPACE'),
 V('5', 'Sarocha Naree', (31.5, 40.25), 'Pine logs', 40360, 'CBM', 'SAAGAR', '12-25 12:15', '12-31 23:00', P + ": IN at CJ-5 · 31½–40¼ · \"SGR\" — behind Lanna Naree (OUT 10:00 on 25 Dec) → alongside about 12:15 on 25 Dec, est. 40,360 CBM at 4,000 a day runs to about 4 Jan 2027 — the hour here stops at 31 Dec because the board's clock carries no year yet. " + L + ": SGR 1 · GEN 5 · \"SR NO 7\" · 199.9 m · 10.65 m · agent Synergy. CALLED by the board for CJ-1 (or CJ-15A) — she is berthed, but at CJ-5: Lanna Naree was declared after all, and the SAAGAR line took her berth before the General line.", nm=4000, via='SGR 1 — printed "SGR"; both SAAGAR places open with Amalfi and Spica Eternity, and no bulk vessel of the line can be berthed'),
 V('6', 'Haje Nafela', (41.25, 48.75), 'Rice bags', 26500, 'MT', 'GEN', '12-25 07:15', '12-31 21:00', P + ": IN at CJ-6 · 41¼–48¾ · \"SPACE A/C\" · night berthing — behind Yasa Mimosa (OUT 05:00 on 25 Dec) → alongside about 07:15 on 25 Dec, est; 26,500 MT at 4,025 a day → about 21:00 on 31 Dec, est. " + L + ": MADE READY AT THE MEETING (11:00 on 24 Dec; \"DOCS & CARGO NR\" on the morning list) · reported 21:50 on 3 Dec · no rank printed · 169.54 m · 7.9 m · agent Excel Infra. NOT IN THE CALL — she was not ready on the morning list. The 7½ panels between Sarocha Naree and Darya Tiana take her 169.5 m and not Saturn J's 197.5 m.", nm=4025, via='space account ("SPACE A/C") — outside the priority lines; the 7½ panels fit her 169.5 m and not Saturn J (GEN 3, 197.5 m)', slot='SPACE'),
 V('7', 'Darya Tiana', (50, 57), 'Millscale', 60500, 'MT', 'GOV', '12-25 14:15', '12-27 05:00', P + ": SHIFT from CJ-4 to CJ-7 · 50–57 · sailing draft 13.30 m · starboard — behind Amalfi (OUT 12:00 on 25 Dec) → alongside about 14:15 on 25 Dec, est. She leaves CJ-4 at 18:00 on 24 Dec with about 29,500 MT on board (the board's sum from DPR 24.12), so about 31,000 MT is left: at the 19,205 a day she did on 23 Dec → about 05:00 on 27 Dec, est (at her quoted 25,000 → about 20:00 on 26 Dec). THE TEAM (23 Dec): \"balance cargo she will load from CJ 7 to 8\". Her shift was given ahead of CSSC Cape Town (HP 1), whom the board had called for CJ-6 / 7.", nm=25000, via='"GOV (25K)" — a 25K quote in a vacant Govt place; shifted from CJ-4 for her draught'),
 V('15A', 'Singan', (161.75, 171.75), 'JAS Australian logs', 32659, 'CBM', 'SAAGAR', '12-25 20:10', '12-31 23:00', P + ": IN at CJ-15A · 161¾–171¾ · \"SGR\" — behind Spica Eternity (OUT 17:55 on 25 Dec) → alongside about 20:10 on 25 Dec, est. 32,659 CBM at 4,000 a day runs to about 3 Jan 2027 — the hour here stops at 31 Dec because the board's clock carries no year yet. " + L + ": SGR 2 · GEN 8 · \"SR NO.7\" · 179.97 m · 10.35 m · agent DBC. Not in the count of the call; told to Mihir as the one to watch for CJ-15A.", nm=4000, via='SGR 2 — printed "SGR"'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Vishva Vijay':229,", "Object.assign(LOA,{'Hasoonlit':179.92,'Haj Ali':113.22,'Manami Coral':119.93,'Sarocha Naree':199.9,'Haje Nafela':169.54,'Singan':179.97,'Vishva Vijay':229,")
B.rep("const PROG_SAIL=new Set(['Alisios','Bos Costa','Topaz Tobol',", "const PROG_SAIL=new Set(['Zhe Hai 1','Yasa Mimosa','Lanna Naree (reload)','Amalfi','Spica Eternity','Alisios','Bos Costa','Topaz Tobol',")

# ---------------- meeting log: the firm call of 24 Dec scored ----------------
k = "\n {d:'12-24',at:'12-24 11:49',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 25.12 — 2 OF THE 3 GOT A BERTH, NONE AT THE BERTH NAMED. The programme berths six vessels and shifts one: HASOONLIT CJ-1 (6.5K) · HAJ ALI CJ-3 (GEN) · MANAMI CORAL CJ-4 (SPACE A/C) · SAROCHA NAREE CJ-5 (SGR) · HAJE NAFELA CJ-6 (SPACE A/C) · DARYA TIANA shifts CJ-4 → CJ-7 · SINGAN CJ-15A (SGR). "
      "(1) HAJ ALI — berthed, but at CJ-3, not CJ-2: Marina L, 421 MT left at 07:00, is again not printed outward; Haj Ali took the space Darya Tiana's shift opened. "
      "(2) CSSC CAPE TOWN CJ-6 / 7 — WRONG. Darya Tiana reached 10.5 m at CJ-4 by 18:00 on 24 Dec — a day before the board's estimate of her draught limit — and her shift took CJ-7; CJ-6 went \"SPACE A/C\" to Haje Nafela. The risk had been told to Mihir; the board had still put CSSC Cape Town at 60 %. "
      "(3) SAROCHA NAREE — berthed, but at CJ-5 (\"SGR\"), not CJ-1 or CJ-15A: Lanna Naree WAS declared (out 10:00 on 25 Dec) — the board had said not. "
      "NOT NAMED AND BERTHED: Hasoonlit and Haje Nafela — both made ready AT the meeting (N/A on the morning list), so neither could be called from the morning papers; Manami Coral — the engine had her and the board said \"not believed\"; Singan — told to Mihir as the one to watch for CJ-15A, kept out of the count. "
      "COMPLETIONS: Zhe Hai 1, Yasa Mimosa, Amalfi, Spica Eternity declared, as called — but Yasa Mimosa and Amalfi sixteen to seventeen hours later than their DPR rates; Lanna Naree declared — called NOT; Marina L not declared — called declared. "
      "THE ENGINE'S OWN LIST (Haj Ali 2 · Manami Coral 6 · Sarocha Naree 1 · Kypros Bravery 7 · Eva Shanghai 15A · Singan 4): four of its six got a berth, none at the berth it gave. ")
for o, n in [("prog:'',", "prog:'25.12',"), ("got:[],", "got:[['Hasoonlit','1'],['Haj Ali','3'],['Manami Coral','4'],['Sarocha Naree','5'],['Haje Nafela','6'],['Singan','15A']],"), ("note:'FIRM CALL SENT 11:49 on 24 Dec", "note:'" + q(SC) + "FIRM CALL SENT 11:49 on 24 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-24 11:46');", "const NOW=h('12-24 15:35');")
B.rep("const PROG_END=h('12-24 18:00'); // programme 24.12 (meeting of 23 Dec)", "const PROG_END=h('12-25 18:00'); // programme 25.12 (meeting of 24 Dec)")
B.rep('<i>List</i><b>24.12</b>', '<i>List</i><b>24.12 (revised)</b>')
B.rep('<i>Programme</i><b>24.12</b>', '<i>Programme</i><b>25.12</b>')
B.rep("berthing list 24.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 24.12 ·", "berthing list 24.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 25.12 ·")
B.rep("const BOARD_SRC='berthing list 24.12 (as at 0700) ·", "const BOARD_SRC='programme 25.12 (meeting of 24 Dec) · berthing list 24.12 revised after the meeting (saved 14:59 on 24 Dec) · berthing list 24.12 (as at 0700) ·")

# ---------------- engine: the step of the morning taken out again ----------------
o = "    else if(r&&v.nm&&!r.rate&&r.bal<=v.nm&&(()=>{"; assert B.s.count(o) == 1
a = B.s.index(o); e = B.s.index("\n", a); ln = B.s[a:e]
i = ln.index(" // v354 (24 Dec): not when her pace was entered by hand"); ln = ln[:i].replace("r&&v.nm&&!r.rate&&r.bal<=v.nm", "r&&v.nm&&r.bal<=v.nm") + " // v355 (24 Dec): the v354 exception (\"not when her pace was entered by hand\") is taken out — Lanna Naree, under a norm-day left and past her ETC, WAS declared at the meeting of 24 Dec; the step was right"
B.s = B.s[:a] + ln + B.s[e:]
# ---------------- Darya Tiana: the shift takes about 20 hours out of her work (DPR row: lag) ----------------
o = "{loc:'CJ-4',n:'Darya Tiana',ie:'EXP',c:'Millscale',l24:19205,upto:20740,bal:39760,g:'4/4/4',hk:12,note:'19,205 in 24 h on 12 hooks — 20,740 done, 39,760 left → about 26 Dec 08:40 at this rate'}"; assert B.s.count(o) == 1
B.s = B.s.replace(o, "{loc:'CJ-4',n:'Darya Tiana',ie:'EXP',c:'Millscale',l24:19205,upto:20740,bal:39760,lag:20,g:'4/4/4',hk:12,note:'19,205 in 24 h on 12 hooks — 20,740 done, 39,760 left → about 26 Dec 08:40 at this rate; PROGRAMME 25.12 takes her off CJ-4 at 18:00 on 24 Dec and puts her at CJ-7 behind Amalfi (out 12:00 on 25 Dec) — about 20 hours without work → about 05:00 on 27 Dec'}")
B.save(); print('saved 152b')
