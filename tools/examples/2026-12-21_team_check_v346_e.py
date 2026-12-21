#!/usr/bin/env python3
# apply143e — v346 part 5: THE TEAM'S CHECK OF THE 104-RULE SHEET (checked 20 Dec, sent by Mihir 21 Dec 11:33) — rule book section 0H.
# Engine: ball clay berths at CJ-4, 5, 7, 8 (rule 69 corrected). Open questions the sheet answers are closed; one new question (ball clay at CJ-15A on 20 Dec).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='TEAM CHECK 20 Dec'); q = B.q
B.rep("  if(/clay|feldspar|kaolin/.test(x)&&!/bentonite/.test(x))return GL?['7','8'].concat(C):['4','5','7','8'].concat(C);",
      "  if(/ball ?clay/.test(x)&&!/feldspar|kaolin|bentonite/.test(x))return GL?['7','8']:['4','5','7','8'];          // team's check, 20 Dec (rule 69 corrected): ball clay berths at CJ-4, 5, 7 and 8 — not on the clean side; a berth named in the list remark still replaces it\n"
      "  if(/clay|feldspar|kaolin/.test(x)&&!/bentonite/.test(x))return GL?['7','8'].concat(C):['4','5','7','8'].concat(C);")
def close(dkey, add):
    k = "\n {d:'" + dkey; assert B.s.count(k) == 1, (dkey, B.s.count(k))
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    assert ln.count("st:'open'") == 1 and ln.count("fix:'") == 1, dkey
    ln = ln.replace("fix:'", "fix:'" + q(add + ' — EARLIER: ')).replace("st:'open'", "st:'adopted'")
    B.s = B.s[:a] + ln + B.s[e:]
close("17 Dec · Bag vessels at CJ-7 / CJ-8", "ANSWERED BY THE TEAM (check of 20 Dec, question 2): \"That's totally choice of the agent. We can't fix any rule for that.\" The board keeps CJ-7 / 8 open to bag vessels (engine, v343) and names no rule")
close("1 Dec · HP at 49K — who bids what", "ANSWERED BY THE TEAM (check of 20 Dec, question 3): there is NO way to know before the meeting who will bid, or how much. The board shows the bidders and does not name a winner (rule 36)")
close("1 Dec · a General bag vessel past her list ETC", "ANSWERED BY THE TEAM (check of 20 Dec, question 7): the port also gives additional time where the port itself has shifted or warped the vessel. The 2 days stand (rule 56, marked Right); the board counts her at her DPR rate")
close("1 Dec · 24 hours — the next vessel berthed while the first is still alongside", "ANSWERED BY THE TEAM (check of 20 Dec, question 11): normally the second 24-hours vessel is allotted only after the first has vacated; the port may berth her earlier when a suitable berth is there and it has no other suitable option for that berth")
close("1 Dec · the Bitumen place has been vacant since DSM London left", "ANSWERED BY THE TEAM (check of 20 Dec, question 10): on 30 Nov and 7 Dec it was not given because no berth was vacant — the place goes to the 6.5K line (rule 31, marked Right) when a berth is there")
NEW = ("{d:'21 Dec · Ball clay — the team keeps it to CJ-4, 5, 7, 8; Pioneer Harmony lay at CJ-15A',ask:'" + q("The team's check of 20 Dec corrects rule 69: \"Ball Clay berth from CJ 4, 5, 7 & 8. Rest all are same.\" On the same day Pioneer Harmony — \"clay & feldspar\" on the list, \"ball clay bulk / J bags\" on DPR 21.12 — was programmed for CJ-16 and berthed at CJ-15A, on her remark \"CJ-13 TO 16\". Is ball clay barred from CJ-13 to 16, or does it go there when the agent asks and takes a 25K quote?")
       + "',who:'Mihir',v:'" + q("Where a ball clay vessel can berth.") + "',exp:'" + q("Team's table (29 Nov): clay, feldspar, kaolin at CJ-4, 5, 7, 8 and CJ-13 to 16.") + "',act:'" + q("Team, 20 Dec: ball clay at CJ-4, 5, 7, 8 only. Port, 20 Dec: Pioneer Harmony at CJ-15A.")
       + "',why:'" + q("The engine now keeps a cargo printed \"ball clay\" to CJ-4, 5, 7, 8; a berth named in the list remark still replaces the table, so a vessel that asks for CJ-13 to 16 is still put there.") + "',fix:'" + q("MIHIR / TEAM TO SAY. Till then: the team's correction, with the remark's berths standing over it.") + "',st:'open'},")
B.rep("const LEARN=[\n", "const LEARN=[\n " + NEW + "\n")
B.save(); print('saved 143e')
