#!/usr/bin/env python3
# apply131a — v335 part 1 (Mihir 17 Dec 10:12, no text, BEFORE the meeting of 17 Dec): HM AMENDMENT SIGNAL 17 Dec (disp 03:25) + DPR 17.12 — the berths after the morning's shifts.
import sys, re, json, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 17.12'); q = B.q
BASE = DT.datetime(2026, 12, 17, 7, 0)
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, t.strftime('%b'), t.hour, t.minute)
D = 'DPR 17.12'; S = 'HM SIGNAL 17 Dec amendment (disp 03:25)'; P = 'PROGRAMME 17.12'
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

# ---------------- CJ-1 to CJ-8 ----------------
vrow("{b:'1',n:'New Faith',", 0, [], D + ": 6,897 MT in 24 h on 12 hooks — 9,995 loaded, 19,305 left → about " + eta(19305, 6897) + " at this rate; list ETC 20 Dec 05:11.")
vrow("{b:'2',n:'Royal O',", 0, [("t:'12-18 00:45',", "t:'12-18 16:50',est:1,")], D + ": 3,017 MT in 24 h on 13 hooks (3,516 the day before) — 16,821 loaded, 4,607 left → done about 16:50 on 18 Dec at the rate of the last two days (some 3,270 a day), est; list ETC 18 Dec 00:45 will not be met.")
vrow("{b:'3',n:'Yara J (next call)',", 0, [("t:'12-20 12:21',", "t:'12-17 09:00',lt:'12-20 12:21',est:1,")], S + ": SHIFT 09:00 on 17 Dec · Capt Verma · \"A/C PREETIKA\" · 16½–25¼ → 21¾–30½ — moved south on the account of Horizon Chaser's agent, to open CJ-3 for the bitumen tanker.")
vrow("{b:'5',n:'African Pheasant',", 0, [("t:'12-20 13:40',est:1,", "t:'12-17 05:35',")], D + ": work stopped 04:00, LEFT CJ-5 05:35 on 17 Dec (\"shifted to CJ 15A\") · 21,548 pcs / 6,245 CBM in the 24 h. " + S + ": SHIFT 05:30 · Capt Pankaj · \"PORT C.\" · 29½–38¼ → 161½–173.")
vrow("{b:'6',n:'Star Unity',", 0, [("p:[39.25,47.5]", "p:[40.5,48.75]")], S + ": WARP 05:30 on 17 Dec · Capt Verma · 39¼–47½ → 40½–48¾ (room for Lanna Naree at 31½–39½). " + D + ": 3,367 MT in 24 h on 12 hooks — 29,298 loaded, 12,702 left → about " + eta(12702, 3367) + " at this rate; list ETC 19 Dec 15:04.")
vrow("{b:'7',n:'Ulsan',", 0, [("t:'12-16 17:45',lt:'12-16 09:20',", "t:'12-16 16:50',lt:'12-16 09:20',")], D + ": COMPLETED 12:15, LEFT THE BERTH 16:50 on 16 Dec — 40,000 MT.")
vrow("{b:'7',n:'Lanna Naree (reload)',", 0, [("f:'12-16 19:30',t:'12-25 12:00',est:1,", "f:'12-16 19:00',t:'12-17 06:45',")],
     D + ": from OTB 17:48, MADE FAST 19:00, recommenced 21:35 on 16 Dec · 1,365 MT loaded in the night · work stopped 05:45 on 17 Dec (\"shifted to CJ 5\"). " + S + ": SHIFT 06:45 · Capt Pankaj · \"A/C AMBICA\" · 51–57¼ → 31½–39½ — moved on the account of Yangtze Impression's agent, who takes CJ-7.")
vrow("{b:'8',n:'Yasa Uranus',", 0, [], D + ": 31,438 MT in 24 h on 15 hooks — 43,500 loaded, 15,500 left → done about " + eta(15500, 31438) + " at this rate; the programme has her OUT 17:30. NOBODY IS PRINTED BEHIND HER NOW — Yangtze Impression, programmed for this berth, went to CJ-7 in the morning.")
vcut("{b:'8',n:'Yangtze Impression',")
vcut("{b:'15A',n:'SN Opal',")
# ---------------- CJ-9 to CJ-16 ----------------
vrow("{b:'9',n:'TB Pisces',", 0, [("f:'12-16 08:00',t:'12-19 02:00',est:1,", "f:'12-16 08:36',t:'12-18 12:30',est:1,")], D + ": MADE FAST 08:36, commenced 10:50 on 16 Dec · 22,000 MT in her first 20 hours on 15 hooks — 32,517 left → done about 12:30 on 18 Dec at that rate (some 26,400 a day), est.")
vrow("{b:'10',n:'Coral Bay',", 0, [("t:'12-18 22:30',est:1,", "t:'12-19 17:30',est:1,")], D + ": 1,104 MT in 24 h on 3 hooks (1,435 the day before) — 5,593 loaded, 2,693 left → about " + eta(2693, 1104) + " at this rate, est.")
vrow("{b:'13',n:'Al Jimi',", 0, [("t:'12-20 07:58',", "t:'12-19 01:00',est:1,")], D + ": 444 pipes / 3,996 MT in 24 h on 12 hooks (3,708 the day before) — 11,126 loaded, 6,980 left → about " + eta(6980, 3996) + " at this rate, est; list ETC 20 Dec 07:58 (norm 2,875).")
vrow("{b:'14',n:'Erna Oldendorff',", 0, [("t:'12-20 00:15',est:1,", "t:'12-20 12:50',est:1,")], D + ": 47,964 pcs / 5,036 CBM in 24 h on 12 hooks (5,745 the day before) — 18,093 off, 16,331 left → about " + eta(16331, 5036) + " at this rate, est.")
vrow("{b:'15',n:'Elim Inspire',", 0, [], D + ": 24,850 MT in 24 h on 15 hooks — 26,350 loaded, 26,450 left → done about " + eta(26450, 24850) + " at this rate; list ETC 18 Dec 09:44.")
vrow("{b:'15A',n:'Tug Chandra Neptune + barge Alaacrity 99',", 0, [("t:'12-17 12:00',lt:'12-17 09:28',", "t:'12-17 07:00',lt:'12-17 09:28',")], D + ": COMPLETED 01:20, LEFT THE BERTH 07:00 on 17 Dec — 1,058 pipes / 3,948 MT · 21 hours of work. " + S + ": SHIFT 06:15 · Capt Verma · 165¾–171 → OTB.")
vrow("{b:'16',n:'Paiwan Wisdom',", 0, [("t:'12-17 06:00',", "t:'12-17 08:00',")], D + ": COMPLETED 05:00 on 17 Dec — 21,463 pcs / 19,320 CBM · 3 days 5 hours from made fast to completion (some 6,400 CBM a day over the whole stay). " + S + ": RT OUT 08:00 · Capt Pankaj → TEAM BRAVO.")
vrow("{b:'16',n:'Team Bravo',", 0, [("f:'12-17 08:00',t:'12-21 00:30',est:1,", "f:'12-17 09:30',t:'12-21 00:30',est:1,")], S + ": IN on completion · Capt Verma · OTB → 175–188, behind Paiwan Wisdom (RT OUT 08:00) → alongside about 09:30 on 17 Dec, est. " + D + ": \"BERTHING TODAY\".")

a, b = line("{b:'3',n:'Yara J (next call)',", 0); yj = B.s[a:b]; m1 = re.search(r"c:'([^']*)',q:([\d.]+),u:'(\w+)'", yj); assert m1
a, b = line("{b:'5',n:'African Pheasant',", 0); ap = B.s[a:b]; m2 = re.search(r"c:'([^']*)',q:([\d.]+),u:'(\w+)'", ap); assert m2
a, b = line("{b:'7',n:'Lanna Naree (reload)',", 0); ln_ = B.s[a:b]; m3 = re.search(r"c:'([^']*)',q:([\d.]+),u:'(\w+)'", ln_); assert m3
NEWV = [
 V('3', 'Horizon Chaser', (16.5, 20.75), 'Bitumen', 3855, 'MT', 'BIT', '12-17 10:45', '12-18 12:00', S + ": IN on completion · Capt G. Raj · OTB → 16½–20¾, after Yara J's shift at 09:00 and Ishaan's sailing from OJ-4 → alongside about 10:45 on 17 Dec, est. " + D + ": \"BERTHING TODAY\" at CJ-3 · bitumen 3,855 MT IMP · agent Preetika · stevedore IMC. She is on NO programme sheet the board holds — berthed between two programmes, by shifting Yara J on her agent's account. A small parcel: out about noon on 18 Dec, est.", via='Bitumen tanker at CJ-3 — room made by shifting Yara J on her agent\'s account'),
 V('4', 'Yara J (next call)', (21.75, 30.5), m1.group(1), m1.group(2), m1.group(3), '8K', '12-17 09:30', '12-20 12:21', S + ": SHIFT 09:00 on 17 Dec · \"A/C PREETIKA\" · from 16½–25¼ to 21¾–30½ → re-made fast about 09:30, est. " + D + ": rice 6,114 MT in 24 h on 15 hooks — 10,413 loaded, 21,587 left; wheat flour commenced 10:05 on 16 Dec, 550 of 1,100 loaded → about " + eta(21587 + 550, 6664) + " at this rate; list ETC 20 Dec 12:21.", nm=6500, via='6.5K 1', est=True),
 V('5', 'Lanna Naree (reload)', (31.5, 39.5), m3.group(1), m3.group(2), m3.group(3), 'GEN', '12-17 07:00', '12-23 18:00', D + ": at CJ-5 \"(from CJ 7), RMF\" at the 07:00 position · 2,665 MT loaded, 22,335 left on the DPR's figure → at 3,450 a day about 23 Dec 18:00, est (the list prints a larger quantity, 31,238 MT). " + S + ": SHIFT 06:45 · \"A/C AMBICA\" · from 51–57¼ to 31½–39½ — African Pheasant's place, which the port cleared by sending her to CJ-15A.", nm=3450, via='General 1 — shifted on the account of Yangtze Impression\'s agent', est=True),
 V('7', 'Yangtze Impression', (51.5, 58.25), 'Petcoke', 60018, 'MT', 'HP', '12-17 08:30', '12-19 20:00', S + ": IN 06:00 · Capt G. Raj · OTB → 51½–58¼ — CJ-7, NOT CJ-8 as programme 17.12 printed; Lanna Naree was moved off CJ-7 at 06:45 on her agent's (Ambica's) account → alongside about 08:30 on 17 Dec, est. " + D + ": \"BERTHING TODAY\" at CJ-7 · agent Ambika · stevedore SSS. " + P + ": \"HP (25K)\". 60,018 MT at 25,000 a day → about 19 Dec 20:00, est.", nm=25000, via='Higher productivity on the 25K quote — took CJ-7 twelve hours ahead of her programmed CJ-8 by paying for Lanna Naree\'s shift'),
 V('15A', 'African Pheasant', (161.5, 173), m2.group(1), m2.group(2), m2.group(3), '8K', '12-17 06:50', '12-20 00:10', D + ": at CJ-15A \"(from CJ 5), RMF 0650 HRS\" on 17 Dec · 28,350 CBM off, 16,950 left → about " + eta(16950, 6245) + " at her rate of the last day (6,245 CBM), est. " + S + ": SHIFT 05:30 · \"PORT C.\" · from 29½–38¼ to 161½–173 — the panels programme 17.12 had given SN Opal.", nm=4000, via='6,500 CBM priority (Sr No 7) — shifted a second time for the port\'s convenience', est=True),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.wdel('Horizon Chaser')
def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
a = B.s.index("\n ['Xin Hai Tong 67',")
B.s = B.s[:a + 1] + W('SN Opal', 'Salt', 21000, 'MT', 171.59, 6.62, '12-16 11:00', "'24H':1", S + ' + ' + D + ': DISPLACED — programme 17.12 had given her CJ-15A, 161¾–171¾ ("24H"), behind the pipe barge; at 05:30–06:50 on 17 Dec the port shifted African Pheasant onto those panels for its own convenience. Only 6 panels lie free beside Elim Inspire, so she cannot berth until Elim Inspire leaves CJ-15 (about 08:30–10:00 on 18 Dec). LIST 16.12 (revised): 24H 1 · reported 16 Dec 03:24 · readiness 16 Dec 11:00 · SALT 21,000 MT EXP · "CJ 13-16 SR NO 7" · agent BS Shg') + "\n" + B.s[a + 1:]
B.rep("Object.assign(LOA,{'Yangtze Impression':199.9,", "Object.assign(LOA,{'Horizon Chaser':94.4,'Yangtze Impression':199.9,")
# ---------------- header ----------------
B.rep("const NOW=h('12-16 23:34');", "const NOW=h('12-17 10:12');")
B.rep("const HZ=h('12-20 12:00'); let HZRUN=HZ; const OPT_HZ=h('12-27 23:00');", "const HZ=h('12-20 22:00'); let HZRUN=HZ; const OPT_HZ=h('12-28 10:00');")
B.rep("<i>DPR</i><b>16.12</b>", "<i>DPR</i><b>17.12</b>")
B.rep('<i>Signals to</i><b>16 Dec amendment (disp 0725)</b>', '<i>Signals to</i><b>17 Dec amendment (disp 0325)</b>')
B.rep("const BOARD_SRC='programme 17.12 (meeting of 16 Dec)", "const BOARD_SRC='DPR 17.12 (0700) · HM signal 17 Dec amendment (disp 0325) · programme 17.12 (meeting of 16 Dec)")
B.save(); print('saved 131a')
