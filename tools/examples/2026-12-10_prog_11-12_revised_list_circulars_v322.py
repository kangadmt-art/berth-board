#!/usr/bin/env python3
# apply118 — v322 (Mihir 10 Dec 20:53, no text): PROGRAMME 11.12 (call of 10 Dec scored) + LIST 10.12 revised after the meeting + HM signal 10 Dec night sheet as amended (disp 20:35) + two DPA circulars (incident investigation sub-committee; holiday list 2027). On the untrimmed v321.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 11.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 11.12'; L = 'LIST 10.12 (revised)'; S = 'HM SIGNAL 10 Dec night sheet as amended (disp 20:35)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'6',n:'Sohar',", [("t:'12-13 16:41',", "t:'12-11 17:00',lt:'12-13 16:41',")], P + ": OUT 11 DEC 17:00 · draft 7.3 m → STAR UNITY, \"SPACE\" — declared two days ahead of her list ETC, as the board called.")
vedit("{b:'4',n:'Lady Naeima',", [("nm:4025,p:[25,31]", "nm:3450,p:[25.75,31.75]"), ("t:'12-13 04:09',", "t:'12-13 19:03',")], P + ": \"WARPING AT PANELS\" → 25¾–31¾ (to make room for Royal O at CJ-3). " + L + ": norm now 3,450 · ETC 13 DEC 19:03.")
vedit("{b:'5',n:'Deniz ID',", [("p:[32,39.25]", "p:[32.75,40.25]")], P + ": \"WARPING AT PANELS\" → 32¾–40¼ — SHE IS NOT DECLARED OUT (the board had called her; 4,936 MT were left at 07:00 on 10 Dec). Her list ETC stays 12 Dec 00:58.")
vedit("{b:'9',n:'Cleantec',", [("p:[69,76.75],", "nm:7000,p:[69,76.75],"), ("t:'12-12 07:40',est:1,", "t:'12-12 08:38',")], L + ": a norm and an ETC are now printed for the GFPL berth — norm 7,000 · ETC 12 DEC 08:38 (the board's DPR reading was 12 Dec 07:40).")
vedit("{b:'15',n:'Blue Cecil (salt, next call)',", [("f:'12-10 14:45',t:'12-11 16:00',est:1,", "f:'12-10 14:45',t:'12-11 17:30',est:1,")], P + ": OUT 11 DEC 17:30 · draft 10.3 m → SEAGAUTAM, CSTL — as the board called.")
vedit("{b:'15A',n:'CD Glory (salt, next call)',", [("t:'12-11 04:13',", "t:'12-11 04:15',lt:'12-11 04:13',")], P + ": OUT 11 DEC 04:15 · draft 10.5 m · night sailing → \"MV PVT AROMA · 163¼–173 · GOV (25K) · NIGHT BERTHING. PROVISIONAL\". " + S + ": RT OUT 04:15 · Capt G. Raj — AND AT 10:00 \"SHIFT · MARINA L · MOORING-02 → 163–173 · AGENT A/C\"; PVT Aroma is not on the sheet.")
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%sf:'%s',t:'%s',est:1,note:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("via:'%s'," % q(via)) if via else '', f, t, q(note))
NEWV = [
 V('15A', 'Marina L', (163, 173), 'Rice bags', 26000, 'MT', 'GEN', '12-11 11:30', '12-17 12:00', S + ": SHIFT 10:00 on 11 Dec · Capt Madaan · MOORING-02 → 163–173 · \"AGENT A/C\" — the panels of CJ-15A, behind CD Glory (RT OUT 04:15). PROGRAMME 11.12 PRINTS PVT AROMA ON THESE PANELS, \"GOV (25K) · PROVISIONAL\"; the harbour master's sheet, issued after it, brings Marina L and not PVT Aroma. The board follows the signal — TO BE CONFIRMED. " + L + ": GEN 4 · rice bags 26,000 MT (22,378 left on DPR 10.12; working at the mooring since 6 Dec) · LP Karachi · agent Arnav Shg. Alongside about 11:30 on 11 Dec, est; about six days at 3,450 a day, est.", nm=3450),
 V('6', 'Star Unity', (41.25, 49.5), 'Rice bags', 31569, 'MT', 'GEN', '12-11 18:30', '12-20 22:00', P + ": IN at CJ-6 · 41¼–49½ · category printed \"SPACE\" · behind Sohar (OUT 11 Dec 17:00). " + L + ": 6.5K/8K 6 · GEN 16 · rice bags, 31,569 MT left of 42,000 · \"WORKING AT MS\" · agent Excel Infra — she had her 24 hours at CJ-1 on 3 Dec. She was neither first on the 6.5K line (African Pheasant) nor on the General line; \"SPACE\" appears to mean the berth is given as spare space, outside the lines. Alongside about 18:30 on 11 Dec, est; about nine days at 3,450 a day, est.", via='"SPACE" — outside the priority lines'),
 V('3', 'Royal O', (17.75, 24.75), 'Rice in bags', 21428, 'MT', 'GEN', '12-11 08:00', '12-17 13:00', P + ": IN at CJ-3 · 17¾–24¾ · GEN — the berth vacant since 6 Dec; Lady Naeima and Deniz ID warp along to make the room. " + L + ": GEN 2 · rice in bags 21,428 MT EXP · 157.79 m · reported 8 Nov, READY 10 DEC 11:00 · agent DBC — a month-old arrival whose readiness came only today; she takes the General berth ahead of MK Lamis (GEN 1, finishing at midstream). Alongside about 08:00 on 11 Dec, est; about six days at 3,450 a day, est.", nm=3450),
 V('15', 'Seagautam', (144.25, 152), 'Limestone', 2500, 'MT', 'COASTAL', '12-11 19:00', '12-12 13:00', P + ": IN at CJ-15 · 144¼–152 · CSTL · behind Blue Cecil (OUT 11 Dec 17:30) — AS THE BOARD CALLED. " + L + ": CSTL 1 · 24H 3 · GEN 20 · limestone 2,500 MT · ready 9 Dec 11:00 · \"CJ-13 TO 16 / SHORE CRANE\" · agent Gautam Freight. Alongside about 19:00 on 11 Dec, est; under a day, est."),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
for n in ['Marina L', 'Star Unity (balance)', 'Seagautam (salt, next call)']: B.wdel(n)
B.rep("['Ulsan','NPK',40000,'MT',229,null,'12-10 18:30',{},'", "['Ulsan','NPK',40000,'MT',229,13.44,'12-10 16:50',{GOV:98},'" + q(L + ": ARRIVED — reported / ready 10 Dec 16:50 · GP Y · draft 13.44 m · agent Taurus · "))
a = B.s.index("Object.assign(LOA,{'Arrabbiata':179.9,"); b = B.s.index("\n", a)
B.s = B.s[:b] + "\nObject.assign(LOA,{'Marina L':169.36,'Star Unity':189.9,'Royal O':157.79,'Seagautam':109.8}); // programme 11.12" + B.s[b:]
B.rep("Object.assign(AG,{'Arcadia':'Seascape',", "Object.assign(AG,{'Royal O':'DBC','Star Unity':'Excel Infra','Marina L':'Arnav Shg'});Object.assign(AG,{'Arcadia':'Seascape',")
B.rep("const PROG_SAIL=new Set(['Lady Naeima',", "const PROG_SAIL=new Set(['Sohar','Blue Cecil (salt, next call)','CD Glory (salt, next call)','Arcadia','UM Ehime','Lady Naeima',")
ML = {'d': '12-10', 'at': '12-10 11:50', 'basis': 'list 10.12 + DPR 10.12 + HM signal 10 Dec — sent to Mihir at 11:50, at the meeting hour; the board\'s judgment on top of the engine', 'prog': '11.12',
      'call': [['PVT Aroma', '15A'], ['African Pheasant', '6'], ['Marina L', '5'], ['Seagautam', '15']],
      'got': [['Royal O', '3'], ['Star Unity', '6'], ['Seagautam', '15'], ['PVT Aroma', '15A']],
      'note': "TWO OF FOUR RIGHT WITH THE BERTH — PVT AROMA (ours) at CJ-15A behind CD Glory, printed \"GOV (25K) · PROVISIONAL\", and Seagautam at CJ-15 under Coastal behind Blue Cecil. Wrong: African Pheasant at CJ-6 (the berth went to Star Unity as \"SPACE\") and Marina L at CJ-5 (Deniz ID was not declared). Missed: Royal O at CJ-3 (General 2 — her readiness was given only on the day of the meeting, on the revised list) and Star Unity at CJ-6. "
              "DECLARATIONS: three of four right — CD Glory (out 11 Dec 04:15), Sohar (17:00, two days ahead of her list ETC), Blue Cecil (17:30); Deniz ID was called and is not declared. HP BID: none, as called. "
              "AFTER THE PROGRAMME: the harbour master's night sheet (disp 20:35) shifts MARINA L from the mooring to 163–173 at 10:00 on 11 Dec on the agent's account and does not bring PVT Aroma — so the provisional berth may not hold. The score is kept against the programme. "
              "The engine alone would have had one right (Seagautam 15; Lanna Naree 15A and Marina L 5 wrong)."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
MVN = [S + ' — cargo berths (moves of 11 Dec)', [
 ['04:15', 'OUT', 'CD Glory', 'CJ-15A · 162½–173 → OTB', 'G. Raj', '12-11 04:15', 'RT · salt'],
 ['10:00', 'SHIFT', 'Marina L', 'Mooring-02 → 163–173 (CJ-15A)', 'Madaan', '12-11 10:00', 'agent a/c — the programme has PVT Aroma here, provisional'],
 ['01:00', 'IN', 'TCI Anand', 'OTB → CJ-11 · 87½–96', 'Omesh', '12-11 01:00', 'container · flood']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
def add(key, d, exp, b, slot, why):
    a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a)
    B.s = B.s[:e] + ",\n  {d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}" + B.s[e:]
T = '10 Dec 20:56 · programme 11.12 + revised list 10.12 + HM signal disp 20:35 (board v322)'
add('PVT Aroma', T, None, None, 'PROGRAMMED "PROVISIONAL" at CJ-15A · GOV (25K) — BUT THE SIGNAL SHEET BRINGS MARINA L THERE', 'Programme 11.12: CJ-15A, 163¼–173, GOV (25K), night berthing behind CD Glory (out 04:15 on 11 Dec), marked PROVISIONAL — as the board called. The harbour master\'s night sheet, dispatched at 20:35 after the programme, has CD Glory out at 04:15 and then MARINA L shifting from mooring 02 to 163–173 at 10:00 on the agent\'s account; PVT Aroma is not on it. The board follows the signal and keeps her waiting until Mihir confirms. The revised list still shows her waiting: 24H 1 · SGR 7 · GEN 18 · "agent\'s option".')
add('Cleantec', T, '12-08 03:40', '9', 'AT CJ-9 — list ETC 12 Dec 08:38 (norm 7,000 now printed)', 'The revised list 10.12 prints a norm (7,000) and an ETC (12 Dec 08:38) for her; the DPR rate gave 12 Dec 07:40.')
N1 = {'d': '10 Dec', 'src': 'Mihir (chat)', 'ref': 'Traffic/Safety/5779 (office order)', 'rd': '09.12.2026', 'iso': '2026-12-09', 'kind': 'Safety', 't': 'Incident Investigation Sub-Committee constituted under the Dock Safety Committee',
      's': 'A standing sub-committee to investigate every fatal and other serious incident in the port operational area: Traffic Manager (lead), Safety Officer (coordinator), Personnel Officer, one representative of the recognised trade union with the most members, and — when required — a representative of the port users\' association / stevedores / CHAs concerned, and of the liquid terminal operator for incidents at the oil jetties; all drawn from the existing members of the Dock Safety Committee (Regulation 114, Dock Workers (Safety, Health and Welfare) Regulations 1990). It must find the immediate, underlying and contributing causes, recommend corrective and preventive measures, and report to the Chairman of the Dock Safety Committee within 15 days. It is separate from the inspection-rounds sub-committee of office order IT/RA/Safety/228 dt 24.06.2026.',
      'eff': 'For a stevedore: after a serious incident on your vessel or gang, expect this committee, a stevedores\' representative on it "if required", and findings within 15 days — keep the gang list, equipment certificates and the shift record ready.', 'st': 'in force', 'file': 'circ/2026-12-09_incident-investigation-sub-committee.pdf', 'pg': 1}
N2 = {'d': '10 Dec', 'src': 'Mihir (chat)', 'ref': 'GA/GN/5115/20/3761', 'rd': '10.12.2026', 'iso': '2026-12-10', 'kind': 'Reference', 't': 'DPA holidays, restricted holidays and closed holidays for 2027',
      's': 'A. Holidays for regular employees (including A-category shore workers and the reserve pool), 17: Republic Day Tue 26 Jan · Id-ul-Fitr Wed 10 Mar* · Holi Tue 23 Mar · Good Friday 26 Mar · Chetichand Wed 27 Apr** · May Day Sat 1 May · Bakri Eid Mon 17 May* · Muharram Wed 16 Jun* · Independence Day and Id-e-Milad Sun 15 Aug · Janmashtami Wed 25 Aug · Gandhi Jayanti Sat 2 Oct · Dussehra Sat 9 Oct · Diwali Fri 29 Oct · New Year (Diwali) Sat 30 Oct · Guru Nanak\'s Birthday Sun 14 Nov · Christmas Sat 25 Dec (* by the moon, ** by local observance). B. CLOSED / PAID HOLIDAYS, 5: 26 Jan · 1 May · 15 Aug · 2 Oct · 30 Oct. C. 34 restricted holidays, 1 Jan to 24 Dec. 4 pages. The scan carries an office inward stamp with a staff member\'s name on every page, so the file itself is not put on the public site.',
      'eff': 'The five closed holidays are the days port work stops or runs on holiday terms — 26 Jan, 1 May, 15 Aug, 2 Oct and 30 Oct 2027: plan gangs and vessel ETCs around them. On the other twelve dates offices are shut and labour is on holiday rates.', 'st': 'in force'}
a = B.s.index("\n {d:'9 Dec',src:'Mihir (chat)',ref:'DPA Tide Tables 2027',"); B.s = B.s[:a] + "\n " + js(N1) + ",\n " + js(N2) + "," + B.s[a:]
a = B.s.index("const LIQ={prog:'"); B.s = B.s[:a] + "const LIQ={prog:'" + q(P + " + " + S + ": OJ-3 Lubna OUT 11 Dec 04:00 → CT BRIGHT · OJ-5 TG TAURUS IN 10:15 · OJ-7 Sundo Horn RT OUT → WINNER 09:15 · TT-03 HL Balikpapan OUT 10 Dec 21:00 → PHOENIX · ") + B.s[a + len("const LIQ={prog:'"):]
B.rep("const NOW=h('12-10 11:46');", "const NOW=h('12-10 20:53');")
B.rep("const PROG_END=h('12-10 18:00'); // programme 10.12 (meeting of 9 Dec)", "const PROG_END=h('12-11 18:00'); // programme 11.12 (meeting of 10 Dec)")
B.rep("const HZ=h('12-14 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-21 12:00');", "const HZ=h('12-14 08:00'); let HZRUN=HZ; const OPT_HZ=h('12-21 20:00');")
B.rep('<i>List</i><b>10.12</b>', '<i>List</i><b>10.12 (revised)</b>'); B.rep('<i>Programme</i><b>10.12</b>', '<i>Programme</i><b>11.12</b>')
B.rep('<i>Signals to</i><b>10 Dec day sheet (disp 0810)</b>', '<i>Signals to</i><b>10 Dec night sheet (amended 2035)</b>')
B.rep("berthing list 10.12 (no list came for 22.11, 24.11 or 06.12) · programme 10.12 ·", "berthing list 10.12, revised (no list came for 22.11, 24.11 or 06.12) · programme 11.12 ·")
B.rep("const BOARD_SRC='list 10.12 · DPR 10.12 (0700) · HM signal 10 Dec day sheet (disp 0810) · ", "const BOARD_SRC='programme 11.12 (meeting of 10 Dec) · list 10.12 as revised after the meeting · HM signal 10 Dec night sheet as amended (disp 2035) · DPR 10.12 (0700) · HM signal 10 Dec day sheet (disp 0810) · ")
B.save(); print('saved 118')
