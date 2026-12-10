#!/usr/bin/env python3
# apply117b — v321 (Mihir 10 Dec 11:46, meeting hour): LIST 10.12 + DPR 10.12 + HM signal 10 Dec day sheet (disp 08:10) + Kandla Timber Vessel's Position dated 09.12 (pasted). On the untrimmed v320.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 10.12'); q = B.q
BASE = DT.datetime(2026, 12, 10, 7, 0)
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
D = 'DPR 10.12'; L = 'LIST 10.12'; S = 'HM SIGNAL 10 Dec day sheet (disp 08:10)'; P = 'PROGRAMME 10.12'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'1',n:'Fortunelit',", [("t:'12-09 15:00',", "t:'12-09 09:25',")], D + " (sailing table): LEFT CJ-1 09:25 on 9 Dec.")
vedit("{b:'1',n:'Arrabbiata',", [("f:'12-09 16:30',t:'12-14 17:00',est:1,", "f:'12-09 13:20',t:'12-14 15:50',")], L + ": BITUMEN (6.5K) · MADE FAST 9 DEC 13:20, commenced 14:10 · norm 6,500 · ETC 14 DEC 15:50. " + D + ": left OJ-8 11:55 · rice 3,480 + sugar 2,045 MT by 07:00 on 12 hooks; 27,112 left.")
vedit("{b:'4',n:'Lem Gladiolus',", [("t:'12-09 21:00',lt:'12-10 11:20',", "t:'12-09 23:30',lt:'12-10 11:20',")], D + ": WORK STOPPED 22:00, LEFT CJ-4 23:30 on 9 Dec — shifted to CJ-7.")
vedit("{b:'7',n:'Lem Gladiolus',", [("f:'12-09 22:00',t:'12-10 14:15',lt:'12-10 11:20',est:1,", "f:'12-10 00:18',t:'12-10 11:45',lt:'12-10 11:20',")], S + ": OUT 11:45 on 10 Dec · Capt Pankaj · 50–57 → OTB → ARCADIA IN on completion. " + D + ": MADE FAST AT CJ-7 00:18, work resumed 00:48, COMPLETED 07:15 on 10 Dec — 35,500 MT in her last day, 50,000 MT in all, four hours inside her list ETC.")
vedit("{b:'4',n:'Lady Naeima',", [("f:'12-09 23:30',t:'12-13 16:00',est:1,", "f:'12-10 01:30',t:'12-13 04:09',")], L + ": GENERAL · CJ-4 · 25–31 · \"S1 164¼–173\" · norm 4,025 · ETC 13 DEC 04:09. " + D + ": at CJ-15A made fast 08:43 on 9 Dec, commenced 11:35, work stopped 22:15, left 00:30; MADE FAST AT CJ-4 01:30 on 10 Dec, resumed 02:40 · 2,243 MT loaded on 12 hooks; 12,757 left.")
vedit("{b:'7',n:'Kerem',", [("t:'12-09 19:30',", "t:'12-09 22:50',lt:'12-09 19:30',")], D + ": COMPLETED 18:20, LEFT THE BERTH 22:50 on 9 Dec — 28,824 MT in her 24 hours.")
vedit("{b:'7',n:'Arcadia',", [("f:'12-10 15:45',t:'12-12 13:30',est:1,", "f:'12-10 13:15',t:'12-12 11:00',est:1,")], S + ": IN on completion · Capt Pankaj · on the flood · OTB → 50½–57, behind Lem Gladiolus (OUT 11:45) → alongside about 13:15, est. " + L + ": 24 HRS · \"B'TODAY 24 (30K)\" · norm 30,000 — whether she must leave after 24 hours or runs her 30K norm is not known; taken at the norm, about 12 Dec 11:00, est.")
vedit("{b:'8',n:'Sea Aascend',", [("t:'12-10 16:16',lt:'12-10 06:16',", "t:'12-10 13:00',lt:'12-10 06:16',")], S + ": OUT 13:00 on 10 Dec · Capt Sud → UM EHIME IN on completion. " + D + ": 44,500 MT in her last day on 18 hooks — COMPLETED 05:15 on 10 Dec, an hour inside her ETC · 53,000 MT.")
vedit("{b:'8',n:'UM Ehime',", [("f:'12-10 17:45',t:'12-12 16:00',est:1,", "f:'12-10 14:30',t:'12-12 13:00',est:1,")], S + ": IN on completion · Capt Sud · OTB → 58–67¾, behind Sea Aascend (OUT 13:00) → alongside about 14:30, est. " + L + ": HP · \"B'TODAY\" · norm 40,000.")
vedit("{b:'13',n:'HTK Fortune',", [("t:'12-09 16:00',lt:'12-09 22:23',", "t:'12-09 13:40',lt:'12-09 22:23',")], D + ": COMPLETED 10:30, LEFT THE BERTH 13:40 ON 9 DEC — 32,050 MT in 38 hours at the berth, nine hours inside her list ETC.")
vedit("{b:'13',n:'Paiwan Ace',", [("f:'12-09 17:30',t:'12-18 23:00',est:1,", "f:'12-09 16:45',t:'12-19 00:10',")], L + ": SAAGAR · MADE FAST 9 DEC 16:45, commenced 18:10 · norm 4,000 · ETC 19 DEC 00:10. " + D + ": 6,645 pcs / 2,221 CBM in her first 13 hours on 12 hooks (stevedore Mihir) — about 4,100 a day; 34,684 left. (The timber desk note gives her berthing as 14:54.)")
vedit("{b:'14',n:'Kang Qi Fu Hua',", [("f:'12-09 05:00',t:'12-12 05:00',est:1,", "f:'12-09 12:48',t:'12-12 20:00',est:1,")], L + ": PROJECT / STEEL · MADE FAST 9 Dec 12:48, commenced 16:10 · no norm, no ETC. " + D + ": 31 pcs / 674 MT in her first 15 hours on 4 hooks; 2,739 MT left → about 12 Dec 20:00 at that pace, est.")
vedit("{b:'15',n:'Century Zhengzhou',", [("t:'12-10 14:30',lt:'12-10 16:09',", "t:'12-10 13:15',lt:'12-10 16:09',")], S + ": OUT 13:15 on 10 Dec · Capt Rawat → BLUE CECIL IN on completion. " + D + ": 36,020 MT in her last day on 14 hooks — COMPLETED 04:00 on 10 Dec, twelve hours inside her ETC · 61,320 MT.")
vedit("{b:'15',n:'Blue Cecil (salt, next call)',", [("f:'12-10 16:00',t:'12-11 17:00',est:1,", "f:'12-10 14:45',t:'12-11 16:00',est:1,")], S + ": IN on completion · Capt Rawat · OTB → 142–154½, behind Century Zhengzhou (OUT 13:15) → alongside about 14:45, est. " + L + ": COASTAL · \"CSTL (30K) B'TODAY\" · norm 30,000.")
vedit("{b:'15A',n:'CD Glory (salt, next call)',", [("f:'12-09 21:00',t:'12-10 22:00',est:1,", "f:'12-10 01:25',t:'12-11 04:13',")], L + ": GOV (30K) · MADE FAST 10 DEC 01:25, commenced 02:00 · norm 30,000 · ETC 11 DEC 04:13. " + D + ": 9,200 MT in her first 5 hours on 5 hooks; 22,800 left.")
vedit("{b:'9',n:'Cleantec',", [("t:'12-12 04:00',est:1,", "t:'12-12 07:40',est:1,")], D + ": 23,711 pcs / 7,044 CBM in 24 h on 12 hooks — 14,572 off (half the cargo), 14,294 left → about " + eta(14294, 7044) + " at this rate.")
vedit("{b:'10',n:'Haj Abdallah T',", [("t:'12-11 09:00',est:1,", "t:'12-12 18:00',est:1,")], D + ": 1,891 MT in 24 h on 3 hooks — rice 3,379 + lentils 1,250 left → about " + eta(4629, 1891) + " at this rate.")
vedit("{b:'6',n:'Sohar',", [], D + ": 14,506 MT IN 24 H on 12 hooks — 40,475 off, 12,725 left → about " + eta(12725, 14506) + " at this rate, two and a half days inside her list ETC (13 Dec 16:41).")
vedit("{b:'5',n:'Deniz ID',", [], D + ": 3,739 MT in 24 h on 12 hooks — 20,564 loaded, 4,936 left → about " + eta(4936, 3739) + " at this rate; list ETC 12 Dec 00:58.")
vedit("{b:'16',n:'African Tiger',", [], D + ": 17,370 pcs / 6,046 CBM in 24 h on 12 hooks — 6,679 off, 29,649 left → about " + eta(29649, 6046) + " at this rate, three days inside her list ETC (18 Dec 02:28).")
vedit("{b:'2',n:'Porto Fiscardo',", [], D + ": 7,846 MT in 24 h on 12 hooks — 24,951 loaded, 25,049 left → about " + eta(25049, 7846) + " at this rate; list ETC 14 Dec 10:26.")
NV = " {b:'15A',n:'Lady Naeima',p:[164.25,173],c:'Rice in bags',q:15000,u:'MT',cat:'GEN',f:'12-09 08:43',t:'12-10 00:30',note:'" + q(D + ": at CJ-15A from 08:43 on 9 Dec (commenced 11:35) to 00:30 on 10 Dec — nothing loaded on the DPR's count — then shifted to CJ-4 for the port's convenience, to give CD Glory (salt, Govt 30K) the clean berth.") + "'},"
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + NV + "\n" + B.s[b + 1:]
B.rep("const PROG_SAIL=new Set(['Fortunelit',", "const PROG_SAIL=new Set(['Lady Naeima','Fortunelit',")
MVN = [S + ' — cargo berths', [
 ['11:45', 'OUT', 'Lem Gladiolus', 'CJ-7 · 50–57 → OTB', 'Pankaj', '12-10 11:45', 'completed 07:15'],
 ['o/c', 'IN', 'Arcadia', 'OTB → CJ-7 · 50½–57', 'Pankaj', '12-10 13:15', '24 hrs (30K) · flood — est'],
 ['13:00', 'OUT', 'Sea Aascend', 'CJ-8 · 59½–68 → OTB', 'Sud', '12-10 13:00', 'completed 05:15'],
 ['o/c', 'IN', 'UM Ehime', 'OTB → CJ-8 · 58–67¾', 'Sud', '12-10 14:30', 'HP(40K) — est'],
 ['13:15', 'OUT', 'Century Zhengzhou', 'CJ-15 · 141½–155 → OTB', 'Rawat', '12-10 13:15', 'completed 04:00'],
 ['o/c', 'IN', 'Blue Cecil', 'OTB → CJ-15 · 142–154½', 'Rawat', '12-10 14:45', 'salt · Coastal (30K) — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
exec(open('/home/claude/work/seg117_dpr.py').read())
# ---- timber: desk note of 9 Dec + DPR
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
TD = 'TIMBER DESK 9 Dec (updated after the meeting of 9 Dec)'
tl('Paiwan Ace', [("etb:'12-06',", "etb:'12-09',comm:'12-09 18:10',")], TD + ": BERTHED 9 Dec 14:54 under SAAGAR · " + L + ": MADE FAST 9 DEC 16:45, commenced 18:10 · norm 4,000 · ETC 19 Dec 00:10 · " + D + ": 2,221 CBM in the first 13 hours; 34,684 left")
tl('African Tiger', [("etb:'12-05',", "etb:'12-08',comm:'12-09 02:00',")], TD + ": berthed 8 Dec 22:30 under SAAGAR · " + D + ": 6,046 CBM in 24 h; 6,679 off, 29,649 left → about " + eta(29649, 6046))
tl('African Pheasant', [("etb:'12-10',", "etb:'12-11',")], TD + ": ETB 11 DEC \"UNDER 6500 CBM PRIORITY\" · " + L + ": SGR 1 · 6.5K/8K 1 · GEN 5")
tl('Erna Oldendorff', [("etb:'12-08',", "etb:'12-14',")], TD + ": ETB 14 Dec under SAAGAR · " + L + ": SGR 2 · GEN 6")
tl('Paiwan Wisdom', [("etb:'12-13',", "etb:'12-14',")], TD + ": ETB 14 Dec under SAAGAR · " + L + ": SGR 3 · 6.5K/8K 3 · GEN 8")
tl('Team Bravo', [("etb:'12-15',", "etb:'12-16',")], TD + ": ETB 16 Dec under SAAGAR · " + L + ": SGR 4 · 6.5K/8K 4 · GEN 10")
tl('Spica Eternity', [("etb:'12-15',", "etb:'12-18',")], TD + ": ETB 18 Dec under SAAGAR · " + D + ": 2,492 CBM at midstream in 24 h; 28,368 left · " + L + ": SGR 5 · GEN 13")
tl('Sarocha Naree', [], TD + ": arrived 7 Dec 01:12 · ETB 20 Dec under SAAGAR · " + L + ": SGR 6 · 6.5K/8K 7 · GEN 16")
tl('Cleantec', [], D + ": 7,044 CBM in 24 h; 14,572 off, 14,294 left → about " + eta(14294, 7044))
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"d:'30 Nov 1200',upto:'[^']*',", "d:'9 Dec 1200',upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from list 10.12 and DPR 10.12',", ln); assert "d:'9 Dec 1200'" in ln
B.s = B.s[:a] + ln + B.s[e:]
# ---- our vessels
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '10 Dec 11:50 · list 10.12 + DPR 10.12, before the meeting (board v321)'
add('Paiwan Ace', T, '12-09 16:45', '13', 'AT CJ-13 — made fast 9 Dec 16:45 · norm 4,000 · list ETC 19 Dec 00:10', 'DPR 10.12: 6,645 pcs / 2,221 CBM in the first 13 hours on 12 hooks (about 4,100 a day); 34,684 CBM left. CD Glory averaged about 8,700 a day at this berth.')
add('HTK Fortune', T, '12-07 23:48', '13', 'SAILED FROM CJ-13 — completed 9 Dec 10:30, left 13:40', '32,050 MT of salt in 38 hours at the berth, nine hours inside her list ETC.')
add('Cleantec', T, '12-08 03:40', '9', 'AT CJ-9 (GFPL) — half done · about 12 Dec 07:40 at the DPR rate', 'DPR 10.12: 7,044 CBM in 24 hours; 14,572 off, 14,294 left. The board\'s call for today takes her as NOT declared at this meeting (she finishes after the window closes at 18:00 on 11 Dec).')
add('PVT Aroma', T, '12-11 05:45', '15A', 'CALL SENT 11:50 — CJ-15A behind CD Glory (salt), about 11 Dec 05:45 · "agent\'s option"', 'List 10.12: 24H 1 · SGR 7 · GEN 17 · "25K/10K · 13 to 16 · agent\'s option". CD Glory (salt, Govt 30K) reaches her ETC at 04:13 on 11 Dec and leaves a clean berth with no other 30K vessel on the list (the HP column is empty; Mondial Cosmos arrives 11 Dec 16:00). The risk: Ulsan (NPK 40,000 MT, ready 10 Dec 18:30, draft 13.44 m) coming in under Govt and taking the same berth.')
B.rep("const NOW=h('12-09 17:52');", "const NOW=h('12-10 11:46');")
B.rep("const HZ=h('12-13 06:00'); let HZRUN=HZ; const OPT_HZ=h('12-20 18:00');", "const HZ=h('12-14 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-21 12:00');")
B.rep('<i>List</i><b>09.12 (revised)</b>', '<i>List</i><b>10.12</b>'); B.rep("<i>DPR</i><b>09.12</b>", "<i>DPR</i><b>10.12</b>")
B.rep('<i>Signals to</i><b>8 Dec night sheet (disp 2015)</b>', '<i>Signals to</i><b>10 Dec day sheet (disp 0810)</b>')
B.rep("berthing list 09.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 10.12 ·", "berthing list 10.12 (no list came for 22.11, 24.11 or 06.12) · programme 10.12 ·")
B.rep("const BOARD_SRC='programme 10.12 (meeting of 9 Dec) · list 09.12 as revised after the meeting · DPR 09.12 (0700) · programme 09.12 · HM signals 8 Dec day (amended 1225) and night (disp 1650, 2015) · NO SIGNAL SHEET OF 9 DEC YET — the moves of 9 Dec are from the list and the programmes · ", "const BOARD_SRC='list 10.12 · DPR 10.12 (0700) · HM signal 10 Dec day sheet (disp 0810) · programme 10.12 (meeting of 9 Dec) · timber desk position of 9 Dec · no signal sheet of 9 Dec received · ")
B.save(); print('saved 117b')
