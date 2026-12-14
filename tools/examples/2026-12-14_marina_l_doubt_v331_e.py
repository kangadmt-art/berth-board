#!/usr/bin/env python3
# apply127e — v331 part 5: the doubt on Marina L (list remark "LP: KARACHI - PAKISTAN" + trade notice 128 of 09.05.2025) written into the advance call and the open questions. The sent call is NOT changed.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 14.12 (revised)'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
B.rep("The engine alone gave Marina L CJ-15, TB Pisces CJ-7, Team Bravo CJ-8. To be scored against programme 16.12.",
      q("The engine alone gave Marina L CJ-15, TB Pisces CJ-7, Team Bravo CJ-8. DOUBT TOLD TO MIHIR WITH THE CALL: the list prints \"LP: KARACHI - PAKISTAN\" against Marina L and she has lain at mooring MRG-02 since November; trade notice 128 of 09.05.2025 (no berth for a vessel with goods originating in or exported from Pakistan on board) is in force. She does carry a General rank (2). If she is kept off the berths, CJ-15 goes to True Mariner (GEN 3). To be scored against programme 16.12."))
LQ = {'d': '14 Dec · Marina L — does "LP: Karachi – Pakistan" keep her off the berths?',
      'ask': 'Marina L (rice bags, ready since 27 Nov) is General 2 on list 14.12 and the next General vessel in line. The list has printed "LP: KARACHI - PAKISTAN" against her since 28 Nov and she works at mooring MRG-02. Trade notice 128 of 09.05.2025 says DPA will not berth a vessel with goods originating in or exported from Pakistan on board. Can she take a shore berth, or does she finish at the mooring?',
      'who': 'Mihir', 'v': 'Who is the real head of the General line — Marina L or True Mariner.',
      'exp': 'The advance call of 14 Dec gives her CJ-15 behind Bao Nice.', 'act': 'Not known yet — programme 16.12 will show.',
      'why': 'The board called her once before (10 Dec, CJ-5) and she did not berth. If she cannot berth, every General call has to start from True Mariner.',
      'fix': 'MIHIR TO SAY. Till then she stays in the General line as the list ranks her.', 'st': 'open'}
B.rep("const LEARN=[\n", "const LEARN=[\n " + js(LQ) + ",\n")
B.save(); print('saved 127e')
