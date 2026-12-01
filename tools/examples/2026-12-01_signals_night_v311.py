#!/usr/bin/env python3
# apply107 — v311 (Mihir 1 Dec 23:08, no text): HM signal 1 Dec afternoon sheet (disp 14:55, 15:25, 17:50) and HM signal 2 Dec night sheet (disp 18:55, 22:00).
# THE HARBOUR MASTER HAS CHANGED THE HP BERTHS OF PROGRAMME 02.12: Jiaxin IN at CJ-15A at 23:45 on 1 Dec; Feng Shou Hai IN at CJ-16 behind KM Jakarta; Century Zhengzhou is on no sheet.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='HM SIGNAL 2 Dec night sheet'); q = B.q
def js(o):
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
SA = 'HM SIGNAL 1 Dec afternoon sheet (disp 14:55, 15:25, 17:50)'; SN = 'HM SIGNAL 2 Dec night sheet (disp 18:55, 22:00)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
B.rep("const NOW=h('12-01 15:01');", "const NOW=h('12-01 23:08');")
B.rep('<i>Signals to</i><b>1 Dec sheet as amended (to 17:45)</b>', '<i>Signals to</i><b>2 Dec night sheet (disp 2200, 1 Dec)</b>')
B.rep("const BOARD_SRC='", "const BOARD_SRC='HM signal 2 Dec night sheet (disp 1855, 2200) · HM signal 1 Dec afternoon sheet (disp 1455, 1525, 1750) · ")
vedit("{b:'7',n:'Princess Manissa',", [("t:'12-01 17:45'", "t:'12-01 19:15'")], SA + ": SHIFT 19:15 (\"OUT\" struck) · Capt Yadav · 51¾–57 → OTB · \"agent req\" — a 24-hours vessel going to OTB at her agent's request, 3 hours past her 24 hours; 10,010 MT were left at 07:00.")
vedit("{b:'7',n:'New Joyful',", [("f:'12-01 19:30'", "f:'12-01 20:45'")], SA + ": IN on completion · Capt Mittal, his second move (after YC Azalea at 17:30) · OTB → 50–57 · on the flood — behind Princess Manissa (19:15) → alongside about 20:45, est.")
vedit("{b:'15A',n:'Meghna Prestige (salt, next call)',", [("t:'12-01 19:37'", "t:'12-01 21:00',lt:'12-01 19:37'")], SA + ": RT OUT now 21:00 (19:37 struck) · Capt Mittal, his third move · 160½–171¾ → OTB.")
vedit("{b:'4',n:'Safi Alfa',", [], SN + ": OUT 23:45 on 1 Dec · Capt Rawat · 21¼–29½ → OTB.")
vedit("{b:'4',n:'Sea Postman',", [], SN + ": IN on completion · Capt Rawat, after Safi Alfa (23:45) · OTB → 21¼–29½.")
vedit("{b:'15',n:'Rex',", [("t:'12-02 05:07'", "t:'12-02 05:45',lt:'12-02 05:07'")], SN + ": RT OUT 05:45 on 2 Dec · Capt Deepak · 141–155 → OTB.")
vedit("{b:'15',n:'Josco Taicang',", [], SN + ": IN 04:15 on 2 Dec · Capt Rawat · OTB → 141½–155 — written ahead of Rex's 05:45 sailing from the same panels; the board keeps her alongside about 07:00, est.")
vedit("{b:'16',n:'KM Jakarta',", [("t:'12-02 04:30'", "t:'12-02 06:00',lt:'12-02 04:30'")], SN + ": RT OUT 06:00 on 2 Dec · Capt Pankaj · 173½–188 → OTB.")
vedit("{b:'13',n:'Bunun Miracle',", [("t:'12-02 06:48'", "t:'12-02 08:00',lt:'12-02 06:48'")], SN + ": OUT on completion · Capt Sandeep, after Gibe (07:00) · 113–124¾ → OTB → about 08:00 on 2 Dec, est.")
vedit("{b:'13',n:'Kurushima',", [("f:'12-02 08:30',t:'12-03 08:30'", "f:'12-02 09:30',t:'12-03 09:30'")], SN + ": IN on completion · Capt Sandeep, after Bunun Miracle · OTB → 113–124½ → alongside about 09:30 on 2 Dec, est.")
# Feng Shou Hai: CJ-15A (programme) → CJ-16 (signal)
vedit("{b:'15A',n:'Feng Shou Hai',", [("{b:'15A',n:'Feng Shou Hai',nm:49000,p:[160.5,171.75],", "{b:'16',n:'Feng Shou Hai',nm:49000,p:[173.5,188],"), ("f:'12-01 21:30',t:'12-03 05:00'", "f:'12-02 08:30',t:'12-03 16:00'")],
      SN + ": IN on completion · Capt Madaan, after SSL Bharat (07:00) · OTB → 173½–188 — CJ-16, BEHIND KM JAKARTA (RT OUT 06:00), NOT CJ-15A as programme 02.12 printed. (The afternoon sheet of 1 Dec still had her for 160½–171¾.) Alongside about 08:30 on 2 Dec, est; at 49,000 a day → about 3 Dec 16:00, est. THE BOARD'S CALL OF 1 DEC HAD HER AT CJ-16.")
# Century Zhengzhou: on no signal sheet — back to the waiting rows
a, b = B.line_of(" {b:'16',n:'Century Zhengzhou',"); B.s = B.s[:a] + B.s[b + 1:]
old = open('/home/claude/work/pre106.html', encoding='utf-8').read(); i = old.index("\n ['Century Zhengzhou','Salt in bulk'"); j = old.index("\n", i + 1); cz = old[i:j]
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a); B.s = B.s[:e] + (',' if B.s[e - 1] == ']' else '') + cz + (',' if not cz.endswith(',') else '') + B.s[e:]
B.wrow('Century Zhengzhou', 'programme 02.12 gave her CJ-16 at HP(49K) behind KM Jakarta — but the night sheet brings FENG SHOU HAI into CJ-16 and JIAXIN into CJ-15A, and she is on no sheet. Taken as NOT BERTHING; put back on the waiting rows till list 02.12 says')
# Jiaxin: IN at CJ-15A
a, b = B.line_of(" {b:'16',n:'Feng Shou Hai',")
B.s = B.s[:b + 1] + " {b:'15A',n:'Jiaxin',nm:49000,p:[161,171.75],c:'Salt in bulk',q:54800,u:'MT',cat:'HP',f:'12-02 00:30',t:'12-03 05:15',est:1,note:'" + q(SN + ": IN 23:45 on 1 Dec · Capt Deepak · OTB → 161–171¾ — CJ-15A behind Meghna Prestige (RT OUT 21:00). SHE WAS NOT ON PROGRAMME 02.12 — the Harbour Master has put her where the programme had Feng Shou Hai. Taken as HP at 49K (to be confirmed by list 02.12). Alongside about 00:30 on 2 Dec, est; 54,800 MT at 49,000 a day → about 3 Dec 05:15, est. LIST 01.12: 30K line 4 · \"DD 12.80 M\". THE BOARD'S CALL OF 1 DEC HAD HER FOR HP, at CJ-15.") + "'},\n" + B.s[b + 1:]
B.wdel('Jiaxin')
B.rep("'Josco Taicang':197});", "'Josco Taicang':197,'Jiaxin':189.99});")
# the score note
B.rep("All three are in v310; the HP bid and the overstaying General bag vessel are asked of the team.'", "All three are in v310; the HP bid and the overstaying General bag vessel are asked of the team. AFTER THE PROGRAMME — HM signal, night of 1 Dec: JIAXIN is brought into CJ-15A at 23:45 and FENG SHOU HAI into CJ-16 behind KM Jakarta; Century Zhengzhou is on no sheet. That is the pair the board called for HP, with Feng Shou Hai at the berth it called. The score above stays as measured against the programme.'")
MVN = [SA + ' and ' + SN + ' — cargo berths', [
 ['19:15', 'SHIFT', 'Princess Manissa', 'CJ-7 · 51¾–57 → OTB', 'Yadav', '12-01 19:15', '24 hrs · "agent req"'],
 ['o/c', 'IN', 'New Joyful', 'OTB → CJ-7 · 50–57', 'Mittal', '12-01 20:45', 'SAAGAR · on the flood — est'],
 ['21:00', 'OUT', 'Meghna Prestige', 'CJ-15A · 160½–171¾ → OTB', 'Mittal', '12-01 21:00', 'RT · 19:37 struck'],
 ['23:45', 'OUT', 'Safi Alfa', 'CJ-4 · 21¼–29½ → OTB', 'Rawat', '12-01 23:45', ''],
 ['23:45', 'IN', 'Jiaxin', 'OTB → CJ-15A · 161–171¾', 'Deepak', '12-02 00:30', 'not on programme 02.12 — est'],
 ['o/c', 'IN', 'Sea Postman', 'OTB → CJ-4 · 21¼–29½', 'Rawat', '12-02 01:30', 'Govt place, 30K — est'],
 ['04:15', 'IN', 'Josco Taicang', 'OTB → CJ-15 · 141½–155', 'Rawat', '12-02 07:00', 'project · behind Rex — est'],
 ['05:15', 'IN', 'Arista', 'OTB → CJ-12 · 102–109½', 'Sachin', '12-02 05:15', 'container · on the flood'],
 ['05:45', 'OUT', 'Rex', 'CJ-15 · 141–155 → OTB', 'Deepak', '12-02 05:45', 'RT'],
 ['06:00', 'OUT', 'KM Jakarta', 'CJ-16 · 173½–188 → OTB', 'Pankaj', '12-02 06:00', 'RT'],
 ['o/c', 'IN', 'DP World Indus', 'OTB → CJ-11 · 87–96½', 'Pankaj', '12-02 07:30', 'container · on the flood — est'],
 ['07:00', 'OUT', 'SSL Bharat', 'CJ-12 · 100–109 → OTB', 'Madaan', '12-02 07:00', 'container'],
 ['o/c', 'IN', 'Feng Shou Hai', 'OTB → CJ-16 · 173½–188', 'Madaan', '12-02 08:30', 'HP 49K · programme had CJ-15A — est'],
 ['07:00', 'OUT', 'Gibe', 'CJ-11 · 87–95 → OTB', 'Sandeep', '12-02 07:00', 'container'],
 ['o/c', 'OUT', 'Bunun Miracle', 'CJ-13 · 113–124¾ → OTB', 'Sandeep', '12-02 08:00', '24 hrs — est'],
 ['o/c', 'IN', 'Kurushima', 'OTB → CJ-13 · 113–124½', 'Sandeep', '12-02 09:30', '24 hrs — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
B.rep("const LIQ={prog:'", "const LIQ={prog:'SIGNALS 1–2 Dec (not yet turned below): OJ-1 YC Azalea out 17:30 → Asian Aurora in 16:30 · OJ-2 Nobler out 15:15 → GC Argon · OJ-3 Lyng Trader RT out 20:00 → TPT Mind · OJ-6 Sanmar Santoor in 16:00 · OJ-7 Theresa out 02:30 on 2 Dec → Ahinos · ")
ME = {'d': '1 Dec 23:15 · HM signals to the 2 Dec night sheet (board v311)', 'exp': '12-04 09:45', 'b': '7',
      'slot': 'unchanged — SAAGAR (SGR 1): New Joyful\'s bulk place at CJ-7 about 4 Dec 10:00 if no SAAGAR bulk vessel is ready, else AG Varvara\'s place at CJ-5 about 4 Dec 22:30',
      'why': 'Nothing in tonight\'s signals touches her. New Joyful berths at CJ-7 about 20:45 tonight, an hour later than taken, behind Princess Manissa.'}
a = B.s.index("\n 'CD Glory':[\n"); e = B.s.index("\n ]", a); B.s = B.s[:e] + ",\n  " + js(ME) + B.s[e:]
B.rep("const UPDATED='1 Dec 2026 · 15:10 IST';", "const UPDATED='1 Dec 2026 · 23:12 IST';")
B.save(); print('saved 107')
