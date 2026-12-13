#!/usr/bin/env python3
# apply123 — v327 (Mihir 13 Dec 22:41, no text, after the meeting): PROGRAMME 14.12 + DPR 13.12 + HM signal sheets 13 Dec (disp 13:25, amended to 15:05; and disp 16:40, amended 19:30). No list 13.12 came; no call was sent. On the untrimmed v326.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 14.12'); q = B.q
BASE = DT.datetime(2026, 12, 13, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d Dec %02d:%02d' % (t.day, t.hour, t.minute)
D = 'DPR 13.12'; P = 'PROGRAMME 14.12'; S1 = 'HM SIGNAL 13 Dec day sheet (disp 13:25, amended to 15:05)'; S2 = 'HM SIGNAL 13 Dec night sheet (disp 16:40, amended 19:30)'
def vrow(prefix, nth, subs, note):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1): idx = B.s.index(k, idx + 1)
    a = idx + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))
vrow("{b:'1',n:'Arrabbiata',", 0, [("t:'12-14 15:50',", "t:'12-13 05:30',lt:'12-14 15:50',")], D + ": work stopped 04:15, LEFT CJ-1 05:30 on 13 Dec, \"shifted to CJ No. 2\" (re-made fast 06:45).")
vrow("{b:'3',n:'Royal O',", 0, [("p:[14.5,21.5]", "p:[12.5,19.5]")], P + ": \"SHIFTING AT PANELS\" → 12½–19½ (two panels north; with Arrabbiata at 3½–11½ this opens 20½–28½ for Lanna Naree). The hour is not on a signal sheet yet. " + D + ": 2,641 MT in 24 h on 14 hooks — 3,155 loaded, 18,273 left.")
vrow("{b:'4',n:'Lady Naeima',", 0, [("t:'12-13 19:03',", "t:'12-13 17:55',lt:'12-13 19:03',")], P + ": OUT 13 DEC 17:55 · draft 8.5 m → LANNA NAREE (GEN) at 20½–28½. " + D + ": 2,369 MT in 24 h on 12 hooks — 12,282 loaded, 2,718 left at 07:00.")
vrow("{b:'5',n:'African Pheasant',", 0, [], D + ": 12,137 pcs / 3,517 CBM in 24 h on 12 hooks — 7,038 off, 38,262 left → about " + eta(38262, 3517) + " at this rate; list ETC 22 Dec 14:47.")
vrow("{b:'6',n:'Star Unity',", 0, [], D + ": 2,502 MT in 24 h on 12 hooks — 13,532 loaded, 28,468 left; list ETC 19 Dec 15:04.")
vrow("{b:'7',n:'Arcadia',", 0, [("t:'12-13 02:30',lt:'12-12 14:15',", "t:'12-13 03:20',lt:'12-12 14:15',")], D + ": COMPLETED 00:40, LEFT THE BERTH 03:20 on 13 Dec — 56,930 MT.")
vrow("{b:'7',n:'Ulsan',", 0, [("f:'12-13 04:00',t:'12-16 16:00',est:1,", "f:'12-13 05:30',t:'12-16 19:15',est:1,")], D + ": MADE FAST 05:30, commenced 07:45 on 13 Dec · 40,000 MT at 11,500 a day → about 16 Dec 19:15, est.")
vrow("{b:'8',n:'UM Ehime',", 0, [("t:'12-13 09:00',lt:'12-12 16:07',", "t:'12-13 16:30',lt:'12-12 16:07',")], S1 + ": OUT 16:30 on 13 Dec · Capt Sandeep · 58–67¾ → OTB (the programme printed 09:00). " + D + ": 18,909 MT in 24 h on 11 hooks — 70,358 off, 6,512 left at 07:00.")
vrow("{b:'8',n:'Mondial Cosmos',", 0, [("f:'12-13 10:30',t:'12-16 01:30',est:1,", "f:'12-13 18:00',t:'12-16 09:00',est:1,")], S1 + ": IN 15:40 on 13 Dec · Capt Nanda · OTB → 58–67¾, behind UM Ehime (OUT 16:30) → alongside about 18:00, est; 76,400 MT at 30,000 a day → about 16 Dec 09:00, est.")
vrow("{b:'9',n:'Cleantec',", 0, [("t:'12-12 15:30',lt:'12-12 08:38',", "t:'12-12 12:45',lt:'12-12 08:38',")], D + ": COMPLETED 10:00, LEFT THE BERTH 12:45 on 12 Dec — 97,150 pcs / 28,866 CBM; four days and nine hours at the berth.")
vrow("{b:'9',n:'Coral Bay',", 0, [("f:'12-12 17:00',t:'12-17 12:00',est:1,", "f:'12-12 14:54',t:'12-14 03:30',")], S2 + ": SHIFT 03:30 on 14 Dec · Capt Sud · 69–74 → 79¼–84¼ (CJ-10) · \"AGENT A/C\". " + P + ": \"NIGHT SHIFTING FROM CJ-9 TO CJ-10 ON AG A/C\". " + D + ": MADE FAST 12 DEC 14:54, commenced 19:45 · 554 bags-units / 665 MT in the first night; 7,621 MT left.")
vrow("{b:'10',n:'Haj Abdallah T',", 0, [("t:'12-13 17:30',", "t:'12-14 03:00',")], P + " / " + S2 + ": OUT 14 DEC 03:00 · Capt Goel · draft 8.5 m · night sailing (programme 13.12 had 13 Dec 17:30) → CORAL BAY shifts in. " + D + ": rice 452 + lentils 502 MT left at 07:00.")
vrow("{b:'13',n:'Paiwan Ace',", 0, [("t:'12-19 00:10',", "t:'12-13 20:30',lt:'12-19 00:10',")], S2 + ": OUT 20:30 on 13 Dec · Capt G. Raj · 113–125 → OTB (first written as a 21:00 shift). " + P + ": OUT 13 DEC 21:00 · draft 6.5 m → AL JIMI (STEEL). " + D + ": 37,087 pcs / 12,398 CBM IN 24 H on 12 hooks (stevedore Mihir) — 30,821 off, 6,084 left at 07:00 → completed about " + eta(6084, 12398) + ". FOUR DAYS AND FOUR HOURS AT THE BERTH, five days inside her list ETC (19 Dec 00:10).")
vrow("{b:'14',n:'Kang Qi Fu Hua',", 0, [("t:'12-14 12:00',est:1,", "t:'12-13 15:30',est:1,")], S1 + ": RT OUT on completion · Capt Pankaj · 127–139 → OTB (after Stolt Endurance's berthing at OJ-7) — about 15:30 on 13 Dec, est → ERNA OLDENDORFF IN. " + D + ": blades 37 pcs / 805 MT discharged, frames 130 pcs / 298 MT loaded — 85 MT of blades and 115 frames / 263 MT left at 07:00.")
vrow("{b:'15',n:'PVT Aroma',", 0, [("f:'12-12 10:30',t:'12-13 17:30',est:1,", "f:'12-12 11:30',t:'12-13 15:00',")], S1 + ": RT OUT 15:00 on 13 Dec · Capt Sandeep · 142–154¼ → OTB (the programme printed 17:30) → BAO NICE IN 15:40. " + D + ": MADE FAST 12 DEC 11:30, commenced 14:50 · 23,000 MT IN HER FIRST 16 HOURS on 16 hooks (stevedore Mihir & Co) — 3,000 left at 07:00. 27½ HOURS AT THE BERTH for 26,000 MT.")
vrow("{b:'15',n:'Bao Nice',", 0, [("p:[141.75,155]", "p:[142.5,155.5]"), ("f:'12-13 19:00',t:'12-15 22:00',est:1,", "f:'12-13 17:00',t:'12-15 20:00',est:1,")], S1 + ": IN 15:40 on 13 Dec · Capt Rawat · OTB → 142½–155½ (written over 141¾–155), behind PVT Aroma (RT OUT 15:00) → alongside about 17:00, est; 51,048 MT at 25,000 a day → about 15 Dec 20:00, est.")
vrow("{b:'15A',n:'Porto Fiscardo',", 0, [], D + ": 5,647 MT in 24 h on 12 hooks — 42,872 loaded, 7,128 left → about " + eta(7128, 5647) + " at this rate; list ETC 14 Dec 10:26. NOT on programme 14.12 as a sailing.")
vrow("{b:'16',n:'African Tiger',", 0, [("t:'12-18 02:28',", "t:'12-13 22:00',lt:'12-18 02:28',est:1,")], P + ": OUT 13 DEC 22:00 · draft 6.5 m · night sailing → PAIWAN WISDOM (SGR), night berthing. " + S2 + ": RT OUT on completion · Capt G. Raj, after Paiwan Ace (20:30). " + D + ": 28,829 pcs / 10,035 CBM in 24 h on 12 hooks — 32,380 off, 3,948 left at 07:00 → completed about " + eta(3948, 10035) + ". Four and a half days inside her list ETC.")
NEWV = [
 V('2', 'Arrabbiata', (3.5, 11.5), 'Rice + sugar in bags', 34150, 'MT', 'BIT', '12-13 06:45', '12-15 12:50', D + ": RE-MADE FAST 06:45 on 13 Dec \"at CJ-2\" · rice 3,294 + sugar 1,602 MT in the day on 16 hooks — 23,126 loaded, rice 5,287 + sugar 5,697 left → about " + eta(10984, 4896) + " at this rate; list ETC 14 Dec 15:50. " + P + ": \"SHIFTING AT PANELS\" → 3½–11½ — the panels are taken from the programme.", nm=6500, via='6.5K line · vacant Bitumen place', lt='12-14 15:50'),
 V('4', 'Lanna Naree', (20.5, 28.5), 'Rice in bags / project', 25000, 'MT', 'GEN', '12-14 08:00', '12-21 06:00', P + ": IN at CJ-4 · 20½–28½ · \"GEN\" · behind Lady Naeima (OUT 13 Dec 17:55), once Arrabbiata (3½–11½) and Royal O (12½–19½) have shifted. She is not on a signal sheet yet → alongside about 08:00 on 14 Dec, est. 181 m: the port made an 8-panel run for her at CJ-4 by closing everybody north. DPR 13.12: 1,300 loaded at midstream, 23,700 left → about 21 Dec at 3,450 a day, est.", nm=3450),
 V('10', 'Coral Bay', (79.25, 84.25), 'Rice bags', 8289, 'MT', 'PPP', '12-14 04:30', '12-19 12:00', S2 + " / " + P + ": SHIFT 03:30 on 14 Dec from CJ-9 (69–74) to CJ-10 · 79¼–84¼ · on the agent's account, behind Haj Abdallah T (OUT 03:00) → alongside about 04:30, est. 7,621 MT left at 07:00 on 13 Dec → about 19 Dec at her first-night rate, est."),
 V('9', 'Amyntor', (69, 76.5), 'Manganese ore', 27335, 'MT', '24H', '12-14 05:30', '12-15 08:00', P + ": IN at CJ-9 · 69–76½ · \"NIGHT BERTHING\" · NO CATEGORY PRINTED — a GFPL berth, emptied for her by shifting Coral Bay to CJ-10. " + S2 + ": IN on completion · Capt Goel · OTB → 69–76½, after Haj Abdullah (OUT 03:00) → alongside about 05:30 on 14 Dec, est. LIST 12.12: 24H 1 · GEN 18 · manganese ore 27,334.842 MT IMP · 169.37 m · \"CJ 7 & 8\" · waiting since 8 Dec · agent Arnav Shg. About a day at the berth, est.", via='24H 1 on the list — category not printed · GFPL berth CJ-9'),
 V('13', 'Al Jimi', (112.5, 125.5), 'Steel pipes in bulk', 18253, 'MT', 'STL', '12-14 01:00', '12-20 12:00', P + ": IN at CJ-13 · 112½–125½ · \"STEEL\" · \"NIGHT SHIFTING AG REQ. NIGHT BERTHING\" · behind Paiwan Ace (out 20:30 on 13 Dec). She is not on the 16:40 signal sheet → alongside about 01:00 on 14 Dec, est. LIST 12.12: STL 1 · GEN 13 · steel pipes 18,107 + 146 MT EXP · 199.98 m · \"CJ-13 TO 16\" · waiting since 2 Dec · agent Ben Line. About six days, est."),
 V('14', 'Erna Oldendorff', (126.75, 140.75), 'Pine logs', 34424, 'CBM', 'SAAGAR', '12-13 17:00', '12-22 10:00', S1 + ": IN on completion · Capt Pankaj · OTB → 126¾–140¾ (CJ-14), behind Kang Qi Fu Hua (RT OUT) → alongside about 17:00 on 13 Dec, est. SHE IS ON NEITHER PROGRAMME 13.12 NOR 14.12 — berthed on the day sheet. LIST 12.12: SGR 1 · GEN 5 · Australian pine logs 34,424 CBM · 179.99 m · reported 23 Nov · agent DBC. 34,424 CBM at 4,000 a day → about 22 Dec, est.", nm=4000, via='SAAGAR 1 — berthed on the HM day sheet, not on a programme'),
 V('16', 'Paiwan Wisdom', (175.25, 188), 'Pine logs', 19320, 'CBM', 'SAAGAR', '12-13 23:45', '12-18 20:00', P + ": IN at CJ-16 · \"SGR\" · \"NIGHT SAILING. NIGHT BERTHING\" · behind African Tiger (OUT 13 Dec 22:00). " + S2 + ": IN on completion · Capt G. Raj · OTB → 175¼–188 → alongside about 23:45 on 13 Dec, est. LIST 12.12: SGR 2 · 8K 4 · GEN 8 · pine logs 19,320 CBM · 175.53 m · reported 28 Nov · agent Synergy. 19,320 CBM at 4,000 a day → about 18 Dec 20:00, est.", nm=4000),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ['Lanna Naree (reload)', 'Amyntor', 'Al Jimi', 'Paiwan Wisdom', 'Erna Oldendorff']: B.wdel(n)
B.rep("Object.assign(LOA,{'Mondial Cosmos':228.94,", "Object.assign(LOA,{'Lanna Naree':181,'Amyntor':169.37,'Al Jimi':199.98,'Erna Oldendorff':179.99,'Paiwan Wisdom':175.53,'Mondial Cosmos':228.94,")
B.rep("Object.assign(AG,{'Royal O':'DBC',", "Object.assign(AG,{'Lanna Naree':'ACT Infraport','Royal O':'DBC',")
B.rep("const PROG_SAIL=new Set(['Haj Abdallah T','PVT Aroma',", "const PROG_SAIL=new Set(['Lady Naeima','Paiwan Ace','African Tiger','Kang Qi Fu Hua','Haj Abdallah T','PVT Aroma',")
ML = {'d': '12-13', 'at': None, 'basis': 'no call was sent — no list or DPR reached the board before the meeting of 13 Dec; DPR 13.12, the signal sheets and programme 14.12 came together at 22:41', 'prog': '14.12', 'call': None,
      'got': [['Lanna Naree', '4'], ['Amyntor', '9'], ['Al Jimi', '13'], ['Paiwan Wisdom', '16'], ['Erna Oldendorff', '14']],
      'note': "NOT SCORED. Programme 14.12: LANNA NAREE at CJ-4 (GEN) behind Lady Naeima, in an 8-panel run made by shifting Arrabbiata to 3½–11½ and Royal O to 12½–19½ · AMYNTOR at CJ-9 (no category printed) — Coral Bay shifts to CJ-10 on the agent's account behind Haj Abdallah T · AL JIMI at CJ-13 (STEEL) behind Paiwan Ace · PAIWAN WISDOM at CJ-16 (SGR) behind African Tiger. On the day sheet of 13 Dec, outside any programme: ERNA OLDENDORFF at CJ-14 behind Kang Qi Fu Hua. DECLARED: Lady Naeima (17:55), Paiwan Ace (21:00), African Tiger (22:00), Haj Abdallah T (now 14 Dec 03:00). NOT: Porto Fiscardo (7,128 MT left, list ETC 14 Dec 10:26). HP: none. "
              "For the record, the engine run on the board of 12 Dec named Lanna Naree, Al Jimi, Amyntor, Erna Oldendorff and Paiwan Wisdom among its seven — the five vessels right, every berth wrong (it had CJ-2, 14, 16, 13, 15A)."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
MVN2 = [S2 + ' — moves of the night of 13–14 Dec', [
 ['20:30', 'OUT', 'Paiwan Ace', 'CJ-13 · 113–125 → OTB', 'G. Raj', '12-13 20:30', 'timber · ours · first written 21:00 shift'],
 ['o/c', 'OUT', 'African Tiger', 'CJ-16 · 175–188 → OTB', 'G. Raj', '12-13 22:00', 'RT · timber — est'],
 ['o/c', 'IN', 'Paiwan Wisdom', 'OTB → CJ-16 · 175¼–188', 'G. Raj', '12-13 23:45', 'timber · SAAGAR — est'],
 ['03:00', 'OUT', 'Haj Abdallah T', 'CJ-10 · 79¾–84 → OTB', 'Goel', '12-14 03:00', ''],
 ['o/c', 'IN', 'Amyntor', 'OTB → CJ-9 · 69–76½', 'Goel', '12-14 05:30', 'manganese ore — est'],
 ['03:30', 'SHIFT', 'Coral Bay', 'CJ-9 · 69–74 → CJ-10 · 79¼–84¼', 'Sud', '12-14 03:30', 'agent a/c'],
 ['04:30', 'SHIFT', 'Zyra', 'CJ-11 · 87–96 → OTB', 'Sud', '12-14 04:30', 'container · agent\'s request'],
 ['06:30', 'OUT', 'Marina Arung', 'OJ-2 → OTB', 'Goel', '12-14 06:30', ''],
 ['o/c', 'IN', 'Chemroute Pegasus', 'OTB → OJ-2', 'Sud', '12-14 08:00', 'est']]]
MVN1 = [S1 + ' — moves of 13 Dec', [
 ['15:00', 'OUT', 'PVT Aroma', 'CJ-15 · 142–154¼ → OTB', 'Sandeep', '12-13 15:00', 'RT · SALT · ours · 27½ h at the berth'],
 ['15:40', 'IN', 'Bao Nice', 'OTB → CJ-15 · 142½–155½', 'Rawat', '12-13 17:00', 'salt · CSTL (25K) — est'],
 ['16:30', 'OUT', 'UM Ehime', 'CJ-8 · 58–67¾ → OTB', 'Sandeep', '12-13 16:30', 'coal'],
 ['15:40', 'IN', 'Mondial Cosmos', 'OTB → CJ-8 · 58–67¾', 'Nanda', '12-13 18:00', 'coal · GOVT (30K) — est'],
 ['o/c', 'OUT', 'Kang Qi Fu Hua', 'CJ-14 · 127–139 → OTB', 'Pankaj', '12-13 15:30', 'RT · project — est'],
 ['o/c', 'IN', 'Erna Oldendorff', 'OTB → CJ-14 · 126¾–140¾', 'Pankaj', '12-13 17:00', 'timber · SAAGAR 1 — est'],
 ['13:00', 'OUT', 'Winner', 'OJ-7 → OTB', 'Pankaj', '12-13 13:00', ''],
 ['o/c', 'IN', 'Stolt Endurance', 'OTB → OJ-7', 'Pankaj', '12-13 14:30', 'flood — est'],
 ['19:00', 'OUT', 'Wyralon', 'OJ-6 → OTB', 'Rawat', '12-13 19:00', 'RT']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN2) + ",\n " + js(MVN1) + ",\n")
B.rep("['02:30','OUT','Arcadia','CJ-7 · 50½–57 → OTB','Sud','12-13 02:30','coal']", "['02:30','OUT','Arcadia','CJ-7 · 50½–57 → OTB','Sud','12-13 03:20','coal · left 03:20']")
B.rep("['o/c','IN','Ulsan','OTB → CJ-7 · 49¾–57','Sud','12-13 04:00','NPK · Govt · flood — est']", "['o/c','IN','Ulsan','OTB → CJ-7 · 49¾–57','Sud','12-13 05:30','NPK · Govt · made fast 05:30']")
exec(open('/home/claude/work/seg123_dpr.py').read())
# ---- timber: three vessels done, two berthed
def cut(prefix):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('CUT %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); B.s = B.s[:a] + B.s[b + 1:]
for n in ['Cleantec', 'Paiwan Ace', 'African Tiger']: cut(n)
DONE = [
 "{n:'Paiwan Ace',cbm:36905,pcs:110397,from:'Uruguay',lp:'Montevideo',c:'Pine logs',ag:'Mihir & Company',berth:'13',pri:'SAAGAR',nor:'11-22 00:06',mf:'12-09 16:45',comm:'12-09 18:10',done:'12-13 18:45',out:'12-13 20:30',note:'" + q("OURS · stevedore Mihir & Co · 4 days 4 hours at the berth · best day 12,398 CBM (DPR 13.12) · five days inside her list ETC (19 Dec 00:10) · waited 17½ days from reporting · the hour of completion is the DPR rate from 07:00 on 13 Dec (6,084 CBM left), the sailing is the HM sheet — DPA out-turn to come on DPR 14.12") + "'},",
 "{n:'African Tiger',cbm:36328,pcs:104352,from:'Uruguay',c:'Pine logs',ag:'Synergy',berth:'16',pri:'SAAGAR',nor:'11-18 06:30',mf:'12-08 22:30',comm:'12-09 02:00',done:'12-13 16:30',out:'12-13 22:00',note:'" + q("stevedore Synergy · about 5 days at the berth · best day 10,035 CBM (DPR 13.12) · four and a half days inside her list ETC (18 Dec 02:28) · the hours are the DPR rate from 07:00 on 13 Dec (3,948 CBM left) and programme 14.12 — DPA out-turn to come on DPR 14.12") + "'},",
 "{n:'Cleantec',cbm:28866,pcs:97150,from:'Uruguay',c:'Pine logs',ag:'Mihir & Company',berth:'9',pri:'GFPL berth',nor:'12-04 03:48',mf:'12-08 03:40',comm:'12-08 05:30',done:'12-12 10:00',out:'12-12 12:45',note:'" + q("OURS as agent · stevedore GFPL · DPA out-turn 28,866 CBM / 97,150 pcs · 4 days 9 hours at the berth · best day 7,044 CBM (DPR 10.12) · finished 1½ hours after her list ETC (12 Dec 08:38) · waited four days from reporting") + "'},",
]
a = B.s.index(" done:[\n {n:'Dariya Priya',"); B.s = B.s[:a] + " done:[\n " + "\n ".join(DONE) + "\n" + B.s[a + len(" done:[\n"):]
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Erna Oldendorff', [("etb:'12-14',", "etb:'12-13',")], S1 + ": BERTHING — IN at CJ-14 (126¾–140¾) behind Kang Qi Fu Hua on 13 Dec, about 17:00, est · SAAGAR 1")
tl('Paiwan Wisdom', [("etb:'12-14',", "etb:'12-13',")], P + " / " + S2 + ": BERTHING — IN at CJ-16 (175¼–188), SGR, behind African Tiger on the night of 13 Dec, about 23:45, est")
tl('African Pheasant', [], D + ": 3,517 CBM in 24 h; 7,038 off, 38,262 left")
tl('Spica Eternity', [], D + ": 6,113 CBM at the bunder and midstream in 24 h")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 13.12, programme 14.12 and the HM sheets of 13 Dec',", ln); assert 'programme 14.12' in ln
B.s = B.s[:a] + ln + B.s[e:]
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '13 Dec 22:41 · DPR 13.12 + programme 14.12 + HM sheets of 13 Dec (board v327)'
add('PVT Aroma', T, '12-12 11:30', '15', 'SAILED — RT out 15:00 on 13 Dec (HM sheet) · made fast 12 Dec 11:30 · 27½ hours at the berth', 'DPR 13.12: made fast 11:30, commenced 14:50 on 12 Dec; 23,000 MT in the first 16 hours on 16 hooks, 3,000 left at 07:00 on 13 Dec. The programme had 17:30; the harbour master sailed her at 15:00. Bao Nice followed at 15:40.')
add('Cleantec', T, '12-08 03:40', '9', 'SAILED — completed 10:00, left 12:45 on 12 Dec (DPR 13.12)', 'DPA out-turn 97,150 pcs / 28,866 CBM. Four days nine hours at CJ-9.')
add('Paiwan Ace', T, '12-09 16:45', '13', 'SAILED — out 20:30 on 13 Dec (HM sheet) · 4 days 4 hours at the berth · five days inside her list ETC', 'DPR 13.12: 37,087 pcs / 12,398 CBM in 24 hours on 12 hooks — her best day; 6,084 CBM left at 07:00, done by the evening. Al Jimi (steel) follows at CJ-13.')
a = B.s.index("const LIQ={prog:'"); e = B.s.index("',src:'", a)
B.s = B.s[:a] + "const LIQ={prog:'" + q("PROGRAMME 14.12: OJ-2 Marina Arung OUT 14 Dec 06:30 → CHEMROUTE PEGASUS · OJ-4 Winter 79 OUT 11:30 → ISHAAN · OJ-1 Bochem Shanghai OUT 13:00 → CHASE OCEAN · OJ-5 Cara OUT 14:00 → STOLT BRELAND (ETA 14 Dec 14:00, arrival draft 10.70 m) · OJ-3 Ocean Charites OUT 17:30 → BOCHEM MORENGO · HM 13 Dec: Winner out 13:00 → STOLT ENDURANCE at OJ-7 · Wyralon RT out 19:00 from OJ-6 — the berth blocks below are still as of list 12.12 / DPR 12.12 (no list came for 13.12)") + B.s[e:]
B.rep("const NOW=h('12-12 21:59');", "const NOW=h('12-13 22:41');")
B.rep("const PROG_END=h('12-13 18:00'); // programme 13.12 (meeting of 12 Dec)", "const PROG_END=h('12-14 18:00'); // programme 14.12 (meeting of 13 Dec)")
B.rep("const HZ=h('12-15 23:00'); let HZRUN=HZ; const OPT_HZ=h('12-23 11:00');", "const HZ=h('12-17 10:00'); let HZRUN=HZ; const OPT_HZ=h('12-24 22:00');")
B.rep('<i>Programme</i><b>13.12</b>', '<i>Programme</i><b>14.12</b>'); B.rep("<i>DPR</i><b>12.12</b>", "<i>DPR</i><b>13.12</b>")
B.rep('<i>Signals to</i><b>12 Dec night sheet (disp 1600, amended 1920)</b>', '<i>Signals to</i><b>13 Dec night sheet (disp 1640, amended 1930)</b>')
B.rep("berthing list 12.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 13.12 ·", "berthing list 12.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 14.12 ·")
B.rep("const BOARD_SRC='HM signal 12 Dec night sheet", "const BOARD_SRC='programme 14.12 (meeting of 13 Dec) · DPR 13.12 (0700) · HM signal 13 Dec day sheet (disp 1325) and night sheet (disp 1640, amended 1930) · no list for 13.12 · HM signal 12 Dec night sheet")
B.rep("const UPDATED='12 Dec 2026 · 21:59 IST';", "const UPDATED='13 Dec 2026 · 22:43 IST';")
B.save(); print('saved 123')
