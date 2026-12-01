#!/usr/bin/env python3
# apply102b — v306: the record — CD Glory's reading under the SAAGAR rule, the open HP question closed, stamp.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if isinstance(o, dict): return '{' + ','.join("%s:%s" % (k, js(v)) for k, v in o.items()) + '}'
    return "'" + q(o) + "'"
cd = {'d': "1 Dec 07:53 · the team's corrections to the rule sheet (board v306)", 'exp': '12-04 20:00', 'b': '5',
      'slot': "SAAGAR (SGR 1) — AG Varvara's break-bulk place at CJ-5, about 4 Dec 20:00",
      'why': "THREE DAYS LATER than the reading of 30 Nov (CJ-13 on 1 Dec) — the board had the SAAGAR rule wrong. The team's correction (rule 24): with a break-bulk vessel alongside (AG Varvara, logs), the place Xin Bo leaves is the BULK place and goes to the next eligible SAAGAR BULK vessel — their own example is exactly this pair. New Joyful (petcoke, SGR 8) is ready and a berth she can use comes free (CJ-7, behind Princess Manissa), so the place is hers, and CJ-13 goes to another line. A log vessel takes the bulk place only when no eligible bulk vessel is available. "
             "So CD Glory waits for the break-bulk place: AG Varvara has 18,743 CBM left at 4,352 a day → about 4 Dec 14:20; list ETC 5 Dec 08:52; counted from about 4 Dec 18:00–20:00. "
             "WHAT CAN BRING IT FORWARD: no berth being made for New Joyful at today's or tomorrow's meeting (then the bulk place can come to CD Glory — the team's case 2). Programme 01.12 will show which way the meeting of 30 Nov went."}
a = B.s.index("{d:'30 Nov 11:10 · list 30.11 + DPR 30.11 (board v305)'"); e = B.s.index("\n ],", a)
B.s = B.s[:e] + ",\n  " + js(cd) + B.s[e:]
a = B.s.index("{d:'29 Nov · HP bid and the 30K line — clay against salt, pellets, aggregates'"); e = B.s.index("st:'open'}", a) + len("st:'open'}")
seg = B.s[a:e]; i = seg.index("fix:'"); 
B.s = B.s[:a] + seg[:i] + "fix:'" + q("ANSWERED by the team, 1 Dec (rule sheet, rules 21 and 27): HP — any cargo with a parcel of 40,000 MT or more; the bid runs from 40,000 to 50,000 a day and a vessel can bid only up to her parcel size; highest bid first, equal bids by seniority. Sea Postman's parcel is 40,015 MT, so she cannot match 50K. The 30K / 25K / 10K line is NOT ranked by cargo — the senior eligible vessel by list rank; one such vessel may also take a vacant 24-hours berth. Board changed in v306.") + "',st:'adopted'}" + B.s[e:]
B.rep("const UPDATED='30 Nov 2026 · 11:25 IST';", "const UPDATED='1 Dec 2026 · 08:10 IST';")
B.save(); print('saved 102b')
