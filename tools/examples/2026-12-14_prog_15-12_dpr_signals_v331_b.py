#!/usr/bin/env python3
# apply127b — v331 (Mihir 14 Dec 21:33, no text, after the meeting): PROGRAMME 15.12 + LIST 14.12 (morning and revised) + DPR 14.12 + HM signal sheets of 14 Dec (day sheet disp 04:46, sheet disp 14:00, night sheet disp 16:10).
# No call was sent for the meeting of 14 Dec. On the untrimmed v330 after apply127a (list).
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 15.12'); q = B.q
BASE = DT.datetime(2026, 12, 14, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, t.strftime('%b'), t.hour, t.minute)
D = 'DPR 14.12'; P = 'PROGRAMME 15.12'; L = 'LIST 14.12 (revised)'
S1 = 'HM SIGNAL 14 Dec day sheet (disp 04:46, amended to 13:10)'; S2 = 'HM SIGNAL 14 Dec sheet (disp 14:00)'; S3 = 'HM SIGNAL 14 Dec night sheet (disp 16:10)'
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

# ---------------- vessels at the berths: what the papers of 14 Dec correct ----------------
vrow("{b:'2',n:'Arrabbiata',", 0, [("p:[3.5,11.5]", "p:[5.5,13.5]"), ("t:'12-15 12:50',lt:'12-14 15:50',est:1,", "t:'12-15 12:30',lt:'12-14 15:50',")],
     P + ": OUT 15 DEC 12:30 · draft 10.6 m → ROYAL O shifts to 8–15 and LOLO GATE takes 0–7. " + L + ": she lies at 5½–13½ (the morning list still printed 3½–11½) — the shift to 3½–11½ of programme 14.12 was NOT made. "
     + D + ": rice 4,255 + sugar 2,501 MT in 24 h on 19 hooks — 29,882 loaded, rice 1,032 + sugar 3,196 left at 07:00 → loading done about 22:00 on 14 Dec; list ETC 14 Dec 15:50. She then waits for the water (10.6 m).")
vrow("{b:'3',n:'Royal O',", 0, [("p:[12.5,19.5]", "p:[14.5,21.5]"), ("t:'12-18 00:45',est:1,", "t:'12-15 13:30',lt:'12-18 00:45',est:1,")],
     P + ": SHIFTS to 8–15 (\"SHIFTING AT PANELS. PORT C\") once Arrabbiata is out at 12:30 on 15 Dec — about 13:30, est. " + L + ": she lies at 14½–21½ — the shift to 12½–19½ of programme 14.12 was NOT made. "
     + D + ": 3,135 MT in 24 h on 13 hooks — 6,290 loaded, 15,138 left → about " + eta(15138, 3135) + " at this rate; list ETC 18 Dec 00:45.")
vrow("{b:'4',n:'Lady Naeima',", 0, [("t:'12-13 17:55',lt:'12-13 19:03',", "t:'12-14 21:00',lt:'12-13 19:03',")],
     S3 + ": RT OUT 21:00 on 14 Dec · Capt Sachin · 22½–28½ → OTB (" + P + " printed 20:30 · draft 8.5 m → YARA J). She did NOT sail on 13 Dec as programme 14.12 had printed (17:55): "
     + D + " has her loading still — 1,874 MT in 24 h on 12 hooks, 14,156 loaded, 844 left at 07:00 on 14 Dec.")
vcut("{b:'4',n:'Lanna Naree',")   # she did not berth — back on the waiting sheet (apply127a restored her W row)
vrow("{b:'5',n:'African Pheasant',", 0, [], D + ": 14,439 pcs / 4,184 CBM in 24 h on 12 hooks — 11,222 off, 34,078 left → about " + eta(34078, 4184) + " at this rate; list ETC 22 Dec 14:47.")
vrow("{b:'6',n:'Star Unity',", 0, [("p:[40.25,48.5]", "p:[39.25,47.5]")], L + ": lies at 39¼–47½ (\"SPACE A/C W1 41¼–49½\") — one panel north again, Ulsan next to her at 48¾–57 · ETC 19 Dec 15:04. "
     + D + ": 3,588 MT in 24 h on 12 hooks — 17,120 loaded, 24,880 left → about " + eta(24880, 3588) + " at this rate.")
vrow("{b:'7',n:'Ulsan',", 0, [("nm:11500,p:[49.75,57]", "nm:13000,p:[48.75,57]"), ("t:'12-16 19:15',est:1,", "t:'12-16 09:20',")],
     L + ": 48¾–57 · norm 13,000 · ETC 16 Dec 09:20. " + D + ": 13,748 MT in her first day on 11 hooks (commenced 07:45 on 13 Dec) — 26,252 left → about " + eta(26252, 13748) + " at this rate.")
vrow("{b:'8',n:'UM Ehime',", 0, [("t:'12-13 16:30',lt:'12-12 16:07',", "t:'12-13 16:45',lt:'12-12 16:07',")], D + ": COMPLETED 15:05, LEFT THE BERTH 16:45 on 13 Dec — 76,870 MT.")
vrow("{b:'8',n:'Mondial Cosmos',", 0, [("f:'12-13 18:00',t:'12-16 09:00',est:1,", "f:'12-13 17:36',t:'12-16 08:43',")],
     D + ": MADE FAST 17:36, commenced 19:30 on 13 Dec · 26,622 MT printed for her first 11½ hours on 9 hooks — 49,778 left. " + L + ": \"GOV (30K)\" · norm 30,000 · ETC 16 Dec 08:43. If the first-night figure holds she is done on 15 Dec, a day inside her ETC — to be seen on DPR 15.12.")
vrow("{b:'9',n:'Coral Bay',", 0, [("t:'12-14 04:00',est:1,", "t:'12-14 03:40',")], D + ": work stopped 02:00, LEFT CJ-9 03:40 on 14 Dec (\"shifted to CJ 10\").")
vrow("{b:'9',n:'Amyntor',", 0, [("n:'Amyntor',p:", "n:'Amyntor',nm:20000,p:"), ("f:'12-14 06:00',t:'12-15 08:30',est:1,", "f:'12-14 05:42',t:'12-15 16:30',")],
     D + ": MADE FAST 05:42, commenced 07:30 on 14 Dec · 27,335 MT to discharge on 4 hooks · stevedore GFPL. " + L + ": printed in the GFPL block · norm 20,000 · ETC 15 Dec 16:30.")
vrow("{b:'10',n:'Haj Abdallah T',", 0, [("t:'12-14 02:30',est:1,", "t:'12-14 03:30',")], D + ": COMPLETED 00:15, LEFT THE BERTH 03:30 on 14 Dec — rice 6,450 + lentils 1,250 MT.")
vrow("{b:'10',n:'Coral Bay',", 0, [("p:[79.25,84.25]", "p:[79.5,84.5]"), ("f:'12-14 05:00',t:'12-19 12:00',est:1,", "f:'12-14 04:36',t:'12-20 00:00',est:1,")],
     D + ": RE-MADE FAST at CJ-10 04:36, recommenced 05:30 on 14 Dec · 898 MT in the 24 h (a shift day) on 3 hooks — 1,563 loaded since 12 Dec 19:45, 6,723 left → about 20 Dec at her rate so far (some 1,200 a day), est. "
     + L + ": 79½–84½ · norm 7,000 · ETC still printed 13 Dec 21:19 — past.")
vrow("{b:'13',n:'Paiwan Ace',", 0, [("t:'12-13 20:30',lt:'12-19 00:10',", "t:'12-13 20:40',lt:'12-19 00:10',")], D + ": COMPLETED 18:35, LEFT THE BERTH 20:40 on 13 Dec — 110,397 pcs / 36,905 CBM · 4 days 2 hours from made fast to completion.")
vrow("{b:'13',n:'Al Jimi',", 0, [("n:'Al Jimi',p:", "n:'Al Jimi',nm:2875,p:"), ("f:'12-14 01:00',t:'12-20 12:00',est:1,", "f:'12-13 21:36',t:'12-20 07:58',")],
     D + ": MADE FAST 21:36 on 13 Dec, commenced 00:55 on 14 Dec · 75 pipes / 675 MT by 07:00 on 4 hooks — 17,431 MT left. " + L + ": PROJECT/STEEL · norm 2,875 · ETC 20 Dec 07:58.")
vrow("{b:'14',n:'Kang Qi Fu Hua',", 0, [("t:'12-13 15:30',est:1,", "t:'12-13 16:35',")], D + ": COMPLETED 11:30 (blades) and 10:45 (frames), LEFT THE BERTH 16:35 on 13 Dec — 3,413 + 700 MT.")
vrow("{b:'14',n:'Erna Oldendorff',", 0, [("f:'12-13 17:00',t:'12-22 10:00',est:1,", "f:'12-13 19:30',t:'12-19 10:00',lt:'12-22 12:02',est:1,")],
     D + ": MADE FAST 19:30 on 13 Dec, commenced 00:15 on 14 Dec · 13,912 pcs / 1,789 CBM in her first 6¾ hours on 4 hooks — 32,635 CBM left → about 19 Dec 10:00 at that rate (some 6,400 CBM a day), est. " + L + ": SAAGAR · ETC 22 Dec 12:02 · agent DBC · stevedore RSIPL.")
vrow("{b:'15',n:'PVT Aroma',", 0, [("t:'12-13 15:00',", "t:'12-13 15:10',")], D + ": COMPLETED 11:45, LEFT THE BERTH 15:10 on 13 Dec — 26,000 MT salt in bulk · loaded in 21 hours (commenced 14:50 on 12 Dec) · 27 h 40 min at the berth.")
vrow("{b:'15',n:'Bao Nice',", 0, [("f:'12-13 17:00',t:'12-15 20:00',est:1,", "f:'12-13 17:36',t:'12-15 20:36',")],
     D + ": MADE FAST 17:36, commenced 19:50 on 13 Dec · 9,822 MT in her first 11 hours on 8 hooks — 41,226 left · agent and stevedore printed GFPL. " + L + ": \"CSTL (25K)\" · norm 25,000 · ETC 15 Dec 20:36 (agent printed Gautam).")
vrow("{b:'15A',n:'Porto Fiscardo',", 0, [("t:'12-14 10:26',", "t:'12-14 19:00',lt:'12-14 22:16',")],
     S3 + ": RT OUT 19:00 on 14 Dec · Capt Pankaj · 162¼–173 → OTB → TUG SAGAR 5 + BARGE VICTORIA 250 IN. " + P + ": OUT 14 DEC 19:00 · draft 12.92 m · night sailing. " + D + ": 6,307 MT in 24 h on 12 hooks — 49,179 loaded, 821 left at 07:00 on 14 Dec; list ETC 14 Dec 22:16.")
vrow("{b:'16',n:'African Tiger',", 0, [("t:'12-13 22:00',lt:'12-18 02:28',est:1,", "t:'12-13 21:40',lt:'12-18 02:28',")], D + ": COMPLETED 18:00, LEFT THE BERTH 21:40 on 13 Dec — 104,352 pcs / 36,328 CBM.")
vrow("{b:'16',n:'Paiwan Wisdom',", 0, [("f:'12-13 23:45',t:'12-18 20:00',est:1,", "f:'12-14 00:01',t:'12-17 03:00',lt:'12-18 21:56',est:1,")],
     D + ": MADE FAST 00:01, commenced 02:15 on 14 Dec · 1,401 pcs / 1,261 CBM in her first 4¾ hours on 4 hooks — 18,059 CBM left → about 17 Dec 03:00 at that rate (some 6,400 CBM a day), est. " + L + ": SAAGAR · ETC 18 Dec 21:56 · agent Synergy.")

a, b = line("{b:'3',n:'Royal O',", 0); ro = B.s[a:b]
m = re.search(r"c:'([^']*)',q:([\d.]+),u:'(\w+)'", ro); assert m, ro[:200]
NEWV = [
 V('2', 'Royal O', (8, 15), m.group(1), m.group(2), m.group(3), 'GEN', '12-15 13:30', '12-18 00:45', P + ": \"SHIFTING AT PANELS. PORT C\" — from 14½–21½ to 8–15, for the port's convenience, once Arrabbiata is out of CJ-2 at 12:30 on 15 Dec → about 13:30, est. The move opens 16–24¾ for Yara J. List ETC 18 Dec 00:45; at her DPR rate (3,135 a day) about " + eta(15138, 3135) + ".", nm=3450),
 V('1', 'Lolo Gate', (0, 7), 'Rice in bags', 26000, 'MT', 'BIT', '12-15 15:00', '12-16 22:00', P + ": IN at CJ-1 · \"7 – N\" (the north end to panel 7) · \"BITUMEN 6.5K\" · starboard — the place Arrabbiata leaves at 12:30 on 15 Dec → alongside about 15:00, est. " + L + ": 8K 2 · GEN 5 · readiness 11 Dec · \"WORKING AT MS SR.NO 07\" · agent BS Shg. " + D + ": 2,409 MT in 24 h at midstream — 14,528 of 26,000 loaded, 11,472 left at 07:00 on 14 Dec; some 8,300 MT left by the time she berths → at 6,500 a day done about 16 Dec 22:00, est.", nm=6500, via='Bitumen place at 6.5K — the 6.5K line (she is 8K 2)'),
 V('3', 'Yara J (next call)', (16, 24.75), 'Wheat flour + rice in bags', 32000, 'MT', '8K', '12-15 16:00', '12-20 14:00', P + ": IN at CJ-3 · 16–24¾ · \"6.5 K\" · behind Lady Naeima (out 21:00 on 14 Dec) — but the panels open only when Royal O has moved from 14½–21½ to 8–15, after Arrabbiata's sailing at 12:30 on 15 Dec → alongside about 16:00 on 15 Dec, est. " + L + ": 8K 1 · GEN 4 · wheat flour 1,100 + rice 30,900 MT EXP · 199.99 m · readiness 1 Dec · \"SR.NO :07 , SHORE BERTH CJ 1-4\" · agent DBC. 32,000 MT at 6,500 a day → about 20 Dec 14:00, est. Her panels overlap those programme 14.12 had given Lanna Naree (20½–28½).", nm=6500, via='6.5K 1'),
 V('15A', 'Tug Sagar 5 + barge Victoria 250', (165.75, 171), 'Coated pipes', 4000, 'MT', '24H', '12-14 20:30', '12-15 20:30', S3 + ": IN on completion · Capt Pankaj · OTB → 165¾–171, behind Porto Fiscardo (RT OUT 19:00) → alongside about 20:30 on 14 Dec, est. " + P + ": IN at CJ-15A · \"24 HRS\" · night sailing, night berthing. " + L + ": CSTL 1 · 24H 1 · STL 1 · GEN 11 · coated pipes 4,000 MT EXP · readiness 14 Dec 11:00 · \"SPACE A/C SR NO 7 2 SHORE CRANE\" · agent JM Baxi. 24 hours from made fast → out about 20:30 on 15 Dec, est.", via='24H 1'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ['Yara J (next call)', 'Lolo Gate', 'Tug Sagar 5 + barge Victoria 250']: B.wdel(n)
B.wrow('Lanna Naree (reload)', q("NOT PRINTED. Programme 14.12 had given her CJ-4 (20½–28½, GEN) behind Lady Naeima; Lady Naeima sailed only at 21:00 on 14 Dec, the shifts of Arrabbiata and Royal O were not made, and she did not berth. Programme 15.12 puts YARA J at 16–24¾ — over the same panels. The revised list of 14.12 still prints her \"B'TODAY\" at CJ-4. Whether she declined, was not ready, or still follows is NOT ON ANY PAPER — open question to Mihir. " + D + ": 0 in 24 h; 1,300 loaded, 23,700 left."))
B.rep("Object.assign(LOA,{'Lanna Naree':181,", "Object.assign(LOA,{'Yara J (next call)':199.99,'Lolo Gate':167,'Tug Sagar 5 + barge Victoria 250':76.2,'Lanna Naree':181,")
B.rep("const PROG_SAIL=new Set(['Lady Naeima','Paiwan Ace',", "const PROG_SAIL=new Set(['Arrabbiata','Lady Naeima','Paiwan Ace',")

# ---------------- meeting log ----------------
ML = {'d': '12-14', 'at': None, 'basis': 'no call was sent — the list, the DPR, the signal sheets and programme 15.12 all reached the board together at 21:33 on 14 Dec, after the meeting', 'prog': '15.12', 'call': None,
      'got': [['Yara J (next call)', '3'], ['Lolo Gate', '1'], ['Tug Sagar 5 + barge Victoria 250', '15A']],
      'note': "NOT SCORED. Programme 15.12: YARA J (6.5K 1) at CJ-3, 16–24¾ · LOLO GATE (6.5K 2) at CJ-1 under \"BITUMEN 6.5K\" · TUG SAGAR 5 + BARGE VICTORIA 250 (24H 1) at CJ-15A behind Porto Fiscardo · Royal O shifts to 8–15 for the port's convenience after Arrabbiata sails at 12:30 on 15 Dec. "
              "LANNA NAREE — given CJ-4 on programme 14.12 — did not berth and is not printed on 15.12; her panels go to Yara J. No HP, Government or 30K/25K berth was given: none comes free inside the window (Bao Nice and Amyntor are due on the evening of 15 Dec, Ulsan and Mondial Cosmos on 16 Dec). "
              "For the record, the engine run on the board of 13 Dec named Yara J (CJ-1), Team Bravo (CJ-15A) and Rui Yuan (CJ-2) — one vessel of three right and her berth wrong; it did not see the Bitumen place going to Lolo Gate, nor the 24-hours place at CJ-15A."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")

# ---------------- movements ----------------
MVN3 = [S3 + ' — moves of the night of 14–15 Dec', [
 ['19:00', 'OUT', 'Porto Fiscardo', 'CJ-15A · 162¼–173 → OTB', 'Pankaj', '12-14 19:00', 'RT'],
 ['o/c', 'IN', 'Tug Sagar 5 + barge Victoria 250', 'OTB → CJ-15A · 165¾–171', 'Pankaj', '12-14 20:30', 'coated pipes · 24 HRS — est'],
 ['23:15', 'IN', 'Avantika', 'OTB → OJ-6', 'Pankaj', '12-14 23:15', 'flood'],
 ['21:00', 'OUT', 'Lady Naeima', 'CJ-4 · 22½–28½ → OTB', 'Sachin', '12-14 21:00', 'RT · the programme printed 20:30'],
 ['03:15', 'IN', 'TCI Express', 'OTB → CJ-11 · 87–95', 'Rawat', '12-15 03:15', 'container · ETA · flood'],
 ['o/c', 'OUT', 'Coastal Amigo', 'Barge basin → OTB', 'Rawat', '12-15 05:30', 'hour from the programme'],
 ['o/c', 'IN', 'Shree Krishna 9', 'OTB → barge basin (north side)', 'Rawat', '12-15 06:30', 'steel slabs — est'],
 ['05:00', 'OUT', 'Ming Qiang Xing', 'CJ-11 · 87–96 → OTB', 'G. Raj', '12-15 05:00', 'container · speed 7.0 knots'],
 ['o/c', 'OUT', 'Saruk', 'CJ-12 · 97½–110 → OTB', 'G. Raj', '12-15 06:00', 'container — est']]]
MVN2 = [S2 + ' — afternoon of 14 Dec', [
 ['16:00', 'OUT', 'Ocean Charites', 'OJ-3 → OTB', 'Sachin', '12-14 16:00', 'RT'],
 ['o/c', 'IN', 'Bochem Morengo', 'OTB → OJ-3', 'Sachin', '12-14 17:30', 'methanol — est'],
 ['16:30', 'SHIFT', 'Waterlily', 'SNA jetty → dry dock', 'Pathak', '12-14 16:30', 'pending on the day sheet']]]
MVN1 = [S1 + ' — moves of 14 Dec', [
 ['07:30', 'SHIFT', 'Zyra', 'CJ-11 · 87–96 → OTB', 'Verma', '12-14 07:30', 'RT · container'],
 ['o/c', 'IN', 'Ishaan', 'OTB → OJ-4', 'Verma', '12-14 09:30', 'HSD + MS · behind Winter 79 — est'],
 ['08:00', 'OUT', 'Winter 79', 'OJ-4 → OTB', 'Omesh', '12-14 08:00', ''],
 ['10:30', 'SHIFT', 'Cara', 'OJ-5 → OTB', 'Verma', '12-14 10:30', 'RT · first written OUT · speed 6.5 knots'],
 ['11:15', 'IN', 'Chase Ocean', 'OTB → OJ-1', 'Madaan', '12-14 13:30', 'flood · first written 12:30 · behind Bochem Shanghai — est'],
 ['12:30', 'IN', 'Stolt Breland', 'OTB → OJ-5', 'Pathak', '12-14 14:00', 'flood — est'],
 ['12:00', 'OUT', 'Bochem Shanghai', 'OJ-1 → OTB', 'Sandeep', '12-14 12:00', 'RT · first written 13:00'],
 ['o/c', 'IN', 'Ming Qiang Xing', 'OTB → CJ-11 · 87–96', 'Sandeep', '12-14 14:00', 'container · flood · 7.0 knots — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN3) + ",\n " + js(MVN2) + ",\n " + js(MVN1) + ",\n")

exec(open('/home/claude/work/seg127_dpr.py').read())

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Paiwan Ace', [("done:'12-13 18:45',out:'12-13 20:30',", "done:'12-13 18:35',out:'12-13 20:40',")], D + ": COMPLETED 18:35, LEFT THE BERTH 20:40 on 13 Dec — DPA out-turn 110,397 pcs / 36,905 CBM")
tl('African Tiger', [("done:'12-13 16:30',out:'12-13 22:00',", "done:'12-13 18:00',out:'12-13 21:40',")], D + ": COMPLETED 18:00, LEFT THE BERTH 21:40 on 13 Dec — DPA out-turn 104,352 pcs / 36,328 CBM")
tl('Erna Oldendorff', [("etb:'12-13',", "etb:'12-13',comm:'12-14 00:15',")], D + ": MADE FAST 19:30 on 13 Dec at CJ-14, commenced 00:15 on 14 Dec · 1,789 CBM in the first 6¾ hours; 32,635 left · " + L + ": ETC 22 Dec 12:02")
tl('Paiwan Wisdom', [("etb:'12-13',", "etb:'12-14',comm:'12-14 02:15',")], D + ": MADE FAST 00:01 on 14 Dec at CJ-16, commenced 02:15 · 1,261 CBM in the first 4¾ hours; 18,059 left · " + L + ": ETC 18 Dec 21:56")
tl('African Pheasant', [], D + ": 4,184 CBM in 24 h; 11,222 off, 34,078 left · " + L + ": ETC 22 Dec 14:47")
tl('Spica Eternity', [], D + ": 1,872 CBM by barge at midstream in 24 h — 16,592 CBM by barge so far, 19,388 left on board (bunder: 12,049 CBM landed) · " + L + ": SGR 2 · GEN 10 · \"SR.NO 07 WORKING AT MS\"")
tl('Team Bravo', [], L + ": SGR 1 · 6.5K/8K 4 · GEN 8 — first of the SAAGAR line now")
tl('Sarocha Naree', [], L + ": SGR 3 · 6.5K/8K 6 · GEN 12")
k = "\n {n:'Sarocha Naree',"; a = B.s.index(k) + 1; b = B.s.index("\n", a)
B.s = B.s[:b + 1] + " {n:'Singan',cbm:32659,from:'Australia',lp:'',lpn:'',c:'JAS logs',eta:'12-16',etb:null,note:'" + q(L + ": (expected sheet) NEW · JAS Australian logs 32,659 CBM · ETA 16 Dec · SGR Y · \"SR NO.7\" · agent DBC") + "'},\n" + B.s[b + 1:]
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 14.12, list 14.12 (revised), programme 15.12 and the HM sheets of 14 Dec',", ln); assert 'programme 15.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- own vessels: log ----------------
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '14 Dec 21:33 · DPR 14.12 + list 14.12 + programme 15.12 (board v331)'
add('PVT Aroma', T, '12-12 11:30', '15', 'SAILED — completed 11:45, left the berth 15:10 on 13 Dec (DPR 14.12) · 26,000 MT', 'DPA out-turn 26,000 MT salt in bulk. Loaded in 21 hours from commencement (14:50 on 12 Dec); 27 h 40 min at the berth. Bao Nice (salt, CSTL 25K) made fast behind her at 17:36.')
add('Paiwan Ace', T, '12-09 16:45', '13', 'SAILED — completed 18:35, left the berth 20:40 on 13 Dec (DPR 14.12) · 110,397 pcs / 36,905 CBM', 'DPA out-turn 110,397 pcs / 36,905 CBM. Four days two hours from made fast to completion. She reported again at 23:00 on 13 Dec for her next call — rice bags 37,000 MT, agent ACT Infraport (list 14.12).')

# ---------------- open question ----------------
LQ = {'d': '14 Dec · Lanna Naree — CJ-4 on programme 14.12, not printed on programme 15.12',
      'ask': 'Programme 14.12 gave Lanna Naree CJ-4 (20½–28½, GEN) behind Lady Naeima. Lady Naeima sailed only at 21:00 on 14 Dec, the shifts of Arrabbiata and Royal O were not made, and Lanna Naree did not berth. Programme 15.12 does not print her and puts Yara J (6.5K) at 16–24¾ — over the same panels. The revised list of 14.12 still shows her "B\'TODAY" at CJ-4. Did her agent decline, was she not ready, or does she still follow somewhere?',
      'who': 'Mihir', 'v': 'Whether Lanna Naree still holds a berth, and where she stands in the 6.5K and General lines.',
      'exp': 'The board had her berthing at CJ-4 on 14 Dec.', 'act': 'Not berthed; her panels go to Yara J on programme 15.12.',
      'why': 'She was 8K 1 · GEN 2 on list 12.12 — back in the line she is ahead of every General vessel waiting. And a declined berth is one of the four things the board has to call before a meeting.',
      'fix': 'MIHIR TO SAY. Till then the board keeps her waiting with no rank (the list prints none) and does not place her.', 'st': 'open'}
B.rep("const LEARN=[\n", "const LEARN=[\n " + js(LQ) + ",\n")

# ---------------- header ----------------
B.rep("const NOW=h('12-13 23:13');", "const NOW=h('12-14 21:33');")
B.rep("const PROG_END=h('12-14 18:00'); // programme 14.12 (meeting of 13 Dec)", "const PROG_END=h('12-15 18:00'); // programme 15.12 (meeting of 14 Dec)")
B.rep("const HZ=h('12-17 10:00'); let HZRUN=HZ; const OPT_HZ=h('12-24 22:00');", "const HZ=h('12-18 09:00'); let HZRUN=HZ; const OPT_HZ=h('12-25 21:00');")
B.rep('<i>List</i><b>12.12 (revised)</b>', '<i>List</i><b>14.12 (revised)</b>')
B.rep('<i>Programme</i><b>14.12</b>', '<i>Programme</i><b>15.12</b>'); B.rep("<i>DPR</i><b>13.12</b>", "<i>DPR</i><b>14.12</b>")
B.rep('<i>Signals to</i><b>13 Dec late-night sheet (disp 2255)</b>', '<i>Signals to</i><b>14 Dec night sheet (disp 1610)</b>')
B.rep("berthing list 12.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 14.12 ·", "berthing list 14.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 15.12 ·")
B.rep("const BOARD_SRC='HM signal 13 Dec late-night sheet (disp 2255)", "const BOARD_SRC='programme 15.12 (meeting of 14 Dec) · berthing list 14.12, morning and revised · DPR 14.12 (0700) · HM signal 14 Dec day sheet (disp 0446, amended to 1310), sheet disp 1400 and night sheet (disp 1610) · HM signal 13 Dec late-night sheet (disp 2255)")
B.save(); print('saved 127b')
