#!/usr/bin/env python3
# apply140b — v343 part 2 (Mihir 18 Dec 16:57, no text, AFTER the meeting of 18 Dec): PROGRAMME 19.12 (TF/SH/2102 dt 18 Dec) + HM EVENING SHEET of 18 Dec (disp 15:50, 16:20) + list 18.12 at-berth sheet.
# The firm call of 18 Dec (Marina L CJ-2, Topaz Tobol CJ-13) scored: 2 of 2 — but the programme gave four berths (Bos Costa CJ-15 and V Pacific CJ-7 under "SR.NO 07").
# ENGINE: a Sr. No. 7 line (rule 35); bag vessels may take CJ-7 / 8; the project cross-fill is for project cargo only. On the untrimmed v342 after apply140a (list).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 19.12'); q = B.q
P = 'PROGRAMME 19.12'; L = 'LIST 18.12'; SE = 'HM SIGNAL 18 Dec evening sheet (disp 15:50, 16:20)'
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
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None, slot=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%s%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("slot:'%s'," % slot) if slot else '', ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

vrow("{b:'2',n:'Royal O',", "f:'12-15 10:57'", [("t:'12-19 00:00',est:1,", "t:'12-19 16:30',")],
     P + ": OUT 19 DEC 16:30 · draft 9.5 m → MARINA L \"GEN\" (shifting from her mooring, agent's account). DECLARED at the meeting of 18 Dec, as called — the hour is 16½ hours later than the DPR rate gave (1,907 MT left at 07:00 on 18 Dec at 2,700 a day → about midnight). " + L + ": ETC still 18 Dec 00:45.")
vrow("{b:'7',n:'Yangtze Impression',", "f:'12-17 08:26'", [("t:'12-19 21:25',est:1,", "t:'12-19 17:45',lt:'12-19 20:03',")],
     P + ": OUT 19 DEC 17:45 · draft 7.4 m → V PACIFIC \"SR.NO 07\". DECLARED — the board had her done about 21:25 on 19 Dec at her 25,000 quote, four hours past the window, and did not count her; her agent declared her inside it. " + L + ": GOV (25K) · tide B · ETC 19 Dec 20:03.")
vrow("{b:'10',n:'Coral Bay',", "f:'12-14 04:36'", [("t:'12-20 19:20',est:1,", "t:'12-18 18:30',")],
     SE + ": OUT 18:30 on 18 Dec · 79½–84½ → OTB · pilot Mittal · " + P + ": OUT 18 DEC 18:30 · draft 8.2 m · night sailing — nobody printed behind her; CJ-10 falls empty. DPR 18.12 had 1,927 MT left at 07:00 at 766 a day (about 20 Dec at that rate) — DPR 19.12 will show what she sailed with. " + L + ": tide F · ETC 13 Dec 21:19.")
vrow("{b:'13',n:'Al Jimi',", "f:'12-13 21:36'", [("t:'12-18 21:20',est:1,", "t:'12-19 10:00',lt:'12-20 07:58',")],
     P + ": OUT 19 DEC 10:00 · draft 9.2 m → TOPAZ TOBOL \"STEEL/PROJ\". DECLARED, as called — the hour is 12½ hours after the DPR rate gave (2,606 MT left at 07:00 on 18 Dec → about 21:20 on 18 Dec). " + L + ": ETC 20 Dec 07:58.")
vrow("{b:'15',n:'SN Opal',", "f:'12-18 05:48'", [("f:'12-18 05:48',t:'12-19 05:48',est:1,", "f:'12-18 05:48',t:'12-19 05:48',")],
     P + ": OUT 19 DEC 05:48 · draft 8.2 m · night sailing → BOS COSTA \"SR.NO 07\" (night berthing) — her 24 hours to the minute · " + SE + ": OUT 05:48 · 143–155 → OTB · pilot Pankaj. " + L + ": 24 HRS · made fast 05:48, commenced 06:50 on 18 Dec · ETC 19 Dec 05:48.")
vrow("{b:'9',n:'TB Pisces',", "f:'12-16 08:36'", [],
     SE + ": RT OUT 16:00 · 69–77¼ → OTB · pilot Mittal — the same hour as the day sheet. " + L + ": printed in brackets (outgoing) · ETC 19 Dec 04:01.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [],
     SE + ": IN on completion · OTB → 69–76½ · pilot Mittal, behind TB Pisces — alongside about 18:00 on 18 Dec, est. " + L + ": \"B'TODAY\" at CJ-9 under GFPL.")
vrow("{b:'15A',n:'African Pheasant',", "f:'12-17 07:36'", [("cat:'8K',via:", "cat:'8K',slot:'SR7',via:")],
     P + ": NOT printed outward — not declared at the meeting of 18 Dec, as the board said (10,509 CBM left at 07:00 on 18 Dec → about 22:10 on 19 Dec). " + L + ": printed on the line \"SR. NO. 07\" at CJ-15A, apart from \"6.5K / 8K\" (Yara J) — from v343 the board holds her on the Sr. No. 7 line, outside the 8K place · ETC 22 Dec 14:47.")
vrow("{b:'6',n:'Star Unity',", "slot:'SPACE'", [], P + ": not printed outward — not declared, as the board said. " + L + ": OTHERS · \"SPACE A/C\" · ETC 19 Dec 15:04.")

NEWV = [
 V('2', 'Marina L', (8.25, 15.75), 'Rice bags', 26000, 'MT', 'GEN', '12-19 18:30', '12-24 18:30', P + ": IN at CJ-2 · 8¼–15¾ · \"GEN\" · \"SHIFTING FROM MRG TO CJ-02. AGENT'S A/C\" · behind Royal O (OUT 19 Dec 16:30) → alongside about 18:30 on 19 Dec, est. CALLED by the board on 17 Dec (14:35) and 18 Dec (11:19). " + L + ": GEN 1 · rice bags 26,000 MT EXP · 169.36 m · reported 10 Nov 20:30 · readiness 27 Nov 11:00 · \"LP: KARACHI - PAKISTAN. MRG -02, SR.NO 07\" · agent Arnav Shg. Her last port did not keep her off a berth. DPR 18.12: at mooring 2 — 7,560 MT loaded, 18,440 left at 07:00 on 18 Dec (800 a day there). At the berth some 17,300 MT at 3,450 a day → about 24 Dec, est.", via="General 1 — the General place Royal O leaves"),
 V('7', 'V Pacific', (52, 58.25), 'Rice in bags', 42000, 'MT', 'GEN', '12-19 19:45', '12-30 06:00', P + ": IN at CJ-7 · 52–58¼ · \"SR.NO 07\" · sailing draft 10.55 m · behind Yangtze Impression (OUT 19 Dec 17:45) → alongside about 19:45 on 19 Dec, est. " + L + ": readiness \"RDY\" (no date — made ready on the day of the meeting; N/A on list 17.12) · 8K/6.5K Y · rice in bags 42,000 MT EXP · 189.94 m · arrival draught 5.8 m · reported 2 Dec 07:30 · \"SR NO 7\" · agent Excel Infra. NOT CALLED by the board: she was not ready on any paper before the meeting, and the board had Yangtze Impression done four hours past the window. A bag vessel at CJ-7 — the third in four programmes outside the team's table (Lanna Naree CJ-7, El Matador CJ-8). No norm printed yet: 42,000 MT at 4,025 a day → about 30 Dec, est.", via='Sr. No. 7 — norm + 15 % · a berth with no taker from the priority lines; the three General places are held', slot='SR7'),
 V('13', 'Topaz Tobol', (113, 121), 'Project cargo (18 piles)', 1236, 'MT', 'STL', '12-19 12:00', '12-20 12:00', P + ": IN at CJ-13 · 113–121 · \"STEEL/PROJ\" · behind Al Jimi (OUT 19 Dec 10:00) → alongside about 12:00 on 19 Dec, est. CALLED by the board on 17 Dec (14:35) and 18 Dec (11:19). " + L + ": STL 1 · GEN 7 · project cargo (18 piles) 1,236 MT EXP · 123 m · readiness 15 Dec 11:00 · \"CJ 13 TO 16 2 HMC\" — no \"DOC NR\" on this list · agent JM Baxi. Eighteen piles on two harbour cranes — taken as one day, est.", via='STL 1'),
 V('15', 'Bos Costa', (143, 155.25), 'Rice in bags', 18621, 'MT', 'GEN', '12-19 08:15', '12-23 11:00', P + ": IN at CJ-15 · 143–155¼ · \"SR.NO 07\" · night berthing · behind SN Opal (OUT 19 Dec 05:48) · " + SE + ": IN on completion · pilot Pankaj → alongside about 08:15 on 19 Dec, est. " + L + ": 8K/6.5K 1 · GEN 4 · rice in bags 18,621 MT EXP · 176.63 m · reported 30 Nov 21:00 · readiness 4 Dec 11:00 · \"CJ-02,3 SR.NO 07 WORKING AT MS\" · agent Kashmira (DBC on the earlier lists). NOT CALLED by the board: it kept her to CJ-2 / 3 (her list remark) and held bag vessels back once three were in the General places. The port gave her CJ-15 — the berth named in a remark is an ask, not a bar, and the three-bag limit is on the General line, not on Sr. No. 7. DPR 18.12: at midstream — 3,037 MT loaded, 15,384 left at 07:00 on 18 Dec (1,192 a day there). At the berth some 14,200 MT at 3,450 a day → about 23 Dec, est.", via='Sr. No. 7 — norm + 15 % · the 24-hours berth with no 24-hours vessel ready; the three General places are held', slot='SR7'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'El Matador':199.9,", "Object.assign(LOA,{'Marina L':169.36,'V Pacific':189.94,'Topaz Tobol':123,'Bos Costa':176.63,'El Matador':199.9,")
B.rep("const PROG_SAIL=new Set(['Elim Inspire',", "const PROG_SAIL=new Set(['Royal O','Yangtze Impression','Coral Bay','Al Jimi','SN Opal','Elim Inspire',")
B.rep("const LIST_ASK={'True Mariner':['1','2','3','4','13','14','15','15A','16'],'Princess Manissa':['7','8'],'Star Unity':['1','2','3','4','5'],'Porto Fiscardo':['1','2','3','4'],'Bos Costa':['2','3'],", "const LIST_ASK={'True Mariner':['1','2','3','4','13','14','15','15A','16'],'Princess Manissa':['7','8'],'Star Unity':['1','2','3','4','5'],'Porto Fiscardo':['1','2','3','4'],")

# ---------------- engine (rule 35) ----------------
B.rep("  if(/bag/.test(x))return R(1,5).concat(C);", "  if(/bag/.test(x))return R(1,5).concat(C).concat(['7','8']); /* v343: also CJ-7 / 8 — the port has put bag vessels there on three programmes in four days (Lanna Naree CJ-7, 16.12; El Matador CJ-8, 18.12; V Pacific CJ-7, 19.12). The team's table (CJ-1 to 5, 13 to 16) is an open question to Mihir. */")
B.rep("const QUOTE_IN_HP=false;", "const SR7=w=>typeof SR7N!=='undefined'&&SR7N.has(w.n); // v343 (programme 19.12): a vessel whose list remark carries \"SR NO 7\" has offered norm + 15 % — she stands on the Sr. No. 7 line. SR7N is rebuilt from every list (the list script).\nconst QUOTE_IN_HP=false;")
B.rep("const pj=rkQ('STL').concat(pools.WIND()).filter(", "const pj=rkQ('STL').filter(w=>PROJ(w.c)) /* v343: project cargo only — Nesreena (steel pipes, STL 2) was not given CJ-15 against the vacant HP place on 18 Dec; no steel vessel has been seen in one since 13 Dec */.concat(pools.WIND()).filter(")
old = "      if(!ranked.length&&vac.length){const g=genQ().filter(w=>onlyOK(w,'GEN','General · cross-fill'));"
new = ("      // v343 — SR. NO. 7 (sequence note, Mihir 27 Nov: \"any berth still vacant after that goes to Sr. No. 7: a vessel ready to handle norm + 15 %, by seniority\"). Programme 19.12: with the three General places held,\n"
       "      // CJ-15 (no 24-hours vessel) and CJ-7 (no Govt vessel) went \"SR.NO 07\" to Bos Costa and V Pacific — the two senior-most ready vessels whose list remark carries \"SR NO 7\", by reporting date, past Haj Ali (GEN 2) and True Mariner (GEN 3),\n"
       "      // whose remarks do not carry it. Both are bag vessels: the three-bag limit is on the General line, not on this one. She holds no place of any line (slot SR7).\n"
       "      if(!ranked.length){const s7=baseUse.filter(w=>SR7(w)&&onlyOK(w,'GEN','Sr. No. 7')).sort((a,z)=>(a.rep||0)-(z.rep||0));if(s7.length)ranked.push({w:s7[0],cat:'GEN',via:'Sr. No. 7 — norm + 15 % · the senior-most ready vessel carrying \"SR NO 7\" · a berth with no taker up to General',slot:'SR7'});}\n")
B.rep(old, new + old)
B.rep("CL.SPACE='Space a/c · outside the lines';", "CL.SPACE='Space a/c · outside the lines';CL.SR7='Sr. No. 7 · norm + 15 %';")
B.rep("CL.PPP='GFPL berth';CL.SPC='Space a/c';", "CL.PPP='GFPL berth';CL.SPC='Space a/c';CL.SPACE='Space a/c';CL.SR7='Sr. No. 7 · norm + 15 %';")
B.rep("const MB_HOLD=Object.assign({},MB_PR,{HP:'HP'});", "const MB_HOLD=Object.assign({},MB_PR,{HP:'HP',SR7:'Sr. No. 7 (norm + 15 %)',SPACE:'Space a/c'});")

# ---------------- meeting log: the firm call of 18 Dec scored ----------------
k = "\n {d:'12-18',at:'12-18 11:19',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 19.12 — 2 OF 2 WITH THE BERTH: Marina L CJ-2 \"GEN\" (8¼–15¾, shifting from her mooring, behind Royal O OUT 19 Dec 16:30) and Topaz Tobol CJ-13 \"STEEL/PROJ\" (113–121, behind Al Jimi OUT 19 Dec 10:00). "
      "BUT THE PROGRAMME GAVE FOUR BERTHS AND THE BOARD NAMED TWO. MISSED: Bos Costa → CJ-15 and V Pacific → CJ-7, both printed \"SR.NO 07\". "
      "(1) BOS COSTA (8K/6.5K 1, GEN 4, \"SR.NO 07\", reported 30 Nov) took the 24-hours berth behind SN Opal — the board had told Mihir CJ-15 had no taker: it kept her to CJ-2 / 3 (her list remark) and its fallback shut bag vessels out once three were in the General places. "
      "(2) V PACIFIC (reported 2 Dec, \"SR NO 7\") took CJ-7 behind Yangtze Impression — she was N/A on every paper before the meeting and is printed \"RDY\" on list 18.12, made ready on the day (rule 28 a); and the board had Yangtze Impression done at 21:25 on 19 Dec, four hours past the window — her agent declared 17:45. "
      "WHAT THE PORT DID: with the three General places held (Lanna Naree, El Matador, Marina L) the two berths left with no taker went under Sr. No. 7 (norm + 15 %) to the two senior-most ready vessels carrying \"SR NO 7\", by reporting date — past Haj Ali (GEN 2, made ready 18 Dec) and True Mariner (GEN 3), whose remarks do not carry it. "
      "COMPLETIONS — 3 OF 5: Royal O (OUT 16:30 on 19 Dec), Al Jimi (10:00) and SN Opal (05:48) declared as called; Yangtze Impression declared though the board said not; Coral Bay (GFPL) sails 18:30 on 18 Dec, two days ahead of the board's DPR-rate estimate. African Pheasant and Star Unity not declared, as the board said. "
      "IN THE ENGINE FROM v343 (rule 35): a Sr. No. 7 line; bag vessels may take CJ-7 / 8; the project cross-fill is for project cargo only. ")
for o, n in [("prog:'',", "prog:'19.12',"), ("got:[],", "got:[['Marina L','2'],['V Pacific','7'],['Topaz Tobol','13'],['Bos Costa','15']],"), ("note:'FIRM CALL SENT 11:19 on 18 Dec", "note:'" + q(SC) + "FIRM CALL SENT 11:19 on 18 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-18 11:14');", "const NOW=h('12-18 16:57');")
B.rep("const PROG_END=h('12-18 18:00'); // programme 18.12 (meeting of 17 Dec)", "const PROG_END=h('12-19 18:00'); // programme 19.12 (meeting of 18 Dec)")
B.rep("const HZ=h('12-21 23:00'); let HZRUN=HZ; const OPT_HZ=h('12-29 11:00');", "const HZ=h('12-22 05:00'); let HZRUN=HZ; const OPT_HZ=h('12-29 17:00');")
B.rep('<i>List</i><b>17.12 (revised)</b>', '<i>List</i><b>18.12</b>')
B.rep('<i>Programme</i><b>18.12</b>', '<i>Programme</i><b>19.12</b>')
B.rep('<i>Signals to</i><b>18 Dec day (disp 1105, 1120)</b>', '<i>Signals to</i><b>18 Dec evening (disp 1550, 1620)</b>')
B.rep("berthing list 17.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 18.12 · DPR 18.12 (position 07:00) · HM signal sheets to the day sheet of 18 Dec (disp 11:05, 11:20) ·", "berthing list 18.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 19.12 · DPR 18.12 (position 07:00) · HM signal sheets to the evening sheet of 18 Dec (disp 15:50, 16:20) ·")
B.rep("const BOARD_SRC='DPR 18.12 (0700) ·", "const BOARD_SRC='programme 19.12 (meeting of 18 Dec) · berthing list 18.12 (as at 0700; saved 14:56 on 18 Dec) · HM signal 18 Dec evening sheet (disp 1550, 1620) · DPR 18.12 (0700) ·")
B.save(); print('saved 140b')
