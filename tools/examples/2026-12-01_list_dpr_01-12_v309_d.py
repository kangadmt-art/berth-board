#!/usr/bin/env python3
# apply105d — v309 part 4: engine — a 30K-line vessel berthed on her own 24H rank is a 24-hours vessel (list 01.12: Bunun Miracle "24 HRS", no norm, ETC = made fast + 24 h); record.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 01.12'); q = B.q
def js(o):
    if isinstance(o, str): return "'" + q(o) + "'"
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
B.rep("const RKG=(w,k)=>RK(w,k)&&!((k==='COASTAL'||k==='24H'||k==='GOV')&&Q7(w));",
      "const RKG=(w,k)=>RK(w,k)&&!((k==='COASTAL'||k==='GOV')&&Q7(w)); // 1 Dec: a 30K-line vessel with her own 24H rank IS a 24-hours vessel — list 01.12 prints Bunun Miracle (\"25K/8K\") under 24 HRS with no norm and ETC = made fast + 24 h")
# the open question on 24 hours: half of it is answered by the list
B.rep("'fix':'x'", "'fix':'x'") if False else None
o = "fix:'Till the team says otherwise the board gives ONE 24-hours berth in each programme (the place counts as free when its vessel sails inside the same window), and holds a 30K / 25K vessel on it to her quote. TEAM TO CONFIRM.',st:'open'}"
n = "fix:'Till the team says otherwise the board gives ONE 24-hours berth in each programme (the place counts as free when its vessel sails inside the same window). The second half is ANSWERED by list 01.12: Bunun Miracle is printed under 24 HRS with no norm and ETC 2 Dec 06:48 — made fast + 24 hours; she is held to 24 hours, not to her quote. TEAM TO CONFIRM the first half.',st:'open'}"
B.rep(o, n)
ME = {'d': '1 Dec 10:20 · list 01.12 + DPR 01.12 + signal 1 Dec (board v309)', 'exp': '12-04 18:34', 'b': '5',
      'slot': 'SAAGAR (SGR 1) — AG Varvara\'s break-bulk place at CJ-5, about 4 Dec evening · not in the call for the meeting of 1 Dec · timber desk: 3 Dec',
      'why': 'List 01.12: SGR 1 · 8K 3 · GEN 11 (Captainannis L finished at midstream and is off the list). AG Varvara did 4,501 CBM in the day and has 15,300 left → about 4 Dec 16:35 at this rate (list ETC 5 Dec 08:52); the board counts her out about 4 Dec 20:30 and CD Glory in behind her. New Joyful berths tonight on the SAAGAR bulk place with a norm of 21,850 — out about 4 Dec 07:45, but that is the bulk place and Patmos John / the next SAAGAR bulk vessel has it first; it comes to logs only if no SAAGAR bulk vessel is ready then. Nothing she can use comes free in the window of today\'s meeting.'}
a = B.s.index("\n 'CD Glory':[\n"); e = B.s.index("\n ]", a)
B.s = B.s[:e] + ",\n  " + js(ME) + B.s[e:]
# timber tab
a, b = B.line_of(" {n:'AG Varvara',cbm:"); ln = B.s[a:b]; i = ln.index("note:'") + 6
B.s = B.s[:a] + ln[:i] + q("DPR 01.12: 33,100 pcs / 4,501 CBM in 24 h on 12 hooks — 23,812 CBM off, 15,300 left → about 4 Dec 16:35 at this rate; list ETC 5 Dec 08:52 · ") + ln[i:] + B.s[b:]
B.save(); print('saved 105d')
