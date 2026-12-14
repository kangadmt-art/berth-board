#!/usr/bin/env python3
# apply127d — v331 part 4: the ADVANCE CALL for the meeting of 15 Dec (sent to Mihir at 21:51 on 14 Dec from the papers of 14 Dec), small note fixes.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 14.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
B.rep("'PROGRAMME 15.12: PROGRAMME 15.12: NOT PRINTED.", "'PROGRAMME 15.12: NOT PRINTED.")
B.wrow('MK Lamis', q('COMPLETED at OTB 00:30 on 14 Dec — 11,500 MT loaded at midstream, nothing left; she needs no berth. List 14.12 (revised) still prints her waiting, GEN 1 · "CJ-01 TO 04 WORKING AT MS"'))
ML = {'d': '12-15', 'at': '12-14 21:51', 'basis': 'ADVANCE CALL — list 14.12 (revised) + DPR 14.12 + programme 15.12 + HM sheets of 14 Dec; sent to Mihir at 21:51 on 14 Dec, the evening before the meeting; the board\'s judgment on top of the engine. To be made firm if the list and DPR of 15 Dec come before the meeting', 'prog': '',
      'call': [['TB Pisces', '8'], ['Marina L', '15']], 'got': [],
      'note': "ADVANCE CALL SENT 21:51 on 14 Dec: TB PISCES → CJ-8 behind Mondial Cosmos, on the 30K/25K quote (steam coal 54,517 MT, ETA and readiness 15 Dec 15:00, \"CJ-6 TO 9\"; 190 m in a 9¾-panel run — fits) · MARINA L → CJ-15 behind Bao Nice, General 2 through the vacant Coastal place (no clean-cargo quote vessel is waiting; 169 m in a 13-panel run — fits). "
              "DECLARE: Bao Nice (15 Dec night), Amyntor (15 Dec evening), Tug Sagar 5 + barge Victoria 250 (24 hours, about 20:30 on 15 Dec), Mondial Cosmos and Ulsan (16 Dec morning). HP: nobody — Yangtze Impression (HP Y) is due only at 16:00 on 16 Dec. No decline called; Lanna Naree's standing is an open question. "
              "NOT IN THE SENT CALL: CJ-7 behind Ulsan — Adam A (coal, 25K/10K) if she has arrived and declares, else General · CJ-15A behind the barge — New Faith (first of the 6.5K line now) or True Mariner · CJ-9 behind Amyntor — GFPL's own choice · Paiwan Wisdom, if her rate rises, frees CJ-16 for Team Bravo (SGR 1). "
              "The engine alone gave Marina L CJ-15, TB Pisces CJ-7, Team Bravo CJ-8. To be scored against programme 16.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.save(); print('saved 127d')
# (also in v331, applied by hand: the Accuracy tile counts only a SCORED call — MEETLOG.find(m=>call&&m.prog) — and adds "next call sent" when one is pending)
