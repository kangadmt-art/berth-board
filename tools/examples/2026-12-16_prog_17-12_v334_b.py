#!/usr/bin/env python3
# apply130b — v334 (Mihir 16 Dec 23:34, no text, AFTER the meeting of 16 Dec): PROGRAMME 17.12 (TF/SH/2102 dt 16 Dec) + LIST 16.12 revised (saved 13:56 on 16 Dec).
# The call of 16 Dec (Team Bravo CJ-16, Topaz Tobol CJ-15A) scored. On the untrimmed v333 after apply130a (list).
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 17.12'); q = B.q
P = 'PROGRAMME 17.12'; L = 'LIST 16.12 (revised)'
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def line(prefix, nth):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1): idx = B.s.index(k, idx + 1)
    a = idx + 1; return a, B.s.index("\n", a)
def vrow(prefix, nth, subs, note):
    a, b = line(prefix, nth); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

vrow("{b:'8',n:'Yasa Uranus',", 0, [("t:'12-17 20:30',lt:'12-18 08:32',est:1,", "t:'12-17 17:30',lt:'12-18 08:32',")],
     P + ": OUT 17 DEC 17:30 · draft 13.55 m → YANGTZE IMPRESSION \"HP (25K)\". Her agent declared her done 15 hours inside the list ETC (18 Dec 08:32); the board's DPR-rate estimate was 20:30.")
vrow("{b:'15A',n:'Tug Chandra Neptune + barge Alaacrity 99',", 0, [("t:'12-17 09:28',", "t:'12-17 12:00',lt:'12-17 09:28',")], P + ": OUT 17 DEC 12:00 · draft 4.0 m → SN OPAL \"24H\".")
vrow("{b:'16',n:'Paiwan Wisdom',", 0, [("t:'12-17 10:30',est:1,", "t:'12-17 06:00',")], P + ": OUT 17 DEC 06:00 · draft 6.5 m → TEAM BRAVO \"SGR\". Declared two days inside the list ETC (18 Dec 21:56); the board's DPR-rate estimate was done 08:25, out 10:30.")
NEWV = [
 V('8', 'Yangtze Impression', (59.25, 68), 'Petcoke', 60018, 'MT', 'HP', '12-17 19:30', '12-20 05:00', P + ": IN at CJ-8 · 59¼–68 · \"HP (25K)\" · behind Yasa Uranus (OUT 17 Dec 17:30 · draft 13.55 m) → alongside about 19:30 on 17 Dec, est. " + L + ": (ETA sheet) HP Y · ETA and readiness 16 Dec 12:00 · petcoke 60,018 MT IMP · 199.9 m · draught 13.23 m · \"30K/25K/8K, SR NO 7. CJ-6 TO 9\" · agent Ambica. 60,018 MT at 25,000 a day → about 20 Dec 05:00, est.", nm=25000, via='Higher productivity on the 25K quote (HP Y on the list)'),
 V('15A', 'SN Opal', (161.75, 171.75), 'Salt', 21000, 'MT', '24H', '12-17 14:00', '12-18 14:00', P + ": IN at CJ-15A · 161¾–171¾ · \"24H\" · behind Tug Chandra Neptune + barge (OUT 17 Dec 12:00) → alongside about 14:00 on 17 Dec, est. " + L + ": 24H 1 · reported 16 Dec 03:24 · readiness 16 Dec 11:00 (N/A on the morning list) · SALT 21,000 MT EXP · 171.59 m · \"CJ 13-16 SR NO 7\" · agent BS Shg. A 24-hours place: out about 14:00 on 18 Dec, est.", via='24H 1 — made ready on the meeting morning'),
 V('16', 'Team Bravo', (175, 188), 'Pine logs', 20722, 'CBM', 'SAAGAR', '12-17 08:00', '12-21 00:30', P + ": IN at CJ-16 · 175–188 · \"SGR\" · behind Paiwan Wisdom (OUT 17 Dec 06:00) → alongside about 08:00 on 17 Dec, est. " + L + ": SGR 1 · 8K 1 · GEN 4 · pine logs 20,722 CBM · 179.99 m · draught 9.84 m · agent Synergy. At Paiwan Wisdom's rate at this berth (some 5,750 CBM a day) done about 21 Dec 00:30, est. CALLED by the board on 16 Dec.", nm=4000, via='SAAGAR 1'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'New Faith':170,", "Object.assign(LOA,{'Yangtze Impression':199.9,'SN Opal':171.59,'Team Bravo':179.99,'New Faith':170,")
B.rep("const PROG_SAIL=new Set(['Ulsan',", "const PROG_SAIL=new Set(['Yasa Uranus','Paiwan Wisdom','Tug Chandra Neptune + barge Alaacrity 99','Ulsan',")

# ---------------- meeting log: the call of 16 Dec scored ----------------
k = "\n {d:'12-16',at:'12-16 11:14',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("prog:'',", "prog:'17.12',"), ("got:[],", "got:[['Yangtze Impression','8'],['SN Opal','15A'],['Team Bravo','16']],"),
             ("note:'CALL SENT 10:01 on 16 Dec:", "note:'" + q("SCORED AGAINST PROGRAMME 17.12 — 1 OF 2 WITH THE BERTH. Team Bravo CJ-16 — right (\"SGR\", 175–188, behind Paiwan Wisdom OUT 17 Dec 06:00). Topaz Tobol — NOT called; SN Opal's panels (161¾–171¾) now leave only 6¼ panels beside Elim Inspire. MISSED: Yangtze Impression CJ-8 \"HP (25K)\" behind Yasa Uranus (declared OUT 17 Dec 17:30, 15 hours inside her list ETC) and SN Opal CJ-15A \"24H\" behind the pipe barge (OUT 17 Dec 12:00) — both had been told to Mihir as possibles, with exactly these conditions, and left out of the call; the one name ADDED at 11:14 was the wrong one. Completions: Paiwan Wisdom and the barge right; Yasa Uranus was declared and the board had not called her. ") + "CALL SENT 10:01 on 16 Dec:")]:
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
tl('Paiwan Wisdom', [], P + ": OUT 17 DEC 06:00 → Team Bravo")
tl('Team Bravo', [("etb:'12-16',", "etb:'12-17',")], P + ": IN at CJ-16 · 175–188 · \"SGR\" · behind Paiwan Wisdom (OUT 17 Dec 06:00) — about 08:00 on 17 Dec, est")
tl('Singan', [("eta:'12-16 12:00',", "eta:'12-16 19:00',")], L + ": (expected sheet) ETA and readiness now 16 Dec 19:00 · SGR Y")
tl('Zhe Hai 1', [("eta:'12-17',", "eta:'12-17 15:00',")], L + ": (expected sheet) ETA now 17 Dec 15:00")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 16.12, list 16.12 (revised) and programme 17.12',", ln); assert 'programme 17.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-16 11:09');", "const NOW=h('12-16 23:34');")
B.rep("const PROG_END=h('12-16 18:00'); // programme 16.12 (meeting of 15 Dec)", "const PROG_END=h('12-17 18:00'); // programme 17.12 (meeting of 16 Dec)")
B.rep("const HZ=h('12-19 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-27 10:00');", "const HZ=h('12-20 12:00'); let HZRUN=HZ; const OPT_HZ=h('12-27 23:00');")
B.rep('<i>List</i><b>16.12</b>', '<i>List</i><b>16.12 (revised)</b>')
B.rep('<i>Programme</i><b>16.12</b>', '<i>Programme</i><b>17.12</b>')
B.rep("berthing list 16.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 16.12 ·", "berthing list 16.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 17.12 ·")
B.rep("const BOARD_SRC='berthing list 16.12 (as at 0700)", "const BOARD_SRC='programme 17.12 (meeting of 16 Dec) · berthing list 16.12, revised after the meeting · berthing list 16.12 (as at 0700)")
B.save(); print('saved 130b')
