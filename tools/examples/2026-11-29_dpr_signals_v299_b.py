#!/usr/bin/env python3
# apply95b — v299 part 2: DPR 29.11 const (from the PDF), Barge tab day, movements, stevedores, header.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 29.11'); q = B.q
BASE = DT.datetime(2026, 11, 29, 7, 0)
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
def R(loc, n, ie, c, l24, upto, bal, g='', hk=0, note='', partial=None, comm=None, **x):
    d = {'loc': loc, 'n': n, 'ie': ie, 'c': c, 'l24': l24, 'upto': upto, 'bal': bal, 'g': g, 'hk': hk}
    if partial: d['partial'] = 1; d['comm'] = comm
    d.update(x); d['note'] = note; return d
ROWS = [
 R('CJ-1', 'Manta Sena', 'EXP', 'Rice bags', 5046, 15946, 14224, '5/5/4', 14, '5,046 MT in 24 h on 14 hooks (4,461 the day before) — 15,946 loaded, 14,224 left → about ' + eta(14224, 5046) + ' at this rate; list ETC 30 Nov 04:03 · agent ACT Infraport'),
 R('CJ-2', 'DSM London', 'EXP', 'Rice bags + wheat flour + sugar bags', 1185, 31537, 2463, '2/3/2', 7, 'ONLY 1,185 MT in 24 h on 7 hooks (2,301 the day before): rice 1,048 (22,299 loaded, 201 left) + flour 137 (3,238 / 2,262 LEFT) · sugar 6,000 complete — 2,463 left → about ' + eta(2463, 1185) + ' at this rate; list ETC 30 Nov 13:50'),
 R('CJ-4', 'Safi Alfa', 'EXP', 'Rice bags', 3051, 32189, 911, '4/4/4', 12, '3,051 MT in 24 h on 12 hooks — 32,189 loaded, ONLY 911 LEFT → about ' + eta(911, 3051) + ' at this rate; list ETC 30 Nov 01:58'),
 R('CJ-5', 'Asian Summit', 'IMP', 'Petcoke', 2199, 60499, 0, '4/1/0', 5, 'COMPLETED 17:40, LEFT THE BERTH 20:15 on 28 Nov — 60,499 MT'),
 R('CJ-5', 'AG Varvara', 'IMP', 'Pine logs', 3522, 16017, 23095, '4/4/4', 12, 'THE DAY OF THE SHIFT — work stopped at CJ-13 19:30, left 22:15; re-made fast at CJ-5 00:12, resumed 01:50 on 29 Nov. 25,900 pcs / 3,522 CBM in the day; 117,667 pcs / 16,017 CBM off, 168,846 pcs / 23,095 CBM left → at 4,231 a day (her last full day) about ' + eta(23095, 4231) + '; list ETC 5 Dec 08:52 · stevedore RSIPL', noPace=1, rate=4231),
 R('CJ-6', 'Katerina K', 'EXP', 'Kaolin + bentonite J-bags + soya bean meal', 3001, 9407, 37566, '4/4/4', 12, 'bentonite 2,223 J-bags / 3,001 MT in 24 h on 12 hooks (3,450 the day before) — 9,407 MT loaded · left: kaolin 4,981 MT, bentonite 11,985, soya bean meal 20,600 = 37,566 → about ' + eta(37566, 3001) + ' at this rate · stevedore SAS'),
 R('CJ-7', 'Jumbo Kinetic', 'IMP', '2 harbour mobile cranes + 19 packages', 417, 417, 426, '2/2/2', 6, 'COMMENCED 14:15 on 28 Nov — 1 unit / 417 MT off by 07:00 on 6 hooks; 1 unit / 426 MT left → at this rate about midnight of 29 / 30 Nov · no ETC on the list · stevedore GFPL', True, '11-28 14:15', rate=597),
 R('CJ-8', 'Zheng Hui', 'IMP', 'DAP', 4050, 66000, 0, '3/2/0', 5, 'COMPLETED 18:40, LEFT THE BERTH 21:30 on 28 Nov — 66,000 MT'),
 R('CJ-8', 'Zheng Run', 'EXP', 'Oxide pellets', 17242, 17242, 48858, '0/0/4', 4, 'MADE FAST 01:12, COMMENCED 02:50 on 29 Nov — 17,242 MT in her first 4 hours on 4 hooks; 48,858 left → at the 50,000 norm about ' + eta(48858, 50000) + ' (sooner at the rate of the first hours) · agent Genesis · stevedore SSS · for Hazira', True, '11-29 02:50', rate=50000),
 R('CJ-9', 'Pioneer Fortune', 'EXP', 'Sugar bags', 3804, 12997, 12083, '4/4/4', 12, '3,804 MT in 24 h on 12 hooks — 12,997 loaded, 12,083 left → about ' + eta(12083, 3804) + ' at this rate · stevedore GFPL'),
 R('CJ-13', 'Xin Bo', 'EXP', 'Salt in bulk', 710, 710, 49290, '0/0/4', 4, 'MADE FAST 03:40, COMMENCED 06:05 on 29 Nov — 710 MT in her first hour on 4 hooks; 49,290 left → at about 24,000 a day about ' + eta(49290, 24000) + ', est (no norm printed) · agent and stevedore Mihir & Co · for Kuwait', True, '11-29 06:05', rate=24000),
 R('CJ-14', 'Blue Shark', 'EXP', 'Rice bags + wheat flour + sugar bags', 2264, 12943, 13539, '4/4/3', 11, 'rice 1,050 MT + flour 750 + sugar 464 = 2,264 MT in 24 h on 11 hooks (1,803 on the day of the shift) — 12,943 loaded, 13,539 left → about ' + eta(13539, 2264) + ' at this rate; list ETC 30 Nov 13:00'),
 R('CJ-15', 'Xin Hai Tong 71', 'IMP', 'Packaged steel & project cargo', 992, 4073, 1633, '3/3/3', 9, '341 packages / 992 MT in 24 h on 9 hooks (381 the day before) — 1,087 packages / 4,073 MT off, 713 packages / 1,633 MT left → about ' + eta(1633, 992) + ' at this rate · no ETC on the list'),
 R('CJ-15A', 'Hai Nam 81', 'EXP', 'Salt in bulk', 27545, 52000, 0, '4/4/4', 12, 'COMPLETED 04:50, LEFT THE BERTH 06:55 on 29 Nov — 27,545 MT in her last day, 52,000 MT in all'),
 R('CJ-15A', 'Tug Marigold + barge Alaacrity 666', 'EXP', 'Coated steel pipes', 0, 0, 1750, '', 0, '"BERTHING TODAY" — 694 pipes / 1,750 MT · agent Chandra · stevedore AML', True, None),
 R('CJ-16', 'MSC Magali', 'IMP', 'Steam coal', 32922, 100728, 0, '4/4/4', 12, 'COMPLETED 07:30 on 29 Nov — 32,922 MT in her last day, 100,728 MT in all; still alongside at 07:00 · signal: OUT 09:00'),
 R('CJ-16', 'Pacific Apex', 'EXP', 'Aggregates', 0, 0, 63700, '0/0/4', 4, '"BERTHING TODAY" at CJ-16 behind MSC Magali — 63,700 MT · agent Scorpio Shg · stevedore Inayat · for Dahej', True, None),
 R('MS', 'African Loon', 'IMP', 'Barite ore', 4599, 54130, 3620, '1/1/1', 3, 'mother vessel — 4,599 MT to Sheng Tai in 24 h (1,418 the day before); 54,130 off, 3,620 left'),
 R('MS', 'Sheng Tai', 'EXP', 'Barite ore', 4130, 51330, 4670, '1/1/1', 3, 'daughter vessel, ship-to-ship from African Loon — 4,130 MT in 24 h; 51,330 loaded, 4,670 left'),
 R('MS', 'Dariya Priya', 'IMP', 'Pine logs', 1873, 12622, 32346, '2/2/2', 6, 'at midstream 6,700 pcs / 1,873 CBM in 24 h on 6 hooks — 45,150 pcs / 12,622 CBM off, 115,698 pcs / 32,346 CBM left · the same 1,873 CBM landed at OP (11,944 CBM landed so far)'),
 R('MS', 'Aboudi D', 'EXP', 'Rice + sugar bags', 690, 3485, 4655, '1/1/1', 3, 'at midstream rice 327 MT + sugar 363 MT in 24 h — 3,485 loaded, 4,655 left'),
 R('MS', 'MK Lamis', 'EXP', 'Rice bags', 0, 1710, 9790, '', 0, 'no work at midstream — 1,710 loaded, 9,790 left · 1,000 MT came through IFFCO'),
 R('MS', 'Lolo Gate', 'EXP', 'Rice bags', 300, 300, 25700, '1/1/1', 3, 'first 300 MT at midstream; 25,700 left · stevedore Trueblue'),
 R('MS', 'Lanna Naree', 'EXP', 'Rice bags + project cargo', 1200, 1300, 23700, '1/1/1', 3, '1,200 MT at midstream in 24 h — 1,300 loaded, 23,700 left · stevedore ACT'),
 R('MS', 'True Mariner', 'EXP', 'Rice bags', 0, 0, 25000, '', 0, 'at mooring buoy 3 — no cargo on board yet, 25,000 MT to load · 1,500 MT came through IFFCO (1,949 so far) · stevedore RSIPL · for Algeria', True, None),
 R('MS', 'Captainannis L', 'EXP', 'Rice bags', 584, 14541, 3259, '1/1/1', 3, '584 MT at midstream in 24 h — 14,541 loaded, 3,259 left on this row · 1,548 MT through the IFFCO / CJ-10 row'),
 R('MS', 'Fortunelit', 'EXP', 'Rice bags', 0, 7350, 2650, '', 0, 'no work — 2,650 MT of rice left (sugar 12,540 complete)'),
 R('MS', 'Crystal O', 'EXP', 'Sugar bags', 0, 29175, 2025, '0/1/1', 2, 'no cargo in 24 h — 29,175 loaded, 2,025 left'),
 R('MS', 'Ariston Bulker', 'EXP', 'Bentonite J-bags', 0, 3530, 4470, '', 0, 'no work — 4,470 left'),
 R('BA', 'Shree Krishna IX', 'IMP', 'Steel slabs, then steel plates out', 1816, 3205, 1290, '1/1/1', 3, 'slabs: 35 / 853 MT in the day — COMPLETED 15:00 on 28 Nov, 92 slabs / 2,242 MT · then loading steel plates: COMMENCED 17:30 — 138 plates / 963 MT, 185 plates / 1,290 MT left · Dharamtar · stevedore GSI'),
 R('OJ-1', 'Lumis', 'IMP', 'CPO / PFAD', 10612, 29055, 1550, '', 0, '10,612 MT in 24 h — 29,055 off, 1,550 left on the DPR → about ' + eta(1550, 10612) + ' at this rate (the list has 30,605 MT)'),
 R('OJ-2', 'Bow Saturn', 'IMP', 'Chemicals', 8000, 8199, 0, '', 0, 'COMPLETED 23:42 on 28 Nov, LEFT THE BERTH 03:10 on 29 Nov — 8,199 MT'),
 R('OJ-2', 'Bow Tribute', 'IMP', 'Chemicals', 0, 0, 18319, '', 0, 'MADE FAST 06:42 on 29 Nov — not commenced by 07:00; 18,319 MT', True, None),
 R('OJ-3', 'YC Azalea', 'IMP', 'CPO', 1710, 1710, 18290, '', 0, 'MADE FAST 21:48 on 28 Nov, COMMENCED 01:06 on 29 Nov — 1,710 MT by 07:00; 18,290 left', True, '11-29 01:06'),
 R('OJ-4', 'Chemroad Quest', 'IMP', 'Chemicals', 2656, 4956, 0, '', 0, 'COMPLETED 15:25, LEFT THE BERTH 18:20 on 28 Nov — 4,956 MT'),
 R('OJ-4', 'SC Draco', 'IMP', 'Methanol', 17129, 17129, 4207, '', 0, 'commenced at OJ-3 08:50 on 28 Nov, work stopped 17:00, left 18:50 — SHIFTED TO OJ-4: re-made fast 19:48, resumed 20:25 · 17,129 MT in the day; 4,207 left'),
 R('OJ-5', 'Volga', 'IMP', 'Chemicals', 2287, 7477, 0, '', 0, 'COMPLETED 17:20 on 28 Nov, LEFT THE BERTH 00:40 on 29 Nov — 7,477 MT'),
 R('OJ-5', 'Stolt Lind', 'IMP', 'Phosphoric acid', 0, 0, 30982, '', 0, '"BERTHING TODAY" — 30,982 MT on the DPR', True, None),
 R('OJ-6', 'Maria Glory', 'IMP', 'Naphtha', 19468, 20318, 9780, '', 0, '19,468 MT in 24 h — 20,318 off, 9,780 left → about ' + eta(9780, 19468) + ' at this rate'),
 R('OJ-7', 'Camelia', 'IMP', 'CPO', 6880, 6880, 4110, '', 0, 'MADE FAST 13:15, COMMENCED 14:42 on 28 Nov — 6,880 MT by 07:00; 4,110 left', True, '11-28 14:42'),
 R('TT-1', 'Blue Ionian', 'IMP', 'Sugar bulk', 8821, 71176, 2179, '', 0, '8,821 MT in 24 h — 71,176 off, 2,179 left → about ' + eta(2179, 8821) + ' at this rate'),
 R('TT-3', 'Sakizaya Star', 'IMP', 'Coal in bulk', 25200, 25200, 54810, '', 0, 'COMMENCED 08:35 on 28 Nov — 25,200 MT by 07:00 on 29 Nov; 54,810 left → about ' + eta(54810, 25200 * 24 / 22.4) + ' at this rate', True, '11-28 08:35'),
]
a = B.s.index("const DPR={d:'28.11.2026'"); e = B.s.index("\n ]};\n", a) + len("\n ]};")
old = B.s[a:e].split('\n'); ri = next(i for i, l in enumerate(old) if l.startswith(' rows:['))
keep = old[2:ri]
NEWDPR = ("const DPR={d:'29.11.2026',asOf:'11-29 07:00',src:'DPA Traffic Dept Daily Performance Report, position 0700 hrs 29 Nov (PDF from Mihir, 29 Nov 10:41)',\n"
 " tot:{dry:113171,dryL:67196,dryU:45975,ms:16192,kict:30836,tuna:34021,oj:68742,vad:280874,all:543836,gangs:'PR 30 · TR 3 · 42 + 42W gangs demanded / 42 + 12W supplied',rakes:'4 released (indent 2, balance 2)',wb:654,sail:'Peonia · OJ-7 · 09:40'},\n"
 + "\n".join(keep) + ("\n" if keep else "") + " rows:[\n  " + ",\n  ".join(js(r) for r in ROWS) + "\n ]};")
B.s = B.s[:a] + NEWDPR + B.s[e:]
# ---- Barge tab: the day's midstream work, through the same tool (rows written in the tool's own layout from the PDF)
def L(loc, v, ie, c, l24, upto, bal, ag='', st=''):
    return ' | '.join([loc, v, ie, c, '', '', str(l24), '', '', str(upto), '', '', str(bal), '', '', '', '', ag, st])
TXT = [L('MS', 'MV - LOLO GATE', 'EXP', 'RICE BAGS', 300, 300, 25700, 'BSS', 'TRUEBLUE'), L('MS', 'MV - LANNA NAREE', 'EXP', 'RICE BAGS/ P CARGO', 1200, 1300, 23700, 'ACT INFRAPORT', 'ACT'),
 L('MS', 'MV - AFRICAN LOON ( MV )', 'IMP', 'BARITE ORE', 4599, 54130, 3620, 'SYNERGY', 'SYNERGY'), L('MS', 'MV - SHENG TAI ( DV )', 'EXP', 'BARITE ORE', 4130, 51330, 4670, 'SYNERGY', 'SYNERGY'),
 L('MS', 'MV - CAPTAINANNIS L', 'EXP', 'RICE BAGS', 584, 14541, 3259, 'ACT INFRAPORT', 'TRUEBLUE/TSAS'), L('MS', 'MV - ARISTON BULKER', 'EXP', 'BENTONITE J BAGS', 0, 3530, 4470, 'AMBICA', 'INAYAT'),
 L('MS', 'MV - CRYSTAL O', 'EXP', 'SUGAR BAGS', 0, 29175, 2025, 'DBC', 'GFPL'), L('MS', 'MV - FORTUNELIT', 'EXP', 'SUGAR BAGS', 0, 12540, 0, 'AN LINE', 'RSIPL'), L('MS', 'MV - FORTUNELIT', 'EXP', 'RICE BAGS', 0, 7350, 2650, 'AN LINE', 'TSAS'),
 L('MS', 'MV - ABOUDI', 'EXP', 'RICE BAGS', 327, 1745, 2395, 'DBC', 'TRS'), L('MS', 'MV - ABOUDI', 'EXP', 'SUGAR BAGS', 363, 1740, 2260, 'DBC', 'RSIPL'), L('MRG 3', 'MV - TRUE MARINER', 'EXP', 'RICE BAGS', 0, 0, 25000, 'JM BAXI', 'RSIPL'),
 L('MS', 'MV - DARYA PRIYA', 'IMP', 'PINE LOGS', 1873, 12622, 32346, 'DBC', 'RSIPL'), L('MS', 'MV - MK LAMIS', 'EXP', 'RICE BAGS', 0, 1710, 9790, 'DBC', 'TRS/RSIPL'),
 L('OP', 'MV - LOLO GATE', 'EXP', 'RICE BAGS', 300, 1600, 24400), L('OP', 'MV - DARYA PRIYA', 'IMP', 'PINE LOGS', 1873, 11944, 33024), L('IFFCO', 'MV - TRUE MARINER', 'EXP', 'RICE BAGS', 1500, 1949, 23051),
 L('IFFCO/CJ 10', 'MV - CAPTAINANNIS L', 'EXP', 'RICE BAGS', 1548, 12502, 5298), L('IFFCO', 'MV - MK LAMIS', 'EXP', 'RICE BAGS', 1000, 3125, 8375)]
open('/home/claude/in29/d29_ms.txt', 'w', encoding='utf-8').write('\n'.join(TXT) + '\n')
out = subprocess.run(['python3', '-I', '/home/claude/berth-board/tools/barge_from_dpr.py', '/home/claude/in29/d29_ms.txt', '29.11', '11-29 07:00'], capture_output=True, text=True).stdout.rstrip('\n')
assert out.startswith("  {d:'29.11'") and out.endswith("]},"), out[-300:]
out = out.replace("n:'Aboudi',", "n:'Aboudi D',").replace("ag:'Jm Baxi'", "ag:'JM Baxi'").replace("n:'Darya Priya'", "n:'Dariya Priya'")
print(out[:2200])
B.rep("const MSWORK={days:[\n", "const MSWORK={days:[\n" + out + "\n")
# ---- movements
MVN = ['HM signal 28 Nov amendment sheet (disp 19:10, run to 01:35) and 29 Nov sheet (disp 07:00, 09:10), with the hours of DPR 29.11 — cargo berths, 28 / 29 Nov', [
 ['20:15', 'OUT', 'Asian Summit', 'CJ-5 · 30½–39¼ → OTB', 'Yadav', '11-28 20:15', 'completed 17:40, left the berth 20:15 — signal RT OUT 20:00'],
 ['21:30', 'OUT', 'Zheng Hui', 'CJ-8 · 58–67¾ → OTB', 'Yadav', '11-28 21:30', 'completed 18:40 — signal OUT 21:30, the 23:30 struck out'],
 ['22:15', 'SHIFT', 'AG Varvara', 'CJ-13 · 111¾–125 → CJ-5 · 30½–39¼', 'Verma', '11-29 00:12', 'port convenience · work stopped 19:30, left 22:15, re-made fast 00:12, resumed 01:50'],
 ['o/c', 'IN', 'Zheng Run', 'OTB → CJ-8 · 58–67¾', 'Yadav', '11-29 01:12', 'made fast 01:12, commenced 02:50 · HP(50K)'],
 ['o/c', 'IN', 'Xin Bo', 'OTB → CJ-13 · 113–125¼', 'Verma', '11-29 03:40', 'made fast 03:40, commenced 06:05 · SGR · Mihir & Co — the programme had her for CJ-16'],
 ['05:00', 'OUT', 'MSC Magali', 'CJ-16 · 169½–188 → OTB', 'Bali', '11-29 05:00', 'CANCELLED — "due to delay in cargo operation"'],
 ['p/c', 'IN', 'Pacific Apex', 'OTB → 173½–188', 'Bali', '11-29 05:30', 'CANCELLED — "as berth not vacant"'],
 ['p/c', 'IN', 'Meghna Prestige', 'OTB → 160½–171¾', 'Karan', '11-29 05:30', 'CANCELLED — "as berth not vacant"'],
 ['06:30', 'OUT', 'Hai Nam 81', 'CJ-15A · 157½–166¼ → OTB', 'Bali', '11-29 06:55', 'completed 04:50, left the berth 06:55 — the programme had 01:54'],
 ['06:00', 'IN', 'Star Unity', 'OTB → "OJ-08"', 'Karan', '11-29 06:00', 'rice-bag vessel · as written on both sheets — not a cargo-jetty berth'],
 ['07:15', 'WARP', 'Blue Shark', 'CJ-14 · 128–141 → 126¼–139¼', 'Sachin', '11-29 07:15', 'to make room for the tug'],
 ['08:15', 'WARP', 'Xin Hai Tong 71', 'CJ-15 · 143–156¼ → 141¾–155', 'Sachin', '11-29 08:15', 'to make room for the tug'],
 ['o/c', 'IN', 'Tug Marigold + barge Alaacrity 666', 'OTB → 156¼–159¼', 'Goel', '11-29 09:00', 'speed 6.0 knots · 3 panels between CJ-15 and CJ-15A · not on the programme — est'],
 ['09:00', 'OUT', 'MSC Magali', 'CJ-16 · 169½–188 → OTB', 'Goel', '11-29 09:00', 'completed 07:30 · 29 Nov sheet'],
 ['o/c', 'IN', 'Meghna Prestige', 'OTB → CJ-15A · 160½–171¾', 'Karan', '11-29 09:30', 'GOVT(30K) — the programme had her for CJ-13 · est'],
 ['o/c', 'IN', 'Pacific Apex', 'OTB → CJ-16 · 173½–188', 'Goel', '11-29 11:00', 'HP(50K) · behind MSC Magali — the programme had her for CJ-15A · est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
# ---- stevedores: the DPR is a PDF today, so the list is carried forward by hand — same names as 28.11 for the vessels still on the sheet, new entries for the vessels that began
i0 = B.s.index("const STV={"); i1 = B.s.index("\n", i0); stv = B.s[i0:i1]
for k in ['MANTASENA','DSMLONDON','SAFIALFA','AGVARVARA','KATERINAK','JUMBOKINETIC','BLUESHARK','XINHAITONG71','PIONEERFORTUNE','LOLOGATE','LANNANAREE','CRYSTALO','DARYAPRIYA','TRUEMARINER','CAPTAINANNISL','ABOUDID','MKLAMIS','SHREEKRISHNAIX','AFRICANLOON','SHENGTAI','ARISTONBULKER','FORTUNELIT','HAINAM81','MSCMAGALI','ZHENGHUI','ASIANSUMMIT']:
    m = re.search(r"'" + k + r"':\[(?:\[[^\]]*\],?)*\['(\d\d-\d\d)','11-28','((?:[^'\\]|\\.)*)'\]\]", stv)
    if not m: B.die('STV ' + k)
    seg = m.group(0); stv = stv.replace(seg, seg[:-len("'11-28','" + m.group(2) + "']]")] + "'11-29','" + m.group(2) + "']]")
assert stv.endswith('};'), stv[-40:]
stv = stv[:-2] + ",'XINBO':[['11-29','11-29','Mihir & Co']],'ZHENGRUN':[['11-29','11-29','SSS']],'PACIFICAPEX':[['11-29','11-29','Inayat']],'TUGMARIGOLDBARGEALAACRITY666':[['11-29','11-29','AML']]};"
B.s = B.s[:i0] + stv + B.s[i1:]
B.rep("const PROG_SAIL=new Set(['Asian Summit',", "Object.assign(LOA,{'Tug Marigold + barge Alaacrity 666':66});\nconst PROG_SAIL=new Set(['Asian Summit',")
# ---- header
B.rep('<span class="sc"><i>DPR</i><b>28.11</b></span><span class="sc"><i>Signals to</i><b>28 Nov day sheet (disp 1045)</b></span>', '<span class="sc"><i>DPR</i><b>29.11</b></span><span class="sc"><i>Signals to</i><b>29 Nov sheet (disp 0910)</b></span>')
B.rep("DPR 28.11 (position 07:00) · HM signal sheets to the day sheet of 28 Nov (disp 10:45)", "DPR 29.11 (position 07:00) · HM signal sheets to the sheet of 29 Nov (disp 07:00, 09:10)")
B.rep("const BOARD_SRC='programme 29.11 (meeting of 28 Nov;", "const BOARD_SRC='DPR 29.11 (0700, PDF) · HM signal 29 Nov new & amendment sheet (disp 0700, 0910) · HM signal 28 Nov amendment sheet (disp 1910, run to 0135) · team\\'s answers 29 Nov 0337 · programme 29.11 (meeting of 28 Nov;")
B.save(); print('saved 95b')
