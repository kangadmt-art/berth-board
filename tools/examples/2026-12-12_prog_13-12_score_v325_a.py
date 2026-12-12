#!/usr/bin/env python3
# apply121 — v325 (Mihir 12 Dec 13:38, no text, after the meeting): PROGRAMME 13.12 + LIST 12.12 as revised. Scores the call sent at 11:27. On the untrimmed v324.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 12.12 (revised)'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 13.12'; L = 'LIST 12.12 (revised)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'7',n:'Arcadia',", [("t:'12-12 23:30',lt:'12-12 14:15',est:1,", "t:'12-13 07:00',lt:'12-12 14:15',")], P + ": OUT 13 DEC 07:00 · draft 7.1 m → ULSAN (GOVT) at 49¾–57, starboard; Star Unity warps to 40¼–48½ — a day and a half past her list ETC (12 Dec 14:15).")
vedit("{b:'7',n:'Ulsan',", [("f:'12-13 01:00',t:'12-16 13:00',est:1,", "f:'12-13 08:30',t:'12-16 20:30',est:1,")], P + ": IN at CJ-7 · 49¾–57 · \"GOVT\" · starboard · behind Arcadia (OUT 13 Dec 07:00) → alongside about 08:30 on 13 Dec, est. " + L + ": she is back on the waiting sheet (GP 1 · GEN 20, no \"B'TODAY\") — the programme stands.")
vedit("{b:'8',n:'UM Ehime',", [("t:'12-13 05:00',lt:'12-12 16:07',est:1,", "t:'12-13 09:00',lt:'12-12 16:07',")], P + ": OUT 13 DEC 09:00 · draft 7.4 m → MONDIAL COSMOS, GOVT (30K).")
vedit("{b:'10',n:'Haj Abdallah T',", [("t:'12-14 16:00',est:1,", "t:'12-13 17:30',")], P + ": OUT 13 DEC 17:30 · draft 8.5 m — nobody named behind her at CJ-10. (The board had her to 14 Dec on the DPR rate: 2,561 MT left at 1,077 a day.)")
vedit("{b:'15',n:'PVT Aroma',", [("t:'12-13 13:30',est:1,", "t:'12-13 17:30',est:1,")], P + ": OUT 13 DEC 17:30 · draft 10.1 m → BAO NICE, CSTL (25K), at 141¾–155.")
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',est:1,note:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, q(note))
NEWV = [
 V('8', 'Mondial Cosmos', (58, 67.75), 'Steam coal', 76400, 'MT', 'GOV', '12-13 10:30', '12-16 01:30', P + ": IN at CJ-8 · 58–67¾ · \"GOVT (30K)\" · behind UM Ehime (OUT 13 Dec 09:00). " + L + ": HP 1 · SGR 6 · GEN 22 · steam coal 76,400 MT IMP · 228.94 m · ARRIVAL DRAUGHT 14.04 m · ready 11 Dec 13:24 · \"30K,25K,SR N.7\" · agent James Mackintosh. SHE HELD HP 1 BUT IS PRINTED UNDER GOVT (30K), not HP. Alongside about 10:30 on 13 Dec, est; 76,400 MT at 30,000 a day → about 16 Dec 01:30, est.", nm=30000, via='30k quote (Sr No 7) — vacant Govt place'),
 V('15', 'Bao Nice', (141.75, 155), 'Salt in bulk', 51048, 'MT', 'COASTAL', '12-13 19:00', '12-15 22:00', P + ": IN at CJ-15 · 141¾–155 · \"CSTL (25K)\" · sailing draft 12.4 m · behind PVT Aroma (OUT 13 Dec 17:30). " + L + ": HP Y · SALT 51,048 MT EXP · 189.99 m · ETA / ready 12 DEC 15:00 · \"CJ-13 TO 16, 30K/25K/10K SR NO.7, DD-12.60, LP: KARACHI\" · agent Gautam. Alongside about 19:00 on 13 Dec, est; 51,048 MT at 25,000 a day → about 15 Dec 22:00, est.", nm=25000, via='25k quote (Sr No 7) — vacant Coastal place'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ['Mondial Cosmos', 'Bao Nice']: B.wdel(n)
B.rep("Object.assign(LOA,{'PVT Aroma':165.5,", "Object.assign(LOA,{'Mondial Cosmos':228.94,'Bao Nice':189.99,'PVT Aroma':165.5,")
B.rep("const PROG_SAIL=new Set(['UM Ehime','Arcadia',", "const PROG_SAIL=new Set(['Haj Abdallah T','PVT Aroma','UM Ehime','Arcadia',")
# ---- the call of 12 Dec, scored
a, b = B.line_of(" {d:'12-12',at:'12-12 11:27',")
ML = {'d': '12-12', 'at': '12-12 11:27', 'basis': 'list 12.12 + DPR 12.12 + HM morning signal for 12 Dec — sent to Mihir at 11:27, before the meeting; the board\'s judgment on top of the engine', 'prog': '13.12',
      'call': [['Mondial Cosmos', '8'], ['Lanna Naree (reload)', '2'], ['Bao Nice', '15']], 'got': [['Mondial Cosmos', '8'], ['Bao Nice', '15']],
      'note': "2 OF 3 WITH THE BERTH, NOTHING MISSED. RIGHT: Mondial Cosmos → CJ-8 behind UM Ehime · Bao Nice → CJ-15 behind PVT Aroma. WRONG: Lanna Naree → CJ-2 — CJ-2 STAYS VACANT (181 m does not go into the 183 m run 7½–15½; Mihir was told so at 11:30, after the call). ROUTES: Mondial Cosmos held HP 1 but is printed \"GOVT (30K)\" — the call said HP; Bao Nice is \"CSTL (25K)\" — the call said 30K quote. NO HP BERTHING. DECLARATIONS 4 OF 5: UM Ehime (out 09:00) and PVT Aroma (out 17:30) declared, Lady Naeima and Kang Qi Fu Hua not — all as called; HAJ ABDALLAH T IS DECLARED (out 13 Dec 17:30) — called not. Arcadia overran as called, further than called: out 13 Dec 07:00. African Tiger not declared. No decline. Amyntor passed over, as called."}
B.s = B.s[:a] + " " + js(ML) + "," + B.s[b:]
# ---- ours
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
add('PVT Aroma', '12 Dec 13:38 · programme 13.12, after the meeting (board v325)', '12-12 10:30', '15', 'DECLARED — OUT 13 Dec 17:30 · draft 10.1 m · Bao Nice (CSTL 25K) follows at CJ-15', 'Programme 13.12 sails her at 17:30 on 13 Dec — about 31 hours at the berth for 26,000 MT. Her made-fast hour is not on a paper yet (the revised list of 12 Dec still says "B\'TODAY").')
a = B.s.index("const LIQ={prog:'"); e = B.s.index("',src:'", a)
B.s = B.s[:a] + "const LIQ={prog:'" + q("PROGRAMME 13.12: OJ-2 Mulan OUT 12 Dec 20:00 → MARINA ARUNG (night) · OJ-7 Winner OUT 12 Dec 23:54 → STOLT ENDURANCE (night) · OJ-3 (as printed) Sun Kronos OUT 13 Dec 03:15 → WINTER 79 (night) · OJ-1 LPG/C Waasmunster OUT 13 Dec 11:00 → BOCHEM SHANGHAI · OJ-5 TG Taurus OUT 13 Dec 13:00 → CARA (ETA 12 Dec 15:00) · OJ-6 Wyralon OUT 13 Dec 15:00, nobody named — berth blocks below are as of list 12.12 / DPR 12.12") + B.s[e:]
B.rep("const NOW=h('12-12 11:24');", "const NOW=h('12-12 13:38');")
B.rep("const PROG_END=h('12-12 18:00'); // programme 12.12 (meeting of 11 Dec)", "const PROG_END=h('12-13 18:00'); // programme 13.12 (meeting of 12 Dec)")
B.rep('<i>List</i><b>12.12</b>', '<i>List</i><b>12.12 (revised)</b>'); B.rep('<i>Programme</i><b>12.12</b>', '<i>Programme</i><b>13.12</b>')
B.rep("berthing list 12.12 (no list came for 22.11, 24.11 or 06.12) · programme 12.12 ·", "berthing list 12.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 13.12 ·")
B.rep("const BOARD_SRC='list 12.12 (0700) · ", "const BOARD_SRC='programme 13.12 (meeting of 12 Dec) · list 12.12 as revised after the meeting · list 12.12 (0700) · ")
B.rep("const UPDATED='12 Dec 2026 · 11:29 IST';", "const UPDATED='12 Dec 2026 · 13:39 IST';")
B.save(); print('saved 121')
