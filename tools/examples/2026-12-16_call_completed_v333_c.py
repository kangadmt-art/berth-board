#!/usr/bin/env python3
# apply129c — v333 part 3: the call for 16 Dec as finally SENT (Topaz Tobol added at 11:14), Topaz Tobol's waiting row, oil jetties and Tuna from list 16.12.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 16.12'); q = B.q
k = "\n {d:'12-16',at:'12-16 10:01',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("{d:'12-16',at:'12-16 10:01',", "{d:'12-16',at:'12-16 11:14',"),
             ("call:[['Team Bravo','16']],", "call:[['Team Bravo','16'],['Topaz Tobol','15A']],"),
             ("sent to Mihir at 10:01, before the meeting. No list for 16.12 was on hand, so vessels reporting ready on 16 Dec are not seen.", "first sent to Mihir at 10:01, before the meeting, with no list for 16.12 on hand; list 16.12 came at 11:09 and the call was completed at 11:14 (Topaz Tobol added)."),
             ("To be scored against programme 17.12.", q("ADDED AND SENT 11:14: TOPAZ TOBOL → CJ-15A — first printed ready on list 16.12 (STL 1 · GEN 8, readiness 15 Dec 11:00, project cargo 18 piles / 1,236 MT, 123 m, \"CJ 13 TO 16 2 HMC\"); the 156 m lying empty between Elim Inspire and the barge takes her now, and a vacant place goes down the line to a 30K quote or to project cargo the berth suits (Mihir, 22 Nov). Medium — her remark still says \"DOC NR\". The engine on list 16.12 names the same two: Team Bravo CJ-16, Topaz Tobol CJ-15A. ") + "To be scored against programme 17.12.")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]
B.wrow('Topaz Tobol', q('CALLED for CJ-15A (call of 16 Dec, 11:14) — the 156 m between Elim Inspire and the pipe barge (panels 155½–165¾) is empty and takes a vessel up to about 137 m; she is 123 m'))
B.save(); print('saved 129c')
