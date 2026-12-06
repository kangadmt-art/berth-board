#!/usr/bin/env python3
# apply111b — v315 part 2: oil jetties and Tuna from DPR 06.12 / programme 07.12 / signal 6 Dec evening.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
D = 'DPR 06.12'; P = 'PROGRAMME 07.12'
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n wait:[", a); blk = B.s[a:e]
def R(o, n):
    global blk
    if blk.count(o) != 1: B.die('LIQ %d x %r' % (blk.count(o), o[:70]))
    blk = blk.replace(o, n)
R("const LIQ={prog:'", "const LIQ={prog:'" + q(P + " + SIGNAL 6 Dec evening: OJ-2 NCC Danah OUT 6 Dec 23:00 → MANDALA (out 7 Dec 15:30 → OCEAN CHARITES) · OJ-5 NYMPH THETIS, ETA 7 Dec 11:00 · OJ-7 Bochem Shanghai OUT 7 Dec 05:00 → WINNER · "))
R("asOf:'12-06 16:00'", "asOf:'12-06 16:25'"); R("src:'DPR 05.12 (0700)", "src:'DPR 06.12 (0700) · HM signal 6 Dec evening (disp 1425) · programme 07.12 · DPR 05.12 (0700)")
R("n:'Southern Anoa',c:'CPO',q:17998.97,u:'MT',ie:'IMP',loa:145.53,f:'12-05 12:00',est:1,nm:'',rank:'',ag:'Interocean',note:'", "n:'Southern Anoa',c:'CPO',q:17998.97,u:'MT',ie:'IMP',loa:145.53,f:'12-05 11:54',nm:'',rank:'',ag:'Interocean',note:'" + q(D + ": MADE FAST 11:54, commenced 14:24 on 5 Dec — 6,479 MT off; 11,519 left. "))
R("n:'NCC Danah',c:'Methanol',q:25150,u:'MT',ie:'IMP',loa:183,f:'12-05 12:00',est:1,nm:'',rank:'',ag:'GAC Shg',note:'", "n:'NCC Danah',c:'Methanol',q:25150,u:'MT',ie:'IMP',loa:183,f:'12-05 09:12',nm:'',rank:'',ag:'GAC Shg',etc:'12-06 23:00',note:'" + q("HM SIGNAL 6 Dec evening: OUT 23:00 on 6 Dec · Capt Sandeep → MANDALA IN on completion (programme 07.12: 19:00). " + D + ": MADE FAST 09:12, commenced 12:00 on 5 Dec — 17,605 MT off; 7,545 left. "))
R("etc:'12-06 16:41',note:'", "etc:'12-06 16:41',note:'" + q(D + ": 17,734 MT in her last day — COMPLETED 07:00 on 6 Dec · 25,821 MT; let-go hour blank. "))
R("out:'12-05 13:22',outBy:'", "out:'12-05 11:55',outBy:'" + q(D + ": COMPLETED 09:40, LEFT THE BERTH 11:55 on 5 Dec — 4,133 MT · "))
R("n:'Maritime Guardian',c:'Chemicals',q:32993.78,u:'MT',ie:'IMP',loa:183,f:'12-05 15:00',est:1,", "n:'Maritime Guardian',c:'Chemicals',q:32993.78,u:'MT',ie:'IMP',loa:183,f:'12-05 13:54',")
R("ag:'Atlantic Shg',note:'LIST 05.12 (revised): at OJ-4", "ag:'Atlantic Shg',note:'" + q(D + ": MADE FAST 13:54, commenced 16:42 on 5 Dec — 12,526 MT off; 20,467 left. ") + "LIST 05.12 (revised): at OJ-4")
R("out:'12-06 08:00',outBy:'", "out:'12-06 05:55',outBy:'" + q(D + ": 21,449 MT in her last day — COMPLETED 02:36, LEFT THE BERTH 05:55 on 6 Dec · 31,625 MT · "))
R("n:'Bochem Shanghai',c:'CPO',q:23999.99,u:'MT',ie:'IMP',loa:158.9,f:'12-05 12:00',est:1,nm:'',rank:'',ag:'Interocean',note:'", "n:'Bochem Shanghai',c:'CPO',q:23999.99,u:'MT',ie:'IMP',loa:158.9,f:'12-05 09:42',nm:'',rank:'',ag:'Interocean',etc:'12-07 05:00',note:'" + q(P + ": OUT 7 DEC 05:00 · draft 10.5 m · night sailing → WINNER. " + D + ": MADE FAST 09:42, commenced 13:24 on 5 Dec — 16,400 MT off; 7,600 left. "))
B.s = B.s[:a] + blk + B.s[e:]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n wait:[", a); blk = B.s[a:e]
R("const TUNA={src:'", "const TUNA={src:'" + q("DPR 06.12 · TT-1 YM Theresa (sugar 76,531 MT) made fast 6 Dec 01:00 · TT-2 HPC Horizon 11,768 MT left · TT-3 vacant at 07:00 on 6 Dec, HL Balikpapan programmed · "))
R("\n berths:[\n  ", "\n berths:[\n  {b:'TT-1',n:'YM Theresa',c:'Sugar in bulk',q:76531,u:'MT',ie:'IMP',loa:228.99,f:'12-06 01:00',ag:'Interocean',prev:'vacant',next:'nobody named',note:'" + q(D + ": MADE FAST 01:00, commenced 07:45 on 6 Dec — 76,531 MT to discharge. LIST 05.12 (ETA sheet): ETA 5 Dec 15:00 · draft 14.26 m.") + "'},\n  ")
R("note:'DPR 05.12: 8,650 MT in 24 h", "note:'" + q(D + ": 8,400 MT in 24 h — 22,400 loaded, 11,768 left → about 7 Dec 16:40 at this rate. ") + "DPR 05.12: 8,650 MT in 24 h")
R("taken as alongside about 10:00 on 6 Dec, est; not confirmed by a signal sheet.", "taken as alongside about 10:00 on 6 Dec, est; not confirmed by a signal sheet (DPR 06.12: TT-3 vacant at 07:00 on 6 Dec).")
B.s = B.s[:a] + blk + B.s[e:]
# YM Theresa off the Tuna expected list
import re
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a); blk = B.s[a:e]
m = re.search(r"\n  \{n:'YM Theresa',c:[^\n]*", blk)
if m: blk = blk[:m.start()] + blk[m.end():]; blk = blk.replace("eta:[,", "eta:[").replace("eta:[\n,", "eta:[\n"); B.s = B.s[:a] + blk + B.s[e:]
B.save(); print('saved 111b')
