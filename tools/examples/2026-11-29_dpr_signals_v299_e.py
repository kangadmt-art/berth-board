#!/usr/bin/env python3
# apply95e — v299: stamp, CD Glory's reading (our vessel), the learning of the day.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if isinstance(o, dict): return '{' + ','.join("%s:%s" % (k, js(v)) for k, v in o.items()) + '}'
    return "'" + q(o) + "'"
B.rep("const UPDATED='28 Nov 2026 · 14:26 IST';", "const UPDATED='29 Nov 2026 · 10:57 IST';")
cd = {'d': "29 Nov 10:41 · DPR 29.11 + HM signals of 28 / 29 Nov (board v299)", 'exp': '12-01 10:17', 'b': '13',
      'slot': "SAAGAR (SGR 1) — behind our Xin Bo at CJ-13, about 1 Dec 10:15",
      'why': "FOUR DAYS EARLIER than the last reading (5 Dec). The harbour master did not put Xin Bo on CJ-16 as programme 29.11 had it: MSC Magali was late, so Xin Bo was taken to CJ-13, the berth AG Varvara had just left — made fast 03:40 on 29 Nov. "
             "That changes who can follow her. CJ-13 is a clean berth: the SAAGAR bulk vessel next in line, New Joyful (petcoke), cannot use it, and the team's answer of 29 Nov (Q6) is that when no suitable berth can be made for the bulk vessel the place can go to a break-bulk vessel (logs). CD Glory is SGR 1, so CJ-13 comes to her when Xin Bo completes. "
             "Xin Bo: 49,290 MT left at 07:00 on 29 Nov; at about 24,000 a day (no norm printed — the board's estimate) she is done about 1 Dec 08:15 and declared at the meeting of 30 Nov. "
             "WHAT CAN PUSH IT BACK: Xin Bo loading slower than 24,000 a day (every 2,000 a day less is about four hours); the port making CJ-16 for New Joyful instead and treating the place as bulk only. "
             "WHAT CAN BRING IT FORWARD: Xin Bo loading faster. AG Varvara's own place (CJ-5) is counted from about 4 Dec 22:00."}
B.rep("WHAT CAN PUSH IT BACK: another SAAGAR bulk vessel ranked before 4 Dec.'}\n ],\n 'Paiwan Ace':[",
      "WHAT CAN PUSH IT BACK: another SAAGAR bulk vessel ranked before 4 Dec.'},\n  " + js(cd) + "\n ],\n 'Paiwan Ace':[")
L = {'d': "29 Nov · the harbour master changed the berths of programme 29.11",
     'ask': "Programme 29.11 gave CJ-13 to Meghna Prestige, CJ-15A to Pacific Apex and CJ-16 to Xin Bo. The signals put Xin Bo on CJ-13, Meghna Prestige on CJ-15A and Pacific Apex on CJ-16 — and berthed the tug Marigold in a gap, outside the programme.",
     'who': 'port', 'v': "A programme gives the vessels and the priority; the harbour master can change which berth each one gets.",
     'exp': "The board seated each vessel at the berth the programme printed.",
     'act': "MSC Magali did not leave CJ-16 at 05:00 (\"delay in cargo operation\" — she completed 07:30, out 09:00). CJ-13 was free first (22:15), so the first vessel ready — Xin Bo — went there at 03:40; Meghna Prestige took CJ-15A when Hai Nam 81 left (06:55), Pacific Apex CJ-16 behind MSC Magali. Blue Shark and Xin Hai Tong 71 were warped to make three panels for the tug Marigold.",
     'why': "Among vessels of one programme that the same clean berths suit, the berths are filled in the order they fall vacant. The vessels and their priorities stayed as programmed.",
     'fix': "RECORDED. The board keeps the programme's berths until a signal sheet shows otherwise — signal over programme. When scoring a meeting call, the vessel counts; the berth among CJ-13 to 16 can change on the night.",
     'st': 'adopted'}
a = B.s.index("const LEARN=[\n") + len("const LEARN=[\n")
B.s = B.s[:a] + " " + js(L) + ",\n" + B.s[a:]
B.save(); print('saved 95e')
