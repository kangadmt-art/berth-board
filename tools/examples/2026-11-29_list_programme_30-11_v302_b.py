#!/usr/bin/env python3
# apply98b — v302 part 2: PROGRAMME FOR 30.11.2026 (TF/SH/2102, 29 Nov) — the meeting of 29 Nov scored, berths, engine lessons.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 30.11'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 30.11'; L = 'LIST 29.11'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---- header / clock
B.rep("const NOW=h('11-29 11:15');", "const NOW=h('11-29 16:01');")
B.rep("const PROG_END=h('11-29 18:00'); // programme 29.11 (meeting of 28 Nov)", "const PROG_END=h('11-30 18:00'); // programme 30.11 (meeting of 29 Nov)")
B.rep("<i>List</i><b>28.11 · revised after the meeting</b></span><span class=\"sc\"><i>Programme</i><b>29.11</b>", "<i>List</i><b>29.11</b></span><span class=\"sc\"><i>Programme</i><b>30.11</b>")
B.rep("berthing list 28.11 as revised after the meeting (no list came for 22.11 or 24.11) · programme 29.11 ·", "berthing list 29.11 (no list came for 22.11 or 24.11) · programme 30.11 ·")
B.rep("const BOARD_SRC='", "const BOARD_SRC='programme 30.11 (meeting of 29 Nov; TF/SH/2102) · list 29.11 · ")
# ---- the meeting of 29 Nov, scored
ML = {'d': '11-29', 'at': '11-29 11:15', 'basis': 'board v301 — DPR 29.11 · HM signals to the 29 Nov sheet (disp 11:05) · list 28.11 as revised (list 29.11 reached the board only with the programme)', 'prog': '30.11',
      'call': [['Deniz ID', '4'], ['Tai Keystone', '7'], ['Propel Success', '8']],
      'got': [['Propel Success', '1'], ['Princess Manissa', '7'], ['Crystal Land', '2'], ['Tai Keystone', '8'], ['Rex', '15']],
      'note': "FIVE BERTHS GIVEN. TWO OF THE THREE VESSELS CALLED GOT A BERTH — Tai Keystone (Govt) and Propel Success — but each at another berth: Tai Keystone at CJ-8 (called CJ-7), Propel Success at CJ-1 (called CJ-8). Deniz ID got nothing: CJ-4 was not given — Safi Alfa, 911 MT left at 07:00, has no outward row. "
              "WHAT THE BOARD DID NOT SEE: (1) FOUR COMPLETIONS IT SAID WOULD NOT BE DECLARED WERE — Manta Sena (out 30 Nov 14:00, \"shifting from CJ-01 to OTB, agent's request\": she leaves with cargo left), DSM London (out 14:00, ten minutes past her list ETC, though the DPR pace said 1 Dec), Xin Hai Tong 71 (out 17:30 — half an hour inside the window; the board kept a 3-hour margin and her pace said 22:30) — and one it said would be declared was not (Safi Alfa). Zheng Run was right (out 10:00; board 06:27). "
              "(2) HP: the place went to REX — ball clay, HP 2 — at 50K, at CJ-15. The board had put the cargoes that load fast (pellets, aggregates) ahead of clay; the port took the senior of the column. Sea Postman, HP 1, was passed over a second time. "
              "(3) 24 HOURS: Princess Manissa got CJ-7 behind Jumbo Kinetic — the board had given that berth to Tai Keystone. (4) Crystal Land at CJ-2 as \"6.5K\" — the board had her there on 28 Nov and dropped her when it stopped counting DSM London as declared. "
              "THE FIX: the 3-hour margin is cut to half an hour; the HP line goes back to the order of the column, Sea Postman marked as passed over; a vessel whose list ETC falls inside the window is counted as declared at it even when her last day was slow (see the declaration rule, rule book 0D)."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
# ---- outgoing
B.rep("const PROG_SAIL=new Set(['Asian Summit',", "const PROG_SAIL=new Set(['Manta Sena','DSM London','Zheng Run','Xin Hai Tong 71','Jumbo Kinetic','Asian Summit',")
vedit("{b:'1',n:'Manta Sena',", [("t:'11-30 04:03'", "t:'11-30 14:00',lt:'11-30 04:03'")], P + ": OUT 30 Nov 14:00 · draft 9.0 m — \"SHIFTING FROM CJ-01 TO OTB. AGENT'S REQ.\": she leaves the berth with cargo left (14,224 MT at 07:00 on 29 Nov), ten hours past her list ETC. → PROPEL SUCCESS takes CJ-1.")
vedit("{b:'2',n:'DSM London',", [("t:'11-30 13:50'", "t:'11-30 14:00',lt:'11-30 13:50'")], P + ": OUT 30 Nov 14:00 · draft 10.5 m → CRYSTAL LAND (6.5K).")
vedit("{b:'8',n:'Zheng Run',", [("t:'11-30 06:27',est:1,", "t:'11-30 10:00',lt:'11-30 10:55',")], P + ": OUT 30 Nov 10:00 · draft 12.65 m → TAI KEYSTONE (Govt). " + L + ": ETC 30 Nov 10:55 at 50,000 a day.")
vedit("{b:'15',n:'Xin Hai Tong 71',", [("t:'11-30 22:30',est:1,", "t:'11-30 17:30',")], P + ": OUT 30 Nov 17:30 · draft 12.8 m → REX, HP(50K).")
vedit("{b:'7',n:'Jumbo Kinetic',", [("t:'11-30 00:05'", "t:'11-29 20:00'")], P + ": no outward row for her, but CJ-7 is given to PRINCESS MANISSA (24 hrs) with the outward column blank — she is taken as leaving on completion, about 20:00 on 29 Nov, est (1 unit was left at 07:00).")
vedit("{b:'13',n:'Xin Bo',", [("{b:'13',n:'Xin Bo',p:", "{b:'13',n:'Xin Bo',nm:23000,p:"), ("t:'12-01 08:15',est:1,", "t:'12-01 09:50',")], L + ": at CJ-13 under SAAGAR · norm 23,000 a day · ETC 1 DEC 09:50 · made fast 03:40, commenced 06:05 on 29 Nov.")
B.rep("'11-29 06:05',rate:24000,", "'11-29 06:05',rate:23000,")
vedit("{b:'15A',n:'Meghna Prestige (salt, next call)',", [], L + ": printed at CJ-13 · 113–125¼ · \"GOVT (30K) · B'TODAY\" — the list still carries the programme's berth; the signal put her at 160½–171¾.")
vedit("{b:'4',n:'Safi Alfa',", [], P + ": NO OUTWARD ROW and CJ-4 is not given to anyone, though only 911 MT were left at 07:00 on 29 Nov — her completion was not declared at the meeting; list ETC 30 Nov 01:58.")
# ---- incoming (berths as the programme prints them — the harbour master may change them on the night, as on 28 / 29 Nov)
NEWV = [
 "{b:'8',n:'Tai Keystone',p:[58,67.75],c:'Urea + transhipment',q:47250,u:'MT',cat:'GOV',f:'11-30 12:00',t:'12-04 12:00',est:1,note:'" + q(P + ": IN at CJ-8 · 58–67¾ · GOVT, behind Zheng Run (OUT 30 Nov 10:00) — the board had called her for CJ-7. Her agent took the berth this time (declined on 28 Nov). 47,250 MT urea + 22,617 MT transhipment cargo · 228.41 m · agent Interocean. Alongside about 12:00 on 30 Nov, est; about 4 days at 12,000 a day → about 4 Dec 12:00, est (no norm printed).") + "'},",
 "{b:'7',n:'Princess Manissa',p:[51.75,57],c:'Rock phosphate bulk',q:21350,u:'MT',cat:'24H',f:'11-29 22:00',t:'11-30 22:00',est:1,note:'" + q(P + ": IN at CJ-7 · 51¾–57 · 24HRS — outward column blank: she follows Jumbo Kinetic. 21,350 MT rock phosphate · \"3 HMC 7 TO 8\" · agent Alap Carriers. Alongside about 22:00 on 29 Nov, est; 24 hours → about 22:00 on 30 Nov, est. The CJ-01 row carries the remark \"SHIFT FROM CJ-07 TO 01. A/C ALAP CARRIERS\" — not clear which vessel shifts; asked of Mihir.") + "'},",
 "{b:'1',n:'Propel Success',p:[0,8.25],c:'Iron ore pellets',q:54758,u:'MT',cat:'COASTAL',f:'11-30 16:00',t:'12-04 08:00',est:1,note:'" + q(P + ": IN at CJ-1 · panels printed \"8 /14 - N\" (taken as 8¼ to the north end) · category blank · behind Manta Sena (OUT 30 Nov 14:00). Remark on the row: \"SHIFT FROM CJ-07 TO 01. A/C ALAP CARRIERS\" — read as: she comes to CJ-1 by a shift from CJ-7 on Alap Carriers\\' account; whether she first goes to CJ-7 is not clear — asked of Mihir. 54,758 MT pellets, draft 12.37 m, 197 m · CSTL 2 · agent Seascape — the board had called her for CJ-8. Alongside about 16:00 on 30 Nov, est; about 15,000 a day → about 4 Dec 08:00, est.") + "'},",
 "{b:'2',n:'Crystal Land',nm:6500,p:[9.5,18],c:'Rice bags',q:31700,u:'MT',cat:'8K',f:'11-30 16:00',t:'12-05 13:00',est:1,note:'" + q(P + ": IN at CJ-2 · 9½–18 · \"6.5K\" behind DSM London (OUT 30 Nov 14:00) — she takes the 6.5K place Manta Sena leaves. 31,700 MT rice bags · 8K 1 · agent BS Shg. Alongside about 16:00 on 30 Nov, est; at 6,500 a day → about 5 Dec 13:00, est.") + "'},",
 "{b:'15',n:'Rex',nm:50000,p:[141,155],c:'Ball clay',q:63785,u:'MT',cat:'HP',f:'11-30 19:30',t:'12-02 02:10',est:1,note:'" + q(P + ": IN at CJ-15 · 141–155 · HP(50K) behind Xin Hai Tong 71 (OUT 30 Nov 17:30). 63,785 MT ball clay · HP 2 on list 29.11 — the senior of the column after Sea Postman (HP 1, passed over again) · \"DD 13.60\" · agent OTA Kandla. Alongside about 19:30 on 30 Nov, est; at 50,000 a day → about 2 Dec 02:10, est.") + "'},",
]
a, b = B.line_of(" {b:'15',n:'Xin Hai Tong 71',"); B.s = B.s[:b + 1] + "\n".join(" " + x for x in NEWV) + "\n" + B.s[b + 1:]
for n in ['Tai Keystone', 'Princess Manissa', 'Propel Success', 'Crystal Land', 'Rex']: B.wdel(n)
B.rep("Object.assign(LOA,{'Tug Marigold + barge Alaacrity 666':66});", "Object.assign(LOA,{'Tug Marigold + barge Alaacrity 666':66,'Tai Keystone':228.41,'Princess Manissa':157.6,'Propel Success':197,'Crystal Land':189.9,'Rex':199.99});")
B.rep("const DECLINED={'Tai Keystone':'28 Nov ki meeting mein agent ne Govt priority ki berth nahi li (team, 29 Nov)'};", "const DECLINED={};")
B.rep("const NOHP=new Set(['Orion',", "const NOHP=new Set(['Sea Postman','Orion',")
B.wrow('Sea Postman', 'NOT ON IT — HP 1, yet the HP place went to Rex (HP 2) at 50K; passed over on 28 and on 29 Nov → entered as "passed over" for HP')
B.wrow('Deniz ID', 'NOT ON IT — the board had called her for the General place Safi Alfa leaves; Safi Alfa has no outward row')
# ---- engine lessons
B.rep("const BID50=c=>/pellet|aggregate|coal|coke|iron ore|\\bore\\b|limestone|gypsum|clinker|bauxite/i.test(c||'');", "const BID50=c=>true; /* 29 Nov: Rex (ball clay, HP 2) took HP at 50K ahead of pellets and aggregates junior to her — the HP line is the column's order again; the cargo test of v298 is off. Was: /pellet|aggregate|coal|coke|iron ore|ore|limestone|gypsum|clinker|bauxite/ */")
B.rep("const S=k=>PROG_END+24*k, MG=3,", "const S=k=>PROG_END+24*k, MG=0.5, /* 29 Nov: Xin Hai Tong 71 was declared for 17:30, half an hour inside the window — the 3-hour margin is cut */")
B.rep("<b>HP ki bid</b> — parcel 40,000 MT+, tayyar. 50K de sakti hain: ", "<b>HP ki bid</b> — parcel 40,000 MT+, tayyar, list ke HP order mein: ")
B.save(); print('saved 98b')
