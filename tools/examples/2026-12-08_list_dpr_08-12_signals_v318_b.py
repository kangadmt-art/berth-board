#!/usr/bin/env python3
# apply114b — v318 (Mihir 8 Dec 10:09, no text, BEFORE the meeting): LIST 08.12 + DPR 08.12 + HM signals 7 Dec night (disp 22:15), 8 Dec morning (disp 21:30; amended 05:50 / 06:10) and 8 Dec day (disp 08:56). On the untrimmed v317.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 08.12'); q = B.q
BASE = DT.datetime(2026, 12, 8, 7, 0)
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
D = 'DPR 08.12'; L = 'LIST 08.12'; SN = 'HM SIGNAL 7 Dec night sheet (disp 22:15)'; SM = 'HM SIGNAL 8 Dec morning sheet (disp 21:30, amended 06:10)'; SD = 'HM SIGNAL 8 Dec day sheet (disp 08:56)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'13',n:'CD Glory',", [("t:'12-07 17:45',lt:'12-09 21:44',", "t:'12-07 22:20',lt:'12-09 21:44',")], D + ": 1,633 pcs / 4,226 CBM in her last day — COMPLETED 20:00, LEFT THE BERTH 22:20 ON 7 DEC · 11,269 pcs / 29,158 CBM · 3 days 8 hours at the berth, two days inside her list ETC. " + SN + ": RT SHIFT 22:00 · Capt Goel · 112½–124¼ → OTB. " + L + ": she is back on the waiting sheet for salt 31,000 MT — ready 8 Dec 01:25 · GEN 24 · agent BS Shg.")
vedit("{b:'13',n:'HTK Fortune',", [("p:[112.5,124.25],", "nm:17250,p:[112.5,124.25],"), ("f:'12-07 19:15',t:'12-09 02:00',est:1,", "f:'12-07 23:48',t:'12-09 22:23',")], L + ": SAAGAR · MADE FAST 7 DEC 23:48, commenced 01:15 on 8 Dec · norm 17,250 · ETC 9 DEC 22:23. " + D + ": 4,700 MT in her first 5¾ hours on 4 hooks (about 19,600 a day; stevedore Mihir); 27,350 left → about " + eta(27350, 19600) + " at that pace. " + SN + ": IN 21:30 · Capt Yadav.")
vedit("{b:'9',n:'Blue Cecil',", [("t:'12-07 23:30',", "t:'12-07 23:45',")], D + ": COMPLETED 18:45, LEFT THE BERTH 23:45 on 7 Dec — 12,209 pcs / 30,272 CBM · three days at the berth.")
vedit("{b:'9',n:'Cleantec',", [("f:'12-08 01:00',t:'12-11 01:00',est:1,", "f:'12-08 03:40',t:'12-11 03:00',est:1,")], L + ": GFPL · CJ-9 · 69–76¾ · MADE FAST 8 DEC 03:40, commenced 05:30 · no norm, no ETC. " + D + ": 397 pcs / 117 CBM in the first hour and a half on 4 hooks; 28,749 CBM left. " + SN + ": IN on completion · Capt Goel.")
vedit("{b:'10',n:'Seagautam',", [("f:'12-07 15:00',t:'12-08 15:00',est:1,", "f:'12-07 16:35',t:'12-08 07:30',")], D + ": MADE FAST 16:35, commenced 19:30 on 7 Dec, COMPLETED 04:30 on 8 Dec — 6,200 MT. " + SM + ": OUT 07:30 · Capt Pankaj → HAJ ABDALLAH T.")
vedit("{b:'14',n:'Patmos John',", [("t:'12-07 13:00',lt:'12-07 23:14',", "t:'12-07 14:00',lt:'12-07 23:14',")], D + ": COMPLETED 11:00, LEFT THE BERTH 14:00 on 7 Dec — 54,850 MT.")
vedit("{b:'14',n:'Yangtze Alpha',", [("f:'12-07 14:30',t:'12-09 00:00',est:1,", "f:'12-07 15:20',t:'12-09 02:27',")], L + ": HP · MADE FAST 7 Dec 15:20, commenced 18:35 · norm 40,000 · ETC 9 DEC 02:27. " + D + ": 25,532 MT in her first 12½ hours on 15 hooks — salt 20,664 + stone chips 9,000 left → about " + eta(29664, 49000) + " at that pace.")
vedit("{b:'15',n:'Boa',", [("t:'12-08 07:00',lt:'12-08 02:10',", "t:'12-08 12:00',lt:'12-08 02:10',")], SD + ": RT OUT 12:00 on 8 Dec · Capt Rawat. " + D + ": 28,500 MT in her last day — COMPLETED 02:10 on 8 Dec, on her ETC · 57,100 MT.")
vedit("{b:'15',n:'Century Zhengzhou',", [("f:'12-08 08:30',t:'12-10 09:30',est:1,", "f:'12-08 13:30',t:'12-10 14:30',est:1,")], SM + ": IN 10:45 · Capt Pankaj (first issue 10:15) — behind Boa (RT OUT 12:00 on the day sheet) → alongside about 13:30, est. " + L + ": \"GOV (30K) B'TODAY\" · norm 30,000.")
vedit("{b:'4',n:'Glimlit',", [("t:'12-08 13:00',lt:'12-08 04:09',", "t:'12-08 16:00',lt:'12-08 04:09',")], SD + ": RT OUT 16:00 on 8 Dec · Capt Madaan (the morning sheet had 13:00) — twelve hours past her list ETC. " + D + ": 6,019 MT in 24 h on 17 hooks — rice 3,874 + lentils 90 left at 07:00 → about " + eta(3964, 6019) + " at this rate: she finishes her cargo.")
vedit("{b:'4',n:'Lem Gladiolus',", [("f:'12-08 14:30',t:'12-10 08:30',est:1,", "f:'12-08 17:30',t:'12-10 11:30',est:1,")], SD + ": IN on completion · Capt Rawat · OTB → 22¼–31, behind Glimlit (RT OUT 16:00) → alongside about 17:30, est. " + L + ": COASTAL · \"B'TODAY\" · norm 30,000.")
vedit("{b:'7',n:'Magda P',", [], D + ": 10,845 MT in 24 h on 9 hooks — 26,583 off, 1,173 left. " + L + ": she then goes to TT-4 \"B'TODAY\" for DAP 26,986 MT (this is the \"shifting to TT-04\" remark of programme 08.12 — it was hers, not Eternal Stars').")
vedit("{b:'8',n:'Eternal Stars',", [], D + ": 51,000 MT IN 24 H on 15 hooks — 59,644 loaded, 12,356 left at 07:00 on 8 Dec → about " + eta(12356, 51000) + " at this rate · \"transhipment cargo Cape Diversity / Cape Venture / Ian M\". CORRECTION: the TT-04 remark on programme 08.12 was Magda P's; Eternal Stars simply was not declared at the meeting of 7 Dec.")
vedit("{b:'16',n:'Dariya Priya',", [], D + ": 23,103 pcs / 6,460 CBM in 24 h on 12 hooks — 42,577 CBM off, ONLY 2,391 LEFT at 07:00 on 8 Dec → about " + eta(2391, 6460) + " at this rate, two days inside her list ETC.")
vedit("{b:'15A',n:'Katerina K',", [], D + ": soya bean meal 7,600 MT in 24 h on 12 hooks — 15,900 loaded, 4,700 left → about " + eta(4700, 7600) + "; J-bags 1,083 MT still to load (no hook on them).")
vedit("{b:'1',n:'Fortunelit',", [], D + ": 3,575 MT in 24 h on 10 hooks — 2,369 left → about " + eta(2369, 3575) + " at this rate, a day and a half inside her list ETC (10 Dec 08:46).")
vedit("{b:'6',n:'Sohar',", [], D + ": 13,542 MT in 24 h on 12 hooks — 14,627 off, 38,573 left → about " + eta(38573, 13542) + " at this rate; list ETC 13 Dec 16:41.")
vedit("{b:'5',n:'Deniz ID',", [], D + ": 2,805 MT in 24 h on 12 hooks — 12,707 left → about " + eta(12707, 2805) + " at this rate.")
vedit("{b:'2',n:'Porto Fiscardo',", [], D + ": 6,896 MT in 24 h on 12 hooks — 9,785 loaded, 40,215 left.")
NV = " {b:'10',n:'Haj Abdallah T',p:[79.75,84],c:'Rice bags',q:7700,u:'MT',cat:'PPP',f:'12-08 09:00',t:'12-11 09:00',est:1,note:'" + q(L + ": GFPL · at CJ-10 \"B'TODAY\" · 79¾–84 · rice bags 7,700 MT EXP · 98 m · ready 7 Dec 11:00 · agent DBC. " + SM + ": IN 06:00 · Capt Sud — behind Seagautam (OUT 07:30) → alongside about 09:00, est; about three days, est.") + "'},"
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + NV + "\n" + B.s[b + 1:]
a = B.s.index("Object.assign(LOA,{'Seagautam':109.8,"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'Haj Abdallah T':98.17});Object.assign(PROG_SAIL_ADD=[],[]); // list 08.12" + B.s[b:]
B.s = B.s.replace("Object.assign(PROG_SAIL_ADD=[],[]); // list 08.12", " // list 08.12")
# ---- timber: CD Glory and Blue Cecil completed
def cut(prefix):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('CUT %s %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); B.s = B.s[:a] + B.s[b + 1:]
cut('CD Glory'); cut('Blue Cecil')
DONE = [
 "{n:'CD Glory',cbm:29158,pcs:11269,from:'Malaysia',c:'Hardwood logs',ag:'Mihir & Company',berth:'13',pri:'SAAGAR',nor:'11-15 06:42',mf:'12-04 12:30',comm:'12-04 14:10',done:'12-07 20:00',out:'12-07 22:20',note:'" + q("OURS · stevedore Mihir & Co · DPA out-turn 29,158 CBM / 11,269 pcs · best day 11,884 (DPR 06.12) · 2 days inside her list ETC (9 Dec 21:44) · waited 19 days from reporting · programmed for CJ-5, berthed at CJ-13 · back on the list for salt 31,000 MT") + "'},",
 "{n:'Blue Cecil',cbm:30272,pcs:12209,from:'Malaysia',c:'Timber logs',ag:'Synergy',berth:'9',pri:'GFPL berth',nor:'12-02 21:00',mf:'12-04 20:30',comm:'12-04 23:10',done:'12-07 18:45',out:'12-07 23:45',note:'" + q("stevedore GFPL · DPA out-turn 30,272 CBM / 12,209 pcs · best day 11,767 (DPR 07.12) · no list ETC · berthed two days after arrival at the GFPL berth, outside the priority places") + "'},"]
a = B.s.index(" done:[\n {n:'AG Varvara',"); B.s = B.s[:a] + " done:[\n " + "\n ".join(DONE) + "\n" + B.s[a + len(" done:[\n"):]
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Cleantec', [], L + ": AT CJ-9 (GFPL) · MADE FAST 8 DEC 03:40, commenced 05:30 · " + D + ": 117 CBM in the first hour and a half; 28,749 left")
tl('Dariya Priya', [], D + ": 6,460 CBM in 24 h; 42,577 off, 2,391 LEFT → done about 16:00 on 8 Dec")
tl('African Tiger', [], L + ": SGR 1 · 6.5K/8K 1 · GEN 5 — first for Dariya Priya's place")
tl('Paiwan Ace', [], L + ": SGR 2 · 6.5K/8K 2 · GEN 7")
tl('African Pheasant', [], L + ": SGR 3 · 6.5K/8K 3 · GEN 8")
tl('Spica Eternity', [], D + ": 547 CBM at midstream in 24 h; 32,840 left · " + L + ": SGR 7 · GEN 17")
tl('Sarocha Naree', [], L + ": ON THE WAITING SHEET · HP 3 · SGR 8 · 6.5K/8K 9 · GEN 21")
B.rep("upto:'8 Dec 1800 — programme 08.12; berth facts from list 07.12 (revised) and DPR 07.12',", "upto:'8 Dec 1800 — programme 08.12; berth facts from list 08.12 and DPR 08.12',")
MVN = [[SD + ' + ' + SM + ' — cargo berths', [
 ['12:00', 'OUT', 'Boa', 'CJ-15 · 141¾–155 → OTB', 'Rawat', '12-08 12:00', 'RT'],
 ['10:45', 'IN', 'Century Zhengzhou', 'OTB → CJ-15 · 141½–155¼', 'Pankaj', '12-08 13:30', 'Govt (30K) — behind Boa, est'],
 ['16:00', 'OUT', 'Glimlit', 'CJ-4 · 23½–31 → OTB', 'Madaan', '12-08 16:00', 'RT · the morning sheet had 13:00'],
 ['o/c', 'IN', 'Lem Gladiolus', 'OTB → CJ-4 · 22¼–31', 'Rawat', '12-08 17:30', 'Coastal (30K) — est'],
 ['07:30', 'OUT', 'Seagautam', 'CJ-10 · 79½–84½ → OTB', 'Pankaj', '12-08 07:30', 'speed 6 knots'],
 ['06:00', 'IN', 'Haj Abdallah T', 'OTB → CJ-10 · 79¾–84', 'Sud', '12-08 09:00', 'GFPL berth — est'],
 ['07:45', 'IN', 'Arrabbiata', 'OTB → OJ-8', 'Sud', '12-08 07:45', 'rice vessel at oil jetty 8'],
 ['o/c', 'OUT', 'Tina', 'CJ-12 · 103–108¼ → OTB', 'Rawat', '12-08 13:00', 'container']]],
 [SN + ' — cargo berths', [
 ['22:00', 'SHIFT', 'CD Glory', 'CJ-13 · 112½–124¼ → OTB', 'Goel', '12-07 22:20', 'RT · OURS · completed 20:00'],
 ['21:30', 'IN', 'HTK Fortune', 'OTB → CJ-13 · 112½–124¼', 'Yadav', '12-07 23:48', 'OURS · SAAGAR · made fast 23:48 (list)'],
 ['23:30', 'SHIFT', 'Blue Cecil', 'CJ-9 · 69–76¾ → OTB', 'Yadav', '12-07 23:45', ''],
 ['o/c', 'IN', 'Cleantec', 'OTB → CJ-9 · 69–76¾', 'Goel', '12-08 03:40', 'OURS · made fast 03:40 (list)'],
 ['01:13', 'OUT', 'Nixin 86', 'CJ-11 · 88–94½ → OTB', 'Goel', '12-08 01:13', 'container'],
 ['o/c', 'IN', 'DP World Thamirabarani', 'OTB → CJ-11 · 88–94½', 'Yadav', '12-08 02:25', 'container']]]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN[0]) + ",\n " + js(MVN[1]) + ",\n")
exec(open('/home/claude/work/seg114_dpr.py').read())
# ---- our vessels
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '8 Dec 10:12 · list 08.12 + DPR 08.12, before the meeting (board v318)'
add('CD Glory', T, '12-04 12:30', '13', 'SAILED FROM CJ-13 — completed 7 Dec 20:00, left 22:20', 'DPR 08.12: 29,158 CBM / 11,269 pcs in 3 days 8 hours, two days inside her list ETC. She is back on the waiting sheet to load 31,000 MT of salt (ready 8 Dec 01:25 · GEN 24 · agent BS Shg).')
add('HTK Fortune', T, '12-07 23:48', '13', 'AT CJ-13 — made fast 7 Dec 23:48 · norm 17,250 · list ETC 9 Dec 22:23', 'DPR 08.12: 4,700 MT in the first 5¾ hours (about 19,600 a day); 27,350 left — about 9 Dec 16:30 at that pace, 9 Dec 22:23 on the list. The board\'s call for today takes her as NOT declared at this meeting (her ETC falls after the window closes at 18:00 on 9 Dec).')
add('Cleantec', T, '12-08 03:40', '9', 'AT CJ-9 (GFPL) — made fast 8 Dec 03:40, commenced 05:30', 'No norm and no ETC on the list. Blue Cecil discharged 30,272 CBM here in three days; at that rate about 11 Dec.')
add('Paiwan Ace', T, None, None, 'WAITING — SGR 2 · 6.5K/8K 2 · GEN 7 · not in today\'s call', 'African Tiger is ahead of her in both lines and takes the SAAGAR place Dariya Priya leaves today. Her next openings: the SAAGAR place African Tiger\'s turn frees (not before about 14 Dec), the 6.5K place (Porto Fiscardo, list ETC 14 Dec 10:26), or the GFPL berths CJ-9 / CJ-10, where Cleantec (about 11 Dec) and Haj Abdallah T are working.')
a = B.s.index("const OPTS={'Paiwan Ace':{fixed:[],"); e = B.s.index("]}};", a) + 4
B.s = B.s[:a] + ("const OPTS={'Paiwan Ace':{fixed:[],\n routes:[{label:'SAAGAR',only:'SAAGAR',rk:{SAAGAR:2},note:'SGR 2 (list 08.12) behind African Tiger, who takes the place Dariya Priya leaves today.'},\n"
  "  {label:'6.5K / 8K',only:'8K',rk:{'8K':2},note:'6.5K / 8K 2 (list 08.12) behind African Tiger. Porto Fiscardo holds the place till 14 Dec.'},\n"
  "  {label:'General · by seniority',only:'GEN',rk:{GEN:7},note:'GEN 7 (list 08.12).'}]},\n"
  " 'PVT Aroma':{fixed:[],\n routes:[{label:'SAAGAR (bulk)',only:'SAAGAR',rk:{SAAGAR:10},note:'SGR 10 (list 08.12) · ready 8 Dec 23:54 · salt, needs CJ-13 to 16. The SAAGAR bulk place is HTK Fortune\\'s till about 9 Dec 22:23; UM Ehime (coal, SGR 9) is the only bulk vessel ahead of her in the line.'},\n"
  "  {label:'24 hours',only:'24H',rk:{'24H':2},note:'24H 2 (list 08.12) behind Sea Aascend; Kerem holds the place till about 9 Dec 19:00.'},\n"
  "  {label:'General · by seniority',only:'GEN',rk:{GEN:23},note:'GEN 23 (list 08.12).'}]}};") + B.s[e:]
a = B.s.index("\n 'Paiwan Ace':[\n"); e = B.s.index("\n ]", a) + 3
B.s = B.s[:e] + ",\n 'PVT Aroma':[\n  {d:'" + q(T) + "',exp:null,b:null,slot:'" + q("WAITING — ready 8 Dec 23:54 · SGR 10 · 24H 2 · GEN 23") + "',why:'" + q("Salt 26,000 MT, draft 10 m, berths 13 to 16. Not in today's call — she is not ready until tonight. Next meeting: the SAAGAR bulk place when HTK Fortune finishes (UM Ehime, coal, is SGR 9 and may take an HP berth today), or the 24-hours place after Kerem.") + "'}\n ]" + B.s[e:]
B.rep("const NOW=h('12-07 13:52');", "const NOW=h('12-08 10:09');")
B.rep("const HZ=h('12-11 02:00'); let HZRUN=HZ; const OPT_HZ=h('12-18 14:00');", "const HZ=h('12-11 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-19 10:00');")
B.rep('<i>List</i><b>07.12 (revised)</b>', '<i>List</i><b>08.12</b>'); B.rep("<i>DPR</i><b>07.12</b>", "<i>DPR</i><b>08.12</b>")
B.rep('<i>Signals to</i><b>7 Dec day sheet (amended 0744)</b>', '<i>Signals to</i><b>8 Dec day sheet (disp 0856)</b>')
B.rep("berthing list 07.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 08.12 ·", "berthing list 08.12 (no list came for 22.11, 24.11 or 06.12) · programme 08.12 ·")
B.rep("const BOARD_SRC='programme 08.12 (meeting of 7 Dec) · list 07.12 as revised after the meeting · DPR 07.12 (0700) · ", "const BOARD_SRC='list 08.12 · DPR 08.12 (0700) · HM signals 7 Dec night (disp 2215), 8 Dec morning (disp 2130, amended 0610) and 8 Dec day (disp 0856) · programme 08.12 (meeting of 7 Dec) · ")
B.save(); print('saved 114b')
