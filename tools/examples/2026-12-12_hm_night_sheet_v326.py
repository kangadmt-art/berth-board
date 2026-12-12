#!/usr/bin/env python3
# apply122 — v326 (Mihir 12 Dec 21:59, no text): HM signal sheet 12 Dec (disp 16:00, amended 16:35 / 19:20). The programme 13.12 and list 12.12 files sent with it are re-saves of the afternoon ones (same contents). On the untrimmed v325.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
S = 'HM SIGNAL 12 Dec night sheet (disp 16:00, amended 16:35 and 19:20)'
def vrow(prefix, nth, subs, note):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1): idx = B.s.index(k, idx + 1)
    a = idx + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vrow("{b:'3',n:'Royal O',", 0, [("p:[15.5,22.5]", "p:[14.5,21.5]")], S + ": WARP 22:00 on 12 Dec · Capt Goel · 15½–22½ → 14½–21½ (one panel north; the vacant run at CJ-2 is now 7½–14½).")
vrow("{b:'4',n:'Lady Naeima',", 0, [("p:[23.5,29.5]", "p:[22.5,28.5]")], S + ": WARP 23:00 on 12 Dec · Capt Goel · 23½–29½ → 22½–28½.")
vrow("{b:'5',n:'African Pheasant',", 0, [("p:[30.5,39.25]", "p:[29.5,38.25]")], S + ": WARP 01:30 on 13 Dec · Capt Sud · 30½–39¼ → 29½–38¼ (room for Star Unity to come down to 40¼).")
vrow("{b:'6',n:'Star Unity',", 0, [("f:'12-12 11:00',t:'12-19 15:04',est:1,", "f:'12-13 02:15',t:'12-19 15:04',")], S + ": SHIFT 02:15 on 13 Dec · Capt Verma · 41¼–49½ → 40¼–48½ — the 11:00 warp of the morning signal was not done.")
vrow("{b:'6',n:'Star Unity',", 1, [("t:'12-12 11:00',", "t:'12-13 02:15',")], S + ": stays at 41¼–49½ until 02:15 on 13 Dec.")
vrow("{b:'7',n:'Arcadia',", 0, [("t:'12-13 07:00',lt:'12-12 14:15',", "t:'12-13 02:30',lt:'12-12 14:15',")], S + ": OUT 02:30 on 13 Dec · Capt Sud · 50½–57 → OTB (the programme printed 07:00) → ULSAN IN on completion.")
vrow("{b:'7',n:'Ulsan',", 0, [("f:'12-13 08:30',t:'12-16 20:30',est:1,", "f:'12-13 04:00',t:'12-16 16:00',est:1,")], S + ": IN on completion · Capt Sud · on the flood · OTB → 49¾–57, behind Arcadia (OUT 02:30) → alongside about 04:00 on 13 Dec, est.")
MVN = [S + ' — moves of the night of 12–13 Dec', [
 ['22:00', 'WARP', 'Royal O', 'CJ-3 · 15½–22½ → 14½–21½', 'Goel', '12-12 22:00', ''],
 ['23:00', 'WARP', 'Lady Naeima', 'CJ-4 · 23½–29½ → 22½–28½', 'Goel', '12-12 23:00', ''],
 ['01:30', 'WARP', 'African Pheasant', 'CJ-5 · 30½–39¼ → 29½–38¼', 'Sud', '12-13 01:30', ''],
 ['02:15', 'SHIFT', 'Star Unity', 'CJ-6 · 41¼–49½ → 40¼–48½', 'Verma', '12-13 02:15', 'was "warp 02:00"'],
 ['02:30', 'OUT', 'Arcadia', 'CJ-7 · 50½–57 → OTB', 'Sud', '12-13 02:30', 'coal'],
 ['o/c', 'IN', 'Ulsan', 'OTB → CJ-7 · 49¾–57', 'Sud', '12-13 04:00', 'NPK · Govt · flood — est'],
 ['19:00', 'OUT', 'Mulan', 'OJ-2 → OTB', 'Goel', '12-12 19:00', 'RT · advanced from 20:00'],
 ['o/c', 'IN', 'Marina Arung', 'OTB → OJ-2', 'Goel', '12-12 20:30', 'est'],
 ['03:15', 'OUT', 'Sun Kronos', 'OJ-4 → OTB', 'Verma', '12-13 03:15', ''],
 ['o/c', 'IN', 'Winter 79', 'OTB → OJ-4', 'Verma', '12-13 04:45', 'est'],
 ['23:54', 'OUT', 'Winner', 'OJ-7 → OTB — CANCELLED', 'Goel', None, 'cancelled due to delay in cargo operation'],
 ['23:30', 'IN', 'Stolt Endurance', 'OTB → OJ-7 — CANCELLED', 'Sud', None, 'cancelled, berth not vacant']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
B.rep("['11:00','WARP','Star Unity','CJ-6 · 41¼–49½ → 40¼–48¼','Sandeep','12-12 11:00','']", "['11:00','WARP','Star Unity','CJ-6 · 41¼–49½ → 40¼–48¼ — NOT DONE','Sandeep',null,'re-ordered as a shift at 02:15 on 13 Dec']")
a = B.s.index("const LIQ={prog:'"); e = B.s.index("',src:'", a)
B.s = B.s[:e] + q(" · HM sheet 12 Dec (disp 1600): Mulan out 19:00, Marina Arung in · Sun Kronos out 03:15 from OJ-4, Winter 79 in at OJ-4 · WINNER's sailing CANCELLED (cargo delay) and STOLT ENDURANCE's berthing at OJ-7 CANCELLED (berth not vacant)") + B.s[e:]
B.rep("const NOW=h('12-12 13:38');", "const NOW=h('12-12 21:59');")
B.rep('<i>Signals to</i><b>12 Dec morning signal (disp 2200 on 11 Dec)</b>', '<i>Signals to</i><b>12 Dec night sheet (disp 1600, amended 1920)</b>')
B.rep("const BOARD_SRC='programme 13.12 (meeting of 12 Dec) · ", "const BOARD_SRC='HM signal 12 Dec night sheet (disp 1600, amended 1920) · programme 13.12 (meeting of 12 Dec) · ")
B.rep("const UPDATED='12 Dec 2026 · 13:39 IST';", "const UPDATED='12 Dec 2026 · 21:59 IST';")
B.save(); print('saved 122')
