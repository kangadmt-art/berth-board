#!/usr/bin/env python3
# apply109 — v313 (Mihir 6 Dec 12:44: "yeh updated hua hai ya nahi?"): HM signal 3 Dec evening sheet (disp 16:10). It had NOT been on the board — nothing reached the board between 3 Dec 00:25 and 6 Dec 12:44.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='HM SIGNAL 3 Dec evening sheet'); q = B.q
def js(o):
    if isinstance(o, str): return "'" + q(o) + "'"
    return '[' + ','.join(js(x) for x in o) + ']'
S = 'HM SIGNAL 3 Dec evening sheet (disp 16:10)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
B.rep("const NOW=h('12-03 00:25');", "const NOW=h('12-03 16:10');")
B.rep("const UPDATED='3 Dec 2026 · 00:34 IST';", "const UPDATED='6 Dec 2026 · 12:47 IST';")
B.rep('<i>Signals to</i><b>2 Dec evening sheet (disp 1850)</b>', '<i>Signals to</i><b>3 Dec evening sheet (disp 1610) — NOTHING LATER RECEIVED</b>')
B.rep("const BOARD_SRC='", "const BOARD_SRC='HM signal 3 Dec evening sheet (disp 1610; received 6 Dec) · NO LIST, DPR OR PROGRAMME AFTER 02.12 / 03.12 HAS REACHED THE BOARD · ")
vedit("{b:'14',n:'Blue Shark',", [("t:'12-03 11:00'", "t:'12-03 17:45'")], S + ": RT OUT 17:45 on 3 Dec · Capt Rawat · 127–139¾ → OTB (the programme had 11:00).")
vedit("{b:'14',n:'Glimlit',", [("p:[119.5,130.5],", "p:[126.5,139.75],"), ("f:'12-03 13:00',t:'12-07 19:00'", "f:'12-03 19:15',t:'12-08 01:00'")], S + ": IN on completion · Capt Rawat, after Blue Shark (17:45) · OTB → 126½–139¾ — CJ-14, Blue Shark's berth, not CJ-13 as programme 03.12 printed (the tug had taken 113–118). The board's guess of 3 Dec (between CJ-13 and 14) is replaced. Alongside about 19:15 on 3 Dec, est.")
vedit("{b:'15A',n:'Jiaxin',", [("t:'12-03 12:40'", "t:'12-03 20:15',lt:'12-03 12:40'")], S + ": RT OUT 20:15 on 3 Dec · Capt Pankaj · 161–171¾ → OTB — 7½ hours past her list ETC.")
vedit("{b:'15A',n:'Star New London',", [("f:'12-03 14:40',t:'12-05 05:20'", "f:'12-03 21:45',t:'12-05 12:30'")], S + ": IN on completion · Capt Pankaj, after Jiaxin (20:15) · OTB → 160½–171¾ → alongside about 21:45 on 3 Dec, est.")
vedit("{b:'16',n:'Feng Shou Hai',", [("t:'12-03 23:50'", "t:'12-03 23:00'")], S + ": she is not on this sheet, but Gutian Trust is brought into her panels after 23:15 — so she is taken out by about 23:00 on 3 Dec, on a later sheet the board has not seen.")
a, b = B.line_of(" {b:'16',n:'Feng Shou Hai',")
B.s = B.s[:b + 1] + " {b:'16',n:'Gutian Trust',nm:40000,p:[174.5,188],c:'Salt in bulk',q:53500,u:'MT',cat:'HP',f:'12-04 00:45',t:'12-05 10:50',est:1,note:'" + q(S + ": IN on completion · Capt Omesh, after Ahinos (RT OUT 23:15, OJ-7) · OTB → 174½–188 — CJ-16, behind Feng Shou Hai. She is on NO programme the board has; taken as HP at 40K like the last three vessels of this berth — group, norm and the meeting she was given at are NOT KNOWN to the board. THE BOARD'S READING FOR THE MEETING OF 3 DEC HAD BOA AT THIS BERTH. Salt 53,500 MT · 189.9 m. Alongside about 00:45 on 4 Dec, est; at 40,000 a day → about 5 Dec 10:50, est.") + "'},\n" + B.s[b + 1:]
B.wdel('Gutian Trust')
B.rep("'Star New London':199.99,'Glimlit':169.37});", "'Star New London':199.99,'Glimlit':169.37,'Gutian Trust':189.9});")
MVN = [S + ' — cargo berths', [
 ['17:45', 'OUT', 'Blue Shark', 'CJ-14 · 127–139¾ → OTB', 'Rawat', '12-03 17:45', 'RT · programme 11:00'],
 ['o/c', 'IN', 'Glimlit', 'OTB → CJ-14 · 126½–139¾', 'Rawat', '12-03 19:15', 'Bitumen place, 6.5K line · programme had CJ-13 — est'],
 ['20:15', 'OUT', 'Jiaxin', 'CJ-15A · 161–171¾ → OTB', 'Pankaj', '12-03 20:15', 'RT · list ETC 12:40'],
 ['20:15', 'OUT', 'DP World Indus', 'CJ-11 · 87–96½ → OTB', 'Deepak', '12-03 20:15', 'container'],
 ['o/c', 'IN', 'Star New London', 'OTB → CJ-15A · 160½–171¾', 'Pankaj', '12-03 21:45', 'HP 40K — est'],
 ['o/c', 'IN', 'TCI Anand', 'OTB → CJ-11 · 87–95½', 'Deepak', '12-03 21:45', 'container · on the flood — est'],
 ['o/c', 'IN', 'Gutian Trust', 'OTB → CJ-16 · 174½–188', 'Omesh', '12-04 00:45', 'after Ahinos 23:15 · on no programme the board has — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
B.rep("const LIQ={prog:'", "const LIQ={prog:'SIGNAL 3 Dec evening (not turned below): OJ-2 Qushan Star RT OUT 18:30 → SAEHAN MARINE in 17:45 · OJ-4 Ishaan RT OUT 22:00 → ZHENG HE 3 · OJ-7 Ahinos RT OUT 23:15 · ")
B.save(); print('saved 109')
