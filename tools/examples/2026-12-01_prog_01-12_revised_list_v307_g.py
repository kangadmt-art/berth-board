#!/usr/bin/env python3
# apply103g — v307 part 7: the record — open questions closed / opened, CD Glory's log.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='TEAM, 1 Dec'); q = B.q
def js(o):
    if isinstance(o, str): return "'" + q(o) + "'"
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
# ---- the two open questions are answered (team, 1 Dec — answers 2 and 3)
B.rep("fix:'TEAM TO SAY: a vessel past her list ETC — does she stay till she completes, or does the port order her out at the next meeting? Is it different for a priority vessel (HP, 6.5K) and a General vessel?',st:'open'}",
      "fix:'ANSWERED — TEAM, 1 Dec: a bag vessel berthed under a PRIORITY gets no 2-day extension. If she does not complete she is shifted to OTB and loads the rest at anchorage by barge. Sometimes, when the port sees the balance can be finished in 6–7 hours more, it gives that as a special case. (Manta Sena went to OTB at 14:00 on 30 Nov with cargo left.) The board: a priority bag vessel leaves at her list ETC; a General bag vessel is declared at the first meeting after her list ETC, never more than 2 days past it.',st:'adopted'}")
B.rep("fix:'TEAM TO SAY when confirmed.',st:'open'}",
      "fix:'ANSWERED — TEAM, 1 Dec: steel slabs come only in GEARED vessels and work at CJ-1 to 5 and CJ-7, 8. Entered in the cargo table.',st:'adopted'}")
NEWQ = [
 {'d': '1 Dec · 24 hours — the next vessel berthed while the first is still alongside', 'ask': 'Bunun Miracle got CJ-13 under "24 HRS" on programme 01.12 while Princess Manissa (24 hrs) is still at CJ-7 till 17:45 on 1 Dec. Is one 24-hours berth given in EVERY programme, without waiting for the earlier vessel to leave? And is Bunun Miracle (a 25K vessel) held to 24 hours or to her 25K quote?', 'who': 'Mihir',
  'v': 'How the 24-hours place is counted.', 'exp': 'Mihir, 22 Nov: a place is free only when its vessel has sailed. The board therefore kept the 24-hours place closed till 17:45 on 1 Dec.', 'act': 'Programme 01.12 berths the next 24-hours vessel in the morning of 1 Dec. The same happened on 7 Nov (Mettle Star at CJ-15A while Orion lay at CJ-16).',
  'why': 'It decides whether a 24-hours berth comes up at every meeting. The revised list of 30 Nov shows Sea Postman (24H 1) and Tomkar (24H 3) joining that line.', 'fix': 'Till the team says otherwise the board gives ONE 24-hours berth in each programme (the place counts as free when its vessel sails inside the same window), and holds a 30K / 25K vessel on it to her quote. TEAM TO CONFIRM.', 'st': 'open'},
 {'d': '1 Dec · the steel place — Josco Taicang passed over', 'ask': 'Kurushima (still on the expected sheet, STL "Y", ETA 30 Nov 19:00) got the steel place at CJ-4. Josco Taicang is STL 1 and Kang Qi Fu Hua STL 2. Was it because CJ-4 does not suit them (Josco Taicang: draft 11.6 m, 197 m; Kang Qi Fu Hua needs 2 HMC), or did their agents not take it?', 'who': 'Mihir',
  'v': 'Who gets the steel / project place when the senior vessels cannot use the berth.', 'exp': 'The board held the steel place for Josco Taicang and called her for CJ-7.', 'act': 'CJ-7 went to SAAGAR (New Joyful), CJ-13 to 24 hrs, CJ-16 to HP; the steel place went to a junior, unnumbered vessel at CJ-4.',
  'why': 'It decides when Josco Taicang berths — she now waits for Kurushima to finish (about 2–3 Dec).', 'fix': 'The board now lets the place go to the vessel the berth suits when the senior gets no berth in the window, and counts a "Y" vessel with a readiness hour as last of her line. TEAM TO SAY which berths Josco Taicang and Kang Qi Fu Hua can use.', 'st': 'open'},
 {'d': '1 Dec · the Bitumen place has been vacant since DSM London left', 'ask': 'DSM London held the Bitumen place (as General). She left on 30 Nov and nobody was given the place at the meeting of 30 Nov. Does it go to the 6.5K line (Glimlit is 8K 1 now) at the next suitable berth, or to General?', 'who': 'Mihir',
  'v': 'Who takes the vacant Bitumen place.', 'exp': 'Circular 5237 (iii) as corrected on 26.11.2026: a vacant Bitumen place goes to the 6.5K line, break bulk only.', 'act': 'No berth was given against it on programme 01.12 — the only berth of that kind (CJ-4) went to the steel place.',
  'why': 'The board gives Glimlit CJ-14 against it on 2 Dec, if Blue Shark\'s completion is declared today.', 'fix': 'TEAM TO SAY.', 'st': 'open'},
]
B.rep("const LEARN=[\n", "const LEARN=[\n " + ",\n ".join(js(x) for x in NEWQ) + ",\n")
# ---- CD Glory's log
ME = {'d': '1 Dec 08:30 · programme 01.12 + list 30.11 (revised) + signals to 1 Dec 04:35 + timber desk of 30 Nov (board v307)', 'exp': '12-03 20:00', 'b': '4',
      'slot': 'TWO WAYS IN — (a) the firm one: SAAGAR (SGR 1), AG Varvara\'s break-bulk place at CJ-5, about 4 Dec 20:00 · (b) the board\'s earliest, a WEAK date: General cross-fill against a vacant HP place, CJ-4 behind Kurushima, about 3 Dec 20:00 · timber desk: 3 Dec under SAAGAR',
      'why': 'NOT ON PROGRAMME 01.12 — the call of 30 Nov (CJ-13) was wrong, as said this morning: the SAAGAR bulk place went to New Joyful (petcoke) at CJ-7 and CJ-13 to Bunun Miracle under 24 hrs. Her firm way in is unchanged: AG Varvara had 18,743 CBM left at 07:00 on 30 Nov at 4,352 a day → about 4 Dec 14:20 (list ETC 5 Dec 08:52), so CJ-5 from about 4 Dec 18:00–20:00. '
             'The board\'s run now also finds an earlier berth — CJ-4 on the evening of 3 Dec as a General vessel filling a vacant HP place, the bag vessels senior to her being held by the limit of three bag vessels under General. It rests on three soft things (Kurushima leaving CJ-4 by 3 Dec 18:00, an HP place lying vacant then, the bag limit) — do not plan on it. '
             'The timber desk (30 Nov, after the meeting) writes ETB 3 Dec under SAAGAR for her and for Dariya Priya; the board cannot see a SAAGAR place opening on 3 Dec — New Joyful has just taken the bulk place for about three days and AG Varvara does not finish before the 4th. On the revised list she is SGR 1 · 8K 4 · GEN 12.'}
a = B.s.index("\n 'CD Glory':[\n"); e = B.s.index("\n ]", a)
B.s = B.s[:e] + ",\n  " + js(ME) + B.s[e:]
B.save(); print('saved 103g')
