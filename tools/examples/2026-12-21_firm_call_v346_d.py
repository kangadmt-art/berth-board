#!/usr/bin/env python3
# apply143d — v346 part 4: the advance call of 20 Dec SCORED against programme 21.12 (0 of 4 with the berth), the FIRM CALL for the meeting of 21 Dec (sent 11:37),
# the four signal sheets of 20–21 Dec, timber (Erna Oldendorff and Team Bravo to the completed record, Zhe Hai 1 and Spica Eternity at the berth, two new log vessels),
# oil jetties and Tuna from list 21.12 / DPR 21.12 / programme 21.12.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 21.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 21.12'; D = 'DPR 21.12'; P = 'PROGRAMME 21.12'
S1 = 'HM SIGNAL 20 Dec day sheet (disp 06:20, 07:48)'; S2 = 'HM SIGNAL 20 Dec second day sheet (disp 09:58, 10:30, 13:05, 15:50)'; S3 = 'HM SIGNAL 20 Dec evening sheet (disp 17:25, 17:42, 18:12)'; S4 = 'HM SIGNAL 21 Dec day sheet (disp 22:25 on 20 Dec, amended 00:50, 06:25)'

# ---------------- meeting log: the advance call of 20 Dec scored ----------------
k = "\n {d:'12-20',at:'12-20 03:01',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 21.12 — 0 OF 4 WITH THE BERTH (one vessel right, at another berth). It stayed an advance call: no list or DPR came on Sunday 20 Dec. "
      "The programme: TB Pisces → CJ-14 \"HP (41.5K)\" · Alisios → CJ-8 \"HP (41.5K)\", with El Matador shifted from CJ-8 to CJ-16 \"port c[onvenience]\" · Spica Eternity → CJ-15A \"SGR\" behind Pioneer Harmony · Rider → CJ-10 \"GFPL\" (GFPL berths are not scored). "
      "(1) SPICA ETERNITY — berthed, but at CJ-15A, not CJ-14: the engine had said CJ-15A and the board turned it round — wrongly. Erna Oldendorff's CJ-14 went to an HP vessel, not to the next SAAGAR vessel. "
      "(2) DARYA TIANA — she reported at 00:42 on 21 Dec, twelve hours after her ETA, and was not in the meeting. "
      "(3) SINGAN — CJ-1 was given on the day of 20 Dec to Zhe Hai 1 on the 6.5K line, when Team Bravo's shift was dropped — the alternative the call had named. "
      "(4) NESREENA — Topaz Tobol was not declared: 9 of her 18 piles were still to load at 07:00 on 21 Dec. "
      "NOT SEEN: TB Pisces (salt 52,000 MT) was N/A on the revised list of 19 Dec; she was made ready at 11:00 on the meeting day and went in at 41,500 a day. Alisios — the call had said no berth for her at 14.1 m; she went in at 41,500 a day and the port shifted El Matador out of CJ-8 for her. "
      "COMPLETIONS — 3 OF 4 named: Erna Oldendorff (09:00 on 21 Dec on the programme; she left 06:30), Team Bravo (20:00 on 20 Dec — at CJ-16, her shift was dropped) and Sea Gautam (left 10:45 on 20 Dec) as called; Topaz Tobol not. Star Unity (02:00 on 21 Dec) and Pioneer Harmony (17:30 on 21 Dec), both left at the edge, were declared. "
      "ON THE DAY OF 20 DEC, OUTSIDE PROGRAMME 20.12: Pioneer Harmony berthed at CJ-15A (not CJ-16) behind Sea Gautam; Team Bravo stayed at CJ-16; Zhe Hai 1 took CJ-1 and Kadhim (80 m, \"OTHERS\") the CJ-3 gap on the day sheet; Yara J sailed nine hours late and Manali made fast at 23:50. ")
for o, n in [("prog:'',", "prog:'21.12',"), ("got:[],", "got:[['TB Pisces','14'],['Alisios','8'],['Spica Eternity','15A']],"), ("note:'ADVANCE CALL SENT 03:01 on 20 Dec", "note:'" + q(SC) + "ADVANCE CALL SENT 03:01 on 20 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]
ML = {'d': '12-21', 'at': '12-21 11:37', 'basis': 'FIRM CALL — list 21.12 + DPR 21.12 + programme 21.12 + the signal sheets to the day sheet of 21 Dec. The papers came at 11:33 on the meeting morning; the call was sent to Mihir at 11:37 from a reading of the papers, before the engine was run, and the engine\'s two differences at 11:43. The board\'s judgment, not the engine\'s', 'prog': '',
      'call': [['Yasa Mimosa', '6'], ['Amalfi', '7'], ['Nesreena', '13'], ['Darya Tiana', '14']], 'got': [],
      'note': "FIRM CALL SENT 11:37 on 21 Dec — four berths: (1) YASA MIMOSA → CJ-6, the Govt line — urea 30,000 + ammonium sulphate 5,000 MT, due and ready 23:00 on 21 Dec, \"CJ 1-8, 13-16\": CJ-6 has stood empty since Star Unity left at 03:40 on 21 Dec and the meeting of 20 Dec gave it to nobody; the urea and DAP vessels of the Govt line have lain at CJ-5 to 8. The surest of the four. "
              "(2) AMALFI → CJ-7 behind Manali (her 24 hours end 23:50 on 21 Dec; at the DPR pace about 03:00 on 22 Dec) — coal 72,435 MT, HP 1, \"30K,25K,8K\", working at midstream to come down from 14.5 m. "
              "(3) NESREENA → CJ-13 behind Topaz Tobol, STL 1 — 9 of 18 piles were loaded by 07:00 on 21 Dec; she should be declared today. "
              "(4) DARYA TIANA → CJ-14 behind TB Pisces, HP 2 — millscale 59,500 MT, departure draught 13.10 m; TB Pisces needs about thirty hours at 41,500 a day → the evening of 22 Dec. An edge call. "
              "TOLD TO MIHIR AS CONDITIONS, NOT IN THE SCORED CALL: if Lanna Naree (5,649 MT left → about 09:45 on 22 Dec) is declared, HAJ ALI → CJ-5 (GEN 1); if the port gives CJ-13 to Darya Tiana on her quote, Nesreena is left out again. "
              "THE ENGINE (sent to Mihir at 11:43): Yasa Mimosa CJ-6 and Darya Tiana CJ-14 the same; at CJ-7 VISHVA VIJAY (coal, 13.9 m, HP Y — Amalfi's 14.5 m is over what the engine lets into CJ-7; it puts Amalfi at CJ-8 behind Alisios on 23 Dec); at CJ-5 SINGAN on the SAAGAR line (the second SAAGAR place is vacant and Sarocha Naree's 10.65 m does not fit CJ-5), not Haj Ali; Nesreena at CJ-13 two hours past the window. "
              "DECLARE: Manali (CJ-7), Topaz Tobol (CJ-13), Lanna Naree (CJ-5), Kadhim (CJ-3), Rider (CJ-10); TB Pisces at the edge. NOT: Predator, Bos Costa, Marina L, Alisios, Zhe Hai 1, V Pacific, El Matador. "
              "HP: Amalfi (HP 1), Darya Tiana (HP 2), Vishva Vijay (HP Y); both HP berths of 20 Dec went at 41,500 a day. NORM + 15 %: Sarocha Naree, Singan, Nesreena, Eva Shanghai; Bell Bay and Orient Glory (logs) are due tonight. "
              "SAROCHA NAREE (SGR 2): the second SAAGAR place is vacant but no berth of this window is seen for her 10.65 m. To be scored against programme 22.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Yasa Mimosa', q('FIRM CALL for the meeting of 21 Dec (sent 11:37): CJ-6 on the Govt line'))
B.wrow('Amalfi', q('FIRM CALL for the meeting of 21 Dec (sent 11:37): CJ-7 behind Manali — the engine has Vishva Vijay there and Amalfi at CJ-8 on 23 Dec'))
B.wrow('Nesreena', q('FIRM CALL for the meeting of 21 Dec (sent 11:37): CJ-13 behind Topaz Tobol, STL 1'))
B.wrow('Darya Tiana', q('FIRM CALL for the meeting of 21 Dec (sent 11:37): CJ-14 behind TB Pisces, HP 2 — an edge call'))
B.wrow('Haj Ali', q('NOT in the scored call of 21 Dec — told to Mihir as a condition: CJ-5 if Lanna Naree is declared; the engine gives CJ-5 to Singan on the SAAGAR line'))

# ---------------- signal sheets (newest first) ----------------
MVS = [
 [S4 + ' — Erna Oldendorff out, TB Pisces in at CJ-14; Rigel shifts to OJ-3 and Elora 1 takes OJ-7. First issued 22:25 on 20 Dec with the two CJ-14 moves only', [
  ['06:15', 'OUT', 'Erna Oldendorff', 'CJ-14 · 126¾–140¾ → OTB', 'Deepak', '12-21 06:30', 'pine logs · "RT" · DPR 21.12: completed 03:15, left 06:30'],
  ['o/c', 'IN', 'TB Pisces', 'OTB → CJ-14 · 125¾–140', 'Deepak', '12-21 08:45', 'salt 52,000 MT · "HP (41.5K)" on programme 21.12 — est'],
  ['09:45', 'OUT', 'Niseko Galaxy', 'OJ-3 → OTB', 'Omesh', '12-21 07:30', 'CPO / PFAD · "RT" · 09:00 struck out · DPR 21.12 writes completed 06:50, left 07:30 — the DPR hour is taken'],
  ['o/c', 'IN', 'UAFL Liberty', 'OTB → CJ-11 · 87–95', 'Deepak', '12-21 11:00', 'container · "ETA" · "FLOOD" · behind Konrad — est'],
  ['o/c', 'IN', 'Elora 1', 'OTB → OJ-7', 'Bali', '12-21 12:30', 'CPO 24,999 MT · 08:30 struck out · "FLOOD" · behind Rigel\'s shift — est'],
  ['08:00', 'OUT', 'DS Rosa', 'OJ-4 → OTB', 'Bali', '12-21 08:00', 'chemicals · "RT" · written "DS Rose" · DPR 21.12: completed 05:45'],
  ['09:00', 'OUT', 'Konrad', 'CJ-11 · 87–95 → OTB', 'Deepak', '12-21 09:00', 'container · "RT" · 10:00 and pilot Omesh struck out · DPR 21.12: completed 06:33'],
  ['o/c', 'IN', 'SK Catalonia', 'OTB → OJ-4', 'Omesh', '12-21 10:15', 'chemicals 16,433 MT · behind DS Rosa — est'],
  ['10:00', 'SHIFT', 'Rigel', 'OJ-7 → OJ-3', 'Pathak', '12-21 10:00', 'CDSBO · programme 21.12: "shifting from OJ-7 on port c[onvenience]"']]],
 [S3 + ' — the berths of programme 21.12 and the shifts of programme 20.12: Rider, Alisios and Manali in, El Matador and V Pacific shifted, Team Bravo, Yara J and Star Unity out', [
  ['17:00', 'IN', 'Rider', 'OTB → CJ-10 · 79½–84½', 'G. Raj', '12-20 18:57', 'rice & sugar in bags · GFPL · DPR 21.12: made fast 18:57'],
  ['19:30', 'OUT', 'T Procyon', 'OJ-2 → OTB', 'G. Raj', '12-20 19:45', 'castor oil · DPR 21.12: completed 18:00, left 19:45'],
  ['o/c', 'IN', 'Diwakar', 'OTB → OJ-6', 'G. Raj', '12-20 22:50', 'HSD / MS · "FLOOD" · DPR 21.12: made fast 22:50'],
  ['—', 'SHIFT', 'El Matador', 'CJ-8 · 59¼–68 → CJ-16 · 173½–188', 'G. Raj', '12-20 22:50', 'rice in bags · port convenience, to clear CJ-8 for Alisios · DPR 21.12: left CJ-8 22:50, re-made fast 00:18 on 21 Dec'],
  ['19:00', 'OUT', 'Dawn Madurai', 'OJ-6 → OTB', 'Verma + Ashish', '12-20 17:35', 'naphtha / ATF · DPR 21.12 writes completed 16:30, left 17:35 — the DPR hour is taken'],
  ['o/c', 'IN', 'No.3 Ocean Pioneer', 'OTB → OJ-2', 'Verma + Ashish', '12-20 22:30', 'chemicals · "FLOOD" · DPR 21.12: made fast 22:30'],
  ['21:15', 'IN', 'Risen', 'OTB → OJ-5', 'Verma + Ashish', '12-21 00:50', 'chemicals · "SPEED 6.0 KTS" · DPR 21.12: made fast 00:50 on 21 Dec'],
  ['20:00', 'OUT', 'Team Bravo', 'CJ-16 · 175–188 → OTB', 'Mittal', '12-20 20:18', 'pine logs · her shift to CJ-1 was dropped · DPR 21.12: completed 17:30, left 20:18'],
  ['21:30', 'SHIFT', 'V Pacific', 'CJ-7 · 52–58¼ → CJ-4 · 21¾–30½', 'Mittal', '12-20 22:00', 'rice in bags · DPR 21.12: left CJ-7 22:00, re-made fast 22:45'],
  ['22:30', 'IN', 'Alisios', 'OTB → CJ-8 · 58–67¾', 'Mittal', '12-21 01:20', 'coal · HP 41.5K · DPR 21.12: made fast 01:20 on 21 Dec'],
  ['21:30', 'OUT', 'Yara J', 'CJ-4 · 21¾–30½ → OTB', 'Karan', '12-20 21:20', 'rice bags · 20:30 struck out · DPR 21.12: completed 18:15, left 21:20'],
  ['o/c', 'IN', 'Manali', 'OTB → CJ-7 · 51¼–57', 'Karan', '12-20 23:50', 'sulphur · 24 hours · DPR 21.12: made fast 23:50'],
  ['02:00', 'OUT', 'Star Unity', 'CJ-6 · 40½–48¾ → OTB', 'Karan', '12-21 03:40', 'rice bags · DPR 21.12: completed 01:30, left 03:40']]],
 [S2 + ' — Pioneer Harmony in at CJ-15A (programme 20.12 had CJ-16), New Faith out, Zhe Hai 1 in at CJ-1 and Kadhim at CJ-3, neither on a programme', [
  ['10:30', 'IN', 'Pioneer Harmony', 'OTB → CJ-15A · 162½–171¼', 'Deepak', '12-20 13:30', 'clay & feldspar · 161¾–170¼ struck out · DPR 21.12: made fast 13:30'],
  ['10:30', 'IN', 'Konrad', 'OTB → CJ-11 · 87–95', 'Bali', '12-20 13:25', 'container · "ETA" · "EBB" · DPR 21.12: made fast 13:25'],
  ['14:00', 'OUT', 'New Faith', 'CJ-1 · 7¼ N → OTB', 'Bali', '12-20 14:15', 'sugar in bags · "RT" · DPR 21.12: completed 13:00, left 14:15'],
  ['o/c', 'IN', 'Zhe Hai 1', 'OTB → CJ-1 · 7¾ N', 'Bali', '12-20 17:00', 'timber logs · behind New Faith · DPR 21.12: made fast 17:00'],
  ['o/c', 'IN', 'Kadhim', 'OTB → CJ-3 · 17¼–20¾', 'Bali', '12-20 17:45', 'rice in bags · 80 m, gearless · DPR 21.12: made fast 17:45']]],
 [S1 + ' — the oil-jetty changes of programme 20.12 and Sea Gautam out. Pioneer Harmony, Konrad and New Faith, also on this sheet, are carried on the second sheet', [
  ['06:00', 'OUT', 'Kruibeke (LPG/C)', 'OJ-1 → OTB', 'Karan', '12-20 06:00', 'propane & butane'],
  ['o/c', 'IN', 'Chem Star', 'OTB → OJ-1', 'Karan', '12-20 09:12', 'CPO · "FLOOD" · DPR 21.12: made fast 09:12'],
  ['o/c', 'OUT', 'Rawan', 'OJ-5 → OTB', 'Karan', '12-20 09:45', 'chemicals · DPR 21.12 sailing table: 09:45'],
  ['o/c', 'IN', 'DS Rosa', 'OTB → OJ-4', 'Karan', '12-20 12:12', 'chemicals · DPR 21.12: made fast 12:12'],
  ['07:30', 'OUT', 'TB Qingyuan', 'CJ-12 · 100–109½ → OTB', 'Deepak', '12-20 07:30', 'container'],
  ['o/c', 'IN', 'Tava 4', 'OTB → CJ-12 · 96½–110', 'Deepak', '12-20 10:44', 'container · "ETA" · "FLOOD" · DPR 21.12: made fast 10:44'],
  ['07:30', 'OUT', 'Tong Young', 'OJ-4 → OTB', 'Sachin', '12-20 07:30', 'chemicals · "RT" · DPR 21.12 sailing table: 07:30'],
  ['o/c', 'IN', 'Lady Yasso', 'OTB → OJ-5', 'Sachin', '12-20 11:45', 'CSFO / CDSBO for export · written "Lady Yasoo" · "FLOOD" · NOT CARRIED OUT — DPR 21.12 has no line for her and list 21.12 still has her waiting'],
  ['10:00', 'OUT', 'Seagautam', 'CJ-15A · 163–168½ → OTB', 'Bali', '12-20 10:45', 'limestone · "SPEED 7.0 KTS" · DPR 21.12 sailing table: 10:45']]],
]
B.rep("const MV=[\n", "const MV=[\n " + ",\n ".join(js(x) for x in MVS) + ",\n")
k = "'pine logs · completion hour from DPR 20.12'"; assert B.s.count(k) == 1; B.s = B.s.replace(k, "'pine logs · the DPR of 20 Dec did not come — completion hour not on record'")

# ---------------- timber ----------------
def trow(prefix):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); return a, b
def tl(prefix, subs, note):
    a, b = trow(prefix); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
def tdel(prefix):
    a, b = trow(prefix); B.s = B.s[:a] + B.s[b + 1:]
tdel('Erna Oldendorff'); tdel('Team Bravo')
DONE = [
 "{n:'Erna Oldendorff',cbm:34424,pcs:267663,from:'Australia',lp:'Burnie + Portland',c:'Pine logs',ag:'DBC',berth:'14',pri:'SAAGAR',nor:'11-23 13:12',mf:'12-13 19:30',comm:'12-14 00:15',done:'12-21 03:15',out:'12-21 06:30',note:'" + q(D + ": COMPLETED 03:15, LEFT THE BERTH 06:30 on 21 Dec — DPA out-turn 267,663 pcs / 34,424 CBM · " + S4 + ": RT OUT 06:15 · 7 days 8 hours from made fast to completion · a day and a half inside her list ETC (22 Dec 12:02) · the last 4,909 CBM took 44 hours · berthed on the HM day sheet of 13 Dec, not on a programme · TB Pisces (salt, HP 41.5K) follows at CJ-14") + "'},",
 "{n:'Team Bravo',cbm:20722,pcs:23832,from:'USA',lp:'Pascagoula',c:'Pine logs',ag:'Synergy',berth:'16',pri:'SAAGAR',nor:'11-29 01:42',mf:'12-17 10:12',comm:'12-17 11:25',done:'12-20 17:30',out:'12-20 20:18',note:'" + q(D + ": COMPLETED 17:30, LEFT THE BERTH 20:18 on 20 Dec — DPA out-turn 23,832 pcs / 20,722 CBM · " + S3 + ": OUT 20:00 · 3 days 7 hours from made fast to completion · two days inside her list ETC (22 Dec 16:31) · programme 20.12 had printed her shift to CJ-1 for the port's convenience — it was not carried out · El Matador (rice bags) was shifted into CJ-16 behind her") + "'},",
]
B.rep(" done:[\n", " done:[\n " + "\n ".join(DONE) + "\n")
tl('African Pheasant', [], "The DPR of 20 Dec did not come — her completion hour and last day's figures are not on record; she left at 22:00 on 19 Dec (signal)")
tl('Zhe Hai 1', [("from:'',", "from:'Malaysia',"), ("etb:null,", "etb:'12-20',comm:'12-20 20:00',")], D + ": AT CJ-1 — made fast 17:00, commenced 20:00 on 20 Dec · 1,212 pcs / 2,898 CBM off by 07:00 on 21 Dec (eleven hours, 8 hooks); 10,795 pcs / 25,818 CBM left · origin printed Malaysia · " + L + ": 6.5K / 8K line · norm 5,750 · ETC 25 Dec 18:51 · berthed on the day sheet of 20 Dec behind New Faith, not on a programme")
tl('Spica Eternity', [("etb:'12-20',", "etb:'12-21',")], P + ": IN at CJ-15A · 161¾–171¾ · \"SGR\" — behind Pioneer Harmony (OUT 17:30 on 21 Dec), about 19:30 tonight, est · " + D + ": at midstream 149,250 pcs / 20,840 CBM off; 100,492 pcs / 15,140 CBM left for the berth")
tl('Sarocha Naree', [], L + ": SGR 2 · GEN 4 · \"SR NO 7\" — the second SAAGAR place is vacant since 20 Dec but programme 21.12 gave her no berth")
tl('Singan', [], L + ": SGR 3 · GEN 7 · \"SR NO.7\" — CJ-1, called for her on 19 and 20 Dec, went to Zhe Hai 1 on the 6.5K line")
NEWT = [
 "{n:'Bell Bay',cbm:31114,from:'Australia',lp:'',lpn:'',c:'Pine logs',eta:'12-21 21:00',etb:null,note:'" + q(L + ": (expected sheet) NEW · Australian pine logs 31,114 CBM · ETA and readiness 21:00 on 21 Dec · SGR Y · \"SR NO.7\" · 175.53 m · draught 10.2 m · agent DBC") + "'},",
 "{n:'Orient Glory',cbm:32155,from:'',lp:'',lpn:'',c:'JAS pine logs',eta:'12-22 00:00',etb:null,note:'" + q(L + ": (expected sheet) NEW · JAS pine logs 32,155 CBM · ETA and readiness 00:00 on 22 Dec · SGR Y · 6.5K/8K Y · \"SR NO.7\" · 177 m · draught 10.2 m · agent DBC · country of the cargo not printed") + "'},",
]
a, b = trow('Zhe Hai 1'); B.s = B.s[:b + 1] + " " + "\n ".join(NEWT) + "\n" + B.s[b + 1:]
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 21.12 (the DPR of 20 Dec did not come), the signal sheets to the day sheet of 21 Dec, list 21.12 and programme 21.12',", ln); assert 'programme 21.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg143_liq.py').read())
def part(name):
    for x in ow + oe:
        if x['n'].upper().replace(' (LPG/C)', '') == name.upper(): return x
    B.die('not on the list: ' + name + ' — ' + ', '.join(x['n'] for x in ow[:40]))
def now(n, c, qty, loa, f, ag, note, nm='', etc=None, est=False, ie='IMP'):
    d = {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'loa': loa, 'f': f}
    if est: d['est'] = 1
    d.update({'nm': nm, 'rank': '', 'ag': ag})
    if etc: d['etc'] = etc
    d['note'] = note; return d
def prev(n, c, qty, ag, out, by, ie='IMP'): return {'n': n, 'c': c, 'q': qty, 'u': 'MT', 'ie': ie, 'ag': ag, 'out': out, 'outBy': by}
def nxt(name, how):
    x = part(name); return {'n': x['n'], 'rank': x.get('rank', ''), 'c': x['c'], 'q': x['q'], 'u': 'MT', 'ag': x['ag'], 'how': how + ' · ' + x['rem']}
BER = [
 {'b': 'OJ-1', 'prev': prev('Kruibeke (LPG/C)', 'Propane & butane', 21181.73, 'Atlantic Shg', '12-20 06:00', S1 + ': OUT 06:00 on 20 Dec · pilot Karan'),
  'now': now('Chem Star', 'CPO', 10500, 117.2, '12-20 09:12', 'Scorpio', D + ': made fast 09:12, commenced 12:18 on 20 Dec · 3,100 MT off by 07:00 on 21 Dec; 7,400 left · ' + L + ': norm 300 · ETC 22 Dec 02:12', '300', '12-22 02:12')},
 {'b': 'OJ-2', 'prev': prev('T Procyon', 'Castor oil', 2100, 'Atlantic Shg', '12-20 19:45', D + ': commenced 07:42, COMPLETED 18:00, left the berth 19:45 on 20 Dec — 2,100 MT · ' + P + ': OUT 20 Dec 18:09', ie='EXP'),
  'now': now('No.3 Ocean Pioneer', 'Chemicals', 18447, 146.19, '12-20 22:30', 'Atlantic Shg', D + ': made fast 22:30 on 20 Dec, commenced 01:10 on 21 Dec · 2,600 MT off by 07:00; 15,847 left · ' + L + ': norm 475 · ETC 22 Dec 17:20 · ' + P + ': "NIGHT SAILING. NIGHT BERTHING."', '475', '12-22 17:20')},
 {'b': 'OJ-3', 'prev': prev('Niseko Galaxy', 'CPO / PFAD', 20203, 'Atlantic Shg', '12-21 07:30', D + ': COMPLETED 06:50, left the berth 07:30 on 21 Dec — 20,203 MT · ' + S4 + ' had her OUT at 09:45 · ' + P + ': OUT 21 Dec 09:00'),
  'now': now('Rigel', 'CDSBO', 44000, 182.9, '12-21 11:15', 'Interocean', S4 + ': SHIFT 10:00 · OJ-7 → OJ-3 · pilot Pathak — alongside about 11:15 on 21 Dec, est · ' + P + ': "SHIFTING FROM OJ-7 ON PORT C[ONVENIENCE]" · ' + L + ': printed at OJ-3 "S1 EX OJ-7" · made fast (OJ-7) 21:40 on 19 Dec · norm 650 · ETC 22 Dec 23:21 · ' + D + ': 4,300 MT in 24 h; 8,500 off, 19,000 left on the DPR (the list prints 44,000 MT)', '650', '12-22 23:21', est=True)},
 {'b': 'OJ-4', 'prev': prev('DS Rosa', 'Chemicals', 6904, 'Nexwave', '12-21 08:00', S4 + ': OUT 08:00 "RT" · pilot Bali · ' + D + ': made fast 12:12 on 20 Dec, COMPLETED 05:45 on 21 Dec — 6,904 MT · ' + P + ': OUT 21 Dec 10:00'),
  'now': now('SK Catalonia', 'Chemicals', 16433, 151.48, '12-21 10:15', 'GAC Shg', S4 + ': IN on completion · pilot Omesh, behind DS Rosa (out 08:00) — alongside about 10:15 on 21 Dec, est · ' + L + ': "B\'TODAY" at OJ-4 · rank 1C · "OJ - 2,3,4"', est=True)},
 {'b': 'OJ-5', 'prev': prev('Rawan', 'Chemicals', 23990, 'Nexwave', '12-20 09:45', D + ' (sailing table): left OJ-5 at 09:45 on 20 Dec · ' + S1 + ': OUT on completion · pilot Karan', ie='EXP'),
  'now': now('Risen', 'Chemicals', 6165, 117, '12-21 00:50', 'Scorpio', D + ': made fast 00:50, commenced 03:40 on 21 Dec · 550 MT off by 07:00; 5,615 left · ' + L + ': norm 200 · ETC 22 Dec 11:39 · ' + S3 + ': IN 21:15 · pilot Verma. LADY YASSO, printed for OJ-5 on programme 20.12 and IN on the day sheet of 20 Dec, did not berth — she is still on the waiting sheet (4E, "OJ 5 (FOR EXPORT)").', '200', '12-22 11:39')},
 {'b': 'OJ-6', 'prev': prev('Dawn Madurai', 'Naphtha + ATF', 10419, 'Malara', '12-20 17:35', D + ': COMPLETED 16:30, left the berth 17:35 on 20 Dec · ' + S3 + ' had her OUT at 19:00', ie='I/E'),
  'now': now('Diwakar', 'HSD + MS', 32000, 179.93, '12-20 22:50', 'Victory Shg', D + ': made fast 22:50 on 20 Dec, commenced 01:48 on 21 Dec · 4,633 MT off by 07:00; 29,367 left (34,000 on the DPR; the list prints 32,000) · ' + P + ': IN behind Dawn Madurai · ETA 17:00 on 20 Dec · no norm or ETC printed')},
 {'b': 'OJ-7', 'prev': prev('Rigel', 'CDSBO', 44000, 'Interocean', '12-21 10:00', S4 + ': SHIFT 10:00 on 21 Dec to OJ-3 · pilot Pathak — she had lain at OJ-7 since 21:40 on 19 Dec'),
  'now': None, 'next': nxt('Elora 1', S4 + ': IN on completion · pilot Bali · "FLOOD" (08:30 struck out) — behind Rigel\'s shift, about 12:30 on 21 Dec, est · ' + P + ': IN at OJ-7 · "STARBOARD"')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 21.12 and the day sheet of 21 Dec: OJ-3 Niseko Galaxy OUT → RIGEL shifts in from OJ-7 (10:00) · OJ-7 → ELORA 1 (about 12:30) · OJ-4 DS Rosa OUT 08:00 → SK CATALONIA (about 10:15) · in on 20 Dec: OJ-1 CHEM STAR, OJ-2 NO.3 OCEAN PIONEER, OJ-6 DIWAKAR; OJ-5 RISEN at 00:50 on 21 Dec (Lady Yasso did not berth) · waiting and expected lines from list 21.12")
  + "',src:'DPA berthing list 21.12.26 · DPR 21.12 (0700) · programme 21.12 · HM signal sheets of 20 Dec and the day sheet of 21 Dec (disp 0625)',asOf:'12-21 11:33',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]

# ---------------- Tuna ----------------
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [{'b': 'TT-1', 'n': 'Castillo de Malpica', 'c': 'Coal', 'q': 50000, 'u': 'MT', 'ie': 'IMP', 'loa': 258.9, 'f': '12-18 22:06', 'ag': 'Atlantic Shg', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': 15,000 MT in 24 h; 40,000 off, 10,000 left → done about 23:00 on 21 Dec at this rate (the list prints 66,000 MT).'},
      {'b': 'TT-3', 'n': 'Marina', 'c': 'Coal', 'q': 82762, 'u': 'MT', 'ie': 'IMP', 'loa': 229, 'f': '12-19 23:18', 'ag': 'Seascape', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': 27,200 MT in 24 h; 32,000 off, 50,762 left → done about 03:45 on 23 Dec at this rate · ' + L + ': made fast 23:18 on 19 Dec, commenced 02:30 on 20 Dec · the list of 19.12 had written her "Marine".'}]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 21.12.26 and DPR 21.12: CASTILLO DE MALPICA (coal) at TT-1 since 22:06 on 18 Dec, 10,000 MT left · MARINA (coal 82,762 MT) at TT-3 since 23:18 on 19 Dec · TT-2 and TT-4 vacant · waiting: Star Altair (coal, ready 19:10 on 20 Dec) · due: Star Norita (petcoke, 14:00 on 21 Dec)") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
print('TUNA wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
B.rep("const UPDATED='20 Dec 2026 · 03:10 IST';", "const UPDATED='21 Dec 2026 · 11:52 IST';")
B.save(); print('saved 143d')
