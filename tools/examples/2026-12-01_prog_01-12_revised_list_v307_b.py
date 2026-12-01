#!/usr/bin/env python3
# apply103b — v307 part 2 (Mihir 1 Dec 08:01 / 08:09: "list 30 ki hi hai, kal upload nahi kar paya"): PROGRAMME FOR 01.12.2026 (TF/SH/2102, 30 Nov) — the meeting of 30 Nov scored ·
# HM day signal 30 Nov as amended (disp 07:55, 08:05, 09:30) · HM signal 30 Nov evening / night sheet (disp 17:45, 18:45, 04:35) · list 30.11 as revised after the meeting.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 01.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 01.12'; L = 'LIST 30.11 (revised)'; SD = 'HM DAY SIGNAL 30 Nov as amended (disp 09:30)'; SN = 'HM SIGNAL 30 Nov evening / night sheet (disp 17:45, 18:45, 04:35)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---- header / clock
B.rep("const NOW=h('11-30 11:10');", "const NOW=h('12-01 08:01');")
B.rep("const PROG_END=h('11-30 18:00'); // programme 30.11 (meeting of 29 Nov)", "const PROG_END=h('12-01 18:00'); // programme 01.12 (meeting of 30 Nov)")
B.rep('<i>List</i><b>30.11</b></span><span class="sc"><i>Programme</i><b>30.11</b>', '<i>List</i><b>30.11 · revised after the meeting</b></span><span class="sc"><i>Programme</i><b>01.12</b>')
B.rep('<i>Signals to</i><b>30 Nov day signal (disp 0805)</b>', '<i>Signals to</i><b>30 Nov night sheet (disp 0435, 1 Dec)</b>')
B.rep("berthing list 30.11 (no list came for 22.11 or 24.11) · programme 30.11 ·", "berthing list 30.11 as revised after the meeting (no list came for 22.11 or 24.11) · programme 01.12 ·")
B.rep("const BOARD_SRC='", "const BOARD_SRC='programme 01.12 (meeting of 30 Nov; TF/SH/2102) · list 30.11 as revised after the meeting · HM signal 30 Nov evening / night sheet (disp 1745, 1845, 0435) · HM day signal 30 Nov as amended (disp 0930) · ")
# ---- the meeting of 30 Nov, scored
ML = {'d': '11-30', 'at': '11-30 11:10', 'basis': 'board v305 — list 30.11 · DPR 30.11 · HM signals to the day signal of 30 Nov (disp 08:05)', 'prog': '01.12',
      'call': [['KM Jakarta', '16'], ['CD Glory', '13'], ['Josco Taicang', '7']],
      'got': [['KM Jakarta', '16'], ['Bunun Miracle', '13'], ['Kurushima', '4'], ['New Joyful', '7']],
      'note': "FOUR BERTHS GIVEN. ONE OF THE THREE CALLS WAS RIGHT, VESSEL AND BERTH — KM Jakarta, HP at 50K, at CJ-16: the first call the board has got fully right. The other two were wrong. "
              "(1) CJ-13 went to BUNUN MIRACLE under 24 HRS, not to CD Glory. Two things the board had wrong: the SAAGAR place Xin Bo leaves is the BULK place and goes to the next SAAGAR bulk vessel — NEW JOYFUL, petcoke, who got CJ-7 (the team's rule 24, which reached the board only on 1 Dec); and the board had counted the 24-hours place as full till Princess Manissa leaves at 17:45 on 1 Dec — the port gave the next 24-hours vessel a berth in the same programme while the first is still alongside (as Mettle Star / Orion on 7 Nov). "
              "(2) CJ-7 went to New Joyful, not to Josco Taicang. The steel place went to KURUSHIMA at CJ-4 — a vessel still on the EXPECTED sheet (ETA 30 Nov 19:00, STL \"Y\", no number) — behind Safi Alfa. Josco Taicang, STL 1, was passed: every other berth of the window went to a higher group (HP, 24 hrs, SAAGAR). The board had held the steel place for her. "
              "DECLARATIONS: three of the four outward rows were foreseen (Pacific Apex, Xin Bo, Princess Manissa) and none was called wrongly; SAFI ALFA was missed — a bag vessel under General, 34 hours past her list ETC, declared out for 1 Dec 12:00 (the board had given her the full two days). "
              "THE FIX (v307): 24 hours — one berth in each programme; a \"Y\" vessel with a readiness hour stands last in her line; a place waits for a senior only if she really gets a berth in the window; a General bag vessel past her list ETC is declared at the first meeting after it (North Gate, Safi Alfa); the team's answers of 1 Dec on bag vessels under priority and steel slabs. "
              "Run on the papers of 30 Nov with these rules the board gives all four berths — but that is hindsight, not a score."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
# ---- outgoing
B.rep("const PROG_SAIL=new Set(['Manta Sena',", "const PROG_SAIL=new Set(['Safi Alfa','Princess Manissa','Xin Bo','Pacific Apex','Manta Sena',")
vedit("{b:'2',n:'DSM London',", [("t:'11-30 14:00'", "t:'11-30 13:00'")], SD + ": RT OUT now 13:00 (was 14:00) · Capt Madaan.")
vedit("{b:'2',n:'Crystal Land',", [], SD + ": IN now 13:30 (was 12:30) · Capt Karan — behind DSM London (13:00); alongside about 14:30, est.")
vedit("{b:'1',n:'Manta Sena',", [], SD + ": unchanged — SHIFT 14:00 · Capt Pathak · 7½–N → OTB, \"agent requirement\". TEAM, 1 Dec: a bag vessel berthed under a priority gets no 2-day extension — she is shifted to OTB and loads the rest at anchorage by barge.")
vedit("{b:'1',n:'Propel Success',", [], SD + ": RT SHIFT 13:30 · Capt Omesh (his second move, after the tug at 10:30) · 50–57 → 8¼–N · \"a/c Alap Carriers\".")
vedit("{b:'7',n:'Princess Manissa',", [("t:'12-01 15:30',est:1,", "t:'12-01 17:45',")], P + ": OUT 1 DEC 17:45 · draft 5.3 m → NEW JOYFUL (SAAGAR). " + SD + ": IN on completion · Capt Madaan, after DSM London (13:00) and once Propel Success has shifted out of CJ-7 (13:30).")
vedit("{b:'4',n:'Safi Alfa',", [("t:'11-30 01:58'", "t:'12-01 12:00',lt:'11-30 01:58'")], P + ": OUT 1 DEC 12:00 · draft 10.5 m → KURUSHIMA (steel / project). Her completion is declared 34 hours past the list ETC (30 Nov 01:58) — a bag vessel under General; 5,138 MT were left at 07:00 on 30 Nov at 1,773 a day, so she is likely to leave with cargo on the quay. " + L + ": at-berth sheet unchanged.")
vedit("{b:'13',n:'Xin Bo',", [("t:'12-01 09:50'", "t:'12-01 04:00',lt:'12-01 09:50'")], SN + ": OUT 04:00 on 1 Dec (hour written in red over the first one) · Capt Deepak, his first move · 113–125¼ → OTB — six hours ahead of the programme. " + P + ": OUT 1 Dec 09:50 · draft 12.5 m → BUNUN MIRACLE (24 hrs).")
vedit("{b:'15',n:'Xin Hai Tong 71',", [("t:'11-30 17:30'", "t:'11-30 16:30'")], SN + " and the day signal: RT OUT 16:30 · Capt Goel · 141½–155 → OTB — an hour ahead of the programme.")
vedit("{b:'15',n:'Rex',", [], SN + ": IN on completion · Capt Mittal, after shifting Zyra off CJ-11 at 18:00 · OTB → 141–155 → alongside about 19:30 on 30 Nov, est.")
vedit("{b:'16',n:'Pacific Apex',", [("t:'11-30 20:16'", "t:'11-30 19:30',lt:'11-30 20:16'")], SN + ": OUT 19:30 on 30 Nov · Capt Goel · 173½–188 → OTB. " + P + ": OUT 30 Nov 20:30 · draft 13.8 m · night sailing → KM JAKARTA, HP(50K).")
vedit("{b:'15A',n:'Tug Marigold + barge Alaacrity 666',", [("t:'11-30 12:00',est:1,", "t:'11-30 10:30',")], SD + ": OUT 10:30 · Capt Omesh, his first move · 156¼–159¼ → OTB.")
vedit("{b:'9',n:'Pioneer Fortune',", [("t:'11-29 03:35',est:1,", "t:'12-02 05:15',est:1,")], "DPR 30.11: 4,126 MT in 24 h on 12 hooks — 17,123 loaded, 7,957 left → about 2 Dec 05:15 at this rate (the row had not been moved since DPR 28.11). " + L + ": still at CJ-9, no ETC printed (GFPL berth).")
# ---- incoming
NEWV = [
 "{b:'16',n:'KM Jakarta',nm:50000,p:[173.5,188],c:'Salt in bulk',q:60000,u:'MT',cat:'HP',f:'11-30 21:00',t:'12-02 01:50',est:1,note:'" + q(P + ": IN at CJ-16 · 173½–188 · HP(50K) behind Pacific Apex · sailing draft 13.5 m · night berthing — THE BOARD HAD CALLED HER FOR THIS BERTH. " + SN + ": IN on completion · Capt Goel, after taking Pacific Apex out at 19:30 → alongside about 21:00 on 30 Nov, est. 60,000 MT salt · HP 2 on list 30.11 · \"DD 13.30 M\" · agent True Blue. At 50,000 a day → about 2 Dec 01:50, est.") + "'},",
 "{b:'13',n:'Bunun Miracle',p:[113,124.75],c:'Salt in bulk',q:32000,u:'MT',cat:'24H',f:'12-01 05:30',t:'12-02 05:30',est:1,note:'" + q(P + ": IN at CJ-13 · 113–124¾ · 24HRS behind Xin Bo — given while Princess Manissa (24 hrs) is still at CJ-7 till 17:45: one 24-hours berth in each programme. " + SN + ": IN on completion · Capt Deepak, after taking Xin Bo out at 04:00 → alongside about 05:30 on 1 Dec, est; 24 hours → about 05:30 on 2 Dec. 32,000 MT salt · 24H 1 on the morning list (24H 2 on the revised one — Sea Postman has joined ahead of her) · \"25K/8K · DD 9.95 M\" · agent Gautam Freight.") + "'},",
 "{b:'4',n:'Kurushima',p:[21.75,29.5],c:'Steel general cargo',q:1291,u:'MT',cat:'STL',via:'steel / project place — \"Y\" on the expected sheet, no number',f:'12-01 14:00',t:'12-02 14:00',est:1,note:'" + q(P + ": IN at CJ-4 · 21¾–29½ · STEEL/PROJ behind Safi Alfa (OUT 1 Dec 12:00) · ETA 30 Nov 19:00. " + L + ": on the EXPECTED sheet — ETA and readiness 30 Nov 19:00 · 24H Y · STL Y · 1,291.49 MT steel general cargo IMP · 174.43 m · draft 8.18 m · agent DBC. She takes the steel place ahead of Josco Taicang (STL 1) and Kang Qi Fu Hua (STL 2), who are numbered. Alongside about 14:00 on 1 Dec, est; about a day's work → about 14:00 on 2 Dec, est (no norm).") + "'},",
 "{b:'7',n:'New Joyful',nm:16100,p:[50,57],c:'Petcoke',q:53011,u:'MT',cat:'SAAGAR',via:'SAAGAR bulk place — behind Xin Bo',f:'12-01 19:30',t:'12-05 02:30',est:1,note:'" + q(P + ": IN at CJ-7 · 50–57 · SAAGAR behind Princess Manissa (OUT 1 Dec 17:45) · starboard side — she takes the SAAGAR BULK place Xin Bo leaves, as the team's rule 24 says. " + L + ": SGR 8 · now also in the 30K line (HP column 9) · 53,010.95 MT petcoke IMP · 199.95 m · draft 11.87 m · agent Benline. Alongside about 19:30 on 1 Dec, est; at 16,100 a day (the norm the list printed for Asian Summit's petcoke — hers is not printed yet) → about 5 Dec 02:30, est.") + "'},",
 "{b:'10',n:'Marsal',p:[79.25,84.5],c:'Rice in bags & fabric rolls',q:11000,u:'MT',cat:'PPP',f:'11-30 21:00',t:'12-05 06:00',est:1,note:'" + q(SN + ": IN 21:00 on 30 Nov · Capt Mittal · OTB → 79¼–84½ (CJ-10, the GFPL side) · written \"MARSHAL\" — taken as MV MARSAL (115 m, rice in bags & fabric rolls, 11,000 MT, GEN 13, agent DBC). She is on no programme. " + L + ": still printed on the waiting sheet, GEN 13 — the sheet was revised before this move. About 4 days at 2,500 a day → about 5 Dec, est.") + "'},",
]
a, b = B.line_of(" {b:'16',n:'Pacific Apex',"); B.s = B.s[:b + 1] + "\n".join(" " + x for x in NEWV) + "\n" + B.s[b + 1:]
for n in ['KM Jakarta', 'Bunun Miracle', 'Kurushima', 'New Joyful', 'Marsal']: B.wdel(n)
B.rep("'Crystal Land':189.9,'Rex':199.99});", "'Crystal Land':189.9,'Rex':199.99,'KM Jakarta':199.98,'Bunun Miracle':179.97,'Kurushima':174.43,'New Joyful':199.95,'Marsal':115});")
B.wrow('Josco Taicang', 'NOT ON IT — STL 1, yet the steel place went to Kurushima (STL "Y", on the expected sheet) at CJ-4. Every other berth of the window went to a higher group: CJ-16 HP, CJ-13 24 hrs, CJ-7 SAAGAR. The board had called her for CJ-7. Asked: could she not use CJ-4 (draft 11.6 m, 197 m), or did her agent not take it?')
B.wrow('CD Glory', 'NOT ON IT — the board had called her for CJ-13. The SAAGAR place Xin Bo leaves is the bulk place: it went to New Joyful (petcoke) at CJ-7, and CJ-13 went to Bunun Miracle under 24 hrs. Her place is the break-bulk one AG Varvara holds at CJ-5')
B.wrow('Deniz ID', 'NOT ON IT — GEN 1; Safi Alfa leaves CJ-4 on 1 Dec 12:00 but the berth goes to the steel vessel, and no General berth is given')
B.wrow('Sea Postman', 'not on it. ' + L + ': she has JOINED THE 24-HOURS LINE — 24H 1, ahead of Bunun Miracle (24H 2, berthing) and Tomkar (24H 3, also new) · HP column 1')
# ---- movements
MVN = [SD + ' and ' + SN + ' — cargo berths', [
 ['10:30', 'OUT', 'Tug Marigold + barge Alaacrity 666', 'CJ-15A · 156¼–159¼ → OTB', 'Omesh', '11-30 10:30', 'his first move'],
 ['13:00', 'OUT', 'DSM London', 'CJ-2 · 8½–16½ → OTB', 'Madaan', '11-30 13:00', 'RT · amended from 14:00'],
 ['13:30', 'IN', 'Crystal Land', 'OTB → CJ-2 · 9½–18', 'Karan', '11-30 14:30', '6.5K · amended from 12:30 — est'],
 ['13:30', 'SHIFT', 'Propel Success', 'CJ-7 · 50–57 → CJ-1 · 8¼–N', 'Omesh', '11-30 15:30', 'RT · a/c Alap Carriers — est'],
 ['14:00', 'SHIFT', 'Manta Sena', 'CJ-1 · 7½–N → OTB', 'Pathak', '11-30 14:00', 'agent requirement'],
 ['o/c', 'IN', 'Princess Manissa', 'OTB → CJ-7 · 51¾–57', 'Madaan', '11-30 15:30', '24 hrs — est'],
 ['16:30', 'OUT', 'Xin Hai Tong 71', 'CJ-15 · 141½–155 → OTB', 'Goel', '11-30 16:30', 'RT · programme 17:30'],
 ['18:00', 'SHIFT', 'Zyra', 'CJ-11 · 87½–96½ → OTB', 'Mittal', '11-30 18:00', 'container · "OUT 17:00" on the day sheet'],
 ['o/c', 'IN', 'Jin Shun He', 'OTB → CJ-11 · 88–97½', 'Goel', '11-30 18:30', 'container · on the flood — est'],
 ['o/c', 'IN', 'Rex', 'OTB → CJ-15 · 141–155', 'Mittal', '11-30 19:30', 'HP 50K — est'],
 ['19:30', 'OUT', 'Pacific Apex', 'CJ-16 · 173½–188 → OTB', 'Goel', '11-30 19:30', 'programme 20:30'],
 ['o/c', 'IN', 'KM Jakarta', 'OTB → CJ-16 · 173½–188', 'Goel', '11-30 21:00', 'HP 50K — est'],
 ['21:00', 'IN', 'Marsal', 'OTB → CJ-10 · 79¼–84½', 'Mittal', '11-30 21:00', 'written "Marshal" · on no programme'],
 ['04:00', 'OUT', 'Xin Bo', 'CJ-13 · 113–125¼ → OTB', 'Deepak', '12-01 04:00', 'programme 09:50'],
 ['o/c', 'IN', 'Bunun Miracle', 'OTB → CJ-13 · 113–124¾', 'Deepak', '12-01 05:30', '24 hrs — est'],
 ['05:30', 'IN', 'Gibe', 'OTB → CJ-11 · 87–95', 'Rawat', '12-01 05:30', 'container · on the flood · the sheet also has Jin Shun He OUT from these panels, hour struck over']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
B.save(); print('saved 103b')
