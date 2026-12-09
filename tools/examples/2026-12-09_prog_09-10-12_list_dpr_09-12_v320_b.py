#!/usr/bin/env python3
# apply116b — v320 (Mihir 9 Dec 17:52, no text): PROGRAMME 09.12 (call of 8 Dec scored) + PROGRAMME 10.12 + LIST 09.12 and its revision + DPR 09.12 + HM signals 8 Dec day (amended 12:25) and night (disp 16:50, 20:15) + DPA Tide Tables 2027 (register entry only). On the untrimmed v319.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 10.12'); q = B.q
BASE = DT.datetime(2026, 12, 9, 7, 0)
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
D = 'DPR 09.12'; L = 'LIST 09.12 (revised)'; P9 = 'PROGRAMME 09.12'; P = 'PROGRAMME 10.12'; SN = 'HM SIGNAL 8 Dec night sheet (disp 16:50, re-issued 20:15)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'1',n:'Fortunelit',", [("t:'12-10 08:46',", "t:'12-09 15:00',lt:'12-10 08:46',")], P9 + ": OUT 9 DEC 15:00 · draft 10.5 m → ARRABBIATA, BIT(6.5K) — declared a day ahead of her list ETC, as the board called. " + D + ": COMPLETED 02:05 on 9 Dec — 18,000 MT of rice.")
vedit("{b:'4',n:'Glimlit',", [("t:'12-08 16:00',lt:'12-08 04:09',", "t:'12-08 16:20',lt:'12-08 04:09',")], D + ": lentils done 10:40, rice COMPLETED 16:00, LEFT THE BERTH 16:20 on 8 Dec — 27,560 MT, the whole cargo.")
vedit("{b:'4',n:'Lem Gladiolus',", [("f:'12-08 17:30',t:'12-10 11:30',est:1,", "f:'12-08 17:20',t:'12-09 21:00',lt:'12-10 11:20',est:1,")], P + ": \"NIGHT SHIFTING FROM CJ-04 TO CJ-07. PORT C.\" → 50–57, behind Kerem (OUT 9 Dec 19:30); LADY NAEIMA takes CJ-4. Taken as leaving CJ-4 about 21:00 on 9 Dec, est. " + L + ": COASTAL \"CSTL(30K)\" · MADE FAST 8 Dec 17:20, commenced 18:20 · norm 30,000 · ETC 10 Dec 11:20. " + D + ": 14,500 MT in her first 12½ hours on 8 hooks; 35,500 left.")
vedit("{b:'7',n:'Magda P',", [], D + ": COMPLETED 12:30, LEFT THE BERTH 17:30 on 8 Dec — 27,756 MT; she is at TT-4 for her DAP (made fast 9 Dec 03:30).")
vedit("{b:'7',n:'Kerem',", [("f:'12-08 19:00',t:'12-09 19:00',est:1,", "f:'12-08 19:30',t:'12-09 19:30',")], P + ": OUT 9 DEC 19:30 · draft 10.3 m · night sailing → Lem Gladiolus shifts in. " + L + ": 24 HRS · MADE FAST 8 Dec 19:30, commenced 22:15 · ETC 9 Dec 19:30. " + D + ": 18,000 MT in her first 9 hours on 13 hooks; 10,824 left.")
vedit("{b:'8',n:'Eternal Stars',", [("t:'12-08 16:02',", "t:'12-08 23:55',lt:'12-08 16:02',")], D + ": COMPLETED 19:00, LEFT THE BERTH 23:55 on 8 Dec — 72,000 MT. " + P9 + ": OUT 8 Dec 21:00 → SEA AASCEND, HP(50K) — as the board called.")
vedit("{b:'13',n:'HTK Fortune',", [("t:'12-09 22:23',", "t:'12-09 16:00',lt:'12-09 22:23',")], P9 + ": OUT 9 DEC 16:00 · draft 10.5 m → PAIWAN ACE, SGR — declared at the meeting of 8 Dec, six hours ahead of her list ETC (the board had called \"not declared\"). " + D + ": 24,300 MT IN 24 H on 12 hooks (norm 17,250) — 29,000 loaded, 3,050 left at 07:00 on 9 Dec → about " + eta(3050, 24300) + " at this rate.")
vedit("{b:'14',n:'Yangtze Alpha',", [("t:'12-09 02:27',", "t:'12-09 03:10',lt:'12-09 02:27',")], D + ": COMPLETED 02:00, LEFT THE BERTH 03:10 on 9 Dec — salt 37,196 + stone chips 18,000 MT.")
vedit("{b:'15',n:'Boa',", [("t:'12-08 12:00',lt:'12-08 02:10',", "t:'12-08 12:15',lt:'12-08 02:10',")], D + " (sailing table): left CJ-15 12:15 on 8 Dec.")
vedit("{b:'15',n:'Century Zhengzhou',", [("f:'12-08 13:30',t:'12-10 14:30',est:1,", "f:'12-08 13:06',t:'12-10 14:30',lt:'12-10 16:09',")], P + ": OUT 10 DEC 14:30 · draft 13.7 m → BLUE CECIL, CSTL(30K). " + L + ": MADE FAST 8 Dec 13:06, commenced 14:00 · norm 30,000 · ETC 10 Dec 16:09. " + D + ": 25,300 MT in her first 17 hours on 15 hooks; 36,020 left.")
vedit("{b:'15A',n:'Katerina K',", [("t:'12-10 03:48',", "t:'12-09 05:10',lt:'12-10 03:48',")], D + ": soya bean meal COMPLETED 19:30 on 8 Dec, J-bags 00:05, LEFT THE BERTH 05:10 ON 9 DEC — 46,128 MT. " + P9 + " had her out at 17:30 on 9 Dec; she left twelve hours earlier.")
vedit("{b:'16',n:'Dariya Priya',", [("t:'12-10 13:50',lt:'12-10 13:50',", "t:'12-08 21:25',lt:'12-10 13:50',")], D + ": COMPLETED 17:30, LEFT THE BERTH 21:25 on 8 Dec — 160,848 pcs / 44,968 CBM. " + SN + ": OUT 21:00 · Capt Goel.")
vedit("{b:'10',n:'Seagautam',", [("t:'12-08 07:30',", "t:'12-08 08:00',")], D + " (sailing table): left CJ-10 08:00 on 8 Dec.")
vedit("{b:'10',n:'Haj Abdallah T',", [], L + ": MADE FAST 8 Dec 09:00, commenced 15:05. " + D + ": 1,180 MT of rice by 07:00 on 9 Dec on 2 hooks; 5,270 rice + 1,250 lentils left.")
vedit("{b:'9',n:'Cleantec',", [("t:'12-11 03:00',est:1,", "t:'12-12 04:00',est:1,")], D + ": 24,945 pcs / 7,411 CBM IN 24 H on 12 hooks (stevedore GFPL) — 7,528 off, 21,338 left → about " + eta(21338, 7411) + " at this rate.")
vedit("{b:'6',n:'Sohar',", [("p:[41.5,49.75]", "p:[40.5,49]")], P + ": \"NIGHT WARPING AT PANELS\" → 40½–49 (to make room for Lem Gladiolus at 50–57). " + D + ": 11,342 MT in 24 h on 12 hooks — 25,969 off, 27,231 left → about " + eta(27231, 11342) + " at this rate.")
vedit("{b:'5',n:'Deniz ID',", [], D + ": 4,032 MT in 24 h on 12 hooks — 8,675 left → about " + eta(8675, 4032) + " at this rate; list ETC 12 Dec 00:58.")
vedit("{b:'2',n:'Porto Fiscardo',", [], D + ": 7,320 MT in 24 h on 12 hooks — 17,105 loaded, 32,895 left.")
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))
NEWV = [
 V('1', 'Arrabbiata', (0, 7.5), 'Rice in bags', 32637, 'MT', 'BIT', '12-09 16:30', '12-14 17:00', P9 + ": IN at CJ-1 · 7½–N · BIT (6.5K) · \"SHIFTING FROM OJ-8 TO CJ-01 ON AGENT'S A/C\" · behind Fortunelit (OUT 9 Dec 15:00). " + L + ": BITUMEN place · \"B'TODAY\" · rice in bags 32,637 MT to load here (total 34,150; she began at oil jetty 8 on 8 Dec) · norm 6,500 · agent B Shg. THE VACANT BITUMEN PLACE WENT TO THE 6.5K LINE THIS TIME (she was 6.5K 3 on list 07.12). Alongside about 16:30 on 9 Dec, est; at 6,500 a day → about 14 Dec 17:00, est.", nm=6500, via='6.5K line · vacant Bitumen place'),
 V('7', 'Lem Gladiolus', (50, 57), 'Ball clay', 50000, 'MT', 'COASTAL', '12-09 22:00', '12-10 14:15', P + ": SHIFTS TO CJ-7 · 50–57 · night, port's convenience, starboard — then OUT 10 DEC 14:15 · draft 11.5 m → ARCADIA, 24HRS(30K). (CJ-4 allows 10.5 m; she finishes at CJ-7, which allows 12.0 m.) Alongside CJ-7 about 22:00 on 9 Dec, est.", nm=30000, via='30k/25k quote (Sr No 7) — vacant Coastal place', lt='12-10 11:20'),
 V('4', 'Lady Naeima', (25, 31), 'Rice in bags', 15000, 'MT', 'GEN', '12-09 23:30', '12-13 16:00', P + ": \"NIGHT SHIFTING FROM CJ-15A TO CJ-04. PORT C.\" · 25–31 — behind Lem Gladiolus. " + P9 + " + " + L + ": GENERAL · at CJ-15A \"B'TODAY\" (164¼–173) behind Katerina K · rice in bags 15,000 MT · norm 4,025 · agent DBC — GEN 1. She is put at CJ-15A and moved the same night to CJ-4 so that CD GLORY (salt, Govt 30K) gets the clean berth. Alongside CJ-4 about 23:30 on 9 Dec, est; at 4,025 a day → about 13 Dec 16:00, est.", nm=4025),
 V('7', 'Arcadia', (50.5, 57), 'Coal in bulk', 56930, 'MT', '24H', '12-10 15:45', '12-12 13:30', P + ": IN at CJ-7 · 50½–57 · \"24HRS(30K)\" · behind Lem Gladiolus (OUT 10 Dec 14:15) · starboard. " + L + ": coal in bulk 56,930 MT IMP · reported / ready 9 Dec 03:30 · HP 4 · SGR 9 · GEN 22 · draft 13.2 m · \"30K/25K/10K SR.NO 07\" · agent Seascape — SHE ARRIVED ON 9 DEC AND IS PROGRAMMED FOR 10 DEC: the vacant 24-hours place sold on the 30K line. Alongside about 15:45 on 10 Dec, est; at 30,000 a day → about 12 Dec 13:30, est.", nm=30000, via='30k/25k quote (Sr No 7) — vacant 24-hours place'),
 V('8', 'Sea Aascend', (59.5, 68), 'Clay in bulk', 53000, 'MT', 'HP', '12-09 02:50', '12-10 16:16', P + ": OUT 10 DEC 16:16 · draft 13.27 m → UM EHIME, HP(40K). " + L + ": HP · MADE FAST 9 DEC 02:50, commenced 03:45 · norm 50,000 · ETC 10 Dec 06:16. " + D + ": 8,500 MT in her first 3 hours on 6 hooks; 44,500 left. " + P9 + ": IN at CJ-8 · HP(50K) behind Eternal Stars — AS THE BOARD CALLED, berth and bid.", nm=50000, est=False, lt='12-10 06:16'),
 V('8', 'UM Ehime', (58, 67.75), 'Coal', 76870, 'MT', 'HP', '12-10 17:45', '12-12 16:00', P + ": IN at CJ-8 · 58–67¾ · HP(40K) · behind Sea Aascend (OUT 10 Dec 16:16). " + L + ": HP 2 · SGR 7 · GEN 18 · coal 76,870 MT IMP · ready 7 Dec 18:30 · draft 14.09 m (CJ-8 allows 12.0 m — she must have lightened or will work the tide). The board had called her a day earlier, at CJ-16. Alongside about 17:45 on 10 Dec, est; at 40,000 a day → about 12 Dec 16:00, est.", nm=40000),
 V('13', 'Paiwan Ace', (113, 125), 'Pine logs', 36905, 'CBM', 'SAAGAR', '12-09 17:30', '12-18 23:00', P9 + ": OURS · IN at CJ-13 · 113–125 · SGR · behind HTK Fortune (OUT 9 Dec 16:00). " + L + ": SAAGAR · \"B'TODAY\" · pine logs 36,904.588 CBM · norm 4,000 · agent MIHIR. THE BOARD HAD SAID \"NOT TODAY\" — wrong: with African Tiger taking Dariya Priya's place the same day, the place HTK Fortune left went to the next SAAGAR vessel, SGR 2. Waited 17½ days from reporting (22 Nov 00:06). Alongside about 17:30 on 9 Dec, est; at the norm of 4,000 a day → about 18 Dec 23:00; CD Glory did more than twice her norm at this berth.", nm=4000, via='SAAGAR — behind HTK Fortune'),
 V('14', 'Kang Qi Fu Hua', (127, 139), 'Windmill blades & accessories', 3413, 'MT', 'STL', '12-09 05:00', '12-12 05:00', P9 + ": IN at CJ-14 · 127–139 · \"PROJ PRIO\" · behind Yangtze Alpha (OUT 9 Dec 02:27) · night, starboard. " + L + ": PROJECT / STEEL · \"B'TODAY\" · windmill blades 3,412.741 MT (306 pcs) · 154 m · 2 HMC · agent JM Baxi — STL 1, waiting since 26 Nov for a berth of this kind. Alongside about 05:00 on 9 Dec, est; about three days, est."),
 V('15', 'Blue Cecil (salt, next call)', (142, 154.5), 'Salt in bulk', 30830, 'MT', 'COASTAL', '12-10 16:00', '12-11 17:00', P + ": IN at CJ-15 · 142–154½ · CSTL(30K) · behind Century Zhengzhou (OUT 10 Dec 14:30). " + L + ": salt in bulk 30,830 MT EXP · ready 8 Dec 00:30 · HP 3 · \"30K/25K/10K SR.NO 07\" · agent Cross Trade — the log vessel that left CJ-9 on 7 Dec, back to load salt. Alongside about 16:00 on 10 Dec, est; at 30,000 a day → about 11 Dec 17:00, est.", nm=30000, via='30k/25k quote (Sr No 7) — vacant Coastal place'),
 V('15A', 'CD Glory (salt, next call)', (162.5, 173), 'Salt in bulk', 31000, 'MT', 'GOV', '12-09 21:00', '12-10 22:00', P + ": IN at CJ-15A · 162½–173 · GOVT(30K) · night berthing — Lady Naeima is moved to CJ-4 to make the berth free. " + L + ": salt in bulk 31,000 MT EXP · ready 8 Dec 01:25 · 24H 2 · GEN 20 · \"30K/25K/10K SR.NO 07\" · agent BS Shg — the ship that discharged our logs at CJ-13 till 7 Dec. Alongside about 21:00 on 9 Dec, est; at 30,000 a day → about 10 Dec 22:00, est.", nm=30000, via='30k/25k quote (Sr No 7)'),
 V('16', 'African Tiger', (175, 188), 'Pine logs', 36328, 'CBM', 'SAAGAR', '12-08 22:30', '12-18 02:28', L + ": SAAGAR · CJ-16 · 175–188 · MADE FAST 8 DEC 22:30, commenced 02:00 on 9 Dec · norm 4,000 · ETC 18 DEC 02:28 · agent Synergy. " + D + ": 1,820 pcs / 633 CBM in her first 5 hours on 4 hooks; 35,695 left. " + SN + ": IN 21:00 · Capt Karan. " + P9 + ": IN at CJ-16 · SGR behind Dariya Priya — the board had her at CJ-14 and had said the two berths might be the other way round.", nm=4000, via='SAAGAR — behind Dariya Priya', est=False),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
a = B.s.index("Object.assign(LOA,{'Haj Abdallah T':98.17});"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'Arrabbiata':179.9,'Lady Naeima':137.03,'Arcadia':189.99,'Sea Aascend':190,'UM Ehime':229,'Paiwan Ace':182.93,'Kang Qi Fu Hua':154,'Blue Cecil (salt, next call)':177,'CD Glory (salt, next call)':179.9,'African Tiger':180}); // programme 09.12 / 10.12" + B.s[b:]
B.rep("Object.assign(AG,{'HTK Fortune':'Mihir & Company',", "Object.assign(AG,{'Arcadia':'Seascape','Blue Cecil (salt, next call)':'Cross Trade','Seagautam (salt, next call)':'Gautam Freight','Topaz Tobol':'JM Baxi'});Object.assign(IE,{'Arcadia':'IMP'});Object.assign(AG,{'HTK Fortune':'Mihir & Company',")
B.rep("const PROG_SAIL=new Set(['Glimlit','Magda P','Blue Cecil','Boa',", "const PROG_SAIL=new Set(['Fortunelit','Eternal Stars','HTK Fortune','Yangtze Alpha','Katerina K','Dariya Priya','Kerem','Sea Aascend','Lem Gladiolus','Century Zhengzhou','Glimlit','Magda P','Blue Cecil','Boa',")
# ---- MEETLOG
ML8 = {'d': '12-08', 'at': '12-08 10:12', 'basis': 'list 08.12 + DPR 08.12 + HM signals of 8 Dec — sent to Mihir at 10:12, before the meeting; the board\'s judgment on top of the engine', 'prog': '09.12',
       'call': [['Sea Aascend', '8'], ['UM Ehime', '16'], ['African Tiger', '14'], ['Lady Naeima', '1']],
       'got': [['Arrabbiata', '1'], ['Sea Aascend', '8'], ['Paiwan Ace', '13'], ['Kang Qi Fu Hua', '14'], ['Lady Naeima', '15A'], ['African Tiger', '16']],
       'note': "ONE OF FOUR RIGHT WITH THE BERTH — Sea Aascend at CJ-8 on an HP bid (50K), behind Eternal Stars. THREE OF THE FOUR VESSELS CALLED GOT A BERTH: African Tiger under SAAGAR at CJ-16 (called CJ-14 — the board had said the two might be the other way round) and Lady Naeima, General 1, at CJ-15A (called CJ-1). Wrong: UM Ehime — not this meeting; she got CJ-8 on HP(40K) a day later. "
               "MISSED: PAIWAN ACE (ours) at CJ-13 under SAAGAR behind HTK Fortune — the board had told Mihir \"not today\"; Kang Qi Fu Hua at CJ-14 on the project place; Arrabbiata at CJ-1 on the Bitumen place (6.5K line), shifted from oil jetty 8. "
               "DECLARATIONS: FIVE OF FIVE called were declared (Dariya Priya, Eternal Stars, Yangtze Alpha, Fortunelit, Katerina K). HTK Fortune, called \"not declared\", WAS declared (out 9 Dec 16:00) — and that is what opened CJ-13 for Paiwan Ace. HP BID: Sea Aascend right (50K), UM Ehime wrong. DECLINE: none, as called. "
               "The engine alone would have scored nothing (UM Ehime 8, Kang Qi Fu Hua 16, Erna Oldendorff 1, Sea Aascend 14, African Tiger 15A, Al Jimi 16)."}
ML9 = {'d': '12-09', 'at': '12-08 10:12', 'basis': 'NO CALL — the papers of 9 Dec (list, DPR) reached the board at 17:52, with the programme, after the meeting', 'prog': '10.12', 'call': None,
       'got': [['Lady Naeima', '4'], ['Arcadia', '7'], ['UM Ehime', '8'], ['Blue Cecil (salt, next call)', '15'], ['CD Glory (salt, next call)', '15A']],
       'note': "Not scored. Programme 10.12: CD Glory (salt) CJ-15A GOVT(30K), with Lady Naeima moved CJ-15A → CJ-4 and Lem Gladiolus CJ-4 → CJ-7 for the port's convenience · UM Ehime CJ-8 HP(40K) behind Sea Aascend · Arcadia CJ-7 \"24HRS(30K)\" behind Lem Gladiolus · Blue Cecil (salt) CJ-15 CSTL(30K) behind Century Zhengzhou. Four 30K vessels in one programme, through the Govt, Coastal, 24-hours and HP heads."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML9) + ",\n " + js(ML8) + ",\n")
MVN = [SN + ' + day sheet (amended 12:25) — cargo berths', [
 ['17:30', 'SHIFT', 'Magda P', 'CJ-7 · 50¾–57 → OTB', 'Goel', '12-08 17:30', 'RT · agent\'s request'],
 ['o/c', 'IN', 'Kerem', 'OTB → CJ-7 · 51¼–57', 'Goel', '12-08 19:30', '24 hrs · made fast 19:30 (list)'],
 ['21:00', 'OUT', 'Dariya Priya', 'CJ-16 · 173½–188 → OTB', 'Goel', '12-08 21:25', 'completed 17:30'],
 ['21:00', 'IN', 'African Tiger', 'OTB → CJ-16 · 175–188', 'Karan', '12-08 22:30', 'SAAGAR · made fast 22:30 (list)'],
 ['23:15', 'SHIFT', 'Eternal Stars', 'CJ-8 · 58–67¾ → OTB', 'Karan', '12-08 23:55', 'RT'],
 ['o/c', 'IN', 'Sea Aascend', 'OTB → CJ-8 · 59½–68', 'Karan', '12-09 02:50', 'HP(50K) · made fast 02:50 (list)'],
 ['02:27', 'OUT', 'Yangtze Alpha', 'CJ-14 · 125½–139¾ → OTB', 'Karan', '12-09 03:10', 'RT'],
 ['20:30', 'OUT', 'DP World Thamirabarani', 'CJ-11 · 88–94½ → OTB', 'Yadav', '12-08 20:30', 'container'],
 ['o/c', 'IN', 'Lisbon Express', 'OTB → CJ-12 · 100–110', 'Yadav', '12-08 23:10', 'container · flood'],
 ['23:45', 'IN', 'Kashan', 'OTB → CJ-11 · 87½–96', 'Yadav', '12-09 02:25', 'container · flood']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
exec(open('/home/claude/work/seg116_dpr.py').read())
# ---- timber
def cut(prefix):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('CUT %s %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); B.s = B.s[:a] + B.s[b + 1:]
cut('Dariya Priya')
DONE = "{n:'Dariya Priya',cbm:44968,pcs:160848,from:'New Zealand',c:'Pine logs',ag:'DBC',berth:'16',pri:'SAAGAR',nor:'11-16 09:00',mf:'12-04 10:45',comm:'12-04 12:40',done:'12-08 17:30',out:'12-08 21:25',note:'" + q("stevedore RSIPL · began at CJ-7, shifted to CJ-16 on the night of 5 Dec (port's convenience) · part of the cargo came off at midstream before berthing · DPA out-turn 44,968 CBM / 160,848 pcs · best day 6,460 (DPR 08.12) · 40 h inside her list ETC (10 Dec 13:50)") + "'},"
a = B.s.index(" done:[\n {n:'CD Glory',"); B.s = B.s[:a] + " done:[\n " + DONE + "\n" + B.s[a + len(" done:[\n"):]
def tl(prefix, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Paiwan Ace', P9 + " + " + L + ": OURS · IN AT CJ-13 · SAAGAR · behind HTK Fortune (out 9 Dec 16:00) — \"B'TODAY\" · norm 4,000")
tl('African Tiger', L + ": AT CJ-16 · SAAGAR · MADE FAST 8 DEC 22:30, commenced 02:00 on 9 Dec · norm 4,000 · ETC 18 Dec 02:28 · " + D + ": 633 CBM in the first 5 hours; 35,695 left")
tl('Cleantec', D + ": 24,945 pcs / 7,411 CBM in 24 h on 12 hooks; 7,528 off, 21,338 left → about " + eta(21338, 7411))
tl('African Pheasant', L + ": SGR 1 · 6.5K/8K 1 · GEN 5 — now the head of both lines")
tl('Erna Oldendorff', L + ": SGR 2 · GEN 6")
tl('Paiwan Wisdom', L + ": SGR 3 · 6.5K/8K 3 · GEN 8")
tl('Team Bravo', L + ": SGR 4 · 6.5K/8K 4 · GEN 10")
tl('Spica Eternity', D + ": 1,980 CBM at midstream in 24 h; 30,860 left · " + L + ": SGR 5 · GEN 13")
tl('Sarocha Naree', L + ": SGR 6 · 6.5K/8K 7 · GEN 17")
B.rep("upto:'8 Dec 1800 — programme 08.12; berth facts from list 08.12 and DPR 08.12',", "upto:'10 Dec 1800 — programme 10.12; berth facts from list 09.12 (revised) and DPR 09.12',")
# ---- our vessels
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '9 Dec 17:57 · programmes 09.12 + 10.12, list 09.12 (revised), DPR 09.12 (board v320)'
add('Paiwan Ace', T, '12-09 17:30', '13', 'PROGRAMMED — CJ-13 · SAAGAR · behind HTK Fortune, this evening', 'Programme 09.12 (meeting of 8 Dec) gave her CJ-13 behind HTK Fortune, declared out at 16:00 on 9 Dec; the revised list 09.12 prints her there "B\'TODAY", norm 4,000. The board\'s call of 8 Dec said "not today" — it took HTK Fortune as not declared and the place as a bulk place; both were wrong. 17½ days from reporting.')
add('HTK Fortune', T, '12-07 23:48', '13', 'AT CJ-13 — OUT 9 DEC 16:00 (programme 09.12) · 3,050 MT left at 07:00', 'DPR 09.12: 24,300 MT in 24 hours on 12 hooks against a norm of 17,250; 29,000 loaded, 3,050 left at 07:00 on 9 Dec — done about 10:00. About 40 hours at the berth.')
add('Cleantec', T, '12-08 03:40', '9', 'AT CJ-9 (GFPL) — 7,411 CBM in the first full day · about 12 Dec 04:00 at that rate', 'DPR 09.12: 24,945 pcs / 7,411 CBM in 24 hours on 12 hooks (stevedore GFPL); 7,528 off, 21,338 left.')
add('PVT Aroma', T, None, None, 'WAITING — SGR 8 · 24H 1 · GEN 19 · "agent\'s option"', 'List 09.12: first on the 24-hours line, yet programme 10.12 sold the vacant 24-hours place to Arcadia on the 30K line ("24HRS(30K)") and the Govt 30K place to CD Glory (salt). Her remark is 25K/10K — below the 30K the others quoted. The 24-hours place opens again when Arcadia leaves, about 12 Dec.')
add('CD Glory', T, '12-09 21:00', '15A', 'SALT CALL — CJ-15A · GOVT(30K) · tonight (agent BS Shg, not ours)', 'Programme 10.12: night berthing at CJ-15A, 162½–173, for 31,000 MT of salt on the 30K line.')
a = B.s.index("const OPTS={'Paiwan Ace':{fixed:[],"); e = B.s.index("]}};", a) + 4
B.s = B.s[:a] + ("const OPTS={'PVT Aroma':{fixed:[],\n routes:[{label:'24 hours',only:'24H',rk:{'24H':1},note:'24H 1 (list 09.12). Arcadia takes the place on 10 Dec at 30K and holds it about two days.'},\n"
  "  {label:'SAAGAR (bulk)',only:'SAAGAR',rk:{SAAGAR:8},note:'SGR 8 (list 09.12). Both SAAGAR places are now with log vessels (Paiwan Ace CJ-13, African Tiger CJ-16) for about nine days.'},\n"
  "  {label:'General · by seniority',only:'GEN',rk:{GEN:19},note:'GEN 19 (list 09.12).'}]}};") + B.s[e:]
# ---- register: tide tables 2027 (booklet not published — Government of India copyright)
N = {'d': '9 Dec', 'src': 'Mihir (chat)', 'ref': 'DPA Tide Tables 2027', 'rd': '2026', 'iso': '2026-12-08', 'kind': 'Reference', 't': 'Tide Tables for Deendayal Port (Kandla, Gulf of Kachchh), year 2027',
     's': 'The printed tide-table booklet for 2027, published by Deendayal Port Authority as authorised by the Surveyor General of India: times and heights of every high and low water at Kandla (23°01′N 70°13′E) for each day of the year, heights in metres above chart datum, with a short preface on how the predictions are made. 20 scanned pages. The booklet carries a Government of India copyright, so the scan is kept with Mihir and is not put on the public site.',
     'eff': 'This is the source for the board\'s high-water line and tide checks from 1 January 2027, together with the draught circular MR/SH/1120/2026 (which gives the permissible channel draught for each tide of January to March).', 'st': 'in force'}
a = B.s.index("\n {d:'7 Dec',src:'Mihir (chat)',ref:'MR/SH/1120/2026',"); B.s = B.s[:a] + "\n " + js(N) + "," + B.s[a:]
# ---- header
B.rep("const NOW=h('12-08 10:09');", "const NOW=h('12-09 17:52');")
B.rep("const PROG_END=h('12-08 18:00'); // programme 08.12 (meeting of 7 Dec)", "const PROG_END=h('12-10 18:00'); // programme 10.12 (meeting of 9 Dec)")
B.rep("const HZ=h('12-11 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-19 10:00');", "const HZ=h('12-13 06:00'); let HZRUN=HZ; const OPT_HZ=h('12-20 18:00');")
B.rep('<i>List</i><b>08.12</b>', '<i>List</i><b>09.12 (revised)</b>'); B.rep('<i>Programme</i><b>08.12</b>', '<i>Programme</i><b>10.12</b>'); B.rep("<i>DPR</i><b>08.12</b>", "<i>DPR</i><b>09.12</b>")
B.rep('<i>Signals to</i><b>8 Dec day sheet (disp 0856)</b>', '<i>Signals to</i><b>8 Dec night sheet (disp 2015)</b>')
B.rep("berthing list 08.12 (no list came for 22.11, 24.11 or 06.12) · programme 08.12 ·", "berthing list 09.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 10.12 ·")
B.rep("const BOARD_SRC='list 08.12 · DPR 08.12 (0700) · ", "const BOARD_SRC='programme 10.12 (meeting of 9 Dec) · list 09.12 as revised after the meeting · DPR 09.12 (0700) · programme 09.12 · HM signals 8 Dec day (amended 1225) and night (disp 1650, 2015) · NO SIGNAL SHEET OF 9 DEC YET — the moves of 9 Dec are from the list and the programmes · list 08.12 · DPR 08.12 (0700) · ")
B.save(); print('saved 116b')
