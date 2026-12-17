#!/usr/bin/env python3
# apply133b — v337 part 2 (Mihir 17 Dec 14:25, no text, AFTER the meeting of 17 Dec): PROGRAMME 18.12 (TF/SH/2102 dt 17 Dec) + LIST 17.12 revised (saved 13:46 on 17 Dec).
# The call of 17 Dec (SN Opal CJ-15, Marina L CJ-2) scored. On the untrimmed v336 after apply133a (list).
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 18.12'); q = B.q
P = 'PROGRAMME 18.12'; L = 'LIST 17.12 (revised)'
def line(prefix, nth):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1): idx = B.s.index(k, idx + 1)
    a = idx + 1; return a, B.s.index("\n", a)
def vrow(prefix, nth, subs, note, must=None):
    a, b = line(prefix, nth); ln = B.s[a:b]
    if must and must not in ln: B.die('VROW %s[%d]: not the row expected (%s)' % (prefix, nth, must))
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

# v336 put the list-17.12 note of Horizon Chaser on her call of 24 Nov (first row of that name in the file) — taken off there, put on the call of 17 Dec
bad = q("LIST 17.12: printed under OTHERS at CJ-3 · 16½–20¾ · \"B'TODAY\" · reported and ready 16 Dec 20:20 — not under BITUMEN, where New Faith is still printed \"BIT (6.5K)\". ")
a, b = line("{b:'3',n:'Horizon Chaser',", 0); ln = B.s[a:b]
if ln.count(bad) != 1 or "f:'11-24 04:00'" not in ln: B.die('Horizon Chaser 24 Nov row: note not found')
B.s = B.s[:a] + ln.replace(bad, '') + B.s[b:]

vrow("{b:'8',n:'Yasa Uranus',", 0, [("t:'12-17 17:30',lt:'12-18 08:32',", "t:'12-18 03:00',lt:'12-18 08:32',")],
     P + ": OUT 18 DEC 03:00 · draft 13.55 m · night sailing → EL MATADOR \"GEN\". Programme 17.12 had her out at 17:30 on 17 Dec — put back 9½ hours.", must="f:'12-15 21:54'")
vrow("{b:'9',n:'TB Pisces',", 0, [("t:'12-18 12:30',est:1,", "t:'12-18 17:45',lt:'12-19 04:01',")],
     P + ": OUT 18 DEC 17:45 · draft 6.8 m → PREDATOR \"GFPL\". " + L + ": tide B. The board's DPR-rate estimate was 12:30 on 18 Dec.")
vrow("{b:'15',n:'Elim Inspire',", 0, [("t:'12-18 09:44',", "t:'12-17 23:30',lt:'12-18 09:44',")],
     P + ": OUT 17 DEC 23:30 · draft 12.6 m · night sailing → SN OPAL \"24H\". " + L + ": printed in brackets (outgoing). Declared 10 hours inside her list ETC (18 Dec 09:44); at the rate of DPR 17.12 (24,850 a day, 26,450 MT left at 07:00) she would have been done about 08:30 on 18 Dec.")
vrow("{b:'3',n:'Horizon Chaser',", 1, [("cat:'BIT',via:", "cat:'BIT',slot:'SPACE',via:"), ("t:'12-18 12:00',est:1,", "t:'12-18 10:00',")],
     P + ": OUT 18 DEC 10:00 · draft 4.5 m — nobody printed behind her. LIST 17.12: printed under OTHERS at CJ-3 · 16½–20¾ · \"B'TODAY\" · reported and ready 16 Dec 20:20 — not under BITUMEN, where New Faith is still printed \"BIT (6.5K)\".", must="f:'12-17 10:45'")
vrow("{b:'6',n:'Star Unity',", 0, [("cat:'GEN',via:", "cat:'GEN',slot:'SPACE',via:")],
     P + ": El Matador is programmed under \"GEN\" while Lanna Naree, Royal O and she are all alongside — so a vessel printed under OTHERS (\"SPACE\") does NOT hold one of the three General places. The board had counted her as the third; from v337 she is outside the count.", must="f:'12-13 02:15'")
vrow("{b:'2',n:'Royal O',", 0, [], P + ": NOT printed outward — not declared at the meeting of 17 Dec, so CJ-2 was not given. " + L + ": ETC still 18 Dec 00:45.")
NEWV = [
 V('8', 'El Matador', (59.25, 68), 'Rice in bags', 52000, 'MT', 'GEN', '12-18 05:00', '12-31 03:00', P + ": IN at CJ-8 · 59¼–68 · \"GEN\" · sailing draft 12.2 m · night berthing · behind Yasa Uranus (OUT 18 Dec 03:00) → alongside about 05:00 on 18 Dec, est. " + L + ": GEN 3 · rice in bags 52,000 MT EXP · 199.9 m · arrival draught 7.02 m · reported 28 Nov 17:00 · readiness 30 Nov 11:00 · \"1 to 5, SR NO.7\" · agent DBC. She asked for CJ-1 to 5 and is given CJ-8 — a bag vessel at CJ-8, outside the team's table (bags: CJ-1 to 5 and 13 to 16); Lanna Naree (rice) was given CJ-7 on programme 16.12. Marina L (GEN 1) and True Mariner (GEN 2), both loading at moorings, were passed. No norm printed yet: 52,000 MT at 4,025 a day (Lanna Naree's norm) → about 31 Dec, est.", via='General 3 — the third General place; CJ-8 had no taker from the priority lines'),
 V('9', 'Predator', (69, 76.5), 'Rice bags', 25221, 'MT', 'PPP', '12-18 19:45', '12-26 03:00', P + ": IN at CJ-9 · 69–76½ · \"GFPL\" · behind TB Pisces (OUT 18 Dec 17:45) → alongside about 19:45 on 18 Dec, est. " + L + ": GEN 9 · 8K 4 · rice bags 25,221 MT EXP · 169.37 m · \"SR NO 7\" · agent Arnav Shg. The GFPL berth is the operator's, outside the DPA lines. 25,221 MT at 3,450 a day → about 26 Dec, est.", via='GFPL berth — "GFPL" on the programme (GEN 9 · 8K 4 on the list)'),
 V('15', 'SN Opal', (143, 155), 'Salt', 21000, 'MT', '24H', '12-18 01:30', '12-19 01:30', P + ": IN at CJ-15 · 143–155 · \"24H\" · sailing draft 10.0 m · night berthing · behind Elim Inspire (OUT 17 Dec 23:30) → alongside about 01:30 on 18 Dec, est. " + L + ": 24H 1 · salt 21,000 MT EXP · 171.59 m · readiness 16 Dec 11:00 · \"CJ 13-16 SR NO 7\" · agent BS Shg. A 24-hours place: out about 01:30 on 19 Dec, est. CALLED by the board on 17 Dec (10:18).", via='24H 1'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Safi Alfa':189.99,", "Object.assign(LOA,{'El Matador':199.9,'Predator':169.37,'SN Opal':171.59,'Safi Alfa':189.99,")
B.rep("const PROG_SAIL=new Set(['Yasa Uranus',", "const PROG_SAIL=new Set(['Elim Inspire','TB Pisces','Horizon Chaser','Yasa Uranus',")
B.rep("const LIST_ASK={'Princess Manissa':['7','8'],", "const LIST_ASK={'True Mariner':['1','2','3','4','13','14','15','15A','16'],'Princess Manissa':['7','8'],")
B.rep("CL.SPACE='Space a/c (barge)';", "CL.SPACE='Space a/c · outside the lines';")

# ---------------- meeting log: the call of 17 Dec scored ----------------
k = "\n {d:'12-17',at:'12-17 10:18',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("prog:'',", "prog:'18.12',"), ("got:[],", "got:[['El Matador','8'],['Predator','9'],['SN Opal','15']],"),
             ("note:'FIRM CALL SENT 10:18 on 17 Dec:", "note:'" + q("SCORED AGAINST PROGRAMME 18.12 — 1 OF 2 WITH THE BERTH. SN Opal CJ-15 — right (\"24H\", 143–155, behind Elim Inspire OUT 17 Dec 23:30). Marina L CJ-2 — wrong: Royal O was not declared, CJ-2 was not given at all. MISSED: El Matador CJ-8 \"GEN\" (59¼–68, behind Yasa Uranus, now OUT 18 Dec 03:00) — the board had told Mihir CJ-8 could lie empty. Two reasons: (1) the board counted Star Unity, printed under OTHERS (\"SPACE\"), as holding the third General place — she does not; (2) the board keeps bag vessels off CJ-6 to 8 (team's table), and the port gave a 52,000 MT bag vessel CJ-8 (sailing draft 12.2 m), past GEN 1 and GEN 2, both loading at moorings. Predator CJ-9 is a GFPL berth — not called by the board. Completions: Elim Inspire, TB Pisces and Horizon Chaser declared as called; Royal O not declared (3 of 4). ") + "FIRM CALL SENT 10:18 on 17 Dec:")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Zhe Hai 1', [("eta:'12-17 15:00',", "eta:'12-17 10:00',")], L + ": (expected sheet) ETA now 17 Dec 10:00 · draught 10.76 m · N/A")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 17.12, the HM amendment sheet of 17 Dec, list 17.12 (revised) and programme 18.12',", ln); assert 'programme 18.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-17 10:33');", "const NOW=h('12-17 14:25');")
B.rep("const PROG_END=h('12-17 18:00'); // programme 17.12 (meeting of 16 Dec)", "const PROG_END=h('12-18 18:00'); // programme 18.12 (meeting of 17 Dec)")
B.rep("const HZ=h('12-20 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-28 10:00');", "const HZ=h('12-21 02:00'); let HZRUN=HZ; const OPT_HZ=h('12-28 14:00');")
B.rep('<i>List</i><b>17.12</b>', '<i>List</i><b>17.12 (revised)</b>')
B.rep('<i>Programme</i><b>17.12</b>', '<i>Programme</i><b>18.12</b>')
B.rep("berthing list 17.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 17.12 ·", "berthing list 17.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 18.12 ·")
B.rep("const BOARD_SRC='berthing list 17.12 (as at 0700)", "const BOARD_SRC='programme 18.12 (meeting of 17 Dec) · berthing list 17.12, revised after the meeting · berthing list 17.12 (as at 0700)")
B.save(); print('saved 133b')
