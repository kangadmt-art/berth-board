#!/usr/bin/env python3
# apply112b — v316 (Mihir 7 Dec 10:11, no text, BEFORE the meeting): LIST 07.12 + DPR 07.12 + HM signals 6 Dec evening as amended (disp 16:55) and 7 Dec day sheet (disp 06:45, amended 07:44). Applied on the untrimmed v315.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 07.12'); q = B.q
BASE = DT.datetime(2026, 12, 7, 7, 0)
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
D = 'DPR 07.12'; L = 'LIST 07.12'; S = 'HM SIGNAL 7 Dec day sheet (disp 06:45, amended 07:44)'; S6 = 'HM SIGNAL 6 Dec evening sheet as amended (disp 16:55)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'1',n:'Manta Sena',p:[0,7.5]", [("t:'12-06 11:05',", "t:'12-06 11:30',lt:'12-06 11:05',")], D + ": COMPLETED 10:30, LEFT THE BERTH 11:30 on 6 Dec — 30,170 MT.")
vedit("{b:'1',n:'Fortunelit',", [("f:'12-06 12:30',t:'12-09 12:00',est:1,", "nm:4025,f:'12-06 13:00',t:'12-09 06:30',")], L + ": GENERAL · 7½–N · MADE FAST 6 Dec 13:00, commenced 14:45 · rice bags 10,650 MT to load here (total 30,500 with sugar) · norm 4,025 · ETC 9 DEC 06:30 · agent Anline. " + D + ": 4,706 MT in her first 16 hours on 11 hooks; 5,944 left → about " + eta(5944, 6900) + " at that pace.")
vedit("{b:'2',n:'Crystal Land',", [("t:'12-06 12:30',", "t:'12-06 12:45',")], D + ": COMPLETED 11:30, LEFT THE BERTH 12:45 on 6 Dec — 31,700 MT.")
vedit("{b:'2',n:'Porto Fiscardo',", [("p:[8.5,16.75]", "p:[9,17.25]"), ("f:'12-06 14:00',t:'12-14 06:30',est:1,", "f:'12-06 15:50',t:'12-14 10:26',")], L + ": 6.5K / 8K · 9–17¼ · MADE FAST 6 Dec 15:50, commenced 17:45 · norm 6,500 · ETC 14 DEC 10:26. " + D + ": 2,889 MT in her first 13 hours on 8 hooks; 47,111 left.")
vedit("{b:'3',n:'Horizon Chaser',p:[17.75,22]", [("t:'12-06 14:00',", "t:'12-06 09:05',")], D + " (sailing table): LEFT CJ-3 09:05 on 6 Dec. CJ-3 VACANT (DPR and list 07.12).")
vedit("{b:'6',n:'Sohar',", [("nm:10000,", "nm:8050,"), ("f:'12-06 23:30',t:'12-12 07:00',est:1,", "f:'12-07 00:05',t:'12-13 16:41',")], L + ": GOV · berth 6 · 41½–49¾ · MADE FAST 7 Dec 00:05, commenced 03:25 · norm 8,050 · ETC 13 DEC 16:41. " + D + ": 1,085 MT by 07:00 on 4 hooks; 52,115 left. " + S6 + ": IN on completion · Capt Goel, after NCC Danah (OUT 21:30).")
vedit("{b:'7',n:'Magda P',", [("nm:10000,p:[50,57]", "nm:11500,p:[50.75,57]"), ("f:'12-06 00:35',t:'12-08 20:00',est:1,", "f:'12-06 00:35',t:'12-08 12:30',")], L + ": GOV · 50¾–57 · norm 11,500 · ETC 8 DEC 12:30. " + D + ": 13,390 MT in 24 h on 10 hooks — 15,738 off, 12,018 left → about " + eta(12018, 13390) + " at this rate.")
vedit("{b:'8',n:'Zheng Hui (pellets, next call)',", [("t:'12-06 23:15',lt:'12-06 19:45',", "t:'12-07 00:15',lt:'12-06 19:45',")], D + ": 18,880 MT in her last day — COMPLETED 19:00 on 6 Dec, LEFT THE BERTH 00:15 on 7 Dec · 65,700 MT (she had finished; the \"shift at the agent's request\" was her sailing from the berth).")
vedit("{b:'8',n:'Eternal Stars',", [("f:'12-07 00:45',t:'12-08 12:00',est:1,", "f:'12-07 03:00',t:'12-08 16:02',")], L + ": HP · 58–67¾ · MADE FAST 7 Dec 03:00, commenced 04:45 · norm 50,000 · ETC 8 DEC 16:02. " + D + ": 8,644 MT in her first 2 hours on 5 hooks; 63,356 left.")
vedit("{b:'9',n:'Blue Cecil',", [], D + ": 4,746 pcs / 11,767 CBM in 24 h on 12 hooks — 26,123 off, 4,149 left → about " + eta(4149, 11767) + " at this rate. " + L + ": no ETC printed.")
vedit("{b:'13',n:'CD Glory',", [], L + ": printed in brackets at CJ-13 — going out today; AFRICAN TIGER is printed on her panels \"B'TODAY\". " + D + ": 3,518 pcs / 9,103 CBM in 24 h on 12 hooks — 24,932 CBM off, 4,226 LEFT at 07:00 on 7 Dec → about " + eta(4226, 9103) + " at this rate, on her declared hour (OUT 17:45).")
vedit("{b:'14',n:'Patmos John',", [("t:'12-07 09:52',", "nm:23000,t:'12-07 13:00',lt:'12-07 23:14',")], S + ": OUT 13:00 on 7 Dec · Capt Karan (the 06:45 issue had 10:45 · Capt Madaan). " + L + ": norm 23,000 · ETC 7 Dec 23:14 · printed in brackets. " + D + ": 31,715 MT in 24 h on 18 hooks — 50,000 loaded, 4,850 left at 07:00.")
vedit("{b:'14',n:'Yangtze Alpha',", [("f:'12-07 11:20',t:'12-08 20:30',est:1,", "f:'12-07 14:30',t:'12-09 00:00',est:1,")], S + ": IN on completion · Capt Pankaj (after Nara OUT 12:23) · OTB → 125½–139¾ — behind Patmos John (OUT 13:00) → alongside about 14:30 on 7 Dec, est. " + L + ": HP · at CJ-14 \"B'TODAY\" · norm 40,000 · \"LP: Karachi, Pakistan\". " + D + ": \"BERTHING TODAY\" — salt 37,196 + stone chips 18,000.")
vedit("{b:'15',n:'Boa',", [("f:'12-06 02:30',t:'12-08 02:40',est:1,", "f:'12-06 02:30',t:'12-08 02:10',")], L + ": GOVT (30K) · norm 30,000 · ETC 8 DEC 02:10. " + D + " (printed under CJ-14): 26,050 MT in 24 h on 12 hooks — 28,600 loaded, 28,500 left → about " + eta(28500, 26050) + " at this rate, seven hours past her ETC.")
vedit("{b:'15A',n:'Katerina K',", [("f:'12-05 14:20',t:'12-09 00:50',est:1,", "f:'12-05 14:20',t:'12-10 03:48',")], L + ": GENERAL · norm 4,600 · ETC 10 DEC 03:48. " + D + ": J-bags done (25,290 MT) · soya bean meal 4,700 MT in 24 h on 12 hooks — 8,300 loaded, 12,300 left → about " + eta(12300, 4700) + " at this rate.")
vedit("{b:'16',n:'Dariya Priya',", [], D + ": 19,256 pcs / 5,383 CBM in 24 h on 12 hooks — 36,117 CBM off, 8,851 left → about " + eta(8851, 5383) + " at this rate; list ETC 10 Dec 13:50.")
vedit("{b:'4',n:'Glimlit',", [], D + ": 5,138 MT in 24 h on 16 hooks — 15,567 loaded, 11,993 left (rice 10,712 + lentils 1,281) → about " + eta(11993, 5138) + " at this rate — a day and a half past her list ETC (8 Dec 04:09).")
vedit("{b:'5',n:'Deniz ID',", [], D + ": 4,401 MT in 24 h on 12 hooks — 9,988 loaded, 15,512 left → about " + eta(15512, 4401) + " at this rate; list ETC 12 Dec 00:58.")
# CJ-13: the list prints African Tiger behind CD Glory, not HTK Fortune
a, b = B.line_of(" {b:'13',n:'HTK Fortune',"); B.s = B.s[:a] + B.s[b + 1:]
NV = " {b:'13',n:'African Tiger',p:[112.5,124.25],c:'Pine logs',q:36328,u:'CBM',cat:'SAAGAR',via:'SAAGAR — behind CD Glory',f:'12-07 19:15',t:'12-13 19:00',est:1,note:'" + q(L + ": SAAGAR · at CJ-13 \"B'TODAY\" · 112½–124¼ · pine logs 36,328 CBM IMP · 180 m · agent Synergy — SGR 1, waiting since 18 Nov. PROGRAMME 07.12 PRINTED HTK FORTUNE (SGR) ON THESE PANELS; the list of the next morning prints African Tiger and keeps HTK Fortune on the waiting sheet with her numbers. The board follows the list (the later paper) — to be confirmed. Alongside about 19:15 on 7 Dec behind CD Glory (OUT 17:45), est; no norm printed — about six days at 6,000 a day, est.") + "'},"
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + NV + "\n" + B.s[b + 1:]
B.wdel('African Tiger')
a = B.s.index("Object.assign(LOA,{'Eternal Stars':229,"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'African Tiger':180,'HTK Fortune':177}); // list 07.12" + B.s[b:]
B.rep("const PROG_SAIL=new Set(['CD Glory','Patmos John',", "const PROG_SAIL=new Set(['Zheng Hui (pellets, next call)','Crystal Land','CD Glory','Patmos John',")
# the MEETLOG row of 6 Dec: the list contradicts the programme at CJ-13
B.rep("got:[['Sohar','7'],['Eternal Stars','8'],['HTK Fortune','13'],['Yangtze Alpha','14']],", "got:[['Sohar','7'],['Eternal Stars','8'],['HTK Fortune','13'],['Yangtze Alpha','14']],/* list 07.12 prints African Tiger at CJ-13, not HTK Fortune */")
MVN = [[S + ' — cargo berths', [
 ['13:00', 'OUT', 'Patmos John', 'CJ-14 · 125½–139¾ → OTB', 'Karan', '12-07 13:00', 'the 06:45 issue had 10:45 · Capt Madaan'],
 ['o/c', 'IN', 'Yangtze Alpha', 'OTB → CJ-14 · 125½–139¾', 'Pankaj', '12-07 14:30', 'HP(40K) — est'],
 ['12:23', 'OUT', 'Nara', 'CJ-12 · 101–109 → OTB', 'Pankaj', '12-07 12:23', 'container'],
 ['12:20', 'OUT', 'Pacific Harmony', 'CJ-11 · 88–95½ → OTB', 'Rawat', '12-07 12:20', 'container'],
 ['o/c', 'IN', 'Nixin 86', 'OTB → CJ-11 · 88–94¼', 'Madaan', '12-07 13:30', 'container · flood · speed 8 knots — est'],
 ['10:45', 'IN', 'Tina', 'OTB → CJ-12 · 103–108¼', 'Karan', '12-07 10:45', 'container · flood']]],
 [S6 + ' — cargo berths', [
 ['o/c', 'IN', 'Sohar', 'OTB → 41½–49¾ (berth 6)', 'Goel', '12-07 00:05', 'Govt · made fast 00:05 (list)'],
 ['23:15', 'SHIFT', 'Zheng Hui', 'CJ-8 · 58–67¾ → OTB', 'Pankaj', '12-07 00:15', 'RT · agent a/c · left 00:15 (DPR)'],
 ['o/c', 'IN', 'Eternal Stars', 'OTB → CJ-8 · 58–67¾', 'Mittal', '12-07 03:00', 'HP(50K) · made fast 03:00 (list)'],
 ['23:15', 'IN', 'Nara', 'OTB → CJ-12 · 101–109', 'Sandeep', '12-07 02:05', 'container · made fast 02:05 (list)']]]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN[0]) + ",\n " + js(MVN[1]) + ",\n")
exec(open('/home/claude/work/seg112_dpr.py').read())
B.rep("const NOW=h('12-06 16:25');", "const NOW=h('12-07 10:11');")
B.rep("const HZ=h('12-10 06:00'); let HZRUN=HZ; const OPT_HZ=h('12-17 18:00');", "const HZ=h('12-10 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-18 10:00');")
B.rep('<i>List</i><b>05.12 (revised)</b>', '<i>List</i><b>07.12</b>'); B.rep("<i>DPR</i><b>06.12</b>", "<i>DPR</i><b>07.12</b>")
B.rep('<i>Signals to</i><b>6 Dec evening sheet (disp 1425)</b>', '<i>Signals to</i><b>7 Dec day sheet (amended 0744)</b>')
B.rep("berthing list 05.12, revised (no list came for 22.11 or 24.11) · programme 07.12 ·", "berthing list 07.12 (no list came for 22.11, 24.11 or 06.12) · programme 07.12 ·")
B.rep("const BOARD_SRC='programme 07.12 (meeting of 6 Dec) · DPR 06.12 (0700) · HM signal 6 Dec evening sheet (disp 1425) · list 05.12 as revised after the meeting · programme 06.12 · NOT RECEIVED: LIST 06.12 (so HTK Fortune, on programme 07.12, is not known to the board), programme 05.12, the signal sheets of 4 Dec evening to 6 Dec morning · ",
      "const BOARD_SRC='list 07.12 · DPR 07.12 (0700) · HM signal 7 Dec day sheet (disp 0645, amended 0744) · HM signal 6 Dec evening sheet as amended (disp 1655) · programme 07.12 (meeting of 6 Dec) · NOT RECEIVED: list 06.12, programme 05.12 · ")
B.save(); print('saved 112b')
