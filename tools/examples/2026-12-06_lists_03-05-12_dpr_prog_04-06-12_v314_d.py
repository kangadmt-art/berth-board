#!/usr/bin/env python3
# apply110d — v314 part 4: Paiwan Ace reading, UPDATED, rule book 0G, process book.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
ME = "{d:'" + q("6 Dec 16:30 · list 05.12 (revised) + DPR 05.12 + programme 06.12 (board v314)") + "',exp:'12-10 05:44',b:'8',slot:'" + q("SAAGAR (SGR 2) — the SAAGAR place CD Glory leaves, about 10 Dec morning · the earliest, not the date") + "',why:'" + q("List 05.12: SGR 2 · 8K 4 · GEN 12 — CD Glory and Dariya Priya have berthed, only African Tiger (SGR 1) is ahead in the SAAGAR line. Both SAAGAR places are held by them (list ETC 9 Dec 21:44 and 10 Dec 13:50); the board gives the first place that opens to her only because it seats African Tiger earlier through the Bitumen place (6.5K line) when Glimlit finishes on 8 Dec. If African Tiger is still waiting on 9 Dec, the first SAAGAR place is his and Paiwan Ace takes Dariya Priya\'s, about 10 Dec 16:00. Blue Cecil showed a third door: a log vessel taken to the GFPL berth CJ-9 two days after arrival.") + "'}"
a = B.s.index("\n 'Paiwan Ace':[\n"); e = B.s.index("\n ]", a); B.s = B.s[:e] + ",\n  " + ME + B.s[e:]
B.rep("const UPDATED='6 Dec 2026 · 12:47 IST';", "const UPDATED='6 Dec 2026 · 16:17 IST';")
B.save()
p = '/home/claude/berth-board/book/RULE_BOOK.md'; s = open(p, encoding='utf-8').read()
add = '''
## 0G. What programmes 04.12 and 06.12 taught (written 6 Dec)

The papers of 3 to 5 Dec reached the board together on 6 Dec. Only the meeting of 3 Dec had a call sent before it: **2 of 4 right with the berth** (CD Glory CJ-5, Dariya Priya CJ-7).

1. **A vessel with under a day's work left at the meeting is declared, even if her list ETC is later.** Held: AG Varvara was declared on programme 04.12 a day ahead of her list ETC. The rule stays in the engine.
2. **The harbour master still changes berths after the programme.** On 4 Dec three of six: CD Glory CJ-5 → CJ-13, Deniz ID CJ-16 → CJ-5, Gutian Trust CJ-13 → stayed at CJ-16. The board cannot call this; the score is kept against the programme.
3. **HP is a bid, not a rank.** On programme 06.12 Lem Gladiolus (HP 5) took the HP berth at 50K while Boa (HP 1) took the Govt place at 30K the same day; Century Zhengzhou (2), Eternal Stars (3) and Jen LR (4) got nothing. Who bids is still the open question for the team.
4. **A salt vessel can be listed under COASTAL.** Patmos John (salt 54,850 MT, on the 30K line) is at CJ-14 under COASTAL on list 05.12. Why is not known (programme 05.12 has not come).
5. **The GFPL berth (CJ-9) takes vessels outside the priority lines.** After Propel Fortune (pellets), Blue Cecil (timber logs) went there two days after arrival. The board does not project CJ-9 or CJ-10.
6. **The port shifts a working vessel to free the berth another cargo needs.** Dariya Priya (logs) goes CJ-7 → CJ-16 so that Magda P (fertiliser, Govt) gets CJ-7; Katerina K went CJ-6 → CJ-15A; Glimlit CJ-14 → CJ-4. The vessel keeps her priority and her ETC.
7. **A 24-hours vessel with cargo left goes back on the waiting sheet** with her 6.5K and General numbers (Star Unity: 10,431 MT in 24 hours, 31,569 left).
'''
i = s.index('\n## 0F.'); j = s.find('\n## ', i + 5)
s = s[:j] + add + s[j:]; open(p, 'w', encoding='utf-8').write(s)
p = '/home/claude/berth-board/book/PROCESS_BOOK.md'; s = open(p, encoding='utf-8').read()
s = s.rstrip('\n') + '''

### When several days of papers come together (6 Dec)

Do not replay each day. Put the newest list and the newest DPR on the board, take the sailing hours of the days in between from the DPRs (their remarks and the sailing table), and mark every move that has no signal sheet as an estimate. Score only the meetings for which a call was sent before the meeting; the others get a row in the meeting log with no call. Rebuild the oil-jetty and Tuna blocks from the newest list in one go instead of turning each jetty.
'''
open(p, 'w', encoding='utf-8').write(s)
print('saved 110d')
