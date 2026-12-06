#!/usr/bin/env python3
# apply111a — v315 (Mihir 6 Dec 16:25: "mere hisab se sab aa gaya, dekh ke batana kuch kaam hai kya"): PROGRAMME 07.12 (meeting of 6 Dec) + DPR 06.12 + HM signal 6 Dec evening sheet (disp 14:25). Applied on the UNTRIMMED v314.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 07.12'); q = B.q
BASE = DT.datetime(2026, 12, 6, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, 'Nov' if t.month == 11 else 'Dec', t.hour, t.minute)
D = 'DPR 06.12'; P = 'PROGRAMME 07.12'; S = 'HM SIGNAL 6 Dec evening sheet (disp 14:25)'; L = 'LIST 05.12 (revised)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'1',n:'Manta Sena',p:[0,7.5]", [("t:'12-06 11:05',est:1,", "t:'12-06 11:05',")], D + ": MADE FAST 11:05, commenced 11:30 on 5 Dec — as the board reckoned · 6,044 MT in 19 hours on 13 hooks; 325 MT left at 07:00 on 6 Dec.")
vedit("{b:'1',n:'Fortunelit',", [], D + ": \"BERTHING TODAY FROM OTB\" — rice 2,650 MT left to load.")
vedit("{b:'3',n:'JSW Manikgad',", [("t:'12-05 08:45'", "t:'12-05 10:10',lt:'12-05 08:45'")], D + ": COMPLETED 08:10, LEFT THE BERTH 10:10 on 5 Dec — 7,800 MT.")
vedit("{b:'3',n:'Horizon Chaser',p:[17.75,22]", [("f:'12-05 10:00',t:'12-06 14:00',est:1,", "f:'12-05 13:00',t:'12-06 14:00',")], D + ": MADE FAST 13:00, commenced 15:54 on 5 Dec, COMPLETED 07:00 on 6 Dec — 3,850 MT; let-go hour blank (programme: 14:00).")
vedit("{b:'4',n:'Tomkar',", [("t:'12-05 09:00',lt:'12-04 19:18',est:1,", "t:'12-05 10:20',lt:'12-04 19:18',")], D + " (sailing table): LEFT CJ-4 10:20 on 5 Dec.")
vedit("{b:'14',n:'Glimlit',", [("t:'12-05 13:00',est:1,", "t:'12-05 11:15',")], D + ": WORK STOPPED 07:00, LEFT CJ-14 11:15 on 5 Dec — shifted to CJ-4.")
vedit("{b:'4',n:'Glimlit',", [("f:'12-05 14:00',t:'12-08 04:09',lt:'12-08 04:09',est:1,", "f:'12-05 12:30',t:'12-08 04:09',lt:'12-08 04:09',")], D + ": MADE FAST AT CJ-4 12:30, work resumed 13:20 on 5 Dec · 3,754 MT in the day (shift day) on 11 hooks — 10,429 loaded, 17,131 left (rice 14,685 + lentils 2,446) → about " + eta(17131, 5100) + " at 5,100 a day; list ETC 8 Dec 04:09.")
vedit("{b:'5',n:'Deniz ID',", [], D + ": 3,575 MT in 24 h on 12 hooks — 5,587 loaded, 19,913 left → about " + eta(19913, 3575) + " at this rate; list ETC 12 Dec 00:58.")
vedit("{b:'6',n:'Katerina K',", [("t:'12-05 16:00',est:1,", "t:'12-05 13:00',")], D + ": WORK STOPPED 12:20, LEFT CJ-6 13:00 on 5 Dec — shifted to CJ-15A.")
vedit("{b:'15A',n:'Katerina K',", [("f:'12-05 17:00',t:'12-10 06:00',est:1,", "f:'12-05 14:20',t:'12-09 00:50',est:1,")], D + ": MADE FAST AT CJ-15A 14:20, work resumed 18:00 on 5 Dec · SOYA BEAN MEAL 3,600 MT in the first 13 hours on 8 hooks (about 6,600 a day); 17,000 SBM + 1,083 J-bags left → about " + eta(18083, 6600) + " at that pace.")
vedit("{b:'7',n:'Dariya Priya',", [("t:'12-07 00:30',est:1,", "t:'12-05 23:40',")], D + ": WORK STOPPED 22:00, LEFT CJ-7 23:40 ON 5 DEC — the shift to CJ-16 was on the night of 5 Dec, a day before the hour the board had taken from programme 06.12.")
vedit("{b:'16',n:'Dariya Priya',", [("f:'12-07 01:30',t:'12-10 13:50',lt:'12-10 13:50',est:1,", "f:'12-06 00:48',t:'12-10 13:50',lt:'12-10 13:50',")], D + ": MADE FAST AT CJ-16 00:48, work resumed 01:50 on 6 Dec · 21,891 pcs / 6,120 CBM in the day on 12 hooks — 30,734 CBM off, 14,234 left → about " + eta(14234, 6120) + " at this rate, two days inside her list ETC (10 Dec 13:50).")
vedit("{b:'16',n:'Gutian Trust',", [("t:'12-06 23:13',lt:'12-05 23:13',", "t:'12-05 23:30',lt:'12-05 23:13',")], D + ": 24,447 MT in her last day — COMPLETED 21:30, LEFT THE BERTH 23:30 ON 5 DEC · 53,530 MT. The list ETC (5 Dec 23:13) was right; \"6 Dec 23:13\" on programme 06.12 was a slip.")
vedit("{b:'7',n:'Magda P',", [("f:'12-07 02:00',t:'12-09 20:40',est:1,", "f:'12-06 00:35',t:'12-08 20:00',est:1,")], D + ": MADE FAST 00:35, commenced 02:45 on 6 Dec · 2,348 MT in her first 4 hours on 3 hooks; 25,408 left → about 8 Dec 20:00 at 10,000 a day, est.")
vedit("{b:'8',n:'Zheng Hui (pellets, next call)',", [("t:'12-06 17:45',lt:'12-06 19:45',", "t:'12-06 23:15',lt:'12-06 19:45',")], S + ": RT SHIFT 23:15 on 6 Dec · Capt Mittal · 58–67¾ → OTB · \"AGENT A/C\" → ETERNAL STARS IN on completion. " + P + ": \"NIGHT SHIFTING FROM CJ-08 TO OTB. AGENT'S REQ.\" 6 Dec 20:00 → ETERNAL STARS, HP(50K) — NOT LEM GLADIOLUS, whom programme 06.12 had here. " + D + ": 34,022 MT in 24 h on 9 hooks — 46,820 loaded, 18,880 left at 07:00 on 6 Dec → about " + eta(18880, 34022) + " at this rate.")
vedit("{b:'9',n:'Blue Cecil',", [("t:'12-10 06:00',est:1,", "t:'12-07 16:00',est:1,")], D + ": 4,580 pcs / 11,356 CBM in 24 h on 12 hooks — 14,356 off, 15,916 left → about " + eta(15916, 11356) + " at this rate. Not on programme 07.12 (the GFPL berth is not programmed with the DPA berths).")
vedit("{b:'13',n:'CD Glory',", [("t:'12-09 21:44',", "t:'12-07 17:45',lt:'12-09 21:44',")], P + ": OUT 7 DEC 17:45 · draft 6.0 m → HTK FORTUNE, SGR — DECLARED TWO DAYS AHEAD OF HER LIST ETC (9 Dec 21:44). " + D + ": 4,593 pcs / 11,884 CBM IN 24 H on 12 hooks (stevedore Mihir) — her best day, more than twice the norm of 5,500 · 15,829 CBM off, 13,329 left at 07:00 on 6 Dec → about " + eta(13329, 11884) + " at this rate.")
vedit("{b:'14',n:'Patmos John',", [("f:'12-05 15:00',t:'12-07 15:00',est:1,", "f:'12-05 12:00',t:'12-07 09:52',")], P + ": OUT 7 DEC 09:52 · draft 12.85 m → YANGTZE ALPHA, HP(40K). " + D + ": MADE FAST 12:00, commenced 14:40 on 5 Dec · 18,285 MT in 16 hours on 14 hooks (about 27,000 a day); 36,565 left → about " + eta(36565, 26900) + " at that pace — the programme has her out six hours earlier.")
vedit("{b:'15',n:'Josco Taicang',", [("t:'12-06 04:00',", "t:'12-05 22:15',")], D + ": COMPLETED 20:00, LEFT THE BERTH 22:15 on 5 Dec — 1,450 packages / 15,424 MT.")
vedit("{b:'15',n:'Boa',", [("f:'12-06 05:30',t:'12-08 03:10',est:1,", "f:'12-06 02:30',t:'12-08 02:40',est:1,")], D + ": MADE FAST 02:30, commenced 04:15 on 6 Dec · 2,550 MT by 07:00; 54,550 left → about 8 Dec 02:40 at 30,000 a day, est.")
vedit("{b:'15A',n:'Star New London',", [("t:'12-05 14:05',", "t:'12-05 11:15',lt:'12-05 14:05',")], D + ": COMPLETED 09:45, LEFT THE BERTH 11:15 on 5 Dec — 61,150 MT.")
vedit("{b:'2',n:'Crystal Land',", [], D + ": 4,446 MT in 24 h on 13 hooks — 31,304 loaded, 396 left at 07:00 on 6 Dec.")
# Lem Gladiolus did not berth: her row goes back to the waiting rows
a, b = B.line_of(" {b:'8',n:'Lem Gladiolus',"); B.s = B.s[:a] + B.s[b + 1:]
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
NW = " ['Lem Gladiolus','Ball clay',50000,'MT',199.9,7.2,'12-04 20:24',{HP:5,'24H':1,GEN:29},'" + q(P + ": SHE DID NOT GET CJ-8 — programme 06.12 gave her HP(50K) behind Zheng Hui; programme 07.12 gives that berth to ETERNAL STARS (HP 3) at HP(50K), and the 6 Dec evening signal brings Eternal Stars in. Lem Gladiolus is on neither paper: back on the waiting rows with her numbers of list 05.12 (HP 5 · 24H 1 · GEN 29 · ready 4 Dec 20:24) — why she lost the berth is not on any paper the board has. · LIST 05.12 (revised): ball clay 50,000 MT EXP · \"30K/25K/10K SR.NO 07 DD-11.48\" · agent ACT Infraport") + "'],"
B.s = B.s[:e] + (',' if B.s[e - 1] == ']' else '') + "\n" + NW + B.s[e:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True):
    return "{b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, 'est:1,' if est else '', q(note))
NEWV = [
 V('8', 'Eternal Stars', (58, 67.75), 'Oxide pellets', 73000, 'MT', 'HP', '12-07 00:45', '12-08 12:00', P + ": IN at CJ-8 · 58–67¾ · HP(50K) · night berthing, behind Zheng Hui (shifting to OTB at the agent's request). " + S + ": IN on completion · Capt Mittal, after Zheng Hui (RT SHIFT 23:15) → alongside about 00:45 on 7 Dec, est. " + L + ": HP 3 · GEN 27 · oxide pellets 73,000 MT EXP · 229 m · ready 4 Dec 16:24 · \"DD-12.59\" · agent Genesis — the same shipper's berth as Zheng Hui (Genesis, pellets). 73,000 MT at 50,000 a day → about 8 Dec 12:00, est.", nm=50000),
 V('13', 'HTK Fortune', (112.5, 124.25), 'Cargo not known — she is on no list the board has', 0, 'MT', 'SAAGAR', '12-07 19:15', '12-10 19:00', P + ": IN at CJ-13 · 112½–124¼ · SGR · behind CD Glory (OUT 7 Dec 17:45). SHE IS NOT ON LIST 05.12 — the board has not received list 06.12, so her cargo, quantity and SAAGAR number are not known; she was given the SAAGAR place ahead of African Tiger (SGR 1) and Paiwan Ace (SGR 2), which by the team's rule means a SAAGAR BULK vessel. Alongside about 19:15 on 7 Dec, est; her stay is a guess (three days).", via='SAAGAR — behind CD Glory'),
 V('14', 'Yangtze Alpha', (125.5, 139.75), 'Salt + stone chips', 55196, 'MT', 'HP', '12-07 11:20', '12-08 20:30', P + ": IN at CJ-14 · 125½–139¾ · HP(40K) · behind Patmos John (OUT 7 Dec 09:52) · sailing draft 13.05 m. " + L + " (ETA sheet): HP Y · salt 37,196 + stone chips 18,000 MT EXP · ETA / readiness 5 Dec 23:30 · 189.99 m · agent Mystic — SHE ARRIVED ON 5 DEC AND HAS AN HP BERTH ON 7 DEC, ahead of Century Zhengzhou (HP 2, waiting since 1 Dec). Alongside about 11:20 on 7 Dec, est; at 40,000 a day → about 8 Dec 20:30, est.", nm=40000),
 V('6', 'Sohar', (41.5, 49.75), 'Urea', 53200, 'MT', 'GOV', '12-06 23:30', '12-12 07:00', P + ": IN · 41½–49¾ · GOVT · ETA 6 Dec 21:30 · arrival draft 12.00 m · night, starboard — the programme prints \"CJ-07\", but these are the panels Katerina K left (CJ-6); Magda P is on 50–57. " + S + ": IN 22:00 on 6 Dec · Capt Goel · OTB → 41½–49¾ → alongside about 23:30, est. " + L + " (ETA sheet): GP Y · urea 53,200 MT IMP · 199.9 m · \"10K\" · agent Cross Trade. At 10,000 a day → about 12 Dec 07:00, est.", nm=10000),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(" " + x for x in NEWV) + "\n" + B.s[b + 1:]
for n in ['Eternal Stars', 'Yangtze Alpha', 'Sohar']: B.wdel(n)
a = B.s.index("Object.assign(LOA,{'Deniz ID':167,"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'Eternal Stars':229,'Yangtze Alpha':189.99,'Sohar':199.9,'HTK Fortune':180}); // programme 07.12 (AG for HTK Fortune is added on the AG line of list 05.12) — HTK Fortune's length is a guess" + B.s[b:]
B.rep("const PROG_SAIL=new Set(['Star Unity',", "const PROG_SAIL=new Set(['CD Glory','Patmos John','Manta Sena','Star Unity',")
# ---- declaration rule: declared when the DPR pace finishes her inside the window (CD Glory, Patmos John — programme 07.12)
B.rep("else if(e<=S(k)+12)d={T:Math.max(S(k),e+2),k,why:'done'};/* 3 Dec:", "else if(e<=S(k)+22)d={T:Math.max(S(k),e+2),k,why:'done'};/* 6 Dec: +12 widened to +22 — programme 07.12 declared CD Glory (pace end 16 h into the window, list ETC two days later) and Patmos John (about 21 h into it): the agent declares when the DPR pace finishes her INSIDE the window. 3 Dec:")
ML = {'d': '12-06', 'at': '12-06 16:20', 'basis': 'NO CALL — the papers of 3 to 5 Dec reached the board at 16:02 on 6 Dec, after this meeting. The board\'s standing reading of 16:20 (v314) is shown for the record only', 'prog': '07.12', 'call': None,
      'got': [['Sohar', '7'], ['Eternal Stars', '8'], ['HTK Fortune', '13'], ['Yangtze Alpha', '14']],
      'note': "Not scored. Programme 07.12: Eternal Stars CJ-8 HP(50K) — in place of Lem Gladiolus, whom programme 06.12 had there · HTK Fortune CJ-13 SGR behind CD GLORY (declared out 7 Dec 17:45, two days ahead of her list ETC) · Yangtze Alpha CJ-14 HP(40K) behind Patmos John (out 7 Dec 09:52) · Sohar GOVT on 41½–49¾ (printed CJ-07; the panels are CJ-6). "
              "The board's reading made after the meeting would have scored NOTHING: it had Kerem at CJ-6 (24 hrs), and it did not expect CD Glory or Patmos John to be declared — it had CD Glory shifted to CJ-8 for an HP vessel instead. The declaration rule is widened (pace finishing inside the window)."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
MVN = [S + ' — cargo berths', [
 ['22:00', 'IN', 'Sohar', 'OTB → 41½–49¾ (CJ-6 panels)', 'Goel', '12-06 22:00', 'Govt · urea'],
 ['23:15', 'SHIFT', 'Zheng Hui', 'CJ-8 · 58–67¾ → OTB', 'Mittal', '12-06 23:15', 'RT · agent a/c'],
 ['o/c', 'IN', 'Eternal Stars', 'OTB → CJ-8 · 58–67¾', 'Goel', '12-07 00:45', 'HP(50K) — est'],
 ['o/c', 'IN', 'Nixin 86', 'OTB → CJ-11 · 88–94¼', 'Mittal', '12-07 01:30', 'container · on the flood — est'],
 ['00:30', 'OUT', 'TCI Express', 'CJ-12 · 101–109 → OTB', 'Pankaj', '12-07 00:30', 'container'],
 ['00:35', 'OUT', 'Pacific Harmony', 'CJ-11 · 88–95½ → OTB', 'Goel', '12-07 00:35', 'container'],
 ['o/c', 'IN', 'Nara', 'OTB → CJ-12 · 101–109', 'Sandeep', '12-07 01:30', 'container · on the flood — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
exec(open('/home/claude/work/seg111_dpr.py').read())
# ---- timber
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('CD Glory', [], P + ": OUT 7 DEC 17:45 → HTK Fortune (SGR) — two days ahead of her list ETC · " + D + ": 4,593 pcs / 11,884 CBM in 24 h on 12 hooks — her best day; 15,829 CBM off, 13,329 left → about " + eta(13329, 11884) + " at this rate")
tl('Dariya Priya', [], D + ": shifted CJ-7 → CJ-16 on the night of 5 Dec (left 23:40, made fast 00:48) · 6,120 CBM in the day; 14,234 left → about " + eta(14234, 6120))
tl('Blue Cecil', [], D + ": 4,580 pcs / 11,356 CBM in 24 h on 12 hooks; 15,916 left → about " + eta(15916, 11356))
tl('Spica Eternity', [], D + ": 519 CBM at midstream in 24 h; 34,453 left")
B.rep("upto:'6 Dec 1800 — programme 06.12; berth facts from list 05.12 (revised) and DPR 05.12',", "upto:'7 Dec 1800 — programme 07.12; berth facts from list 05.12 (revised) and DPR 06.12',")
# ---- header
B.rep("const NOW=h('12-06 16:00');", "const NOW=h('12-06 16:25');")
B.rep("const PROG_END=h('12-06 18:00'); // programme 06.12 (meeting of 5 Dec)", "const PROG_END=h('12-07 18:00'); // programme 07.12 (meeting of 6 Dec)")
B.rep("const HZ=h('12-10 04:00'); let HZRUN=HZ; const OPT_HZ=h('12-17 16:00');", "const HZ=h('12-10 06:00'); let HZRUN=HZ; const OPT_HZ=h('12-17 18:00');")
B.rep('<i>Programme</i><b>06.12</b>', '<i>Programme</i><b>07.12</b>'); B.rep("<i>DPR</i><b>05.12</b>", "<i>DPR</i><b>06.12</b>")
B.rep('<i>Signals to</i><b>4 Dec day sheet (disp 0830)</b>', '<i>Signals to</i><b>6 Dec evening sheet (disp 1425)</b>')
B.rep("berthing list 05.12, revised (no list came for 22.11 or 24.11) · programme 06.12 ·", "berthing list 05.12, revised (no list came for 22.11 or 24.11) · programme 07.12 ·")
B.rep("const BOARD_SRC='programme 06.12 (meeting of 5 Dec) · list 05.12 as revised after the meeting · DPR 05.12 (0700) · HM signal 4 Dec (disp 0830) · lists 03.12, 04.12 · DPR 04.12 · programme 04.12 · NOT RECEIVED: programme 05.12, the papers of 6 Dec, any signal sheet after 4 Dec 08:30 — the moves of 5 and 6 Dec are from the list and the programme, not confirmed by a signal · ",
      "const BOARD_SRC='programme 07.12 (meeting of 6 Dec) · DPR 06.12 (0700) · HM signal 6 Dec evening sheet (disp 1425) · list 05.12 as revised after the meeting · programme 06.12 · NOT RECEIVED: LIST 06.12 (so HTK Fortune, on programme 07.12, is not known to the board), programme 05.12, the signal sheets of 4 Dec evening to 6 Dec morning · ")
B.rep("const UPDATED='6 Dec 2026 · 16:17 IST';", "const UPDATED='6 Dec 2026 · 16:31 IST';")
B.save(); print('saved 111a')
