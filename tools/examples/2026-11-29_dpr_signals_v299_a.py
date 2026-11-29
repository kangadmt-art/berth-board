#!/usr/bin/env python3
# apply95a — v299 part 1 (Mihir 29 Nov 10:41, no text): HM signal 28 Nov amendment sheet (disp 19:10, run to 01:35) + HM signal 29 Nov "new & amendment" (disp 07:00, 09:10) + DPR 29.11 (pdf).
# Berths: the harbour master did NOT follow programme 29.11 berth for berth — Xin Bo went to CJ-13, Meghna Prestige to CJ-15A, Pacific Apex to CJ-16; tug Marigold fitted in a 3-panel gap by warping two vessels.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='SIGNAL 29 Nov'); q = B.q
D = 'DPR 29.11'; S28 = 'HM SIGNAL 28 Nov amendment sheet (disp 19:10, run to 01:35)'; S29 = 'HM SIGNAL 29 Nov sheet (disp 07:00, 09:10)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; ln = ln[:i] + q(note + ' ') + ln[i:]
    B.s = B.s[:a] + ln + B.s[b:]
# ---------- sailings and shifts of 28 Nov evening ----------
vedit("{b:'5',n:'Asian Summit',", [("t:'11-28 20:00'", "t:'11-28 20:15'")], D + ': COMPLETED 17:40, LEFT THE BERTH 20:15 on 28 Nov — 60,499 MT (' + S28 + ': RT OUT 20:00 · Capt Yadav).')
vedit("{b:'8',n:'Zheng Hui',", [("t:'11-28 23:30'", "t:'11-28 21:30'")], D + ': 4,050 MT in the day — COMPLETED 18:40, LEFT THE BERTH 21:30 on 28 Nov, 66,000 MT (' + S28 + ': OUT 21:30, the 23:30 struck out — two hours ahead of the programme).')
vedit("{b:'13',n:'AG Varvara',", [("t:'11-28 22:00'", "t:'11-28 22:15'")], D + ': WORK STOPPED 19:30, LEFT CJ-13 22:15 on 28 Nov — shifted to CJ-5 (' + S28 + ': RT SHIFT 22:15 · Capt Verma · 111¾–125 → 30½–39¼).')
vedit("{b:'5',n:'AG Varvara',", [("f:'11-28 23:00'", "f:'11-29 00:12'"), ("lt:'12-05 08:52',est:1,", "lt:'12-05 08:52',")],
      D + ': RE-MADE FAST AT CJ-5 00:12, RESUMED 01:50 on 29 Nov · 25,900 pcs / 3,522 CBM in the day of the shift on 4 hooks; 117,667 pcs / 16,017 CBM off, 168,846 pcs / 23,095 CBM left → at 4,231 a day (her last full day) about 4 Dec 18:00; list ETC 5 Dec 08:52.')
vedit("{b:'15A',n:'Hai Nam 81',", [("t:'11-29 01:54'", "t:'11-29 06:55'")], D + ': 27,545 MT in 24 h — COMPLETED 04:50, LEFT THE BERTH 06:55 on 29 Nov, 52,000 MT (' + S28 + ': OUT 06:30 · Capt Bali; the programme had 01:54 — five hours late).')
vedit("{b:'16',n:'MSC Magali',", [("t:'11-29 05:00'", "t:'11-29 09:00'")], S28 + ': her sailing of 05:00 CANCELLED "due to delay in cargo operation". ' + S29 + ': OUT 09:00 · 169½–188 → OTB. ' + D + ': 32,922 MT in 24 h — COMPLETED 07:30 on 29 Nov, 100,728 MT; still alongside at 07:00 — 2½ hours after the hour the programme gave.')
# ---------- the three incoming vessels: berths as the harbour master gave them ----------
vedit("{b:'8',n:'Zheng Run',", [("f:'11-29 02:00'", "f:'11-29 01:12'"), ("t:'11-30 09:45'", "t:'11-30 06:27'")],
      D + ': MADE FAST 01:12, COMMENCED 02:50 on 29 Nov — 17,242 MT in her first 4 hours on 4 hooks; 48,858 left → at the 50,000 norm about 30 Nov 06:30 (sooner at the rate of the first hours). ' + S28 + ': IN on completion behind Zheng Hui.')
vedit("{b:'16',n:'Xin Bo',", [("{b:'16',n:'Xin Bo',p:[174.5,188],", "{b:'13',n:'Xin Bo',p:[113,125.25],"), ("f:'11-29 07:30'", "f:'11-29 03:40'"), ("t:'12-01 09:30'", "t:'12-01 08:15'")],
      D + ': MADE FAST 03:40, COMMENCED 06:05 on 29 Nov AT CJ-13 — 710 MT by 07:00 on 4 hooks; 49,290 left · agent and stevedore Mihir & Co · for Kuwait. ' + S28 + ': IN on completion · Capt Verma · OTB → 113–125¼ — the harbour master gave her CJ-13 (vacated by AG Varvara at 22:15) and not the programme\'s CJ-16, which MSC Magali had not left. At about 24,000 a day → about 1 Dec 08:15, est (no norm printed).')
vedit("{b:'13',n:'Meghna Prestige (salt, next call)',", [("{b:'13',n:'Meghna Prestige (salt, next call)',nm:30000,p:[113,125.25],", "{b:'15A',n:'Meghna Prestige (salt, next call)',nm:30000,p:[160.5,171.75],"), ("f:'11-29 00:30'", "f:'11-29 09:30'"), ("t:'12-01 05:15'", "t:'12-01 14:15'")],
      S29 + ': IN on completion · Capt Karan · OTB → 160½–171¾ — that is CJ-15A, behind Hai Nam 81 (left 06:55), NOT CJ-13 as the programme had it. ' + S28 + ' had her IN cancelled, "berth not vacant". Alongside about 09:30 on 29 Nov, est; 65,900 MT at 30,000 a day → about 1 Dec 14:15, est. She keeps her category GOVT(30K). Not on the DPR of 29 Nov yet.')
vedit("{b:'15A',n:'Pacific Apex',", [("{b:'15A',n:'Pacific Apex',nm:50000,p:[161,172.5],", "{b:'16',n:'Pacific Apex',nm:50000,p:[173.5,188],"), ("f:'11-29 04:30'", "f:'11-29 11:00'"), ("t:'11-30 11:05'", "t:'11-30 17:35'")],
      S28 + ': her IN CANCELLED, "berth not vacant" — MSC Magali did not sail at 05:00. ' + S29 + ': IN on completion behind MSC Magali (OUT 09:00) · OTB → 173½–188 — that is CJ-16, NOT CJ-15A as the programme had it. ' + D + ': "berthing today" at CJ-16. Alongside about 11:00 on 29 Nov, est; 63,700 MT at 50,000 a day → about 30 Nov 17:35, est — 6½ hours later than the programme allowed for.')
# ---------- warps, and the vessels that stay ----------
vedit("{b:'14',n:'Blue Shark',", [("p:[128,141]", "p:[126.25,139.25]")], S29 + ': WARP 07:15 · Capt Sachin · 128–141 → 126¼–139¼ (room made for the tug Marigold). ' + D + ': rice 1,050 + flour 750 + sugar 464 = 2,264 MT in 24 h on 11 hooks; 12,943 loaded, 13,539 left → about 5 Dec 06:30 at this rate; list ETC 30 Nov 13:00 — bag cargo under General, up to 2 days beyond it.')
vedit("{b:'15',n:'Xin Hai Tong 71',", [("p:[143,156.25]", "p:[141.75,155]"), ("t:'11-30 17:40'", "t:'11-30 22:30'")], S29 + ': WARP 08:15 · Capt Sachin · 143–156¼ → 141¾–155. ' + D + ': 341 packages / 992 MT in 24 h on 9 hooks — 1,087 packages / 4,073 MT off, 713 packages / 1,633 MT left → about 30 Nov 22:30 at this rate · no ETC on the list.')
vedit("{b:'7',n:'Jumbo Kinetic',", [("q:844,", "q:843,"), ("t:'11-29 12:00'", "t:'11-30 00:05'")], D + ': COMMENCED 14:15 on 28 Nov — 1 crane / 417 MT off by 07:00 on 29 Nov on 6 hooks; 1 unit / 426 MT left → at this rate about midnight of 29 / 30 Nov, est · no ETC on the list.')
a, b = B.line_of(" {b:'1',n:'Manta Sena',"); 
for pre, note in [(" {b:'1',n:'Manta Sena',", D + ': 5,046 MT in 24 h on 14 hooks (4,461 the day before) — 15,946 loaded, 14,224 left → about 2 Dec 02:40 at this rate; list ETC 30 Nov 04:03.'),
                  (" {b:'2',n:'DSM London',", D + ': ONLY 1,185 MT in 24 h (rice 1,048, flour 137) on 7 hooks — rice 201 MT left, WHEAT FLOUR 2,262 MT LEFT, sugar complete; 2,463 left → about 1 Dec 09:00 at this rate (3,570 the day before); list ETC 30 Nov 13:50.'),
                  (" {b:'4',n:'Safi Alfa',", D + ': 3,051 MT in 24 h on 12 hooks — 32,189 loaded, ONLY 911 MT LEFT → about 14:10 on 29 Nov at this rate; list ETC 30 Nov 01:58.'),
                  (" {b:'6',n:'Katerina K',", D + ': bentonite 2,223 J-bags / 3,001 MT in 24 h on 12 hooks — 9,407 MT loaded · left: kaolin 4,981, bentonite 11,985, soya bean meal 20,600 = 37,566 → about 11 Dec 19:30 at this rate.')]:
    a, b = B.line_of(pre); ln = B.s[a:b]; i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---------- tug Marigold + barge: berthed by signal in the gap, outside the programme ----------
row = ("{b:'15A',n:'Tug Marigold + barge Alaacrity 666',p:[156.25,159.25],c:'Coated steel pipes',q:1750,u:'MT',cat:'SPACE',via:'" + q('berthed by signal in a 3-panel gap — not on programme 29.11') + "',f:'11-29 09:00',t:'11-30 15:00',est:1,note:'"
       + q(S29 + ' (first written on the 28 Nov sheet): IN on completion · speed 6.0 knots · OTB → 156¼–159¼ — the three panels between Xin Hai Tong 71 and Meghna Prestige, made by warping Blue Shark (07:15) and Xin Hai Tong 71 (08:15). ' + D + ': "CJ-15A · berthing today" · Jindal coated steel pipes, 694 pipes / 1,750 MT · agent Chandra, stevedore AML. NOT ON PROGRAMME 29.11 — the Coastal place is still Jumbo Kinetic\'s, so she is carried as a space berthing. Alongside about 09:00 on 29 Nov, est; about 30 hours of work (Tug Varahi took 27 for 640 pipes) → about 30 Nov 15:00, est. She was CSTL 1 · GEN 18 on the list.') + "'},")
a, b = B.line_of(" {b:'15',n:'Xin Hai Tong 71',"); B.s = B.s[:b + 1] + " " + row + "\n" + B.s[b + 1:]
B.wdel('Tug Marigold + barge Alaacrity 666')
B.rep("'Tug Marigold + barge Alaacrity 666':['13','14','15','15A','16'],", "")
B.wrow('Star Unity', 'IN 06:00 · Capt Karan · OTB → "OJ-08" as written on both sheets — not a cargo-jetty berth and not on the DPR; she stays in the queue until a list shows her otherwise')
# ---------- clock ----------
B.rep("const NOW=h('11-28 14:24');", "const NOW=h('11-29 10:41');")
B.save(); print('saved 95a')
