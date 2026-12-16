#!/usr/bin/env python3
# apply128b — v332 part 2 (Mihir 16 Dec 09:52, no text, BEFORE the meeting of 16 Dec): the berths.
# PROGRAMME 16.12 (TF/SH/2102 dt 15 Dec) + LIST 15.12 (morning and revised) + DPR 15.12 + DPR 16.12 + HM sheets: 15 Dec day (disp 06:45), 15 Dec night (disp 17:28 / 17:45),
# 16 Dec night signal (disp 01:35 / 07:01), 16 Dec amendment (disp 07:25). On the untrimmed v331 after apply128a (list).
import sys, re, json, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 16.12'); q = B.q
BASE = DT.datetime(2026, 12, 16, 7, 0)
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, t.strftime('%b'), t.hour, t.minute)
D5 = 'DPR 15.12'; D = 'DPR 16.12'; P = 'PROGRAMME 16.12'; L = 'LIST 15.12 (revised)'
S5D = 'HM SIGNAL 15 Dec day sheet (disp 06:45)'; S5N = 'HM SIGNAL 15 Dec night sheet (disp 17:28 / 17:45)'; S6N = 'HM SIGNAL 16 Dec night signal (disp 01:35 / 07:01)'; S6A = 'HM SIGNAL 16 Dec amendment (disp 07:25)'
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
def vcut(prefix, nth=0):
    a, b = line(prefix, nth); B.s = B.s[:a] + B.s[b + 1:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

# ---------------- CJ-1 to CJ-4 ----------------
vrow("{b:'2',n:'Arrabbiata',", 0, [("t:'12-15 12:30',lt:'12-14 15:50',", "t:'12-15 09:30',lt:'12-14 15:50',")],
     D5 + ": COMPLETED 06:30 on 15 Dec — rice 21,930 + sugar 12,180 MT. " + D + " (sailing table): left CJ-2 at 09:30 on 15 Dec. " + S5D + ": OUT 09:00 · Capt Omesh · written from \"7½ N\" → OTB (the programme had printed 12:30).")
vrow("{b:'3',n:'Royal O',", 0, [("t:'12-15 13:30',lt:'12-18 00:45',est:1,", "t:'12-15 10:30',lt:'12-18 00:45',")],
     D + ": LEFT CJ-3 10:30 on 15 Dec for CJ-2 (work stopped 07:00). " + S5D + ": SHIFT 10:00 · Capt Pathak · 14½–21½ → 8–15 · \"PORT C\".")
vrow("{b:'2',n:'Royal O',", 0, [("p:[8,15]", "p:[8.5,15.5]"), ("f:'12-15 13:30',t:'12-18 00:45',est:1,", "f:'12-15 10:57',t:'12-18 00:45',")],
     D + ": RE-MADE FAST at CJ-2 10:57 on 15 Dec, recommenced 13:00 · 3,516 MT in 24 h on 12 hooks — 13,804 loaded, 7,624 left → about " + eta(7624, 3516) + " at this rate. " + L + ": 8½–15½ (\"S1, W1, S2 14½–21½\") · ETC 18 Dec 00:45.")
vcut("{b:'1',n:'Lolo Gate',")   # her movement was cancelled after the allotment (list 15.12) — New Faith took CJ-1
vrow("{b:'3',n:'Yara J (next call)',", 0, [("p:[16,24.75]", "p:[16.5,25.25]"), ("f:'12-15 16:00',t:'12-20 14:00',est:1,", "f:'12-15 12:12',t:'12-20 15:00',est:1,")],
     D + ": MADE FAST 12:12, commenced 15:30 on 15 Dec · rice 4,299 MT in her first 15½ hours on 10 hooks — rice 27,701 + wheat flour 1,100 left → about 20 Dec 15:00 at that rate (some 6,650 a day), est. " + L + ": 16½–25¼. " + S5D + ": IN on completion · Capt Omesh · OTB → 16–24¾, behind Arrabbiata's sailing and Royal O's shift.")
vrow("{b:'4',n:'Lady Naeima',", 0, [("t:'12-14 21:00',lt:'12-13 19:03',", "t:'12-14 21:05',lt:'12-13 19:03',")], D5 + ": COMPLETED 18:50, LEFT THE BERTH 21:05 on 14 Dec — 15,064 MT.")
# ---------------- CJ-5 to CJ-10 ----------------
vrow("{b:'5',n:'African Pheasant',", 0, [("t:'12-22 14:47',", "t:'12-20 13:40',lt:'12-22 14:47',est:1,")],
     D + ": 18,701 pcs / 5,421 CBM in 24 h on 12 hooks (5,462 the day before) — 22,105 off, 23,195 left → about " + eta(23195, 5421) + " at this rate; list ETC 22 Dec 14:47.")
vrow("{b:'6',n:'Star Unity',", 0, [], D + ": 4,240 MT in 24 h on 12 hooks (4,571 the day before) — 25,931 loaded, 16,069 left → about " + eta(16069, 4240) + " at this rate; list ETC 19 Dec 15:04.")
vrow("{b:'7',n:'Ulsan',", 0, [("t:'12-16 09:20',", "t:'12-16 17:45',lt:'12-16 09:20',")],
     P + ": OUT 16 DEC 17:45 · draft 8.4 m → LANNA NAREE (General). " + D + ": 13,009 MT in 24 h on 10 hooks — 38,438 off, 1,562 left at 07:00 on 16 Dec: done by about 10:00, then she waits for the tide.")
vrow("{b:'8',n:'Mondial Cosmos',", 0, [("t:'12-16 08:43',", "t:'12-15 19:30',lt:'12-16 08:43',")],
     D + ": COMPLETED 16:30, LEFT THE BERTH 19:30 on 15 Dec — 76,400 MT in 45 hours of work (42,431 MT in the 24 h to 07:00 on 15 Dec): 16 hours inside her 30K ETC. " + S5N + ": RT OUT 19:30 · Capt Sud → YASA URANUS IN (the programme had printed 23:00).")
vrow("{b:'9',n:'Amyntor',", 0, [("t:'12-15 16:30',", "t:'12-15 23:35',lt:'12-15 16:30',")],
     D + ": COMPLETED 19:00, LEFT THE BERTH 23:35 on 15 Dec — 27,335 MT (22,177 in her first day). " + S5N + ": RT OUT 23:15 · Capt Sachin → TB PISCES.")
vrow("{b:'10',n:'Coral Bay',", 0, [("t:'12-20 00:00',est:1,", "t:'12-18 22:30',est:1,")],
     D + ": 1,435 MT in 24 h on 3 hooks (1,491 the day before) — 4,489 loaded, 3,797 left → about " + eta(3797, 1435) + " at this rate, est.")
# ---------------- CJ-13 to CJ-16 ----------------
vrow("{b:'13',n:'Al Jimi',", 0, [], D + ": 412 pipes / 3,708 MT in 24 h on 12 hooks (2,747 the day before) — 7,130 loaded, 10,976 left → about " + eta(10976, 3708) + " at this rate; list ETC 20 Dec 07:58.")
vrow("{b:'14',n:'Erna Oldendorff',", 0, [("t:'12-19 10:00',lt:'12-22 12:02',est:1,", "t:'12-20 00:15',lt:'12-22 12:02',est:1,")],
     D + ": 44,674 pcs / 5,745 CBM in 24 h on 12 hooks (5,523 the day before) — 13,057 off, 21,367 left → about " + eta(21367, 5745) + " at this rate, est; list ETC 22 Dec 12:02.")
vrow("{b:'15',n:'Bao Nice',", 0, [("t:'12-15 20:36',", "t:'12-16 02:50',lt:'12-15 20:36',")],
     D + ": COMPLETED 20:15 on 15 Dec, LEFT THE BERTH 02:50 on 16 Dec — 51,048 MT salt in bulk in 48½ hours of work (28,304 MT in the 24 h to 07:00 on 15 Dec). " + S6N + ": RT OUT 02:00 · Capt Goel → ELIM INSPIRE.")
vrow("{b:'15A',n:'Porto Fiscardo',", 0, [("t:'12-14 19:00',lt:'12-14 22:16',", "t:'12-14 19:15',lt:'12-14 22:16',")], D5 + ": COMPLETED 16:00, LEFT THE BERTH 19:15 on 14 Dec — 50,000 MT.")
vrow("{b:'15A',n:'Tug Sagar 5 + barge Victoria 250',", 0, [("f:'12-14 20:30',t:'12-15 20:30',est:1,", "f:'12-14 20:40',t:'12-16 00:40',")],
     D5 + ": MADE FAST 20:40, commenced 22:15 on 14 Dec. " + D + ": COMPLETED 23:10 on 15 Dec, LEFT THE BERTH 00:40 on 16 Dec — 1,742 pipes / 3,626 MT · 28 hours at the berth on a \"24 HRS\" place. " + S5N + ": OUT 23:30 · Capt Goel → TUG CHANDRA NEPTUNE + barge.")
vrow("{b:'16',n:'Paiwan Wisdom',", 0, [("t:'12-17 03:00',lt:'12-18 21:56',est:1,", "t:'12-17 10:30',lt:'12-18 21:56',est:1,")],
     D + ": 6,388 pcs / 5,749 CBM in 24 h on 12 hooks (6,224 the day before) — 13,234 off, 6,086 CBM left → done about " + eta(6086, 5749) + " at this rate, out some two hours later, est; list ETC 18 Dec 21:56.")

NEWV = [
 V('1', 'New Faith', (0, 7.25), 'Sugar in bags', 29300, 'MT', 'BIT', '12-15 15:00', '12-20 07:45', D + ": MADE FAST 15:00, commenced 17:05 on 15 Dec · 3,098 MT in her first 14 hours on 10 hooks — 26,202 left → at 6,500 a day about 20 Dec 07:45, est. " + L + ": printed under BITUMEN at CJ-1 · \"7¼ – N\" · \"B'TODAY\" — she took the place programme 15.12 had given LOLO GATE, whose movement was cancelled after the allotment. She was 6.5K 3 · GEN 6 on list 14.12 · agent Anline · stevedores TSAS / RSIPL.", nm=6500, via='Bitumen place at 6.5K — the 6.5K line (6.5K 3; Lolo Gate, 6.5K 2, cancelled)', est=True),
 V('7', 'Lanna Naree (reload)', (51, 57.25), 'Rice in bags + project cargo', 25000, 'MT', 'GEN', '12-16 19:30', '12-23 17:00', P + ": IN at CJ-7 · \"51 – 57¼\" · GENERAL · behind Ulsan (OUT 16 Dec 17:45) → alongside about 19:30 on 16 Dec, est. The panels are as printed — 6¼ panels for a 181 m vessel; she needs about 8, so the north end will be nearer 49¼: to be read off the harbour master's sheet. " + L + ": GEN 1 · readiness 28 Nov · \"CJ-01 TO 04, 13-16 WORKING AT MS DD 9.97M\" · agent ACT Infraport. She was given CJ-4 on programme 14.12, did not berth, was left off programme 15.12 — and is back at the head of General. " + D + ": 0 in 24 h; 1,300 loaded, 23,700 left → at 3,450 a day about 23 Dec, est.", nm=3450, via='General 1', est=True),
 V('8', 'Yasa Uranus', (59.25, 68), 'Pig iron in bulk', 59000, 'MT', '24H', '12-15 21:54', '12-17 20:30', D + ": MADE FAST 21:54, commenced 23:55 on 15 Dec · 12,062 MT in her first 7 hours on 5 hooks — 46,938 left. " + P + ": IN at CJ-8 · 59¼–68 · \"24 (25K)\" · night sailing, night berthing · DD 13.30 m. " + L + ": (ETA sheet) HP Y · ETA and readiness 15 Dec 13:45 · \"CJ 7 & 8. SR 07, 8K/25K/30K MT\" · agent and stevedore AML. On the 25K norm she is due 18 Dec 08:30; a first-night figure ran one-third high for Mondial Cosmos, so the board takes about 30,000 a day → some 17 Dec 20:30, est.", nm=25000, via='24-hours place on the 25K quote (HP Y on the list)', est=True),
 V('9', 'TB Pisces', (69, 77.25), 'Steam coal', 54517, 'MT', 'PPP', '12-16 08:00', '12-19 02:00', S6N + ": IN on completion · Capt Pankaj · OTB → 69–77¼ on the ebb, behind TCI Express (OUT 05:40) → alongside about 08:00 on 16 Dec, est. " + D + ": \"BERTHING TODAY\" at CJ-9 · stevedore GFPL · agent Genesis. " + P + ": IN at CJ-9 · 69–77¼ · \"GFPL\" · behind Amyntor. " + L + ": (ETA sheet) HP Y · readiness 16 Dec 03:00 · remark now \"CJ-9 30K/25K/10K/8K. SR NO 7.\" (list 14.12 said \"CJ-6 TO 9\"). At some 20,000 a day (Amyntor's rate at this berth) about 19 Dec 02:00, est.", via='GFPL berth — asked for by name in the list remark ("CJ-9"); HP Y on the list', est=True),
 V('15', 'Elim Inspire', (142.5, 155.5), 'Salt in bulk', 52800, 'MT', 'GOV', '12-16 05:00', '12-18 08:30', D + ": MADE FAST 05:00, commenced 05:45 on 16 Dec · 1,500 MT by 07:00 on 5 hooks — 51,300 left · agent and stevedore True Blue · for China. " + P + ": IN at CJ-15 · 142½–155½ · \"GOVT (25K)\" · night sailing, night berthing · DD 12.70 m · behind Bao Nice. " + L + ": HP 1 · reported 14 Dec 21:00 · readiness 15 Dec 11:00 · \"CJ-13 TO 16. 30K/25K/10K/8K. SR NO 7. DD-13.20M. PORT QASIM\". 52,800 MT at 25,000 a day → about 18 Dec 08:30, est.", nm=25000, via='Government place on the 25K quote (HP 1 on the list)', est=True),
 V('15A', 'Tug Chandra Neptune + barge Alaacrity 99', (165.75, 171), 'Coated pipes', 3948, 'MT', 'COASTAL', '12-16 02:15', '12-17 08:00', D + ": MADE FAST 02:15, commenced 04:10 on 16 Dec · 153 pipes / 570 MT by 07:00 on 2 hooks — 3,378 MT left · agent Chandra · stevedore AML. " + P + ": IN at CJ-15A · 165¾–171 · \"CSTL\" · behind Tug Sagar 5 + barge. " + L + ": COASTAL 1 · readiness 15 Dec 11:00 · \"CJ 13 -16 REQUIRE HMC\". At the last barge's rate (3,626 MT in 25 hours) done about 06:00 on 17 Dec, out about 08:00, est.", via='COASTAL 1', est=True),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Yara J (next call)':199.99,", "Object.assign(LOA,{'New Faith':170,'Lanna Naree (reload)':181,'Yasa Uranus':199.98,'TB Pisces':189.99,'Elim Inspire':190,'Tug Chandra Neptune + barge Alaacrity 99':76.3,'Yara J (next call)':199.99,")
B.rep("const PROG_SAIL=new Set(['Arrabbiata','Lady Naeima',", "const PROG_SAIL=new Set(['Ulsan','Arrabbiata','Lady Naeima',")

# ---------------- header ----------------
B.rep("const NOW=h('12-14 21:33');", "const NOW=h('12-16 09:52');")
B.rep("const PROG_END=h('12-15 18:00'); // programme 15.12 (meeting of 14 Dec)", "const PROG_END=h('12-16 18:00'); // programme 16.12 (meeting of 15 Dec)")
B.rep("const HZ=h('12-18 09:00'); let HZRUN=HZ; const OPT_HZ=h('12-25 21:00');", "const HZ=h('12-19 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-27 10:00');")
B.rep('<i>List</i><b>14.12 (revised)</b>', '<i>List</i><b>15.12 (revised)</b>')
B.rep('<i>Programme</i><b>15.12</b>', '<i>Programme</i><b>16.12</b>'); B.rep("<i>DPR</i><b>14.12</b>", "<i>DPR</i><b>16.12</b>")
B.rep('<i>Signals to</i><b>14 Dec night sheet (disp 1610)</b>', '<i>Signals to</i><b>16 Dec amendment (disp 0725)</b>')
B.rep("berthing list 14.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 15.12 ·", "berthing list 15.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12; none yet for 16.12) · programme 16.12 ·")
B.rep("const BOARD_SRC='programme 15.12 (meeting of 14 Dec)", "const BOARD_SRC='programme 16.12 (meeting of 15 Dec) · berthing list 15.12, morning and revised · DPR 15.12 and DPR 16.12 (0700) · HM signal 15 Dec day sheet (disp 0645) and night sheet (disp 1728 / 1745), 16 Dec night signal (disp 0135 / 0701) and amendment (disp 0725) · programme 15.12 (meeting of 14 Dec)")
B.save(); print('saved 128b')
