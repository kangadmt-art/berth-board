#!/usr/bin/env python3
# apply108b — v312 part 2 (Mihir 3 Dec 00:25, no text): DPR 02.12 (xlsx) + list 02.12 at-berth sheet + PROGRAMME 03.12 (meeting of 2 Dec scored) + HM signals of 2 Dec.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 03.12'); q = B.q
BASE = DT.datetime(2026, 12, 2, 7, 0)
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
D = 'DPR 02.12'; L = 'LIST 02.12'; P = 'PROGRAMME 03.12'; SE = 'HM SIGNAL 2 Dec evening sheet as amended (disp 16:15, 18:30, 18:50)'; SN2 = 'HM SIGNAL 2 Dec night sheet as amended (disp 22:55 on 1 Dec)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---------------- V ----------------
vedit("{b:'9',n:'Pioneer Fortune',", [("t:'12-02 02:25',est:1,", "t:'12-02 20:00',")], SE + ": RT OUT 20:00 on 2 Dec · Capt Goel · 69–76¼ → OTB → PROPEL FORTUNE. " + D + ": 2,860 MT in 24 h — 24,383 loaded, 697 left.")
vedit("{b:'5',n:'AG Varvara',", [], D + ": 42,648 pcs / 5,800 CBM in 24 h on 12 hooks — her best day; 29,612 CBM off, 9,500 left → about " + eta(9500, 5800) + " at this rate. " + L + ": ETC still 5 Dec 08:52.")
vedit("{b:'15A',n:'Meghna Prestige (salt, next call)',", [("t:'12-01 21:00'", "t:'12-01 21:05'")], D + ": COMPLETED 18:00, LEFT THE BERTH 21:05 on 1 Dec — 60,001 MT.")
vedit("{b:'16',n:'KM Jakarta',", [("t:'12-02 06:00'", "t:'12-02 06:35'")], D + ": 41,714 MT in her last day — COMPLETED 04:00, LEFT THE BERTH 06:35 on 2 Dec · 60,714 MT.")
vedit("{b:'15',n:'Rex',", [("t:'12-02 05:45'", "t:'12-02 06:15'")], D + ": 43,648 MT in her last day — COMPLETED 00:30, LEFT THE BERTH 06:15 on 2 Dec · 63,785 MT.")
vedit("{b:'13',n:'Bunun Miracle',", [], D + ": commenced 07:45 on 1 Dec, COMPLETED 05:00 on 2 Dec — 32,000 MT inside her 24 hours. " + SN2 + ": OUT on completion · Capt Sandeep, his second move (after Theresa at 07:00).")
vedit("{b:'13',n:'Kurushima',", [("f:'12-02 09:30',t:'12-03 09:30',est:1,", "f:'12-02 10:00',t:'12-02 21:30',")], SE + ": OUT 21:30 on 2 Dec · Capt Mittal · 113–124½ → OTB — done in about 12 hours. " + SN2 + ": IN on completion · Capt Sandeep, his third move → alongside about 10:00 on 2 Dec, est. " + L + ": 24 HRS · at CJ-13 \"B'TODAY\".")
vedit("{b:'4',n:'Sea Postman',", [("f:'12-02 01:30',t:'12-03 11:30',est:1,", "f:'12-02 03:00',t:'12-03 13:00',")], P + ": OUT 3 DEC 13:00 · draft 10.6 m → TOMKAR, GOVT(30K). " + L + ": GOV \"GOVT (30K)\" · MADE FAST 2 Dec 03:00, commenced 04:35 · norm 30,000 · ETC 3 DEC 13:00. " + D + ": 3,000 MT by 07:00; 36,903 left (the DPR counts 39,903) · stevedore Samudra / SAS.")
vedit("{b:'16',n:'Feng Shou Hai',", [("nm:49000,", "nm:40000,"), ("f:'12-02 08:30',t:'12-03 16:00'", "f:'12-02 09:30',t:'12-03 23:50'")], L + ": HP · at CJ-16 \"B'TODAY\" · NORM 40,000 (the programme printed 49K) → 60,500 MT takes about 36 hours → about 3 Dec 23:50, est. " + SN2 + ": IN on completion · Capt Madaan, his second move (after Gibe at 07:50) → alongside about 09:30 on 2 Dec, est. PROGRAMME 03.12: not declared.")
vedit("{b:'15A',n:'Jiaxin',", [("nm:49000,", "nm:40000,"), ("f:'12-02 00:30',t:'12-03 05:15',est:1,", "f:'12-02 01:48',t:'12-03 12:40',")], P + ": OUT 3 DEC 12:40 · draft 12.8 m → STAR NEW LONDON, HP(40K). " + L + ": HP · MADE FAST 2 Dec 01:48, commenced 02:40 · NORM 40,000 · ETC 3 DEC 12:40 — she is an HP vessel, as taken. " + D + ": 2,440 MT by 07:00; 52,360 left · stevedore GFPL.")
vedit("{b:'15',n:'Josco Taicang',", [], L + ": PROJECT/STEEL · at CJ-15 \"B'TODAY\" · no norm. " + D + ": berthing today — 1,450 packages / 15,424 MT to discharge.")
vedit("{b:'10',n:'Marsal',", [("t:'12-05 06:00',est:1,", "t:'12-05 02:20',est:1,")], D + ": 2,851 MT in 24 h on 9 hooks — 3,001 loaded, 7,999 left → about " + eta(7999, 2851) + " at this rate.")
vedit("{b:'8',n:'Tai Keystone',", [], D + ": 12,518 MT in 24 h on 6 hooks — 25,721 off, 44,146 left → about " + eta(44146, 12518) + " at this rate; list ETC 6 Dec 06:52.")
vedit("{b:'7',n:'Princess Manissa',", [("t:'12-01 19:15'", "t:'12-01 20:05'")], D + ": 10,010 MT in her last day — COMPLETED 18:45, LEFT THE BERTH 20:05 on 1 Dec · 21,350 MT. She FINISHED her cargo — the board's remark of last night that she left with cargo was wrong.")
vedit("{b:'7',n:'New Joyful',", [("f:'12-01 20:45',t:'12-04 07:45',est:1,", "f:'12-01 20:48',t:'12-04 09:01',")], L + ": SAAGAR · MADE FAST 1 Dec 20:48, commenced 22:50 · norm 21,850 · ETC 4 DEC 09:01. " + D + ": 8,832 MT in 8 hours on 9 hooks (about 26,000 a day); 44,178 left → about 4 Dec 00:00 at this rate.")
vedit("{b:'1',n:'Propel Success',", [("t:'12-02 21:19',lt:", "t:'12-02 23:00',lt:")], SE + ": RT OUT 23:00 on 2 Dec (01:00 on the first issue) · Capt Goel · 8¾–N → OTB. " + P + ": OUT 3 Dec 01:00 · draft 6.5 m → STAR UNITY, 24 hrs. " + D + ": 19,678 MT in 24 h on 12 hooks — 47,638 off, 7,120 left → about " + eta(7120, 19678) + " at this rate.")
vedit("{b:'2',n:'Crystal Land',", [], D + ": 4,950 MT in 24 h on 12 hooks — 8,994 loaded, 22,706 left → about " + eta(22706, 4950) + " at this rate; list ETC 5 Dec 14:47.")
vedit("{b:'6',n:'Katerina K',", [("t:'12-10 06:00',est:1,", "t:'12-09 23:00',est:1,")], D + ": bentonite / kaolin 4,198 MT in 24 h on 12 hooks — 18,991 loaded; left 7,382 + soya bean meal 20,600 = 27,982 → about " + eta(27982, 4198) + " at this rate.")
vedit("{b:'14',n:'Blue Shark',", [("t:'11-30 13:00',", "t:'12-03 11:00',lt:'11-30 13:00',")], P + ": OUT 3 DEC 11:00 · draft 10.0 m → the tug + barge (coastal). Declared at last — 70 hours past her list ETC. " + D + ": 1,671 MT in 24 h on 7 hooks — 20,888 loaded, 5,594 left; she will leave with cargo on the quay.")
NEWV = [
 "{b:'1',n:'Star Unity',p:[0,8],c:'Rice bags',q:42000,u:'MT',cat:'24H',f:'12-03 02:30',t:'12-04 02:30',est:1,note:'" + q(P + ": IN at CJ-1 · 8–N · 24HS behind Propel Success · night berthing, starboard. " + SE + ": IN on completion · Capt Mittal, after Zahra (02:00) · OTB → 8–N · on the flood → alongside about 02:30 on 3 Dec, est; 24 hours → about 02:30 on 4 Dec. " + L + ": 24H 1 · 8K 9 · GEN 19 · rice bags 42,000 MT EXP · 189.9 m · \"1 TO 5\". 42,000 MT of bags cannot be loaded in 24 hours — taken as a part loading, the rest at anchorage.") + "'},",
 "{b:'9',n:'Propel Fortune',p:[69,77.25],c:'Iron ore pellets',q:54866,u:'MT',cat:'PPP',f:'12-02 21:30',t:'12-05 21:30',est:1,note:'" + q(P + ": IN at CJ-9 · 69–77¼ · GFPL behind Pioneer Fortune (OUT 2 Dec 20:00) · night berthing, port side — a COASTAL / 30K-line vessel taken to the GFPL berth, outside the priority places. " + SE + ": IN on completion · Capt Goel · on the ebb → alongside about 21:30 on 2 Dec, est. " + L + ": 30K line 3 (her Coastal number is gone) · pellets 54,866 MT IMP · 189.99 m · draft 12.8 m. About 3 days at 18,400 a day → about 5 Dec 21:30, est.") + "'},",
 "{b:'13',n:'Tug Canara Jog + barge RMG 254',p:[113,118],c:'Coated pipes',q:4000,u:'MT',cat:'COASTAL',f:'12-03 00:30',t:'12-04 12:00',est:1,note:'" + q(SE + ": IN on completion · Capt Goel, after Propel Success (23:00) · OTB → 113–118 — the west end of CJ-13, behind Kurushima (OUT 21:30). " + P + " has her at CJ-14 · 126–132½ · CSTL behind Blue Shark (11:00 on 3 Dec): THE SIGNAL DIFFERS FROM THE PROGRAMME and is followed. " + L + ": CSTL 1 · 24H 2 · coated pipes 4,000 MT EXP · readiness 1 Dec 11:00. Alongside about 00:30 on 3 Dec, est; about a day and a half → 4 Dec 12:00, est.") + "'},",
 "{b:'4',n:'Tomkar',nm:30000,p:[20.75,29.5],c:'Ball clay',q:33500,u:'MT',cat:'GOV',via:'30k/25k quote (Sr No 7)',f:'12-03 15:00',t:'12-04 19:50',est:1,note:'" + q(P + ": IN at CJ-4 · 20¾–29½ · GOVT(30K) behind Sea Postman (OUT 3 Dec 13:00) · sailing draft 10.7 m. " + L + ": 30K line 1 · 24H 3 · ball clay 33,500 MT EXP · 199.9 m · \"DD 10.70\". Alongside about 15:00 on 3 Dec, est; at 30,000 a day → about 4 Dec 19:50, est.") + "'},",
 "{b:'15A',n:'Star New London',nm:40000,p:[160.5,171.75],c:'Salt in bulk',q:61150,u:'MT',cat:'HP',f:'12-03 14:40',t:'12-05 05:20',est:1,note:'" + q(P + ": IN at CJ-15A · 160½–171¾ · HP(40K) behind Jiaxin (OUT 3 Dec 12:40) — THE BOARD'S READING HAD HER AT THIS BERTH. " + L + ": 30K line 2 · salt 61,150 MT EXP · 199.99 m · \"DD 13.50 M\". Alongside about 14:40 on 3 Dec, est; at 40,000 a day → about 5 Dec 05:20, est.") + "'},",
 "{b:'14',n:'Glimlit',nm:6500,p:[119.5,130.5],c:'Rice + lentils in bags',q:27560,u:'MT',cat:'BIT',via:'6.5K line · vacant Bitumen place · break bulk',f:'12-03 13:00',t:'12-07 19:00',est:1,note:'" + q(P + ": IN at CJ-13 · 113–124½ · BIT(6.5K) behind Kurushima · \"REQUESTED FOR CJ-02 & 03\" — the vacant Bitumen place goes to the 6.5K line, as circular 5237 (iii) says and the board read. BUT the evening signal has put the tug + barge at 113–118, so those panels are not free for her: THE BOARD HAS PLACED HER BETWEEN CJ-13 AND CJ-14 FROM ABOUT 13:00 ON 3 DEC (after Blue Shark, 11:00) — A GUESS; she is on no signal sheet yet, and she has asked for CJ-2 / 3. " + L + ": 8K 1 · GEN 8 · rice + lentils in bags 27,560 MT EXP · 169.37 m. At 6,500 a day → about 7 Dec 19:00, est.") + "'},",
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(" " + x for x in NEWV) + "\n" + B.s[b + 1:]
for n in ['Star Unity', 'Propel Fortune', 'Tug Canara Jog + barge RMG 254', 'Tomkar', 'Star New London', 'Glimlit']: B.wdel(n)
B.rep("'Josco Taicang':197,'Jiaxin':189.99});", "'Josco Taicang':197,'Jiaxin':189.99,'Star Unity':189.9,'Propel Fortune':189.99,'Tug Canara Jog + barge RMG 254':76.2,'Tomkar':199.9,'Star New London':199.99,'Glimlit':169.37});")
a, b = B.line_of(" ['Manta Sena (balance)',"); ln = B.s[a:b]; o = "null,{'24H':98},'"; assert ln.count(o) == 1
B.s = B.s[:a] + ln.replace(o, "'11-30 17:35',{'24H':4,GEN:27},'" + q(L + ": NOW READY — readiness 30 Nov 17:35 · 24H 4 · GEN 27 · 7,467 MT left · ")) + B.s[b:]
B.rep("const PROG_SAIL=new Set(['Meghna Prestige (salt, next call)',", "const PROG_SAIL=new Set(['Propel Success','Sea Postman','Kurushima','Blue Shark','Jiaxin','Pioneer Fortune','Meghna Prestige (salt, next call)',")
ML = {'d': '12-02', 'at': '12-01 23:08', 'basis': 'board v311 — NOT SENT TO MIHIR: the papers of 2 Dec reached the board after the meeting, so this is the board\'s standing reading of the night before, not a call', 'prog': '03.12',
      'call': [['Aboudi D', '3'], ['Glimlit', '1'], ['Star New London', '15A'], ['Tomkar', '13'], ['JSW Manikgad', '4'], ['Century Zhengzhou', '14'], ['Propel Fortune', '16']],
      'got': [['Star Unity', '1'], ['Tomkar', '4'], ['Propel Fortune', '9'], ['Glimlit', '13'], ['Tug Canara Jog + barge RMG 254', '14'], ['Star New London', '15A']],
      'note': "SIX BERTHS GIVEN. ONE READING RIGHT WITH ITS BERTH — STAR NEW LONDON at CJ-15A (the board had her under the Govt place on 30K; she got HP at 40K). Three more vessels were right at another berth: GLIMLIT (the vacant Bitumen place through the 6.5K line, as read — CJ-13, not CJ-1), TOMKAR (the Govt place on 30K at CJ-4 — the board had her under 24 hrs at CJ-13) and PROPEL FORTUNE (taken to the GFPL berth CJ-9, outside the priority places — the board had her for HP at CJ-16). "
              "Missed: STAR UNITY — a rice-bag vessel who joined the 24-hours line on list 02.12 (24H 1) and got CJ-1; and the TUG + BARGE (Coastal 1 on list 02.12). The board had not seen list 02.12. Wrong: Aboudi D at CJ-3 (that berth is not being used), JSW Manikgad, Century Zhengzhou. "
              "HP is now printed at 40K and the list gives Jiaxin and Feng Shou Hai a norm of 40,000 — the \"49K\" of programme 02.12 did not hold. "
              "DECLARATIONS: Propel Success, Sea Postman, Kurushima, Blue Shark and Jiaxin are out on programme 03.12 — the board had all five; it also had Feng Shou Hai, who is not declared (her norm is 40,000, not 49,000). Century Zhengzhou never berthed."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
MVN = [SE + ' and ' + SN2 + ' — cargo berths', [
 ['07:50', 'OUT', 'Gibe', 'CJ-11 · 87–95 → OTB', 'Madaan', '12-02 07:50', 'container'],
 ['o/c', 'OUT', 'Bunun Miracle', 'CJ-13 · 113–124¾ → OTB', 'Sandeep', '12-02 08:30', '24 hrs — est'],
 ['o/c', 'IN', 'Feng Shou Hai', 'OTB → CJ-16 · 173½–188', 'Madaan', '12-02 09:30', 'HP — est'],
 ['o/c', 'IN', 'Kurushima', 'OTB → CJ-13 · 113–124½', 'Sandeep', '12-02 10:00', '24 hrs — est'],
 ['19:00', 'SHIFT', 'SSL Bharat', 'CJ-12 · 100–109 → OTB', 'Omesh', '12-02 19:00', 'container'],
 ['o/c', 'IN', 'Arista', 'OTB → CJ-12 · 102–109½', 'Omesh', '12-02 20:30', 'container · on the flood — est'],
 ['20:00', 'OUT', 'Pioneer Fortune', 'CJ-9 · 69–76¼ → OTB', 'Goel', '12-02 20:00', 'RT'],
 ['o/c', 'IN', 'Propel Fortune', 'OTB → CJ-9 · 69–77¼', 'Goel', '12-02 21:30', 'GFPL berth · on the ebb — est'],
 ['21:30', 'OUT', 'Kurushima', 'CJ-13 · 113–124½ → OTB', 'Mittal', '12-02 21:30', 'done in 12 hours'],
 ['23:00', 'OUT', 'Propel Success', 'CJ-1 · 8¾–N → OTB', 'Goel', '12-02 23:00', 'RT · 01:00 on the first issue'],
 ['o/c', 'IN', 'Tug Canara Jog + barge RMG 254', 'OTB → CJ-13 · 113–118', 'Goel', '12-03 00:30', 'coastal · programme had CJ-14 — est'],
 ['o/c', 'IN', 'Star Unity', 'OTB → CJ-1 · 8–N', 'Mittal', '12-03 02:30', '24 hrs · on the flood — est'],
 ['08:30', 'OUT', 'DP World Indus', 'CJ-11 · 87–96½ → OTB', 'Yadav', '12-03 08:30', 'container'],
 ['o/c', 'IN', 'TCI Anand', 'OTB → CJ-11 · 87–95½', 'Sandeep', '12-03 09:30', 'container · on the flood — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
# ---------------- DPR const from the xlsx ----------------
J = json.load(open('/home/claude/in02/dpr02.json')); rows = J[list(J.keys())[0]]
NM = {'JIA XIN': 'Jiaxin', 'SEA POSTMAN': 'Sea Postman', 'NEW JOYFUL': 'New Joyful', 'KURUSHIMA': 'Kurushima', 'JOSCO TAICANG': 'Josco Taicang', 'FENG SHOU HAI': 'Feng Shou Hai', 'ASIAN ARORA': 'Asian Aurora', 'GC ARGON': 'GC Argon', 'TPT MIND': 'TPT Mind', 'RB LEAH': 'RB Leah', 'TRUE MARINER': 'True Mariner', 'ARISTON BULKER': 'Ariston Bulker', 'LOLO GATE': 'Lolo Gate', 'MANTA SENA': 'Manta Sena', 'DSM LONDON': 'DSM London', 'CRYSTAL LAND': 'Crystal Land', 'SAFI ALFA': 'Safi Alfa', 'AG VARVARA': 'AG Varvara', 'KATERINA K': 'Katerina K', 'PROPEL SUCCESS': 'Propel Success', 'PRINCESS MANISSA': 'Princess Manissa', 'TAI KEYSTONE': 'Tai Keystone', 'PIONEER FORTUNE': 'Pioneer Fortune', 'MARSAL': 'Marsal', 'XIN BO': 'Xin Bo', 'BUNUN MIRACEL': 'Bunun Miracle', 'BLUE SHARK': 'Blue Shark', 'XIN HAI TONG 71': 'Xin Hai Tong 71', 'REX': 'Rex', 'TUG MARIGOLD + BARGE ALAACRITY 666': 'Tug Marigold + barge Alaacrity 666', 'MEGHNA PRESTIGE': 'Meghna Prestige (salt, next call)', 'PACIFIC APEX': 'Pacific Apex', 'KM JAKARTA': 'KM Jakarta',
      'ABOUDI': 'Aboudi D', 'DARYA PRIYA': 'Dariya Priya', 'MK LAMIS': 'MK Lamis', 'AFRICAN LOON ( MV )': 'African Loon', 'SHENG TAI ( DV )': 'Sheng Tai', 'CAPTAINANNIS L': 'Captainannis L', 'LPG/C KRUIBEKE': 'Kruibeke (LPG/C)', 'NO. 5 OCEAN PIONEER': 'No.5 Ocean Pioneer', 'YC AZALEA': 'YC Azalea', 'NOBLAR': 'Nobler', 'SHREE KRISHNA IX': 'Shree Krishna IX', 'CRYSTAL O': 'Crystal O', 'LOLO GATE': 'Lolo Gate', 'LANNA NAREE': 'Lanna Naree (reload)'}
LOC = {'CJ-15 A': 'CJ-15A', 'CJ-15 B': 'CJ-15A', 'T.T-1': 'TT-1', 'T.T-2': 'TT-2', 'T.T-3': 'TT-3', 'MRG 3': 'MS'}
def num(x):
    try: return float(str(x).replace(',', ''))
    except Exception: return 0.0
agg = {}; order = []
for r in rows:
    p = [('' if x is None else str(x).strip()) for x in r] + [''] * 24
    loc = re.sub(r'\s+', ' ', p[0]); loc = LOC.get(loc, loc)
    if not re.match(r'^(CJ-\d+A?|MS|OJ-\d|TT-\d)$', loc) and not (loc == 'BA' and 'KRISHNA' in p[1]): continue
    nm = re.sub(r'\s+', ' ', re.sub(r'^(MV|MT)\s*-\s*', '', p[1])).strip()
    if not nm or 'VACANT' in nm: continue
    if 'SHIFTED CJ 01' in p[20] or ('SHIFTED TO OTB' in p[20] and loc == 'OJ-3'): continue      # the stale half of a vessel that shifted (Propel Success at CJ-7, YC Azalea at OJ-3)
    n = NM.get(nm, ' '.join(w.capitalize() for w in nm.split()))
    if n == 'Marsal': loc = 'CJ-10'                                                               # printed under CJ-9; she lies at CJ-10 (list 01.12)
    k = (loc, n)
    if k not in agg: agg[k] = dict(loc=loc, n=n, ie=p[2], c=[], l24=0, upto=0, bal=0, g=[0, 0, 0], hk=0, rem=[]); order.append(k)
    a = agg[k]; a['c'].append(p[3].title()); a['l24'] += num(p[6]); a['upto'] += num(p[9]); a['bal'] += num(p[12])
    for i in range(3): a['g'][i] += int(num(p[13 + i]))
    a['hk'] += int(num(p[16]))
    if p[20]: a['rem'].append(re.sub(r'\s+', ' ', p[20]))
X = {'Sea Postman': dict(partial=1, comm='12-02 04:35'), 'New Joyful': dict(partial=1, comm='12-01 22:50'), 'Jiaxin': dict(partial=1, comm='12-02 02:40'), 'Kurushima': dict(partial=1, comm=None), 'Josco Taicang': dict(partial=1, comm=None), 'Feng Shou Hai': dict(partial=1, comm=None)}
CN = {'Sea Postman': 'Ball clay', 'New Joyful': 'Petcoke', 'Josco Taicang': 'Project / steel cargo', 'Manta Sena': 'Rice bags', 'DSM London': 'Rice bags + wheat flour + sugar bags', 'Katerina K': 'Kaolin + bentonite J-bags + soya bean meal', 'Blue Shark': 'Rice bags + wheat flour + sugar bags', 'AG Varvara': 'Pine logs', 'Xin Hai Tong 71': 'Packaged steel & project cargo', 'Tug Marigold + barge Alaacrity 666': 'Coated steel pipes', 'Rex': 'Ball clay', 'Marsal': 'Rice bags & fabric rolls', 'Princess Manissa': 'Rock phosphate'}
ROWS = []
for k in order:
    a = agg[k]; l24, upto, bal = int(round(a['l24'])), int(round(a['upto'])), int(round(a['bal']))
    c = CN.get(a['n'], ' + '.join(dict.fromkeys(a['c'])))
    note = '{:,} in 24 h'.format(l24) + (' on %d hooks' % a['hk'] if a['hk'] else '') + ' — {:,} done, {:,} left'.format(upto, bal)
    x = X.get(a['n'], {})
    if bal > 0 and l24 > 0 and not x.get('partial'): note += ' → about ' + eta(bal, l24) + ' at this rate'
    if x.get('rate') and bal > 0: note += ' → about ' + eta(bal, x['rate']) + ' at ' + '{:,}'.format(x['rate']) + ' a day'
    if a['rem']: note += ' · ' + ' · '.join(a['rem'])
    d = {'loc': a['loc'], 'n': a['n'], 'ie': a['ie'], 'c': c, 'l24': l24, 'upto': upto, 'bal': bal, 'g': '/'.join(str(v) for v in a['g']) if sum(a['g']) else '', 'hk': a['hk']}
    d.update(x); d['note'] = note; ROWS.append(d)
print(len(ROWS), 'DPR rows'); print([(r['loc'], r['n'], r['l24'], r['bal']) for r in ROWS if r['loc'].startswith('CJ')])
a = B.s.index("const DPR={d:'01.12.2026'"); e = B.s.index("\n ]};\n", a) + len("\n ]};")
old = B.s[a:e].split('\n'); ri = next(i for i, l in enumerate(old) if l.startswith(' rows:[')); keep = old[2:ri]
B.s = B.s[:a] + ("const DPR={d:'02.12.2026',asOf:'12-02 07:00',src:'DPA Traffic Dept Daily Performance Report, position 0700 hrs 2 Dec (xlsx from Mihir, 3 Dec 00:25)',\n"
 " tot:{dry:212957,dryL:153388,dryU:59569,ms:7921,kict:24868,tuna:21308,oj:48674,vad:338351,all:654079,gangs:'PR 19 · TR 6 · 48 + 6W gangs demanded / 48 + 6W supplied',rakes:'3 released (indent 2, balance 2)',wb:698,sail:''},\n"
 + "\n".join(keep) + ("\n" if keep else "") + " rows:[\n  " + ",\n  ".join(js(r) for r in ROWS) + "\n ]};") + B.s[e:]
out = subprocess.run(['python3', '-I', '/home/claude/berth-board/tools/barge_from_dpr.py', '/home/claude/in02/dpr02.txt', '02.12', '12-02 07:00'], capture_output=True, text=True).stdout.rstrip('\n')
assert out.startswith("  {d:'02.12'") and out.endswith("]},"), out[-300:]
out = out.replace("n:'Aboudi',", "n:'Aboudi D',").replace("ag:'Jm Baxi'", "ag:'JM Baxi'").replace("n:'Darya Priya'", "n:'Dariya Priya'").replace("n:'Mk Lamis'", "n:'MK Lamis'")
B.rep("const MSWORK={days:[\n", "const MSWORK={days:[\n" + out + "\n")
# ---------------- stevedores (29.11 was a PDF: still carried by hand) ----------------
i0 = B.s.index("const STV={"); i1 = B.s.index("\n", i0); stv = B.s[i0:i1]; n = 0
keys = set(re.sub(r'[^A-Z0-9]', '', re.sub(r'\(.*?\)', '', r['n'].upper())) for r in ROWS)
def ext(m):
    global n
    if m.group(1) in keys or m.group(1) in ('DARYAPRIYA', 'ABOUDID', 'MEGHNAPRESTIGE'): n += 1; return m.group(0)[:-len("'12-01','" + m.group(3) + "']]")] + "'12-02','" + m.group(3) + "']]"
    return m.group(0)
stv = re.sub(r"'([A-Z0-9]+)':\[(?:\[[^\]]*\],?)*\['(\d\d-\d\d)','12-01','((?:[^'\\]|\\.)*)'\]\]", ext, stv)
stv = stv[:-2] + ",'SEAPOSTMAN':[['12-02','12-02','Samudra / SAS']],'NEWJOYFUL':[['12-02','12-02','RSIPL']],'JIAXIN':[['12-02','12-02','GFPL']]};"
B.s = B.s[:i0] + stv + B.s[i1:]; print('STV extended', n)
# ---------------- header ----------------
B.rep("const NOW=h('12-01 23:08');", "const NOW=h('12-03 00:25');")
B.rep("const PROG_END=h('12-02 18:00'); // programme 02.12 (meeting of 1 Dec)", "const PROG_END=h('12-03 18:00'); // programme 03.12 (meeting of 2 Dec)")
B.rep('<i>List</i><b>01.12</b>', '<i>List</i><b>02.12</b>'); B.rep('<i>Programme</i><b>02.12</b>', '<i>Programme</i><b>03.12</b>'); B.rep("<i>DPR</i><b>01.12</b>", "<i>DPR</i><b>02.12</b>")
B.rep('<i>Signals to</i><b>2 Dec night sheet (disp 2200, 1 Dec)</b>', '<i>Signals to</i><b>2 Dec evening sheet (disp 1850)</b>')
B.rep("berthing list 01.12 (no list came for 22.11 or 24.11) · programme 02.12 ·", "berthing list 02.12 (no list came for 22.11 or 24.11) · programme 03.12 ·")
B.rep("const BOARD_SRC='", "const BOARD_SRC='programme 03.12 (meeting of 2 Dec) · list 02.12 · DPR 02.12 (0700) · HM signal 2 Dec evening sheet as amended (disp 1615, 1830, 1850) · HM signal 2 Dec night sheet as amended (disp 2255) · ")
B.save(); print('saved 108b')
