#!/usr/bin/env python3
# apply111c — v315 part 3: our vessels' log (CD Glory declared out; Paiwan Ace reading), rule book 0G item 8-10.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:'" + exp + "',b:'" + b + "',slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
add('CD Glory', '6 Dec 16:45 · programme 07.12 + DPR 06.12 (board v315)', '12-04 12:30', '13', 'AT CJ-13 — DECLARED OUT 7 DEC 17:45 (programme 07.12), two days ahead of her list ETC',
    'DPR 06.12: 4,593 pcs / 11,884 CBM in 24 hours on 12 hooks — more than twice her norm of 5,500; 15,829 CBM off, 13,329 left at 07:00 on 6 Dec, about 7 Dec 10:00 at that pace. Programme 07.12 has her out at 17:45 on 7 Dec and HTK Fortune (SGR) in behind her. About three and a quarter days at the berth against five and a half on the list.')
add('Paiwan Ace', '6 Dec 16:45 · programme 07.12 + DPR 06.12 (board v315)', '12-10 21:00', '13', 'SAAGAR (SGR 2) — NOT BEFORE 10 DEC: CD Glory\'s place went to HTK Fortune · the earliest, not the date',
    'Programme 07.12 gives the SAAGAR place CD Glory leaves (CJ-13, 7 Dec evening) to HTK FORTUNE — a vessel that is not on list 05.12 — and not to African Tiger (SGR 1) or Paiwan Ace (SGR 2). By the team\'s rule (a vacated SAAGAR place is the bulk place while break bulk is alongside) she should be a SAAGAR bulk vessel; list 06.12 will show. The other SAAGAR place, Dariya Priya at CJ-16, is running to about 8 Dec 15:00 on her DPR pace; the board gives that one to African Tiger. Paiwan Ace then waits for HTK Fortune to finish — the board has guessed three days for her, so 10 Dec evening is no better than that guess.')
B.save()
p = '/home/claude/berth-board/book/RULE_BOOK.md'; s = open(p, encoding='utf-8').read()
k = "7. **A 24-hours vessel with cargo left goes back on the waiting sheet**"; i = s.index(k); j = s.index("\n", i)
s = s[:j + 1] + '''8. **Programme 07.12 (meeting of 6 Dec): completion is declared when the DPR pace finishes the vessel inside the window.** CD Glory (pace end 7 Dec 10:00, list ETC 9 Dec 21:44) and Patmos John (pace end 7 Dec 15:40) were both declared for the window 6 Dec 18:00 → 7 Dec 18:00. The engine's test is widened from "within 12 hours of the window opening" to "within 22 hours".
9. **A programmed berth can go to another vessel the next day.** Programme 06.12 gave CJ-8 HP(50K) to Lem Gladiolus; programme 07.12 gives the same berth to Eternal Stars at HP(50K) and Lem Gladiolus is on no paper. Until a signal sheet brings a vessel in, a programmed berthing is not certain.
10. **The SAAGAR place CD Glory leaves went to HTK Fortune, not to SGR 1 / SGR 2.** She is not on list 05.12; taken as a SAAGAR bulk vessel until list 06.12 is seen. Sohar (Govt, urea) was programmed "CJ-07" on panels 41½–49¾, which are CJ-6: go by the panels.
''' + s[j + 1:]
open(p, 'w', encoding='utf-8').write(s); print('saved 111c')
