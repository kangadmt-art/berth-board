#!/usr/bin/env python3
# apply140c — v343 part 3: the ADVANCE CALL for the meeting of 19 Dec (sent to Mihir at 17:14 on 18 Dec), open questions, the evening signal sheet, oil jetties and Tuna from programme 19.12 / list 18.12, circular IT/RA/PS/3302 (IGAS).
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 19.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 18.12'; D = 'DPR 18.12'; P = 'PROGRAMME 19.12'; SE = 'HM SIGNAL 18 Dec evening sheet (disp 15:50, 16:20)'; SM = 'HM SIGNAL 18 Dec morning sheet (disp 07:46)'
ML = {'d': '12-19', 'at': '12-18 17:14', 'basis': 'ADVANCE CALL — programme 19.12 + list 18.12 + DPR 18.12 + the evening signal sheet of 18 Dec; sent to Mihir at 17:14 on 18 Dec, the evening before the meeting. It cannot see vessels that report or are made ready on 19 Dec (rule 28 a). To be made firm with the list and DPR of 19 Dec. The board\'s judgment on top of the engine', 'prog': '',
      'call': [['Spica Eternity', '14'], ['Sarocha Naree', '15A'], ['Singan', '1']], 'got': [],
      'note': "ADVANCE CALL SENT 17:14 on 18 Dec — three timber vessels: (1) SPICA ETERNITY → CJ-14 behind Erna Oldendorff, SAAGAR 1 (Erna: 10,893 CBM left at 07:00 on 18 Dec at 5,438 a day → done about 07:00 on 20 Dec). (2) SAROCHA NAREE → CJ-15A behind African Pheasant, the senior-most ready \"SR NO 7\" vessel once Spica Eternity is served under SAAGAR — she is also first on the 6.5K line (8K 2) for the Bitumen place New Faith leaves, and CJ-1 does not take her 10.65 m (African Pheasant: 10,509 CBM left at 6,441 a day → done about 22:10 on 19 Dec). (3) SINGAN → CJ-1 behind New Faith, Sr. No. 7 — the weakest of the three: Eva Shanghai (200 m, 50,700 MT) does not fit CJ-1 beside Marina L at 8¼, Nesreena (pipes) works at the clean berths, so the next \"SR NO 7\" vessel CJ-1 suits is Singan (180 m, 10.35 m); a log vessel has worked at CJ-1 once on the record (Drake Well) (New Faith: 12,460 MT left at 6,845 a day → about 02:40 on 20 Dec, list ETC 05:11). "
              "THE ENGINE gives the same three names with Spica Eternity at CJ-15A (it deals the berths in the order they fall free) and Sarocha Naree at CJ-14. The board turns the two round: on programme 19.12 each line's vessel took the berth her own line's vessel left (Marina L CJ-2, Topaz Tobol CJ-13) and the berth with no owner went to Sr. No. 7 — so the SAAGAR vessel is put behind the SAAGAR vessel. TOLD TO MIHIR: the two berths can come out the other way round. "
              "DECLARE: African Pheasant, New Faith, Erna Oldendorff. NOT declared: Yara J (16,089 MT left at 5,498 a day → 21 Dec; list ETC 20 Dec 12:21), Star Unity, Lanna Naree. AT THE EDGE: Team Bravo (15,720 CBM left → about 20:40 on 20 Dec, 2½ hours past the window — Yangtze Impression was declared from just such a place); if she is declared CJ-16 goes to the next SAAGAR vessel. Topaz Tobol (18 piles) may be done inside a day — then CJ-13 goes to Nesreena, STL 2. "
              "CONDITIONS TOLD TO MIHIR: (a) Pioneer Harmony (clay & feldspar 25,000 MT, 24H Y, \"SR NO.7, 8K\", ETA 10:00 on 19 Dec) — if she reports and is made ready before the meeting she takes the first berth as the 24-hours vessel (the 24-hours place is vacant); (b) Haj Ali (GEN 2, made ready 18 Dec, \"2SC\" — a bag vessel that needs CJ-2 / 3) has no \"SR NO 7\" in her remark: with it she could have the empty CJ-3. HP: no bidder (Alisios, coal 82,839 MT, HP Y, is due 14:00 on 20 Dec — the next meeting). Decline: none seen. To be scored against programme 20.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Spica Eternity', q('ADVANCE CALL for the meeting of 19 Dec (sent 17:14 on 18 Dec): CJ-14 behind Erna Oldendorff, SAAGAR 1 — the engine has her at CJ-15A'))
B.wrow('Sarocha Naree', q('ADVANCE CALL for the meeting of 19 Dec (sent 17:14 on 18 Dec): CJ-15A behind African Pheasant, Sr. No. 7 (also first on the 6.5K line) — the engine has her at CJ-14 under SAAGAR · SGR 2 · 8K 2 · GEN 6 · "SR NO 7"'))
B.wrow('Singan', q('ADVANCE CALL for the meeting of 19 Dec (sent 17:14 on 18 Dec): CJ-1 behind New Faith, Sr. No. 7 — the weakest of the three names · SGR 3 · "SR NO.7"'))

# ---------------- open questions ----------------
def learn(title, subs):
    k = "\n {d:'" + q(title) + "',"; assert B.s.count(k) == 1, (title, B.s.count(k))
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    for o, n in subs:
        assert ln.count(o) == 1, (title, o, ln.count(o)); ln = ln.replace(o, n)
    B.s = B.s[:a] + ln + B.s[e:]
learn('14 Dec · Marina L — does "LP: Karachi – Pakistan" keep her off the berths?', [("act:'", "act:'" + q("CLOSED 18 Dec — PROGRAMME 19.12 BERTHS HER: CJ-2 · 8¼–15¾ · \"GEN\", shifting from her mooring on the agent's account, behind Royal O (OUT 19 Dec 16:30). Her last port does not keep her off the berths. ")), ("st:'open'", "st:'adopted'")])
learn('17 Dec · Bag vessels at CJ-7 / CJ-8 — El Matador (rice in bags) is given CJ-8', [("act:'", "act:'" + q("18 Dec — A THIRD ONE: programme 19.12 gives V Pacific (rice in bags, 42,000 MT) CJ-7 under \"SR.NO 07\". From v343 the engine lets a bag vessel take CJ-7 / 8 (rule 35); the team's table still reads CJ-1 to 5 and 13 to 16 — Mihir to confirm. "))])
NEWQ = {'d': '18 Dec · Sr. No. 7 — who gets a berth that no priority line takes',
        'ask': 'Programme 19.12 printed "SR.NO 07" against Bos Costa (CJ-15) and V Pacific (CJ-7). The board now reads it this way: when a berth has no taker from Govt down to General (the three General places held), it goes to the senior-most READY vessel whose list remark carries "SR NO 7" (norm + 15 %), by reporting date — bag vessels too, whatever the three-bag limit; a vessel without the remark is passed (Haj Ali, GEN 2; True Mariner, GEN 3); and the berth a vessel names in her remark does not bind (Bos Costa asked CJ-2 / 3). Is that right? Can an agent add "SR NO 7" at the meeting itself (V Pacific was N/A until the day)?',
        'who': 'Mihir / the team', 'v': 'Every berth that falls vacant while the General places are full — two of the four berths of programme 19.12.',
        'exp': 'The board told Mihir CJ-15 had no taker behind SN Opal, and did not see CJ-7 coming free.',
        'act': 'Programme 19.12: Bos Costa (8K/6.5K 1, GEN 4, reported 30 Nov, "CJ-02,3 SR.NO 07 WORKING AT MS") IN at CJ-15 "SR.NO 07"; V Pacific (reported 2 Dec, "RDY", "SR NO 7") IN at CJ-7 "SR.NO 07". List 18.12 prints African Pheasant on a line of its own, "SR. NO. 07", apart from "6.5K / 8K".',
        'why': 'The board had no Sr. No. 7 line: it kept Bos Costa to the berths in her remark, and its General fallback held bag vessels back once three were in the General places.',
        'fix': 'IN THE ENGINE FROM v343 (rule 35) as the board\'s reading — MIHIR / THE TEAM TO CONFIRM. The list of "SR NO 7" vessels is rebuilt from every list.', 'st': 'open'}
B.rep("const LEARN=[\n", "const LEARN=[\n " + js(NEWQ) + ",\n")

# ---------------- signal sheet: the evening sheet repeats the two moves of the day sheet and adds ten — one sheet per set of movements, the last issue (rule 34 e) ----------------
a = B.s.index("['HM SIGNAL 18 Dec day sheet (disp 11:05, re-issued 11:20) — the GFPL berth turns over',[["); e = B.s.index("]]]", a) + 3
MVE = ['HM SIGNAL 18 Dec evening sheet (disp 15:50, 16:20) — the night of 18 / 19 Dec: CJ-9 turns over, CJ-10 falls empty, Bos Costa in at CJ-15, two oil jetties turn over (the first two moves were on the day sheet, disp 11:05 / 11:20)', [
 ['16:00', 'OUT', 'TB Pisces', 'CJ-9 · 69–77¼ → OTB', 'Mittal', '12-18 16:00', 'RT · GFPL · steam coal · the programme had 17:45'],
 ['o/c', 'IN', 'Predator', 'OTB → CJ-9 · 69–76½', 'Mittal', '12-18 18:00', 'GFPL · rice bags · the day sheet: "At the time of arrival, restricted engine" — est'],
 ['18:30', 'OUT', 'Coral Bay', 'CJ-10 · 79½–84½ → OTB', 'Mittal', '12-18 18:30', 'GFPL · rice bags · nobody behind her'],
 ['o/c', 'IN', 'Kruibeke (LPG/C)', 'OTB → OJ-1', 'Mittal', '12-18 23:30', '"FLOOD" · behind Inspire, out 21:00 — est'],
 ['17:45', 'IN', 'Emily', 'OTB → CJ-11 · 88–93¼', 'Sud', '12-18 22:30', 'container · "FLOOD" · "SPEED 7.5 KTS" · behind DP World Godavari, out 20:30 — est'],
 ['21:00', 'OUT', 'Inspire', 'OJ-1 → OTB', 'Sud', '12-18 21:00', ''],
 ['20:30', 'OUT', 'DP World Godavari', 'CJ-11 · 87½–98 → OTB', 'Deepak', '12-18 20:30', 'container'],
 ['02:30', 'OUT', 'Sky Winner', 'OJ-2 → OTB', 'Pankaj', '12-19 02:30', 'RT'],
 ['o/c', 'IN', 'NCC Maha', 'OTB → OJ-2', 'Pankaj', '12-19 05:00', 'behind Sky Winner — est'],
 ['05:48', 'OUT', 'SN Opal', 'CJ-15 · 143–155 → OTB', 'Pankaj', '12-19 05:48', 'salt · her 24 hours end'],
 ['o/c', 'IN', 'Bos Costa', 'OTB → CJ-15 · 143–155¼', 'Pankaj', '12-19 08:15', 'rice in bags · "SR.NO 07" on the programme — est'],
 ['07:00', 'SHIFT', 'ICGS Arush', 'Dry dock → Flotilla jetty', 'Sachin', '12-19 07:00', 'cold move · Coast Guard ship']]]
B.s = B.s[:a] + js(MVE) + B.s[e:]

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Spica Eternity', [], L + ': SGR 1 · GEN 5 · "SR.NO 07 WORKING AT MS" · ADVANCE CALL for the meeting of 19 Dec: CJ-14 behind Erna Oldendorff (SAAGAR 1), about 07:00 on 20 Dec')
tl('Sarocha Naree', [], L + ': SGR 2 · 8K 2 · GEN 6 · "SR NO 7" · ADVANCE CALL for the meeting of 19 Dec: CJ-15A behind African Pheasant (Sr. No. 7), the night of 19 / 20 Dec')
tl('Singan', [], L + ': SGR 3 · "SR NO.7" · ADVANCE CALL for the meeting of 19 Dec: CJ-1 behind New Faith (Sr. No. 7), about 05:00 on 20 Dec — the weakest of the three')
tl('Zhe Hai 1', [], L + ': ON THE WAITING SHEET — reported 17 Dec 10:00 · draught 10.4 m · readiness N/A · SGR Y · 8K Y · "SR NO.7. LC : 08:10"')
tl('African Pheasant', [], P + ': not printed outward · ' + L + ': on the line "SR. NO. 07" at CJ-15A · ETC 22 Dec 14:47')
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 18.12, the signal sheets of 17 and 18 Dec, list 18.12 and programme 19.12',", ln); assert 'programme 19.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties and Tuna ----------------
exec(open('/home/claude/work/seg140_liq.py').read())
def part(name):
    for x in ow + oe:
        if x['n'].upper().replace(' (LPG/C)', '') == name.upper(): return x
    B.die('not on the list: ' + name)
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
 {'b': 'OJ-1', 'prev': prev('Chase Ocean', 'CDSBO', 21350, 'JM Baxi', '12-16 08:30', 'DPR 17.12 (sailing table): left OJ-1 08:30 on 16 Dec — 21,350 MT'),
  'now': now('Inspire', 'CDSBO', 15740, 183, '12-16 15:00', 'Interocean', D + ': 5,560 MT in 24 h — 11,300 off, 4,440 left · ' + L + ': norm 300 · ETC 19 Dec 01:28', '300', '12-19 01:28'),
  'out': '12-18 21:00', 'outBy': SE + ': OUT 21:00 on 18 Dec · pilot Sud · ' + P + ': OUT 18 DEC 21:00 · draft 6.4 m · night sailing → KRUIBEKE (LPG carrier, night, starboard)',
  'next': nxt('Kruibeke', SE + ': IN on completion · pilot Mittal · "FLOOD" · ' + P)},
 {'b': 'OJ-2', 'prev': prev('Nymph Thetis', 'Sulphuric acid', 16700, 'Atlantic Shg', '12-18 06:30', D + ': COMPLETED 00:30, left the berth 06:30 on 18 Dec — 16,700 MT loaded', ie='EXP'),
  'now': now('Sky Winner', 'Chemicals', 3961, 116.5, '12-18 06:58', 'Nexwave', D + ': MADE FAST 06:58 on 18 Dec · nothing worked at 07:00 · ' + L + ': "B\'TODAY" at OJ-2 · norm 225', '225'),
  'out': '12-19 02:30', 'outBy': SE + ': RT OUT 02:30 on 19 Dec · pilot Pankaj · ' + P + ': OUT 19 DEC 02:30 · draft 5.2 m · night sailing → NCC MAHA (night berthing)',
  'next': nxt('NCC Maha', SE + ': IN on completion · pilot Pankaj · ' + P)},
 {'b': 'OJ-3', 'prev': prev('Oriental Tulip', 'Castor oil', 12070, 'Allied Shg', '12-18 04:55', D + ': COMPLETED 02:30, left the berth 04:55 on 18 Dec — 12,070 MT loaded', ie='EXP'),
  'now': now('Western Carnation', 'CPO', 17500.75, 149.8, '12-18 06:36', 'JM Baxi', D + ': SHIFTED FROM OJ-7 — re-made fast at OJ-3 06:36 on 18 Dec · 5,611 MT off, 11,889 left at 07:00 · ' + L + ': norm 525 · ETC 19 Dec 06:08 · "S1 EX OJ-7"', '525', '12-19 06:08'),
  'out': '12-19 12:00', 'outBy': P + ': OUT 19 DEC 12:00 · draft 6.0 m → NISEKO GALAXY', 'next': nxt('Niseko Galaxy', P)},
 {'b': 'OJ-4', 'prev': prev('Bow Victory', 'Chemicals', 9570.62, 'GAC Shg', '12-18 11:00', SM + ': OUT 11:00 on 18 Dec · pilot Pathak · ' + D + ': COMPLETED 07:48 on 18 Dec — 9,571 MT'),
  'now': now('Woojin Kelly', 'Chemicals', 7110, 134, '12-18 13:00', 'GAC Shg', SM + ': IN on completion · pilot Madaan, behind Bow Victory (out 11:00) — alongside about 13:00 on 18 Dec, est · ' + L + ': "B\'TODAY" at OJ-4', est=True),
  'out': '12-19 12:15', 'outBy': P + ': OUT 19 DEC 12:15 · draft 5.1 m → TONG YOUNG', 'next': nxt('Tong Young', P)},
 {'b': 'OJ-5', 'prev': prev('Volga', 'Chemicals', 7482.81, 'Victory Shg', '12-17 17:40', D + ': COMPLETED 15:12, left the berth 17:40 on 17 Dec — 7,482 MT'),
  'now': now('Rawan', 'Chemicals', 23990, 182.8, '12-17 21:00', 'Nexwave', D + ': MADE FAST 21:00 on 17 Dec, commenced 02:12 on 18 Dec · 1,339 MT loaded by 07:00; 22,651 left · ' + L + ': norm 200 · ETC 23 Dec 00:57', '200', '12-23 00:57', ie='EXP')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31877, 'Victory Shg', '12-18 03:30', D + ': COMPLETED 23:30 on 17 Dec, left the berth 03:30 on 18 Dec — 31,877 MT'),
  'now': None, 'next': {'n': 'Dawn Madurai', 'rank': '', 'c': 'cargo not printed', 'q': 0, 'u': 'MT', 'ag': '', 'how': P + ': IN at OJ-6 · ETA 19 DEC 11:00 · arrival draft 7.20 m · starboard — she is not on list 18.12, waiting or expected'}},
 {'b': 'OJ-7', 'prev': prev('Western Carnation', 'CPO', 17500.75, 'JM Baxi', '12-18 04:30', D + ': left OJ-7 04:30 on 18 Dec for OJ-3 (shifted so that the LPG carrier gets OJ-7) — 5,611 MT off here'),
  'now': now('ES Peace (LPG/C)', 'Propane', 22000, 225.27, '12-18 06:12', 'Interocean', D + ': MADE FAST 06:12 on 18 Dec · nothing worked at 07:00 · ' + L + ': "B\'TODAY" at OJ-7 · "OJ-7, PRIO"')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 19.12 and the evening signal sheet of 18 Dec: OJ-1 Inspire OUT 18 Dec 21:00 → KRUIBEKE (LPG carrier) · OJ-2 Sky Winner OUT 19 Dec 02:30 → NCC MAHA · OJ-3 Western Carnation OUT 19 Dec 12:00 → NISEKO GALAXY · OJ-4 Woojin Kelly OUT 19 Dec 12:15 → TONG YOUNG · OJ-6 → DAWN MADURAI, ETA 19 Dec 11:00 · OJ-5 Rawan and OJ-7 ES Peace stay · waiting and expected lines from list 18.12")
  + "',src:'programme 19.12 · DPA berthing list 18.12.26 · HM signal 18 Dec evening sheet (disp 1550, 1620) · DPR 18.12 (0700)',asOf:'12-18 16:57',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 18.12.26: ALL FOUR BERTHS VACANT · programme 19.12: CASTILLO DE MALPICA (coal 66,000 MT) IN at TT-03, ETA 19:00 on 18 Dec · arrival draft 9.80 m · night berthing — three more coal / petcoke vessels are due by 21 Dec") + "',\n berths:[\n  "
  + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]

# ---------------- circular register ----------------
N = {'d': '18 Dec', 'src': 'Mihir (chat)', 'ref': 'IT/RA/PS/3302', 'rd': '18.12.2026', 'iso': '2026-12-18', 'kind': 'Gate',
     't': 'Circular — CHAs and transporters to register, and to enrol their vehicles, drivers and helpers, on the IGAS eGate Pass portal',
     's': 'The Integrated Gate Automation System (IGAS) is now open on the DPA website for online registration of CHAs and transporters and for enrolment of their vehicles, drivers and helpers. eGate Pass portal: https://www.egatepass.deendayalport.gov.in (also DPA website → Home Page → External Links → IGAS / eGate Pass Portal; information page: www.deendayalport.gov.in/port-userscorner/integrated-gate-automation-system). All CHAs and transporters are advised to start their registration and to complete the enrolment "at the earliest". What is entered is checked against VAHAN, SARATHI and Aadhaar. TO DO: (i) register the CHA / transporter establishment; (ii) enrol every vehicle meant to enter the port; (iii) register every driver and helper of those vehicles; (iv) see that the information and the documents put on the portal are correct, complete and valid. The circular calls this registration a prerequisite for the proposed IGAS gate-in / gate-out operations; it gives no date for the start. Signed by the Traffic Manager; addressed to all trade associations.',
     'eff': 'No bearing on berthing. It follows trade notice Traffic/RP-WB/5876 of 02.12.2026 on the register (register under IGAS). ACTION for the transport side: the CHA and every transporter we use should be on the portal, with each truck, driver and helper enrolled, before gate-in / gate-out moves to IGAS — no last date is printed, only "at the earliest".',
     'st': 'in force', 'file': 'circ/2026-12-18_igas-egate-pass-registration-3302.pdf', 'pg': 2}
k = "\n {d:'13 Dec',src:'Mihir (chat)',ref:'G.S.R. 815(E)"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; B.s = B.s[:a] + " " + js(N) + ",\n" + B.s[a:]
B.rep("const UPDATED='18 Dec 2026 · 11:27 IST';", "const UPDATED='18 Dec 2026 · 17:20 IST';")
B.save(); print('saved 140c')
