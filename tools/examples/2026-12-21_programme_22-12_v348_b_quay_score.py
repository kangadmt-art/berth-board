#!/usr/bin/env python3
# apply145b — v348 part 2 (Mihir 21 Dec 17:59, no text, AFTER the meeting of 21 Dec): PROGRAMME 22.12 + the afternoon (disp 13:45) and evening (disp 16:50) signal sheets
# of 21 Dec into the quay; the firm call of 21 Dec scored (2 of 4 with the berth, 3 of 4 vessels); header.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 22.12'); q = B.q
P = 'PROGRAMME 22.12'; L = 'LIST 21.12 (revised)'; SE = 'HM SIGNAL 21 Dec evening sheet (disp 16:50)'; SA = 'HM SIGNAL 21 Dec afternoon sheet (disp 13:45)'
def find(prefix, must):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    return hits[0]
def vrow(prefix, must, subs, note):
    a, b = find(prefix, must); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' ') + tail[6:] + B.s[b:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None, slot=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%s%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("slot:'%s'," % slot) if slot else '', ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

vrow("{b:'15A',n:'Pioneer Harmony',", "f:'12-20 13:30'", [("t:'12-21 17:30',", "t:'12-21 19:00',")], SE + ": OUT 19:00 \"RT\" · 162½–171¼ → OTB · pilot G. Raj (" + SA + " had 19:45; programme 21.12 had 17:30) — the last signal hour is taken.")
vrow("{b:'15A',n:'Spica Eternity',", "cat:'SAAGAR'", [("f:'12-21 19:30',", "f:'12-21 21:00',")], SE + ": IN on completion · OTB → 161¾–171¾ · pilot G. Raj, behind Pioneer Harmony (OUT 19:00) → alongside about 21:00 on 21 Dec, est.")
vrow("{b:'4',n:'V Pacific',", "f:'12-20 22:45'", [("p:[21.75,30.5],", "p:[21.75,30],"), ("t:'12-29 15:00',lt:'12-29 03:36',est:1,", "t:'12-22 18:30',est:1,")], P + ": SHIFTS AGAIN — to CJ-14 (125¾–140¾) behind TB Pisces (OUT 17:00 on 22 Dec) · \"NIGHT SHIFTING FROM CJ-4 AT PORT C[ONVENIENCE]\": CJ-4 is cleared for Darya Tiana, \"GOVT (25K)\". She leaves CJ-4 about 18:30 on 22 Dec, est. Her second shift in two days (CJ-7 → CJ-4 on 20 Dec). " + SE + ": WARP 17:45 \"RT\" · 22¼–30½ → 21¾–30 · pilot Sachin · " + P + ": \"NIGHT WARPING AT PANELS\".")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("p:[31.5,39.5],", "p:[31,39],"), ("t:'12-22 09:45',lt:'12-23 19:50',est:1,", "t:'12-22 20:00',lt:'12-23 19:50',est:1,")], P + ": NOT printed outward — NOT DECLARED on 21 Dec, though the DPR rate ends her about 09:45 on 22 Dec (5,649 MT left); she is warped to 31–39 (\"NIGHT WARPING AT PANELS\"). The board had called her declared — wrong (rule 84: a bag vessel with little cargo left can stay undeclared). Her hour here, past the window, is a guess until DPR 22.12. " + SE + ": WARP on completion · 31½–39½ → 31–39 · pilot Sachin.")
vrow("{b:'7',n:'Manali',", "cat:'24H'", [("t:'12-22 03:00',lt:'12-21 23:50',est:1,", "t:'12-21 23:50',")], P + ": OUT 21 DEC 23:50 (the year is printed 2021) · draft 7.5 m · \"NIGHT SAILING\" → AMALFI \"SGR\". DECLARED at the end of her 24 hours, as called. " + SE + ": OUT 23:50 \"RT\" · 51¼–57 → OTB · pilot Verma.")
vrow("{b:'14',n:'TB Pisces (salt, next call)',", "cat:'HP'", [("t:'12-22 17:30',est:1,", "t:'12-22 17:00',")], P + ": OUT 22 DEC 17:00 · draft 12.7 m · \"NIGHT SAILING\" → V PACIFIC, shifting from CJ-4. DECLARED an hour inside the window — the team's rule (0H, question 6: a completion before 18:00 is declared) held; the board had put her at 17:30. " + L + ": \"B'TODAY\" — no made-fast hour printed; alongside about 08:45 on 21 Dec, est.")
vrow("{b:'3',n:'Kadhim',", "slot:'SPACE'", [("t:'12-22 12:00',lt:'12-21 14:51',est:1,", "t:'12-22 06:00',lt:'12-21 14:51',est:1,")], P + ": \"SHFTING TO OTB AT AGENT'S A/C\" — she leaves CJ-3 for the anchorage on her agent's account; no hour is printed and she is on no signal sheet yet. The morning of 22 Dec is the board's guess. 2,579 MT of her 2,748 MT were still to load at 07:00 on 21 Dec.")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", [("t:'12-22 02:00',est:1,", "t:'12-22 20:00',est:1,")], P + ": NOT printed outward — not declared for the third day; 9 of her 18 piles were still to load at 07:00 on 21 Dec. The board had called her declared — wrong. Her hour here, past the window, is a guess until DPR 22.12.")

NEWV = [
 V('7', 'Amalfi', (49, 57), 'Coal', 72435, 'MT', 'SAAGAR', '12-22 01:45', '12-26 02:00', P + ": IN at CJ-7 · 49–57 · \"SGR\" · \"NIGHT SAILING. NIGHT BERTHING.\" — behind Manali (OUT 23:50 on 21 Dec). " + SE + ": IN on completion · OTB → 49–57 · pilot Karan → alongside about 01:45 on 22 Dec, est. She takes the SAAGAR BULK place: a log vessel (Spica Eternity) holds the other, so the vacant one goes to the bulk kind (rules 41 to 43) — not to Sarocha Naree or Singan. " + L + ": HP 1 · SGR 4 · GEN 9 · \"30K,25K,8K. SR NO7 WORKING IN MS\" · draught printed 14.5 m — she has been lightening at midstream since 05:30 on 21 Dec (71,724 MT left at 07:00). No norm or ETC printed yet; about four days at the berth is the board's guess. CALLED by the board for CJ-7 — right vessel and berth; the board had her on the quote line, the port on SAAGAR.", via='SAAGAR — the BULK place, with a log vessel on the other ("SGR" on programme 22.12); HP 1 · SGR 4 on the list'),
 V('6', 'Yasa Mimosa', (40, 48), 'Prilled urea + ammonium sulphate', 35000, 'MT', 'GOV', '12-22 02:15', '12-27 02:00', P + ": IN at CJ-6 · 40–48 · \"GOVT\" · ETA 23:30 on 21 Dec · \"NIGHT BERTHING. ARRIVAL DRAFT 10.90M\". " + SE + ": IN on completion · \"ETA\" · OTB → 40–48 · pilot Verma, after Manali's sailing (23:50) → alongside about 02:15 on 22 Dec, est. " + L + ": GOV Y · urea 30,000 + ammonium sulphate 5,000 MT IMP · 179.9 m · \"CJ 6 TO 8\" · agent Alap Carriers. CJ-6 had stood empty for her since 03:40 on 21 Dec. About 7,000 MT a day → 27 Dec, est. CALLED by the board for CJ-6 — right.", via='Government — "GOVT" on programme 22.12; CJ-6 kept empty for her for a day'),
 V('4', 'Darya Tiana', (21.25, 30), 'Millscale', 59500, 'MT', 'GOV', '12-22 21:00', '12-25 06:00', P + ": IN at CJ-4 · 21¼–30 · \"GOVT (25K)\" · sailing draft printed 13.53 m — behind V Pacific, who shifts to CJ-14 once TB Pisces sails (17:00 on 22 Dec) → alongside about 21:00 on 22 Dec, est; 59,500 MT at 25,000 a day → about 06:00 on 25 Dec, est. " + L + ": reported and ready 00:42 on 21 Dec · HP 2 · GEN 10 · remark now \"[DEP DR:13.10M]. 30K/25K,8K. CJ-01 TO 08\" — she asked for CJ-1 to 8 at the meeting · 199.8 m · agent Rajvi Logitrade. CJ-4 is a 10.5 m berth on the port's draught circular; a sailing draught of 13.53 m is printed against her — AS PRINTED; open question. CALLED by the board for CJ-14 behind TB Pisces — right vessel, wrong berth: the port did the reverse, V Pacific goes to CJ-14 and she takes CJ-4.", nm=25000, via='A 25K quote in a vacant Govt place — "GOVT (25K)"; CJ-4 cleared for her by shifting V Pacific to CJ-14'),
 V('14', 'V Pacific', (125.75, 140.75), 'Rice in bags', 42800, 'MT', 'GEN', '12-22 20:15', '12-29 21:00', P + ": SHIFTS IN from CJ-4 · 125¾–140¾ · behind TB Pisces (OUT 17:00 on 22 Dec) · \"NIGHT SAILING. NIGHT SHIFTING FROM CJ-4 AT PORT C[ONVENIENCE]\" → alongside about 20:15 on 22 Dec, est. No category is printed against the shift; the board keeps her on Sr. No. 7. 38,619 MT were left at 07:00 on 21 Dec; at her norm of 4,629 a day, with the shift, about 29 Dec, est. " + L + ": \"SR. NO. 07\" · norm 4,629 · ETC 29 Dec 03:36.", via="Sr. No. 7 — shifted a second time, CJ-4 → CJ-14, for the port's convenience (CJ-4 goes to Darya Tiana, GOVT 25K)", lt='12-29 03:36', slot='SR7'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Kadhim':79.99,'Rider':113.12,", "Object.assign(LOA,{'Amalfi':225,'Yasa Mimosa':179.9,'Darya Tiana':199.8,'Kadhim':79.99,'Rider':113.12,")
B.rep("const PROG_SAIL=new Set(['Pioneer Harmony','Erna Oldendorff',", "const PROG_SAIL=new Set(['Manali','TB Pisces (salt, next call)','Pioneer Harmony','Erna Oldendorff',")
k = "Object.assign(AG,{'Tan Binh 359':'Gautam Freight','Kypros Bravery':'Gautam Freight'});"; assert B.s.count(k) == 1
B.s = B.s.replace(k, "Object.assign(AG,{'Yasa Mimosa':'Alap Carriers','Darya Tiana':'Rajvi Logitrade','Amalfi':'Dariya Shg'});Object.assign(IE,{'Yasa Mimosa':'IMP','Darya Tiana':'EXP','Amalfi':'IMP'}); // programme 22.12\n" + k)

# ---------------- meeting log: the firm call of 21 Dec scored ----------------
k = "\n {d:'12-21',at:'12-21 11:37',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 22.12 — 2 OF 4 WITH THE BERTH; 3 of the 4 vessels were berthed, and every new vessel on the programme was one the board had named. "
      "The programme: Yasa Mimosa → CJ-6 \"GOVT\" · Amalfi → CJ-7 \"SGR\" behind Manali · Darya Tiana → CJ-4 \"GOVT (25K)\", with V Pacific shifted from CJ-4 to CJ-14 behind TB Pisces \"at port c[onvenience]\" · V Pacific and Lanna Naree warped half a panel · Kadhim \"shifting to OTB at agent's a/c\". "
      "(1) YASA MIMOSA CJ-6 — RIGHT. The berth had been kept empty a day for the Govt fertiliser vessel. "
      "(2) AMALFI CJ-7 — RIGHT vessel and berth, wrong line: the board had her on a quote as HP 1; the port printed \"SGR\" — the SAAGAR BULK place (a log vessel holds the other; rules 41 to 43). The engine had Vishva Vijay there. "
      "(3) DARYA TIANA — berthed, at CJ-4, not CJ-14: at the meeting her remark became \"CJ-01 TO 08\", and the port made room by sending V Pacific, a Sr. No. 7 vessel, to CJ-14 — the reverse of the call. "
      "(4) NESREENA CJ-13 — WRONG: Topaz Tobol is not printed outward for the third day. "
      "THE CONDITION told to Mihir (CJ-5 → Singan if Lanna Naree is declared) did not arise: Lanna Naree was not declared; and the second SAAGAR place, which the board had seen going to a log vessel, went to Amalfi (bulk). "
      "COMPLETIONS — 2 OF 5 named: Manali (23:50 on 21 Dec) and TB Pisces (17:00 on 22 Dec — called \"at the edge\") declared; Topaz Tobol and Lanna Naree NOT declared; Kadhim is not printed outward but leaves for the anchorage on her agent's account; Rider is a GFPL berth. ")
for o, n in [("prog:'',", "prog:'22.12',"), ("got:[],", "got:[['Yasa Mimosa','6'],['Amalfi','7'],['Darya Tiana','4']],"), ("note:'FIRM CALL SENT 11:37 on 21 Dec", "note:'" + q(SC) + "FIRM CALL SENT 11:37 on 21 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-21 11:33');", "const NOW=h('12-21 17:59');")
B.rep("const PROG_END=h('12-21 18:00'); // programme 21.12 (meeting of 20 Dec)", "const PROG_END=h('12-22 18:00'); // programme 22.12 (meeting of 21 Dec)")
B.rep("const HZ=h('12-25 00:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');", "const HZ=h('12-25 06:00'); let HZRUN=HZ; const OPT_HZ=h('12-31 23:00');")
B.rep('<i>List</i><b>21.12</b>', '<i>List</i><b>21.12 (revised)</b>')
B.rep('<i>Programme</i><b>21.12</b>', '<i>Programme</i><b>22.12</b>')
B.rep('<i>Signals to</i><b>21 Dec day (disp 0625)</b>', '<i>Signals to</i><b>21 Dec evening (disp 1650)</b>')
B.rep("berthing list 21.12 (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 21.12 · DPR 21.12 (position 07:00) · DPR 20.12 (it came on 21 Dec) · HM signal sheets to the day sheet of 21 Dec (disp 06:25) ·", "berthing list 21.12, revised (no list came for 22.11, 24.11, 06.12, 13.12 or 20.12) · programme 22.12 · DPR 21.12 (position 07:00) · HM signal sheets to the evening sheet of 21 Dec (disp 16:50) ·")
B.rep("const BOARD_SRC='berthing list 21.12 (as at 0700) · DPR 21.12 (0700) ·", "const BOARD_SRC='programme 22.12 (meeting of 21 Dec) · berthing list 21.12 revised after the meeting (saved 15:11 on 21 Dec) · HM signal 21 Dec afternoon sheet (disp 1345) and evening sheet (disp 1650) · berthing list 21.12 (as at 0700) · DPR 21.12 (0700) ·")
B.save(); print('saved 145b')
