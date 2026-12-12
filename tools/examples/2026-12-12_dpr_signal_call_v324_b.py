#!/usr/bin/env python3
# apply120b — v324 (Mihir 12 Dec 11:24, no text, BEFORE the meeting): LIST 12.12 + DPR 12.12 + HM morning signal for 12 Dec (disp 22:00 on 11 Dec). Call sent 11:27. On the untrimmed v323.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 12.12'); q = B.q
BASE = DT.datetime(2026, 12, 12, 7, 0)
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
D = 'DPR 12.12'; L = 'LIST 12.12'; P = 'PROGRAMME 12.12'; S1 = 'HM MORNING SIGNAL for 12 Dec, amendment (disp 22:00 on 11 Dec)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]

def vrow(prefix, nth, subs, note):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1):
        idx = B.s.index(k, idx + 1)
    a = idx + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# rows are stored newest first: [0] = the programmed panels, [1] = where she lay before the move
vrow("{b:'3',n:'Royal O',", 0, [("f:'12-12 04:00',t:'12-17 21:00',est:1,", "f:'12-12 04:00',t:'12-18 00:45',est:1,")], L + ": at 15½–22½ (\"S1 17¾–24¾\") · norm 3,450 · ETC 18 DEC 00:45. " + D + ": 514 MT in her first night on 9 hooks; 20,914 left.")
vrow("{b:'3',n:'Royal O',", 1, [("f:'12-11 16:30',t:'12-12 04:00',est:1,", "f:'12-11 17:42',t:'12-12 04:00',est:1,")], L + ": MADE FAST 11 DEC 17:42, commenced 22:15.")
vrow("{b:'4',n:'Lady Naeima',", 0, [], L + ": at 23½–29½ (\"S1, W1, S2 25¾–31¾\") · ETC 13 DEC 19:03. " + D + ": 2,989 MT in 24 h on 12 hooks — 9,913 loaded, 5,087 left → about " + eta(5087, 2989) + " at this rate.")
vrow("{b:'5',n:'Deniz ID',", 0, [("t:'12-12 03:00',lt:'12-12 00:58',", "t:'12-12 03:40',lt:'12-12 00:58',")], D + ": COMPLETED 23:40 on 11 Dec, LEFT THE BERTH 03:40 on 12 Dec — 25,500 MT.")
vrow("{b:'15A',n:'African Pheasant',", 0, [("t:'12-12 04:30',lt:'12-22 14:47',est:1,", "t:'12-12 02:30',lt:'12-22 14:47',")], D + ": work stopped 01:00, LEFT CJ-15A 02:30 on 12 Dec (shift to CJ-5) — 12,150 pcs / 3,521 CBM off in 17 hours.")
vrow("{b:'5',n:'African Pheasant',", 0, [("f:'12-12 06:00',t:'12-22 14:47',est:1,", "f:'12-12 04:20',t:'12-22 14:47',")], D + ": RE-MADE FAST AT CJ-5 04:20, recommenced 06:30 on 12 Dec · 41,779 CBM left. " + L + ": priority \"SR. NO. 07\" · 30½–39¼ · \"S1 161½–173\" · ETC 22 DEC 14:47.")
vrow("{b:'2',n:'Porto Fiscardo',", 0, [("t:'12-12 06:30',lt:'12-14 10:26',est:1,", "t:'12-12 01:35',lt:'12-14 10:26',")], D + ": work stopped 00:30, LEFT CJ-2 01:35 on 12 Dec (shifted to CJ-15A). CJ-2 IS VACANT FROM THAT HOUR.")
vrow("{b:'15A',n:'Porto Fiscardo',", 0, [("f:'12-12 08:00',t:'12-14 10:26',est:1,", "f:'12-12 03:00',t:'12-14 10:26',")], D + ": RE-MADE FAST AT CJ-15A 03:00 on 12 Dec · 5,386 MT in the day — 37,225 loaded, 12,775 left → about " + eta(12775, 5386) + " at this rate; list ETC 14 DEC 10:26.")
vrow("{b:'6',n:'Star Unity',", 0, [("f:'12-12 14:30',t:'12-20 19:00',est:1,", "f:'12-12 11:00',t:'12-19 15:04',est:1,")], S1 + ": WARP 11:00 on 12 Dec · Capt Sandeep · 41¼–49½ → 40¼–48¼ (the programme printed 48½). " + L + ": OTHERS · \"SPACE A/C\" · norm 4,025 · ETC 19 DEC 15:04.")
vrow("{b:'6',n:'Star Unity',", 1, [("f:'12-11 15:30',t:'12-12 14:30',est:1,", "f:'12-11 16:50',t:'12-12 11:00',")], D + ": left the outer anchorage 12:10, RE-MADE FAST 16:50, recommenced 19:35 on 11 Dec · 599 MT in the night; 11,030 loaded in all, 30,970 left.")
vrow("{b:'7',n:'Arcadia',", 0, [("t:'12-12 14:15',", "t:'12-12 23:30',lt:'12-12 14:15',est:1,")], D + ": 28,700 MT in 24 h on 18 hooks — 39,400 off, 17,530 LEFT AT 07:00 → about " + eta(17530, 28700) + " at this rate: the programmed 14:15 will not be met; out about 23:30 on 12 Dec, est.")
vrow("{b:'7',n:'Ulsan',", 0, [("nm:8050,", "nm:11500,"), ("f:'12-12 16:00',t:'12-17 16:00',est:1,", "f:'12-13 01:00',t:'12-16 13:00',est:1,")], L + ": GOV · CJ-7 · 49¾–57 · \"B'TODAY\" · NORM 11,500. Arcadia has 17,530 MT left at 07:00 → Ulsan alongside about 01:00 on 13 Dec, est; 40,000 MT at 11,500 a day → about 16 Dec 13:00, est.")
vrow("{b:'8',n:'UM Ehime',", 0, [("t:'12-12 16:07',", "t:'12-13 05:00',lt:'12-12 16:07',est:1,")], D + ": 30,827 MT in 24 h on 12 hooks — 51,449 off, 25,421 LEFT AT 07:00 → about " + eta(25421, 30827) + " at this rate: past her list ETC (12 Dec 16:07); out about 05:00 on 13 Dec, est.")
vrow("{b:'9',n:'Cleantec',", 0, [], D + ": 23,597 pcs / 7,011 CBM in 24 h on 12 hooks — 28,208 off, 658 CBM LEFT AT 07:00 → completed about " + eta(658, 7011) + "; programme: out 15:30.")
vrow("{b:'10',n:'Haj Abdallah T',", 0, [("t:'12-14 23:00',est:1,", "t:'12-14 16:00',est:1,")], D + ": 1,077 MT in 24 h on 3 hooks — rice 1,311 + lentils 1,250 left → about " + eta(2561, 1077) + " at this rate.")
vrow("{b:'13',n:'Paiwan Ace',", 0, [], D + ": 27,680 pcs / 9,253 CBM IN 24 H on 12 hooks (stevedore Mihir) — 18,423 off, 18,482 left → about " + eta(18482, 9253) + " at this rate, four and a half days inside her list ETC (19 Dec 00:10).")
vrow("{b:'14',n:'Kang Qi Fu Hua',", 0, [("t:'12-14 02:00',est:1,", "t:'12-14 12:00',est:1,")], D + ": blades 47 pcs / 1,022 MT discharged, frames 26 pcs / 59 MT loaded on 6 hooks — blades 37 pcs / 890 MT left (about " + eta(890, 1022) + "), frames 245 pcs / 561 MT still to load; out about 14 Dec, est.")
vrow("{b:'15',n:'Blue Cecil (salt, next call)',", 0, [("t:'12-11 17:30',lt:'12-11 18:21',", "t:'12-11 17:20',lt:'12-11 18:21',")], D + ": COMPLETED 15:20, LEFT THE BERTH 17:20 on 11 Dec — 30,830 MT in 23 hours of work.")
vrow("{b:'15',n:'Seagautam',", 0, [("f:'12-11 19:00',t:'12-12 15:00',est:1,", "f:'12-11 19:36',t:'12-12 09:00',")], S1 + ": OUT 09:00 on 12 Dec · Capt Sachin · \"speed 6.0 kts\" · 144¼–152 → OTB → PVT AROMA IN on completion. " + L + " / " + D + ": MADE FAST 11 DEC 19:36, commenced 20:30, COMPLETED 05:00 on 12 Dec — 2,500 MT.")
vrow("{b:'15',n:'PVT Aroma',", 0, [("f:'12-12 16:30',t:'12-13 19:30',est:1,", "f:'12-12 10:30',t:'12-13 13:30',est:1,")], S1 + ": IN on completion · Capt Sachin · OTB → 142–154¼, behind Sea Gautam (OUT 09:00) → alongside about 10:30 on 12 Dec, est — six hours ahead of the programme. " + L + ": GOV · CJ-15 · \"B'TODAY GOV (25K)\" · norm 25,000. " + D + ": \"BERTHING TODAY\" · stevedore Mihir & Co. 26,000 MT at 25,000 a day → about 13 Dec 13:30, est.")
vrow("{b:'16',n:'African Tiger',", 0, [], D + ": 26,169 pcs / 9,109 CBM in 24 h on 12 hooks — 22,345 off, 13,983 left → about " + eta(13983, 9109) + " at this rate, four days inside her list ETC (18 Dec 02:28).")
vrow("{b:'1',n:'Arrabbiata',", 0, [], D + ": rice 4,943 + sugar 1,399 MT in 24 h on 14 hooks — 18,157 loaded, 15,953 left → about " + eta(15953, 6342) + " at this rate; list ETC 14 Dec 15:50.")
vrow("{b:'9',n:'Coral Bay',", 0, [], L + ": GFPL · CJ-9 · 69–74 · \"B'TODAY\" — behind Cleantec (out 15:30).")
B.rep("const PROG_SAIL=new Set(['Deniz ID','Cleantec','Seagautam',", "const PROG_SAIL=new Set(['UM Ehime','Arcadia','Deniz ID','Cleantec','Seagautam',")
ML = {'d': '12-12', 'at': '12-12 11:27', 'basis': 'list 12.12 + DPR 12.12 + HM morning signal for 12 Dec — sent to Mihir at 11:27, before the meeting; the board\'s judgment on top of the engine', 'prog': '',
      'call': [['Mondial Cosmos', '8'], ['Lanna Naree (reload)', '2'], ['Bao Nice', '15']], 'got': [],
      'note': "CALL SENT 11:27: MONDIAL COSMOS → CJ-8 (HP 1, behind UM Ehime — 25,421 MT left, out early on 13 Dec) · LANNA NAREE → CJ-2 (vacant since 01:35; 6.5K 1, asked CJ-01 to 04) · BAO NICE → CJ-15 behind PVT Aroma on the 30K quote (weakest of the three: her readiness is 16:00 today). DECLARE: UM Ehime, PVT Aroma (13 Dec about 14:00–15:00); Arcadia overruns to the night of 12 Dec. NOT: Lady Naeima, Kang Qi Fu Hua, Haj Abdallah T. HP: Mondial Cosmos through the HP line; Bao Nice (HP \"Y\") expected on the 30K quote. No decline. Amyntor (24H 1, CJ-7 & 8) not today. NOT IN THE SENT CALL: African Tiger finishes about 13 Dec 19:50 at the DPR rate — if she is declared, CJ-16 goes to the SAAGAR line (Erna Oldendorff, SGR 1). To be scored against programme 13.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
MVN = [S1 + ' — moves of 12 Dec', [
 ['09:00', 'OUT', 'Seagautam', 'CJ-15 · 144¼–152 → OTB', 'Sachin', '12-12 09:00', 'limestone · completed 05:00 · "speed 6.0 kts"'],
 ['o/c', 'IN', 'PVT Aroma', 'OTB → CJ-15 · 142–154¼', 'Sachin', '12-12 10:30', 'SALT · ours · GOV (25K) — est'],
 ['11:00', 'WARP', 'Star Unity', 'CJ-6 · 41¼–49½ → 40¼–48¼', 'Sandeep', '12-12 11:00', ''],
 ['09:20', 'OUT', 'YC Pansy', 'OJ-1 → OTB', 'Nandy', '12-12 09:20', 'RT · CPO · completed 05:20'],
 ['o/c', 'IN', 'LPG/C Waasmunster', 'OTB → OJ-1', 'Nandy', '12-12 10:45', 'flood · priority berthing — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
# the 11:15 sheet of 11 Dec: real hours from the list and DPR
B.rep("['o/c','IN','Star Unity','OTB → CJ-6 · 41¼–49½','Sud','12-11 15:30','\"space a/c\" — est']", "['o/c','IN','Star Unity','OTB → CJ-6 · 41¼–49½','Sud','12-11 16:50','\"space a/c\" · made fast 16:50']")
B.rep("['o/c','IN','Royal O','OTB → CJ-3 · 17¾–24¾','Madaan','12-11 16:30','General — est']", "['o/c','IN','Royal O','OTB → CJ-3 · 17¾–24¾','Madaan','12-11 17:42','General · made fast 17:42']")
B.rep("['17:30','OUT','Blue Cecil','CJ-15 · 142–154½ → OTB','Sud','12-11 17:30','RT · salt']", "['17:30','OUT','Blue Cecil','CJ-15 · 142–154½ → OTB','Sud','12-11 17:20','RT · salt · left 17:20']")
B.rep("['o/c','IN','Seagautam','OTB → CJ-15 · 144¼–152','Rawat','12-11 19:00','limestone · Coastal · \"6.0 knot speed\" — est']", "['o/c','IN','Seagautam','OTB → CJ-15 · 144¼–152','Rawat','12-11 19:36','limestone · Coastal · made fast 19:36']")
exec(open('/home/claude/work/seg120_dpr.py').read())
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('African Pheasant', [], D + ": shifted CJ-15A → CJ-5 on the night (left 02:30, re-made fast 04:20, recommenced 06:30 on 12 Dec) · 3,521 CBM off, 41,779 left")
tl('Paiwan Ace', [], D + ": 9,253 CBM in 24 h; 18,423 off, 18,482 left → about " + eta(18482, 9253))
tl('African Tiger', [], D + ": 9,109 CBM in 24 h; 22,345 off, 13,983 left → about " + eta(13983, 9109))
tl('Cleantec', [], D + ": 7,011 CBM in 24 h; 28,208 off, 658 left at 07:00 — out 15:30 on 12 Dec (programme)")
tl('Erna Oldendorff', [], L + ": SGR 1 · GEN 5")
tl('Paiwan Wisdom', [], L + ": SGR 2 · 6.5K/8K 4 · GEN 8")
tl('Team Bravo', [], L + ": SGR 3 · 6.5K/8K 6 · GEN 11")
tl('Spica Eternity', [], D + ": 3,660 CBM at the bunder and midstream in 24 h; 24,708 left · " + L + ": SGR 4 · GEN 15")
tl('Sarocha Naree', [], L + ": SGR 5 · 6.5K/8K 8 · GEN 17")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from list 12.12 and DPR 12.12',", ln); assert 'DPR 12.12' in ln
B.s = B.s[:a] + ln + B.s[e:]
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '12 Dec 11:24 · list 12.12 + DPR 12.12 + HM morning signal, before the meeting (board v324)'
add('PVT Aroma', T, '12-12 10:30', '15', 'BERTHING — CJ-15 · 142–154¼ · GOV (25K) · in on completion behind Sea Gautam (out 09:00)', 'The harbour master\'s morning signal brings her in right behind Sea Gautam at 09:00 — about six hours ahead of the programme. 26,000 MT at 25,000 a day: about 13 Dec 13:30, est. Bao Nice (salt 51,048 MT, ready 12 Dec 16:00) is the likely follower.')
add('Cleantec', T, '12-08 03:40', '9', 'FINISHING — 658 CBM left at 07:00 · out 15:30 (programme 12.12)', 'DPR 12.12: 7,011 CBM in 24 hours; 28,208 off. Completed about 09:15 at that rate. Coral Bay follows at CJ-9.')
add('Paiwan Ace', T, '12-09 16:45', '13', 'AT CJ-13 — 9,253 CBM in 24 h · about 14 Dec 06:55 at this rate (list ETC 19 Dec 00:10)', 'DPR 12.12: 27,680 pcs / 9,253 CBM in 24 hours on 12 hooks; 18,423 off, 18,482 left — half the cargo is out in two and a half days.')
B.rep("const NOW=h('12-11 17:01');", "const NOW=h('12-12 11:24');")
B.rep("const HZ=h('12-15 05:00'); let HZRUN=HZ; const OPT_HZ=h('12-22 17:00');", "const HZ=h('12-15 23:00'); let HZRUN=HZ; const OPT_HZ=h('12-23 11:00');")
B.rep('<i>List</i><b>11.12 (revised)</b>', '<i>List</i><b>12.12</b>'); B.rep("<i>DPR</i><b>11.12</b>", "<i>DPR</i><b>12.12</b>")
B.rep('<i>Signals to</i><b>11 Dec day sheet (amended 1115)</b>', '<i>Signals to</i><b>12 Dec morning signal (disp 2200 on 11 Dec)</b>')
B.rep("berthing list 11.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 12.12 ·", "berthing list 12.12 (no list came for 22.11, 24.11 or 06.12) · programme 12.12 ·")
B.rep("const BOARD_SRC='programme 12.12 (meeting of 11 Dec) · list 11.12 as revised after the meeting · DPR 11.12 (0700) · ", "const BOARD_SRC='list 12.12 (0700) · DPR 12.12 (0700) · HM morning signal for 12 Dec (disp 2200 on 11 Dec) · programme 12.12 (meeting of 11 Dec) · list 11.12 as revised after the meeting · DPR 11.12 (0700) · ")
B.save(); print('saved 120b')
