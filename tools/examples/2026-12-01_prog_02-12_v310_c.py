#!/usr/bin/env python3
# apply106c — v310 part 3: oil jetties (signal 1 Dec as amended, programme 02.12) · trade notice IT/RA/Safety/1760 of 01.12.2026 on the register · open questions · CD Glory's log.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 02.12'); q = B.q
s1 = open('/home/claude/berth-board/tools/examples/2026-11-26_list_dpr_programme_27-11_signals_v278_c.py').read()
exec(s1[s1.index('def js(o):'):s1.index('# ---- the wait / eta blocks')])
s2 = open('/home/claude/berth-board/tools/examples/2026-11-27_list_dpr_mihir_answers_v280_c.py').read()
exec(s2[s2.index('def setnow('):s2.index("setprev('OJ-1'")])
S1 = 'HM SIGNAL 1 Dec as amended'; P = 'PROGRAMME 02.12'
turn('OJ-5', 'Stolt Lind', '12-01 14:30', S1 + ': RT OUT 14:30 on 1 Dec · Capt Pankaj · OJ-5 → OTB (programme 01.12: 13:00) — DPR 01.12: 29,165 MT off, 1,817 left at 07:00', 'Zahra', '12-01 16:00', 1,
     S1 + ': IN on completion · Capt Pankaj · OTB → OJ-5 · on the flood · "speed 6.0 kts" → alongside about 16:00 on 1 Dec, est. LIST 01.12: at OJ-5 "B\'TODAY" · chemicals 3,702.414 MT · norm 200', nm='200', qty=3702.41)
setnow('OJ-2', 'Nobler', S1 + ': RT OUT 15:15 on 1 Dec · Capt Pathak → GC ARGON IN 15:15 · Capt Madaan', etc='12-01 15:15')
setnow('OJ-1', 'YC Azalea', P + ': OUT readiness 1 DEC 18:00, 5.6 m, night sailing → ASIAN AURORA', etc='12-01 18:00')
setnow('OJ-3', 'Lyng Trader', P + ': OUT readiness 1 DEC 20:00, 5.2 m, night sailing → TPT MIND', etc='12-01 20:00')
setnow('OJ-7', 'Theresa', P + ': OUT readiness 2 DEC 02:30, 5.3 m, night sailing → AHINOS', etc='12-02 02:30')
B.rep("const LIQ={prog:'", "const LIQ={prog:'PROGRAMME 02.12 — OJ-1 YC Azalea OUT 1 Dec 18:00 → ASIAN AURORA · OJ-3 Lyng Trader OUT 20:00 → TPT MIND · OJ-6 (vacant) → SANMAR SANTOOR · OJ-7 Theresa OUT 2 Dec 02:30 → AHINOS · SIGNAL 1 Dec: OJ-5 Stolt Lind out 14:30 → ZAHRA · OJ-2 Nobler out 15:15 → GC ARGON · ")
# ---- circular register
def J(o):
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, int): return str(o)
    return '{' + ','.join(k + ':' + J(v) for k, v in o.items()) + '}'
N = {'d': '1 Dec', 'src': 'Mihir (chat)', 'ref': 'IT/RA/Safety/1760', 'rd': '01.12.2026', 'iso': '2026-12-01', 'kind': 'Safety',
     't': 'Trade notice — two-wheeler restriction inside the port put off to 01.04.2027',
     's': 'With reference to Trade Notice IT/RA/Safety/3077 dt 11.11.2026 (restriction on entry and movement of two-wheelers inside the port from 01.12.2026): on review, keeping in view the operational requirements of the trade and port users, the schedule is extended to the end of the financial year. The restriction stays in abeyance up to 31.03.2027 and applies from 01.04.2027, as per the earlier trade notices. Port users are asked to use the period to get used to the routes, timings and frequency of the internal bus service. Approved by the Competent Authority; signed by the Traffic Manager (I/C).',
     'eff': 'No effect on berthing. Supervisors and tally staff can go on using two-wheelers inside the port till 31 March 2027; the ban starts on 1 April 2027.',
     'st': 'in force', 'file': 'circ/2026-12-01_two-wheeler-restriction-put-off-to-01-04-2027-1760.pdf', 'pg': 2}
a = B.s.index("const NOTICES=["); i = B.s.index("\n {d:'", a)
B.s = B.s[:i] + "\n " + J(N) + "," + B.s[i:]
B.rep("ref:'IT/RA/Safety/… (number not legible on the copy)',rd:'11.11.2026'", "ref:'IT/RA/Safety/3077',rd:'11.11.2026'")
B.rep("From 1 Dec staff cannot move inside the port on two-wheelers — plan the movement of supervisors and tally staff.',st:'in force',file:'circ/2026-11-11_two-wheeler-restriction-revised.pdf'",
      "PUT OFF AGAIN — to 01.04.2027 — by IT/RA/Safety/1760 dt 01.12.2026 on the register (which gives this notice its number, 3077).',st:'superseded',file:'circ/2026-11-11_two-wheeler-restriction-revised.pdf'")
# ---- open questions
B.rep("fix:'The board now lets the place go to the vessel the berth suits when the senior gets no berth in the window, and counts a \"Y\" vessel with a readiness hour as last of her line. TEAM TO SAY which berths Josco Taicang and Kang Qi Fu Hua can use.',st:'open'}",
      "fix:'ANSWERED BY PROGRAMME 02.12: Josco Taicang was seated the next day at CJ-15 (\"PROJ\") — a deep clean berth; CJ-4 did not suit her. The board lets the place go to the vessel the berth suits when the senior gets no berth in the window, and counts a \"Y\" vessel with a readiness hour as last of her line.',st:'adopted'}")
NEWQ = [
 {'d': '1 Dec · HP at 49K — who bids what', 'ask': 'Programme 02.12 gives both HP berths at "HP(49K)": Feng Shou Hai (CJ-15A) and Century Zhengzhou (CJ-16). Century Zhengzhou is the junior-most of the 30K line (8) and arrived on 1 Dec. Jiaxin (4), Star New London (5), Propel Fortune (6) and Zheng Hui (7) are senior and all have parcels above 40,000 MT. Did they bid less than 49K, or not bid at all? Is there a way to know before the meeting who will bid?', 'who': 'Mihir',
  'v': 'Who gets the HP place.', 'exp': 'Team, 1 Dec: the biggest bid first (never above the parcel, 50K at most); equal bids by seniority. The board takes every parcel above 50,000 MT as a 50K bid, so it called Jiaxin.', 'act': 'The second HP place went to the last vessel of the line.',
  'why': 'HP gives two berths almost every day — this is the biggest single source of wrong calls.', 'fix': 'TEAM TO SAY. Till then the board keeps the list order among vessels that can bid 50K and says plainly that the bid is not known.', 'st': 'open'},
 {'d': '1 Dec · a General bag vessel past her list ETC — when is she taken out', 'ask': 'Safi Alfa (General, rice bags, list ETC 30 Nov 01:58) was declared out for 1 Dec 12:00, was not taken out, and is now given till 1 Dec 23:45. Blue Shark (General, bags, list ETC 30 Nov 13:00, 7,265 MT left) has not been declared at all. What decides it — the 2 days, the balance, or that a priority vessel needs that berth?', 'who': 'Mihir',
  'v': 'When an overstaying General bag vessel\'s berth comes free.', 'exp': 'Team: a bag vessel under General gets 2 days beyond her list ETC. The board called Blue Shark\'s completion for the meeting of 1 Dec.', 'act': 'Blue Shark not declared; Safi Alfa out 46 hours past her ETC.',
  'why': 'It decides when CJ-14 (a clean berth) comes free.', 'fix': 'Till the team says, the board counts a General bag vessel at her DPR pace (Blue Shark: about 3 Dec 12:30). TEAM TO SAY.', 'st': 'open'},
]
B.rep("const LEARN=[\n", "const LEARN=[\n " + ",\n ".join(J(x) for x in NEWQ) + ",\n")
# ---- CD Glory's log
ME = {'d': '1 Dec 15:20 · programme 02.12 + signal 1 Dec (board v310)', 'exp': '12-04 09:45', 'b': '7',
      'slot': 'SAAGAR (SGR 1) — TWO PLACES COME UP ON 4 DEC: (a) New Joyful\'s BULK place at CJ-7 about 4 Dec 09:45 — hers only if no SAAGAR bulk vessel is ready then (Patmos John is expected 2 Dec) · (b) AG Varvara\'s break-bulk place at CJ-5 about 4 Dec 22:30 — hers in any case',
      'why': 'NOT ON PROGRAMME 02.12, as the board said in the morning. Nothing in the SAAGAR line moved at the meeting of 1 Dec. New Joyful berths tonight at CJ-7 (norm 21,850 → out about 4 Dec 07:45) on the bulk place; by the team\'s rule 24 that place goes to the next SAAGAR bulk vessel, and to logs only if none is ready. AG Varvara: 15,300 CBM left at 4,501 a day → about 4 Dec 16:35; the board counts her out about 20:30. So: the morning of 4 Dec at CJ-7 if Patmos John is not ready, otherwise the night of 4 Dec at CJ-5. The timber desk says 3 Dec; the board sees no SAAGAR place on the 3rd.'}
a = B.s.index("\n 'CD Glory':[\n"); e = B.s.index("\n ]", a)
B.s = B.s[:e] + ",\n  " + J(ME) + B.s[e:]
B.save(); print('saved 106c')
