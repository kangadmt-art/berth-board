#!/usr/bin/env python3
# apply119b — v323 (Mihir 11 Dec 17:01, no text, after the meeting): PROGRAMME 12.12 + LIST 11.12 (morning and revised) + DPR 11.12 + HM signal sheets 10 Dec 23:30 and 11 Dec 11:15 + ABMP e-filing letter. On the untrimmed v322.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 11.12 (revised)'); q = B.q
BASE = DT.datetime(2026, 12, 11, 7, 0)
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
D = 'DPR 11.12'; L = 'LIST 11.12 (revised)'; P = 'PROGRAMME 12.12'; S1 = 'HM SIGNAL 10 Dec night sheet, amendment and new (disp 23:30)'; S2 = 'HM SIGNAL 11 Dec day sheet, amendment (disp 11:15)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---- the Marina L row of v322 goes: she never shifted
a, b = B.line_of(" {b:'15A',n:'Marina L',"); B.s = B.s[:a] + B.s[b + 1:]
vedit("{b:'15A',n:'CD Glory (salt, next call)',", [("t:'12-11 04:15',lt:'12-11 04:13',", "t:'12-11 02:00',lt:'12-11 04:13',")], S1 + ": OUT 02:00 on 11 Dec · Capt G. Raj (advanced from 04:15) → AFRICAN PHEASANT IN on completion. " + D + ": COMPLETED 22:30 on 10 Dec, LEFT THE BERTH 02:00 on 11 Dec — 32,000 MT in 21 hours of work, six hours inside her list ETC.")
vedit("{b:'6',n:'Sohar',", [("t:'12-11 17:00',lt:'12-13 16:41',", "t:'12-11 14:00',lt:'12-13 16:41',")], S2 + ": OUT 14:00 on 11 Dec · Capt Sud · 40½–49 → OTB → STAR UNITY IN on completion. " + D + ": 12,144 MT in 24 h on 12 hooks — 52,619 off, 581 left at 07:00.")
vedit("{b:'6',n:'Star Unity',", [("p:[41.25,49.5]", "p:[40.25,48.5]"), ("f:'12-11 18:30',t:'12-20 22:00',est:1,", "f:'12-11 15:30',t:'12-20 19:00',est:1,")], P + ": \"WARPING AT PANELS\" → 40¼–48½ on 12 Dec, when Arcadia leaves CJ-7 (14:15) and Ulsan comes to 49¾–57. " + S2 + ": IN on completion · Capt Sud · OTB → 41¼–49½, behind Sohar (OUT 14:00) → alongside about 15:30 on 11 Dec, est. " + L + ": OTHERS · CJ-6 · \"SPACE A/C B'TODAY\".")
vedit("{b:'3',n:'Royal O',", [("p:[17.75,24.75]", "p:[15.5,22.5]"), ("f:'12-11 08:00',t:'12-17 13:00',est:1,", "f:'12-11 16:30',t:'12-17 21:00',est:1,")], P + ": \"NIGHT SHIFTING AT PANELS. PORT C.\" → 15½–22½ on the night of 11–12 Dec (she, Lady Naeima and African Pheasant close up once Deniz ID sails at 03:00). " + S2 + ": IN on completion · Capt Madaan · OTB → 17¾–24¾ → alongside about 16:30 on 11 Dec, est. " + L + ": GENERAL · CJ-3 · \"B'TODAY\".")
vedit("{b:'4',n:'Lady Naeima',", [("p:[25.75,31.75]", "p:[23.5,29.5]"), ("t:'12-13 19:03',", "t:'12-13 19:03',")], P + ": \"NIGHT SHIFTING AT PANELS. PORT C.\" → 23½–29½ on the night of 11–12 Dec. " + S2 + ": WARP 14:45 on 11 Dec · Capt Pankaj · 25–31 → 25¾–31¾. " + D + ": 4,681 MT in 24 h on 12 hooks — 6,924 loaded, 8,076 left → about " + eta(8076, 4681) + " at this rate; list ETC 13 Dec 19:03.")
vedit("{b:'5',n:'Deniz ID',", [("t:'12-12 00:58',", "t:'12-12 03:00',lt:'12-12 00:58',")], P + ": OUT 12 DEC 03:00 · draft 10.3 m · night sailing → AFRICAN PHEASANT shifts to 30½–39¼. " + S2 + ": WARP 14:15 on 11 Dec · Capt Pankaj · 32–39¼ → 32¾–40¼. " + D + ": 3,447 MT in 24 h on 12 hooks — 24,011 loaded, 1,489 left → about " + eta(1489, 3447) + " at this rate.")
vedit("{b:'7',n:'Arcadia',", [("f:'12-10 13:15',t:'12-12 11:00',est:1,", "f:'12-10 14:43',t:'12-12 14:15',")], P + ": OUT 12 DEC 14:15 → ULSAN (GOV) at 49¾–57. " + L + ": 24 HRS · \"24 (30K)\" · MADE FAST 10 DEC 14:43, commenced 17:20 · norm 30,000 · ETC 12 DEC 14:15 — SHE RUNS HER 30K NORM (47½ hours at the berth), she does not leave after 24 hours. " + D + ": 10,700 MT in her first 13½ hours on 10 hooks; 46,230 left.")
vedit("{b:'8',n:'UM Ehime',", [("f:'12-10 14:30',t:'12-12 13:00',est:1,", "f:'12-10 16:00',t:'12-12 16:07',")], L + ": HP · MADE FAST 10 DEC 16:00, commenced 17:35 · norm 40,000 · ETC 12 DEC 16:07 — NOT on programme 12.12 as a sailing. " + D + ": 20,622 MT in her first 13½ hours on 8 hooks; 56,248 left.")
vedit("{b:'9',n:'Cleantec',", [("t:'12-12 08:38',", "t:'12-12 15:30',lt:'12-12 08:38',")], P + ": OUT 12 DEC 15:30 · draft 6.7 m → CORAL BAY (GFPL) at 69–74. " + D + ": 22,301 pcs / 6,625 CBM in 24 h on 12 hooks — 21,197 off, 7,669 left → about " + eta(7669, 6625) + " at this rate.")
vedit("{b:'10',n:'Haj Abdallah T',", [("t:'12-12 18:00',est:1,", "t:'12-14 23:00',est:1,")], D + ": 991 MT in 24 h on 3 hooks — rice 2,388 + lentils 1,250 left → about " + eta(3638, 991) + " at this rate.")
vedit("{b:'13',n:'Paiwan Ace',", [], D + ": 20,789 pcs / 6,949 CBM IN 24 H on 12 hooks (stevedore Mihir) — 9,170 off, 27,735 left → about " + eta(27735, 6949) + " at this rate, three and a half days inside her list ETC (19 Dec 00:10).")
vedit("{b:'14',n:'Kang Qi Fu Hua',", [("t:'12-12 20:00',est:1,", "t:'12-14 02:00',est:1,")], S1 + ": TURN AROUND 08:30 on 11 Dec · Capt Karan · 127–139, flood → ebb. " + D + ": blades 38 pcs / 827 MT discharged, frames 35 pcs / 80 MT loaded (commenced 04:10) on 6 hooks — 1,912 MT to discharge + 620 MT to load → about " + eta(2532, 907) + " at this pace, est.")
vedit("{b:'15',n:'Blue Cecil (salt, next call)',", [("f:'12-10 14:45',t:'12-11 17:30',est:1,", "f:'12-10 15:42',t:'12-11 17:30',lt:'12-11 18:21',")], S2 + ": RT OUT 17:30 on 11 Dec · Capt Sud · 142–154½ → OTB. " + L + ": COASTAL · \"CSTL (30K)\" · MADE FAST 10 DEC 15:42, commenced 16:30 · ETC 11 DEC 18:21. " + D + ": 22,826 MT in her first 14½ hours on 12 hooks; 8,004 left.")
vedit("{b:'15',n:'Seagautam',", [("f:'12-11 19:00',t:'12-12 13:00',est:1,", "f:'12-11 19:00',t:'12-12 15:00',est:1,")], P + ": OUT 12 DEC 15:00 · draft 6.5 m → PVT AROMA, GOV (25K). " + S2 + ": IN on completion · Capt Rawat · \"6.0 knot speed\" · OTB → 144¼–152, after CT Bright (OUT 17:05) and behind Blue Cecil (RT OUT 17:30) → alongside about 19:00 on 11 Dec, est.")
vedit("{b:'16',n:'African Tiger',", [], D + ": 18,839 pcs / 6,557 CBM in 24 h on 12 hooks — 13,236 off, 23,092 left → about " + eta(23092, 6557) + " at this rate, three days inside her list ETC (18 Dec 02:28).")
vedit("{b:'1',n:'Arrabbiata',", [], D + ": rice 4,923 + sugar 269 MT in 24 h on 12 hooks — 11,815 loaded, 22,335 left → about " + eta(22335, 5192) + " at this rate; list ETC 14 Dec 15:50.")
vedit("{b:'2',n:'Porto Fiscardo',", [("p:[9,17.25]", "p:[8.5,16.75]"), ("t:'12-14 10:26',", "t:'12-12 06:30',lt:'12-14 10:26',est:1,")], P + ": \"NIGHT SHIFTING FROM CJ-02 TO CJ-15A. PORT C\" → 162¼–173 on the night of 11–12 Dec, once African Pheasant has left those panels; leaves CJ-2 about 06:30 on 12 Dec, est. " + L + ": at 8½–16¾ (warped from 9–17¼). " + D + ": 6,888 MT in 24 h on 12 hooks — 31,839 loaded, 18,161 left → about " + eta(18161, 6888) + " at this rate; list ETC 14 Dec 10:26.")
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))
NEWV = [
 V('15', 'PVT Aroma', (142, 154.25), 'Salt in bulk', 26000, 'MT', 'GOV', '12-12 16:30', '12-13 19:30', P + ": IN at CJ-15 · 142–154¼ · \"GOV (25K)\" · behind Sea Gautam (OUT 12 Dec 15:00) — no \"provisional\" this time. OURS (agent Mihir). " + L + ": SGR 6 · 24H 1 · GEN 16 · \"DD-10M · 13 TO 16 · 25K/10K · SR.NO 07\" — the words \"AGENT'S OPTION\" of the morning list are gone on the revised list. She was printed at CJ-15A for 11 Dec as \"provisional\"; that berth went to African Pheasant on the night (HM sheet 23:30). Alongside about 16:30 on 12 Dec, est; 26,000 MT at 25,000 a day → about 13 Dec 19:30, est.", nm=25000, via='25k quote (Sr No 7) — vacant Govt place'),
 V('15A', 'African Pheasant', (161.5, 173), 'Pine logs', 45300, 'CBM', '8K', '12-11 05:00', '12-12 04:30', P + ": \"NIGHT SHIFTING FROM CJ-15A TO CJ-5. PORT C\" — leaves these panels on the night of 11–12 Dec, about 04:30, est. " + L + ": priority printed \"SR. NO. 07\" · CJ-15A · 161½–173 · MADE FAST 11 DEC 05:00, commenced 07:40 · norm 4,000 · ETC 22 DEC 14:47. " + S1 + ": IN on completion · Capt Goel · OTB → 161½–173, behind CD Glory (OUT 02:00). THIS IS THE BERTH PROGRAMME 11.12 PRINTED FOR PVT AROMA \"PROVISIONAL\", and the 20:35 sheet for Marina L — the 23:30 sheet gave it to her (timber desk: \"ETB 11.12 under 6500 CBM priority\").", nm=4000, via='6,500 CBM priority (Sr No 7)', lt='12-22 14:47'),
 V('5', 'African Pheasant', (30.5, 39.25), 'Pine logs', 45300, 'CBM', '8K', '12-12 06:00', '12-22 14:47', P + ": at CJ-5 · 30½–39¼ · \"NIGHT SHIFTING FROM CJ-15A TO CJ-5. PORT C\" · behind Deniz ID (OUT 12 Dec 03:00) → alongside about 06:00 on 12 Dec, est. " + L + ": norm 4,000 · ETC 22 DEC 14:47 · arrival draught 10.98 m (the permissible draught of CJ-1 to 5 is 10.5 m on the Jan–Mar circular; she will have discharged a day by then).", nm=4000, via='6,500 CBM priority (Sr No 7) — shifted for the port\'s convenience', est=True),
 V('15A', 'Porto Fiscardo', (162.25, 173), 'Rice in bags', 50000, 'MT', '8K', '12-12 08:00', '12-14 10:26', P + ": at CJ-15A · 162¼–173 · \"NIGHT SHIFTING FROM CJ-02 TO CJ-15A. PORT C\" — behind African Pheasant → alongside about 08:00 on 12 Dec, est. The programme gives no reason; she has 18,161 MT still to load and CJ-15A is the deeper berth (14.5 m against 10.5 m at CJ-2). List ETC 14 DEC 10:26 (the shift will cost some hours).", nm=6500, via='6.5K line — shifted for the port\'s convenience'),
 V('7', 'Ulsan', (49.75, 57), 'NPK', 40000, 'MT', 'GOV', '12-12 16:00', '12-17 16:00', P + ": IN at CJ-7 · 49¾–57 · GOV · behind Arcadia (OUT 12 Dec 14:15). " + L + ": GP 1 · GEN 18 · NPK 40,000 MT IMP · 229 m · reported / ready 10 Dec 16:56 · ARRIVAL DRAUGHT 13.47 m (permissible at CJ-6 to 10: 12.0 m) · agent Taurus. The panels printed are 7¼ for a 229 m vessel — taken as printed. Alongside about 16:00 on 12 Dec, est; about five days at 8,050 a day, est.", nm=8050),
 V('9', 'Coral Bay', (69, 74), 'Rice bags', 8289, 'MT', 'PPP', '12-12 17:00', '12-17 12:00', P + ": IN at CJ-9 · 69–74 · \"GFPL\" · behind Cleantec (OUT 12 Dec 15:30). " + L + ": GEN 4 · rice bags 8,288.6 MT EXP · 111.7 m · reported 18 Nov, READY 11 DEC 11:00 · \"CJ-09\" (the morning list printed CJ-10) · agent Liladhar Pasoo. Alongside about 17:00 on 12 Dec, est; about five days at the GFPL bag rate, est."),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ['PVT Aroma', 'Ulsan', 'Coral Bay']: B.wdel(n)
a = B.s.index("Object.assign(LOA,{'Arrabbiata':179.9,"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'PVT Aroma':165.5,'African Pheasant':199.98,'Ulsan':229,'Coral Bay':111.7,'Porto Fiscardo':189.99}); // programme 12.12" + B.s[b:]
B.rep("const PROG_SAIL=new Set(['Sohar',", "const PROG_SAIL=new Set(['Deniz ID','Cleantec','Seagautam','Porto Fiscardo','African Pheasant','Sohar',")
ML = {'d': '12-11', 'at': None, 'basis': 'no call was sent — the list, the DPR and the programme for 12.12 all reached the board together at 17:01 on 11 Dec, after the meeting', 'prog': '12.12', 'call': None,
      'got': [['Ulsan', '7'], ['Coral Bay', '9'], ['PVT Aroma', '15']],
      'note': "NOT SCORED. Programme 12.12: ULSAN at CJ-7 (GOV) behind Arcadia · CORAL BAY at CJ-9 (GFPL) behind Cleantec · PVT AROMA (ours) at CJ-15, GOV (25K), behind Sea Gautam. SHIFTS FOR THE PORT'S CONVENIENCE on the night of 11–12 Dec: African Pheasant CJ-15A → CJ-5 (behind Deniz ID, out 03:00), Porto Fiscardo CJ-2 → CJ-15A, Royal O and Lady Naeima close up, Star Unity warps. DECLARED: Deniz ID (03:00), Arcadia (14:15), Seagautam (15:00), Cleantec (15:30); UM Ehime (list ETC 12 Dec 16:07) is not on the programme. HP BID: none. "
              "WHAT CHANGED OVERNIGHT: programme 11.12 had PVT Aroma at CJ-15A \"provisional\"; the 20:35 sheet put Marina L there; the 23:30 sheet berthed AFRICAN PHEASANT (timber, 6,500 CBM priority) at 05:00 on 11 Dec. The engine, run on the board of 10 Dec night, named none of the three new berths."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
MVN1 = [S2 + ' — moves of 11 Dec', [
 ['14:00', 'OUT', 'Sohar', 'CJ-6 · 40½–49 → OTB', 'Sud', '12-11 14:00', 'urea · 581 MT left at 07:00'],
 ['o/c', 'IN', 'Star Unity', 'OTB → CJ-6 · 41¼–49½', 'Sud', '12-11 15:30', '"space a/c" — est'],
 ['14:15', 'WARP', 'Deniz ID', 'CJ-5 · 32–39¼ → 32¾–40¼', 'Pankaj', '12-11 14:15', ''],
 ['14:45', 'WARP', 'Lady Naeima', 'CJ-4 · 25–31 → 25¾–31¾', 'Pankaj', '12-11 14:45', ''],
 ['o/c', 'IN', 'Royal O', 'OTB → CJ-3 · 17¾–24¾', 'Madaan', '12-11 16:30', 'General — est'],
 ['17:30', 'OUT', 'Blue Cecil', 'CJ-15 · 142–154½ → OTB', 'Sud', '12-11 17:30', 'RT · salt'],
 ['o/c', 'IN', 'Seagautam', 'OTB → CJ-15 · 144¼–152', 'Rawat', '12-11 19:00', 'limestone · Coastal · "6.0 knot speed" — est'],
 ['13:45', 'IN', 'Saruk', 'OTB → CJ-12 · 97½–110', 'Rawat', '12-11 13:45', 'container · flood · hour as read'],
 ['14:45', 'OUT', 'SCI Chennai', 'CJ-12 · 98–110 → OTB', 'Madaan', '12-11 14:45', 'container · hour as read']]]
MVN0 = [S1 + ' — moves of the night of 10–11 Dec', [
 ['02:00', 'OUT', 'CD Glory', 'CJ-15A · 162½–173 → OTB', 'G. Raj', '12-11 02:00', 'salt · completed 22:30'],
 ['o/c', 'IN', 'African Pheasant', 'OTB → CJ-15A · 161½–173', 'Goel', '12-11 05:00', 'timber · 6,500 CBM priority · made fast 05:00'],
 ['00:15', 'IN', 'TCI Anand', 'OTB → CJ-11 · 87½–96', 'Omesh', '12-11 02:35', 'container · flood · made fast 02:35'],
 ['08:30', 'TURN', 'Kang Qi Fu Hua', 'CJ-14 · 127–139 turn around', 'Karan', '12-11 08:30', 'flood → ebb']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN1) + ",\n " + js(MVN0) + ",\n")
# the 20:35 sheet's Marina L line did not happen
a = B.s.index("['10:00','SHIFT','Marina L','Mooring-02 → 163–173 (CJ-15A)','Madaan','12-11 10:00','"); e = B.s.index("]", a) + 1
B.s = B.s[:a] + "['10:00','SHIFT','Marina L','Mooring-02 → 163–173 (CJ-15A) — CANCELLED','Madaan',null,'superseded by the 23:30 sheet: African Pheasant took the panels']" + B.s[e:]
B.rep("['04:15','OUT','CD Glory','CJ-15A · 162½–173 → OTB','G. Raj','12-11 04:15','RT · salt']", "['04:15','OUT','CD Glory','CJ-15A · 162½–173 → OTB','G. Raj',null,'advanced to 02:00 on the 23:30 sheet']")
exec(open('/home/claude/work/seg119_dpr.py').read())
# ---- timber
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('African Pheasant', [("etb:'12-11',", "etb:'12-11',comm:'12-11 07:40',")], L + ": BERTHED — CJ-15A · MADE FAST 11 DEC 05:00, commenced 07:40 · priority \"SR. NO. 07\" (6,500 CBM) · norm 4,000 · ETC 22 Dec 14:47 · " + P + ": shifts to CJ-5 on the night of 11–12 Dec for the port's convenience")
tl('Paiwan Ace', [], D + ": 6,949 CBM in 24 h; 9,170 off, 27,735 left → about " + eta(27735, 6949))
tl('African Tiger', [], D + ": 6,557 CBM in 24 h; 13,236 off, 23,092 left → about " + eta(23092, 6557))
tl('Cleantec', [], P + ": OUT 12 DEC 15:30 · " + D + ": 6,625 CBM in 24 h; 21,197 off, 7,669 left → about " + eta(7669, 6625))
tl('Erna Oldendorff', [], L + ": SGR 1 · GEN 6")
tl('Paiwan Wisdom', [], L + ": SGR 2 · 6.5K/8K 2 · GEN 8")
tl('Team Bravo', [], L + ": SGR 3 · 6.5K/8K 3 · GEN 10")
tl('Spica Eternity', [], D + ": 3,919 CBM at the bunder and midstream in 24 h · " + L + ": SGR 4 · GEN 13")
tl('Sarocha Naree', [], L + ": SGR 5 · 6.5K/8K 5 · GEN 15")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from list 11.12 (revised), DPR 11.12 and programme 12.12',", ln); assert 'programme 12.12' in ln
B.s = B.s[:a] + ln + B.s[e:]
# ---- our vessels
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '11 Dec 17:01 · programme 12.12 + list 11.12 (revised) + DPR 11.12, after the meeting (board v323)'
add('PVT Aroma', T, '12-12 16:30', '15', 'PROGRAMMED — CJ-15 · 142–154¼ · GOV (25K) · behind Sea Gautam (out 12 Dec 15:00)', 'Programme 12.12 prints her at CJ-15 under GOV (25K), not provisional. Yesterday\'s provisional berth at CJ-15A went to African Pheasant (timber, 6,500 CBM priority) on the 23:30 signal sheet — she made fast at 05:00 on 11 Dec. The revised list of 11 Dec drops the words "agent\'s option" from her line. 26,000 MT at 25,000 a day: about 13 Dec 19:30, est.')
add('Cleantec', T, '12-08 03:40', '9', 'DECLARED — OUT 12 Dec 15:30 (programme 12.12) · Coral Bay follows at CJ-9', 'DPR 11.12: 6,625 CBM in 24 hours; 21,197 off, 7,669 left → about 12 Dec 10:45 at this rate. List ETC 12 Dec 08:38; the programme gives 15:30, draft 6.7 m.')
add('Paiwan Ace', T, '12-09 16:45', '13', 'AT CJ-13 — 6,949 CBM in 24 h · about 15 Dec 06:50 at this rate (list ETC 19 Dec 00:10)', 'DPR 11.12: 20,789 pcs / 6,949 CBM in 24 hours on 12 hooks; 9,170 off, 27,735 left. At this rate she finishes three and a half days inside her list ETC.')
B.rep("const OPTS={'PVT Aroma':{fixed:[],", "const OPTS_OLD={'PVT Aroma':{fixed:[],")
a = B.s.index("const OPTS_OLD={"); B.s = B.s[:a] + "const OPTS={}; // 11 Dec: PVT Aroma is on programme 12.12 (CJ-15, GOV 25K) — no own vessel is waiting on a choice of route\n" + B.s[a:]
B.rep("const NOW=h('12-10 20:53');", "const NOW=h('12-11 17:01');")
B.rep("const PROG_END=h('12-11 18:00'); // programme 11.12 (meeting of 10 Dec)", "const PROG_END=h('12-12 18:00'); // programme 12.12 (meeting of 11 Dec)")
B.rep("const HZ=h('12-14 08:00'); let HZRUN=HZ; const OPT_HZ=h('12-21 20:00');", "const HZ=h('12-15 05:00'); let HZRUN=HZ; const OPT_HZ=h('12-22 17:00');")
B.rep('<i>List</i><b>10.12 (revised)</b>', '<i>List</i><b>11.12 (revised)</b>'); B.rep('<i>Programme</i><b>11.12</b>', '<i>Programme</i><b>12.12</b>'); B.rep("<i>DPR</i><b>10.12</b>", "<i>DPR</i><b>11.12</b>")
B.rep('<i>Signals to</i><b>10 Dec night sheet (amended 2035)</b>', '<i>Signals to</i><b>11 Dec day sheet (amended 1115)</b>')
B.rep("berthing list 10.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 11.12 ·", "berthing list 11.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 12.12 ·")
B.rep("const BOARD_SRC='programme 11.12 (meeting of 10 Dec) · ", "const BOARD_SRC='programme 12.12 (meeting of 11 Dec) · list 11.12 as revised after the meeting · DPR 11.12 (0700) · HM signal 10 Dec night sheet (disp 2330) and 11 Dec day sheet as amended (disp 1115) · programme 11.12 (meeting of 10 Dec) · ")
B.save(); print('saved 119b')
