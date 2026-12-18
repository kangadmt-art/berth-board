#!/usr/bin/env python3
# apply137a — v341 part 1 (Mihir 18 Dec 11:14, no text, BEFORE the meeting of 18 Dec): DPR 18.12 (0700) + HM signal sheets of 18 Dec (night sheet as re-issued 23:15 on 17 Dec; morning sheet disp 07:46; day sheet disp 11:05) — the hours of the vessels alongside.
# The list sent with them is the MORNING list of 17.12 again (saved 09:52 on 17 Dec, same cells) — list 18.12 has not come.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 18.12'); q = B.q
D = 'DPR 18.12'; SN = 'HM SIGNAL 18 Dec night sheet (disp 23:15 on 17 Dec)'; SM = 'HM SIGNAL 18 Dec morning sheet (disp 07:46)'; SD = 'HM SIGNAL 18 Dec day sheet (disp 11:05)'
def vrow(prefix, must, subs, note):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    a, b = hits[0]; ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vrow("{b:'2',n:'Royal O',", "f:'12-15 10:57'", [("t:'12-18 16:50',est:1,", "t:'12-19 00:00',est:1,")],
     D + ": 2,700 MT in 24 h (4, 5, 4 gangs); 19,521 loaded, 1,907 LEFT → done about midnight of 18 / 19 Dec at this rate. Not declared on 17 Dec; under a day's work left — she is for today's meeting.")
vrow("{b:'13',n:'Al Jimi',", "f:'12-13 21:36'", [("t:'12-19 01:00',est:1,", "t:'12-18 21:20',est:1,")],
     D + ": 4,374 MT in 24 h (486 pcs); 15,500 loaded, 2,606 LEFT (313 pcs) → done about 21:20 on 18 Dec at this rate. For today's meeting.")
vrow("{b:'15',n:'SN Opal',", "cat:'24H'", [("f:'12-18 05:30',t:'12-19 05:30',est:1,", "f:'12-18 05:48',t:'12-19 05:48',est:1,")],
     D + ": MADE FAST 05:48, commenced 06:50 on 18 Dec · 200 MT loaded by 07:00, 20,800 left · " + SN + ": IN on completion, pilot Deepak. Her 24 hours run to about 05:48 on 19 Dec.")
vrow("{b:'15',n:'Elim Inspire',", "f:'12-16 05:00'", [("t:'12-18 04:30',lt:'12-18 09:44',", "t:'12-18 04:45',lt:'12-18 09:44',")],
     D + ": COMPLETED 23:40 on 17 Dec — 52,800 MT; 26,450 MT in her last 16½ hours · LEFT THE BERTH 04:45 on 18 Dec · " + SN + ": OUT 04:30, pilot Pankaj. Her agent's declaration (out 23:30) was right to ten minutes on the cargo; the sailing waited five hours.")
vrow("{b:'8',n:'Yasa Uranus',", "f:'12-15 21:54'", [("t:'12-18 05:30',lt:'12-18 08:32',", "t:'12-18 05:40',lt:'12-18 08:32',")],
     D + ": COMPLETED 20:30 on 17 Dec — 59,000 MT · LEFT THE BERTH 05:40 on 18 Dec · " + SN + ": RT OUT 06:00, pilot Deepak. Nine hours alongside after completion.")
vrow("{b:'8',n:'El Matador',", "cat:'GEN'", [],
     D + ": \"BERTHING TODAY\" at CJ-8 · nothing loaded at 07:00 · destination Benin · stevedore Jeel-Kandla · " + SN + ": IN on completion, pilot Verma — alongside about 08:30 on 18 Dec, est.")
vrow("{b:'3',n:'Horizon Chaser',", "f:'12-17 10:45'", [("f:'12-17 10:45',t:'12-18 10:00',", "f:'12-17 12:12',t:'12-18 09:45',")],
     D + ": MADE FAST 12:12, commenced 14:42 on 17 Dec · COMPLETED 06:54 on 18 Dec — 3,855 MT · " + SM + ": OUT 09:45 · 16½–20¾ → OTB · pilot Madaan. CJ-3 is empty behind her.")
vrow("{b:'9',n:'TB Pisces',", "f:'12-16 08:36'", [("t:'12-18 17:45',lt:'12-19 04:01',", "t:'12-18 16:00',lt:'12-19 04:01',")],
     D + ": 23,531 MT in 24 h (6, 5, 5 gangs); 45,531 off, 8,986 left → done about 16:10 on 18 Dec · " + SD + ": OUT 16:00 · 69–77¼ → OTB · pilot Mittal (programme: 17:45).")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("f:'12-18 19:45',t:'12-26 03:00',est:1,", "f:'12-18 18:00',t:'12-26 01:00',est:1,")],
     SD + ": IN · OTB → 69–76½ · pilot Mittal, behind TB Pisces (out 16:00) — alongside about 18:00 on 18 Dec, est · written in red against the pair: \"At the time of berthing, restricted engine\".")
vrow("{b:'7',n:'Yangtze Impression',", "f:'12-17 08:30'", [("f:'12-17 08:30',t:'12-19 20:00',est:1,", "f:'12-17 08:26',t:'12-19 21:25',est:1,")],
     D + ": MADE FAST 08:26, commenced 11:05 on 17 Dec · 20,018 MT off in her first 20 hours (5, 5, 5 gangs); 40,000 left → about 21:25 on 19 Dec at her 25,000 quote. Quote vessels have finished faster on their last day (Elim Inspire) — she may be declared for the evening of 19 Dec.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 07:00'", [("f:'12-17 07:00',t:'12-23 18:00',est:1,", "f:'12-17 08:54',t:'12-21 19:10',est:1,")],
     D + ": re-made fast at CJ-5 08:54, re-commenced 10:10 on 17 Dec · 4,955 MT in 24 h (4, 4, 4 gangs); 7,620 loaded, 17,380 LEFT on the DPR → about 19:10 on 21 Dec at this rate (the list ETC is 24 Dec 15:15 on the list's larger quantity).")
vrow("{b:'4',n:'Yara J (next call)',", "f:'12-17 09:30'", [("f:'12-17 09:30',", "f:'12-17 11:12',")],
     D + ": re-made fast at CJ-4 11:12, re-commenced 11:50 on 17 Dec · rice 5,498 MT in 24 h (5, 5, 5 gangs), 15,911 loaded, 16,089 left · wheat flour COMPLETED 03:10 — 1,100 MT → rice done about 05:15 on 21 Dec at this rate; list ETC 20 Dec 12:21.")
vrow("{b:'6',n:'Star Unity',", "f:'12-13 02:15'", [("t:'12-19 15:04',", "t:'12-21 07:40',lt:'12-19 15:04',est:1,")],
     D + ": 3,155 MT in 24 h (5, 5, 5 gangs); 32,453 loaded, 9,547 left → about 07:40 on 21 Dec at this rate — 40 hours past her list ETC (19 Dec 15:04). She will not be declared today.")
vrow("{b:'1',n:'New Faith',", "f:'12-15 15:00'", [],
     D + ": 6,845 MT in 24 h (4, 4, 4 gangs); 16,840 loaded, 12,460 left → about 02:40 on 20 Dec at this rate; list ETC 20 Dec 05:11.")
vrow("{b:'10',n:'Coral Bay',", "f:'12-14 04:36'", [("t:'12-19 17:30',est:1,", "t:'12-20 19:20',est:1,")],
     D + ": 766 MT in 24 h (639 jumbo bags; 1, 1, 1 gangs); 6,359 loaded, 1,927 left → about 19:20 on 20 Dec at this rate — a week past her list ETC (13 Dec 21:19, at the 7,000 norm).")
vrow("{b:'14',n:'Erna Oldendorff',", "f:'12-13 19:30'", [("t:'12-20 12:50',est:1,", "t:'12-20 07:05',est:1,")],
     D + ": 5,438 CBM in 24 h (38,843 pcs; 4, 4, 4 gangs); 23,531 off, 10,893 left → about 07:05 on 20 Dec at this rate.")
vrow("{b:'15A',n:'African Pheasant',", "f:'12-17 06:50'", [("f:'12-17 06:50',t:'12-20 00:10',est:1,", "f:'12-17 07:36',t:'12-19 22:10',est:1,")],
     D + ": re-made fast at CJ-15A 07:36, re-commenced 09:40 on 17 Dec · 6,441 CBM in 24 h (4, 4, 4 gangs); 34,791 off, 10,509 left → about 22:10 on 19 Dec at this rate — four hours past the end of today's window.")
vrow("{b:'16',n:'Team Bravo',", "f:'12-17 09:30'", [("f:'12-17 09:30',t:'12-21 00:30',est:1,", "f:'12-17 10:12',t:'12-20 20:40',est:1,")],
     D + ": MADE FAST 10:12, commenced 11:25 on 17 Dec · 5,002 CBM (5,754 pcs) off in her first 19½ hours (4, 4, 4 gangs); 15,720 left → about 20:40 on 20 Dec at this rate.")
B.rep("const NOW=h('12-17 20:34');", "const NOW=h('12-18 11:14');")
B.rep("const HZ=h('12-21 08:30'); let HZRUN=HZ; const OPT_HZ=h('12-28 20:30');", "const HZ=h('12-21 23:00'); let HZRUN=HZ; const OPT_HZ=h('12-29 11:00');")
B.save(); print('saved 137a')
