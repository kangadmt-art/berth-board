#!/usr/bin/env python3
# apply150b — v353 part 2 (Mihir 23 Dec 18:16, no text, AFTER the meeting of 23 Dec): PROGRAMME 24.12 (it prints NO cargo-jetty movement) and the evening signal sheet of 23 Dec (disp 14:08)
# into the quay; the firm call of 23 Dec scored (0 of 2); header.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 24.12'); q = B.q
P = 'PROGRAMME 24.12'; L = 'LIST 23.12 (revised)'; SE = 'HM SIGNAL 23 Dec evening sheet (disp 14:08)'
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
NOCJ = P + ": NO CARGO-JETTY MOVEMENT IS PRINTED — only the container berths, four oil jetties and Tuna. "
vrow("{b:'8',n:'Alisios',", "cat:'HP'", [], SE + ": OUT 17:45 · 58–67¾ → OTB · pilot G. Raj — the programme hour.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [("t:'12-23 16:00',lt:'12-23 13:46',", "t:'12-23 20:30',lt:'12-23 13:46',")], SE + ": OUT 20:30 · 143–155¼ → OTB · pilot G. Raj — four and a half hours after the programme hour (16:00).")
vrow("{b:'15',n:'Orient Glory',", "cat:'BIT'", [("f:'12-23 18:15',t:'12-28 10:00',est:1,", "f:'12-23 22:45',t:'12-28 14:00',est:1,")], SE + ": IN on completion · OTB → 143–155¼ · pilot G. Raj, behind Bos Costa (OUT 20:30) → alongside about 22:45 on 23 Dec, est.")
vrow("{b:'8',n:'Vishva Vijay',", "cat:'COASTAL'", [("f:'12-23 20:00',t:'12-26 20:00',est:1,", "f:'12-24 01:30',t:'12-27 01:30',est:1,")], SE + ": IN 23:15 · OTB → 58–67¾ · pilot Verma → alongside about 01:30 on 24 Dec, est; 73,494 MT at 25,000 a day → about 01:30 on 27 Dec, est.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [("t:'12-23 23:20',lt:'12-24 09:21',est:1,", "t:'12-24 18:00',lt:'12-24 09:21',est:1,")], NOCJ + "She is NOT printed outward, although DPR 23.12 left her 3,787 MT (about 23:20 on 23 Dec at her rate) and the list keeps ETC 24 Dec 09:21. THE BOARD HAD CALLED HER DECLARED — wrong. Her hour here, the end of the programme day, is a guess until DPR 24.12.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [], NOCJ + "Not printed outward — not declared, as the board had feared.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [], NOCJ + "Not printed outward — not declared at the meeting of 23 Dec; by her DPR rate she ends about 15:00 on 24 Dec.")
vrow("{b:'7',n:'Amalfi',", "cat:'SAAGAR'", [], NOCJ + "Not printed outward — not declared at the meeting of 23 Dec; by her DPR rate she ends about 18:30 on 24 Dec.")

# ---------------- meeting log: the firm call of 23 Dec scored ----------------
k = "\n {d:'12-23',at:'12-23 12:33',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 24.12 — 0 OF 2. THE PROGRAMME PRINTS NO CARGO-JETTY MOVEMENT AT ALL: only CJ-11 and CJ-12 (containers), OJ-2, 3, 4, 6 and Tuna. No vessel is printed outward from CJ-1 to 16 and none inward. "
      "(1) HAJ ALI CJ-2 — WRONG, and it was the call the board had named sure: Marina L is not printed outward, with 3,787 MT left at 07:00 (about 23:20 on 23 Dec at her rate) and a list ETC of 09:21 on 24 Dec. By the team's 18:00 rule she should have been declared; she was not. "
      "(2) SAROCHA NAREE CJ-5 — WRONG; the condition (Lanna Naree declared) did not come, as the board had put at 60 %. Yasa Mimosa, the other condition, is not printed outward either. "
      "COMPLETIONS — the one named (Marina L) was not declared; the three \"may\" (Yasa Mimosa, Amalfi, Lanna Naree) were not; the \"not\" were right. No berth fell vacant on paper, so nobody could be berthed: CJ-3, empty since 23:50 on 22 Dec, stays empty. "
      "AT THE MEETING, FROM THE REVISED LIST: Saturn J (rice 32,500 MT, reported 23 Nov) was made ready with a GEN mark; Tug Dimitra + barge was made ready (STL 1 · GEN 7); Kypros Bravery added \"SR NO.7\" to her remark — as the team said an agent can. ")
for o, n in [("prog:'',", "prog:'24.12',"), ("note:'FIRM CALL SENT 12:33 on 23 Dec", "note:'" + q(SC) + "FIRM CALL SENT 12:33 on 23 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
assert ln.count("got:[],") == 1
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-23 12:25');", "const NOW=h('12-23 18:16');")
B.rep("const PROG_END=h('12-23 18:00'); // programme 23.12 (meeting of 22 Dec)", "const PROG_END=h('12-24 18:00'); // programme 24.12 (meeting of 23 Dec)")
B.rep('<i>List</i><b>23.12</b>', '<i>List</i><b>23.12 (revised)</b>')
B.rep('<i>Programme</i><b>23.12</b>', '<i>Programme</i><b>24.12</b>')
B.rep('<i>Signals to</i><b>23 Dec day (disp 1055)</b>', '<i>Signals to</i><b>23 Dec evening (disp 1408)</b>')
B.rep("berthing list 23.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 23.12 · DPR 23.12 (position 07:00) · HM signal sheets to the day sheet of 23 Dec (disp 10:55) ·", "berthing list 23.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 24.12 · DPR 23.12 (position 07:00) · HM signal sheets to the evening sheet of 23 Dec (disp 14:08) ·")
B.rep("const BOARD_SRC='berthing list 23.12 (as at 0700) · DPR 23.12 (0700) ·", "const BOARD_SRC='programme 24.12 (meeting of 23 Dec) · berthing list 23.12 revised after the meeting (saved 13:34 on 23 Dec) · HM signal 23 Dec evening sheet (disp 1408) · berthing list 23.12 (as at 0700) · DPR 23.12 (0700) ·")
B.save(); print('saved 150b')
