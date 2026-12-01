#!/usr/bin/env python3
# apply106a — v310 part 1 (Mihir 1 Dec 15:01, no text): PROGRAMME FOR 02.12.2026 (TF/SH/2102, 1 Dec) — the meeting of 1 Dec scored · HM signal 1 Dec as amended (rows 4–9) ·
# list 01.12 "_1" (sent as the revised list: every sheet identical to the morning list).
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 02.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 02.12'; S1 = 'HM SIGNAL 1 Dec as amended (disp 06:45, rows 4–9 added)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---- header / clock
B.rep("const NOW=h('12-01 09:54');", "const NOW=h('12-01 15:01');")
B.rep("const PROG_END=h('12-01 18:00'); // programme 01.12 (meeting of 30 Nov)", "const PROG_END=h('12-02 18:00'); // programme 02.12 (meeting of 1 Dec)")
B.rep('<i>Programme</i><b>01.12</b>', '<i>Programme</i><b>02.12</b>')
B.rep('<i>Signals to</i><b>1 Dec sheet (disp 0645)</b>', '<i>Signals to</i><b>1 Dec sheet as amended (to 17:45)</b>')
B.rep("berthing list 01.12 (no list came for 22.11 or 24.11) · programme 01.12 ·", "berthing list 01.12 (no list came for 22.11 or 24.11) · programme 02.12 ·")
B.rep("const BOARD_SRC='", "const BOARD_SRC='programme 02.12 (meeting of 1 Dec; TF/SH/2102) · HM signal 1 Dec as amended · ")
# ---- the meeting of 1 Dec, scored
ML = {'d': '12-01', 'at': '12-01 09:54', 'basis': 'board v309 — list 01.12 · DPR 01.12 · HM signal 1 Dec (disp 06:45) · sent to Mihir before the meeting', 'prog': '02.12',
      'call': [['Sea Postman', '15A'], ['Feng Shou Hai', '16'], ['Jiaxin', '15'], ['Tomkar', '13'], ['Glimlit', '14']],
      'got': [['Sea Postman', '4'], ['Feng Shou Hai', '15A'], ['Century Zhengzhou', '16'], ['Josco Taicang', '15'], ['Kurushima', '13']],
      'note': "FIVE BERTHS GIVEN. NO CALL WAS RIGHT WITH ITS BERTH. Two of the five vessels were right, each under the group the board named, but at another berth: SEA POSTMAN took the vacant Govt place on her 30K quote — at CJ-4 behind Safi Alfa, not CJ-15A; FENG SHOU HAI took HP — at CJ-15A, not CJ-16. "
              "Wrong: (1) the second HP place went to CENTURY ZHENGZHOU (CJ-16), the junior-most of the line, not to Jiaxin — both HP berths are printed \"HP(49K)\": the bid, not the list order, decided, and the board cannot see who bids what. "
              "(2) CJ-13 under 24 HRS went to KURUSHIMA, not Tomkar. Kurushima had CJ-4 on programme 01.12 but never berthed there: Safi Alfa was not taken out at 12:00 and is now given till 23:45 on 1 Dec. The port re-seated Kurushima first, under 24 hrs (1,291 MT), and gave the steel / project place to JOSCO TAICANG at CJ-15 — the vessel the board had held that place for on 30 Nov. "
              "(3) CJ-14: Blue Shark's completion was NOT declared (a bag vessel under General, now 2 days past her list ETC with 7,265 MT left), so nothing came there; the board had marked that call as weak. "
              "DECLARATIONS: all four new outward rows were foreseen — Meghna Prestige, KM Jakarta, Rex, Bunun Miracle; one was called wrongly (Blue Shark). "
              "WHAT THE BOARD LACKED: that a programmed berthing can lapse (Kurushima), that Sea Postman can load at CJ-4 (the board had her loaded draught too deep for it), and that a vessel able to use a general berth leaves the clean berths to those who need them. All three are in v310; the HP bid and the overstaying General bag vessel are asked of the team."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
# ---- outgoing
B.rep("const PROG_SAIL=new Set(['Safi Alfa',", "const PROG_SAIL=new Set(['Meghna Prestige (salt, next call)','Rex','KM Jakarta','Bunun Miracle','Safi Alfa',")
vedit("{b:'4',n:'Safi Alfa',", [("t:'12-01 12:00'", "t:'12-01 23:45'")], P + ": OUT NOW 1 DEC 23:45 · draft 10.5 m · night sailing → SEA POSTMAN, GOV(30K). She was not taken out at 12:00 as programme 01.12 had it — 46 hours past her list ETC, the full two days a General bag vessel is allowed.")
vedit("{b:'15A',n:'Meghna Prestige (salt, next call)',", [], P + ": OUT 1 DEC 19:37 · draft 13.35 m · night sailing → FENG SHOU HAI, HP(49K).")
vedit("{b:'15',n:'Rex',", [], P + ": OUT 2 DEC 05:00 · draft 13.5 m · night sailing → JOSCO TAICANG, project.")
vedit("{b:'16',n:'KM Jakarta',", [], P + ": OUT 2 DEC 04:30 · draft 13.5 m · night sailing → CENTURY ZHENGZHOU, HP(49K).")
vedit("{b:'13',n:'Bunun Miracle',", [], P + ": OUT 2 DEC 06:50 · draft 10.15 m → KURUSHIMA, 24 hrs.")
vedit("{b:'7',n:'Princess Manissa',", [], S1 + ": OUT 17:45 · Capt Yadav · 51¾–57 → OTB.")
vedit("{b:'7',n:'New Joyful',", [], S1 + ": IN on completion · Capt Yadav, after Princess Manissa (17:45) · OTB → 50–57 · on the flood.")
vedit("{b:'14',n:'Blue Shark',", [], P + ": NOT ON IT — her completion was not declared at the meeting of 1 Dec, 2 days past her list ETC.")
# ---- Kurushima: the CJ-4 berth of programme 01.12 lapsed; now CJ-13 under 24 hrs
a, b = B.line_of(" {b:'4',n:'Kurushima',"); old = B.s[a:b]; i = old.index("note:'") + 6
B.s = B.s[:a] + (" {b:'13',n:'Kurushima',p:[113,124.5],c:'Steel general cargo',q:1291,u:'MT',cat:'24H',f:'12-02 08:30',t:'12-03 08:30',est:1,note:'"
    + q(P + ": IN at CJ-13 · 113–124½ · 24HRS behind Bunun Miracle (OUT 2 Dec 06:50). HER CJ-4 BERTH OF PROGRAMME 01.12 LAPSED — Safi Alfa was not taken out at 12:00 on 1 Dec. The port has re-seated her under 24 hrs (1,291 MT) and given the steel / project place to Josco Taicang. Alongside about 08:30 on 2 Dec, est; 24 hours → about 08:30 on 3 Dec. ") + old[i:]) + B.s[b:]
# ---- incoming
NEWV = [
 "{b:'4',n:'Sea Postman',nm:30000,p:[21.25,29.5],c:'Clay',q:40015,u:'MT',cat:'GOV',via:'30k/25k quote (Sr No 7)',f:'12-02 01:30',t:'12-03 11:30',est:1,note:'" + q(P + ": IN at CJ-4 · 21¼–29½ · GOV(30K) behind Safi Alfa (OUT 1 Dec 23:45) · night berthing — she takes the Govt place Meghna Prestige leaves, on her 30K quote, as the board called; but at CJ-4, not CJ-15A. LIST 01.12: 30K line 1 · 24H 1 · clay 40,015 MT EXP · 189.95 m · agent as listed. Alongside about 01:30 on 2 Dec, est; 40,015 MT at 30,000 a day → about 3 Dec 11:30, est.") + "'},",
 "{b:'15A',n:'Feng Shou Hai',nm:49000,p:[160.5,171.75],c:'Aggregates',q:60500,u:'MT',cat:'HP',f:'12-01 21:30',t:'12-03 05:00',est:1,note:'" + q(P + ": IN at CJ-15A · 160½–171¾ · HP(49K) behind Meghna Prestige (OUT 1 Dec 19:37) · night berthing — the board called her for HP, at CJ-16. LIST 01.12: 30K line 2 · aggregates 60,500 MT EXP · 199.9 m. Alongside about 21:30 on 1 Dec, est; at 49,000 a day → about 3 Dec 05:00, est.") + "'},",
 "{b:'16',n:'Century Zhengzhou',nm:49000,p:[173.5,188],c:'Salt in bulk',q:61320,u:'MT',cat:'HP',f:'12-02 06:30',t:'12-03 14:30',est:1,note:'" + q(P + ": IN at CJ-16 · 173½–188 · HP(49K) behind KM Jakarta (OUT 2 Dec 04:30) · night berthing — the board had called Jiaxin. She is the JUNIOR-MOST of the 30K line (8) and arrived only on 1 Dec 06:30: the 49K bid decided, not the list order. LIST 01.12: salt 61,320 MT EXP · 199.85 m · \"DD 13.40 M\". Alongside about 06:30 on 2 Dec, est; at 49,000 a day → about 3 Dec 14:30, est.") + "'},",
 "{b:'15',n:'Josco Taicang',p:[141.5,155],c:'Project / steel cargo',q:15424,u:'MT',cat:'STL',f:'12-02 07:00',t:'12-07 07:00',est:1,note:'" + q(P + ": IN at CJ-15 · 141½–155 · PROJ behind Rex (OUT 2 Dec 05:00) · night berthing — STL 1, passed on 30 Nov, now seated at a deep clean berth. LIST 01.12: project cargo 389 packages + steel coils, 15,424 MT IMP · 197 m · draft 11.6 m. Alongside about 07:00 on 2 Dec, est; no norm — about 5 days at 3,000 a day → about 7 Dec, a bare estimate.") + "'},",
]
a, b = B.line_of(" {b:'13',n:'Kurushima',"); B.s = B.s[:b + 1] + "\n".join(" " + x for x in NEWV) + "\n" + B.s[b + 1:]
for n in ['Sea Postman', 'Feng Shou Hai', 'Century Zhengzhou', 'Josco Taicang']: B.wdel(n)
B.rep("'Kurushima':174.43,'New Joyful':199.95,'Marsal':115});", "'Kurushima':174.43,'New Joyful':199.95,'Marsal':115,'Sea Postman':189.95,'Feng Shou Hai':199.9,'Century Zhengzhou':199.85,'Josco Taicang':197});")
B.wrow('Jiaxin', 'NOT ON IT — the board had called her for HP at CJ-15. Both HP places went at a 49K bid: Feng Shou Hai (CJ-15A) and Century Zhengzhou (CJ-16), who is junior to her in the list. Asked of the team: did she bid less, or not bid?')
B.wrow('Tomkar', 'NOT ON IT — the board had called her for the 24-hours berth (24H 2). CJ-13 under 24 hrs went to Kurushima, whose CJ-4 berth of programme 01.12 had lapsed')
B.wrow('Glimlit', 'NOT ON IT — the board had called her for CJ-14 against the vacant Bitumen place, if Blue Shark was declared. Blue Shark was not declared; CJ-4 went to the Govt place (Sea Postman)')
B.wrow('CD Glory', 'not on it, as the board said. Nothing in the SAAGAR line moved: AG Varvara works on at CJ-5')
# ---- movements
MVN = [S1 + ' — cargo berths', [
 ['17:45', 'OUT', 'Princess Manissa', 'CJ-7 · 51¾–57 → OTB', 'Yadav', '12-01 17:45', '24 hrs · list ETC 16:00'],
 ['o/c', 'IN', 'New Joyful', 'OTB → CJ-7 · 50–57', 'Yadav', '12-01 19:30', 'SAAGAR · on the flood — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
B.save(); print('saved 106a')
