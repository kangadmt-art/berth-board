#!/usr/bin/env python3
# apply103e — v307 part 5: OIL JETTIES and TUNA brought up to 1 Dec 08:00 — DPR 30.11, list 30.11 (revised), programme 01.12, HM signals 29 Nov night → 30 Nov night sheet (they had not been turned since v300).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 30.11 (revised)'); q = B.q
s1 = open('/home/claude/berth-board/tools/examples/2026-11-26_list_dpr_programme_27-11_signals_v278_c.py').read()
exec(s1[s1.index('def js(o):'):s1.index('# ---- the wait / eta blocks')])
s2 = open('/home/claude/berth-board/tools/examples/2026-11-27_list_dpr_mihir_answers_v280_c.py').read()
exec(s2[s2.index('def setnow('):s2.index("setprev('OJ-1'")])
D = 'DPR 30.11'; L = 'LIST 30.11 (revised)'; P = 'PROGRAMME 01.12'; SD = 'HM DAY SIGNAL 30 Nov (disp 07:55, 08:05, 09:30)'; SN = 'HM SIGNAL 30 Nov evening / night sheet (disp 17:45, 18:45, 04:35)'
def parked(d, rem):   # put a vessel that leaves one jetty back on the wait list so that turn() can seat her at another
    i = B.s.index('const LIQ={'); j = B.s.index(" wait:[\n", i) + len(" wait:[\n")
    B.s = B.s[:j] + "  {" + ','.join(k + ':' + d[k] for k in ('n', 'c', 'q', 'u', 'ie', 'loa', 'ag') if k in d) + ",rem:'" + q(rem) + "'},\n" + B.s[j:]
# OJ-1  Lumis → Kruibeke → YC Azalea (from OJ-3)
turn('OJ-1', 'Lumis', '11-29 15:10', D + ': COMPLETED 13:06, LEFT THE BERTH 15:10 on 29 Nov — 30,605 MT', 'Kruibeke (LPG/C)', '11-29 17:30', 0,
     D + ': MADE FAST 17:30, COMMENCED 19:54 on 29 Nov — propane 5,323 + butane 5,560 off by 07:00 on 30 Nov; 10,017 left. LIST 30.11: norm 775 · ETC 1 Dec 01:18', nm='775', etc='12-01 01:18')
# OJ-3  YC Azalea shifts out → Lyng Trader
az = turn('OJ-3', 'YC Azalea', '11-30 17:00', SN + ' and the day signal: RT SHIFT 17:00 on 30 Nov · Capt Sachin · OJ-3 → OTB — ' + D + ': 12,523 MT off, 7,477 left at 07:00; list ETC 30 Nov 17:53. She comes back to OJ-1 in the night', 'Lyng Trader', '11-30 18:30', 1,
          SN + ': IN on completion · Capt Sachin · OTB → OJ-3 → alongside about 18:30 on 30 Nov, est. ' + L + ': at OJ-3 "B\'TODAY" · chemicals 7,924.721 MT')
parked(az, SN + ': shifted from OJ-3 to OTB at 17:00 on 30 Nov; back IN at OJ-1 behind Kruibeke')
turn('OJ-1', 'Kruibeke', '12-01 01:30', SN + ': OUT 01:30 on 1 Dec · Capt Rawat · OJ-1 → OTB (programme 01.12: out readiness 30 Nov 23:30, night sailing; list ETC 1 Dec 01:18)', 'YC Azalea', '12-01 03:00', 1,
     SN + ': IN on completion · Capt Rawat · OTB → OJ-1 → alongside about 03:00 on 1 Dec, est. ' + P + ': IN at OJ-1 behind Kruibeke · night berthing · "pref port side". She was at OJ-3 till 17:00 on 30 Nov with 7,477 MT of 20,000 left at 07:00')
# OJ-2  Bow Tribute → Nobler
turn('OJ-2', 'Bow Tribute', '11-30 12:30', SD + ': RT OUT 12:30 on 30 Nov · Capt Bali · OJ-2 → OTB — ' + D + ': 17,048 MT off, 1,271 left at 07:00 · ' + L + ': in brackets at [2], ETC 1 Dec 01:15', 'Nobler', '11-30 14:00', 1,
     SD + ': IN 11:00 · Capt Karan · OTB → OJ-2 — written ahead of Bow Tribute\'s 12:30 sailing from the same jetty; taken alongside about 14:00 on 30 Nov, est. ' + L + ': at OJ-2 "B\'TODAY" · chemicals 8,323.694 MT')
# OJ-4  SC Draco → Chemroute Pegasus → No.5 Ocean Pioneer → Ishaan
turn('OJ-4', 'SC Draco', '11-29 20:25', D + ': COMPLETED 15:20, LEFT THE BERTH 20:25 on 29 Nov — 21,336 MT', 'Chemroute Pegasus', '11-29 21:10', 0,
     D + ': RE-MADE FAST 21:10, resumed 21:50 on 29 Nov — 600 MT in the night, 8,709 MT in all')
turn('OJ-4', 'Chemroute Pegasus', '11-30 04:50', D + ': COMPLETED 01:20, LEFT THE BERTH 04:50 on 30 Nov — 8,709 MT', 'No 5 Ocean Pioneer (Atlantic Shg)', '11-30 07:00', 1,
     D + ': at OJ-4 at 07:00 on 30 Nov, not commenced — 6,214 MT to discharge. ' + L + ': at OJ-4 "B\'TODAY" · norm 360', nm='360')
turn('OJ-4', 'No 5 Ocean Pioneer', '12-01 06:00', SN + ': RT OUT 06:00 on 1 Dec · Capt Pankaj · OJ-4 → OTB · ' + P + ': out readiness 1 Dec 06:00', 'Ishaan', '12-01 07:30', 1,
     SN + ': IN on completion · Capt Pankaj · OTB → OJ-4 → alongside about 07:30 on 1 Dec, est. ' + P + ': IN at OJ-4 behind No.5 Ocean Pioneer · HSD 35,000 MT')
# OJ-5  Stolt Lind
setnow('OJ-5', 'Stolt Lind', D + ': MADE FAST 18:06, COMMENCED 20:15 on 29 Nov — 9,500 MT off by 07:00 on 30 Nov; 21,482 left. ' + L + ': phosphoric acid 30,982.147 MT · norm 200 · ETC 6 Dec 09:00. ' + P + ': OUT readiness 1 DEC 13:00, 7.4 m → ZAHRA (starboard) — taken as the hour she leaves the jetty',
       f='11-29 18:06', est=False, q=30982.15, etc='12-01 13:00')
# OJ-6  Maria Glory → Sura
turn('OJ-6', 'Maria Glory', '11-29 23:45', D + ': COMPLETED 18:36, LEFT THE BERTH 23:45 on 29 Nov — 30,098 MT', 'Sura', '11-30 04:00', 0,
     D + ': MADE FAST 04:00 on 30 Nov, not commenced by 07:00 — MS + HSD 29,347 MT to discharge')
# OJ-7  Camelia → Theresa
turn('OJ-7', 'Camelia', '11-30 01:45', D + ': COMPLETED 22:48 on 29 Nov, LEFT THE BERTH 01:45 on 30 Nov — 10,990 MT', 'Theresa', '11-30 04:54', 0,
     D + ': MADE FAST 04:54 on 30 Nov, not commenced by 07:00 — CPO 18,400 MT. LIST 30.11: norm 475 · ETC 2 Dec 01:38', nm='475', etc='12-02 01:38')
B.rep("const LIQ={prog:'", "const LIQ={prog:'PROGRAMME 01.12 — OJ-1 Kruibeke OUT 30 Nov 23:30 → YC AZALEA (night) · OJ-4 No.5 Ocean Pioneer OUT 1 Dec 06:00 → ISHAAN · OJ-5 Stolt Lind OUT 1 Dec 13:00 → ZAHRA · SIGNALS to 1 Dec 04:35 — OJ-2 Nobler · OJ-3 Lyng Trader · the waiting sheet below is still that of list 28.11 · ")
# ---------------- TUNA ----------------
a, b = B.line_of("  {b:'TT-1',n:'Blue Ionian',"); B.s = B.s[:a] + B.s[b + 1:]          # completed 12:30, left 16:42 on 29 Nov — TT-1 vacant
wa, wb = B.line_of("  {n:'Agia Fotini',"); B.s = B.s[:wa] + B.s[wb + 1:]
a, b = B.line_of("  {b:'TT-3',n:'Sakizaya Star',"); ln = B.s[a:b]
i = ln.index("note:'") + 6
ln = ln[:i] + q(P + ": OUT readiness 1 DEC 17:30, 7.5 m → RB LEAH. " + D + ": 24,290 MT in 24 h — 49,490 off, 30,520 left → about 1 Dec 13:10 at this rate. ") + ln[i:]
new = "  {b:'TT-2',n:'Agia Fotini',c:'Lentils in bulk',q:16193,u:'MT',ie:'IMP',loa:184.75,f:'11-29 18:06',ag:'Interocean',prev:'vacant since the list of 28 Nov',next:'nobody named',note:'" + q(D + ": MADE FAST 18:06, COMMENCED 23:30 on 29 Nov — 1,651 MT off by 07:00 on 30 Nov; 14,542 left. " + L + ": at TT-2.") + "'},"
B.s = B.s[:a] + ln + "\n" + new + B.s[b:]
m = re.search(r"const TUNA=\{src:'[^']*',", B.s)
B.s = B.s[:m.start()] + "const TUNA={src:'DPR 30.11 · DPA berthing list 30.11.26 (revised) · programme 01.12 · TT-1 vacant (Blue Ionian completed 12:30, left 16:42 on 29 Nov — 73,355 MT) · TT-2 Agia Fotini made fast 18:06 on 29 Nov · TT-3 Sakizaya Star 30,520 MT left, out 1 Dec 17:30 → RB Leah · TT-4 vacant'," + B.s[m.end():]
B.save(); print('saved 103e')
