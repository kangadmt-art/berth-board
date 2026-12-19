#!/usr/bin/env python3
# apply142d — v345 part 4: the ADVANCE CALL for the meeting of 20 Dec (sent to Mihir at 03:01 on 20 Dec with the score of the 19 Dec call), the night signal sheet of 19 Dec,
# timber notes, oil jetties from programme 20.12 and the revised list.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 20.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 19.12 (revised)'; D = 'DPR 19.12'; P = 'PROGRAMME 20.12'; SN = 'HM SIGNAL 19 Dec night sheet (disp 19:15)'; SA = 'HM SIGNAL 19 Dec afternoon sheet (disp 11:55)'

# ---------------- meeting log: the advance call for the meeting of 20 Dec ----------------
ML = {'d': '12-20', 'at': '12-20 03:01', 'basis': 'ADVANCE CALL — programme 20.12 + list 19.12 as revised after the meeting + DPR 19.12 + the night signal sheet of 19 Dec; sent to Mihir at 03:01 on 20 Dec, with the score of the 19 Dec call. It cannot see vessels that report or are made ready on 20 Dec (rule 28 a) — and the three berths of programme 20.12 all went to such vessels. To be made firm with the DPR and list of 20 Dec. The board\'s judgment on top of the engine', 'prog': '',
      'call': [['Spica Eternity', '14'], ['Darya Tiana', '15A'], ['Singan', '1'], ['Nesreena', '13']], 'got': [],
      'note': "ADVANCE CALL SENT 03:01 on 20 Dec — four berths: (1) SPICA ETERNITY → CJ-14 behind Erna Oldendorff, SAAGAR 1: Erna had 4,909 CBM left at 07:00 on 19 Dec and was not declared on 19 Dec; she should be declared on 20 Dec. "
              "(2) DARYA TIANA → CJ-15A behind Sea Gautam — millscale 59,500 MT for export, HP Y, \"30K/25K,8K\", due and ready 12:00 on 20 Dec, departure draught 13.10 m: the quote vessel for the one vacant Govt place (Pioneer Harmony holds the other); she needs a clean berth of 13.5 m or more. "
              "(3) SINGAN → CJ-1 behind Team Bravo (about 1,800 CBM to finish there, early on 21 Dec), the second SAAGAR place: Sarocha Naree (SGR 2) draws 10.65 m against 10.5 m at CJ-1 — the weakest of the four. If the port holds the place for Sarocha Naree, CJ-1 goes to Zhe Hai 1, now alone on the 6.5K line. "
              "(4) NESREENA → CJ-13 behind Topaz Tobol, STL 1 — only if Topaz Tobol (18 piles) is declared. "
              "THE ENGINE gives Darya Tiana CJ-14 and Spica Eternity CJ-15A (it deals the berths in the order they fall free), Singan CJ-1, and Nesreena CJ-13 two hours past the window. The board turns the first two round by the rule \"the group whose vessel leaves gets a berth in her place\" (rule book, Which berth) — TOLD TO MIHIR: CJ-14 and CJ-15A can come out the other way round. "
              "DECLARE: Erna Oldendorff, Sea Gautam (20 Dec), Team Bravo (CJ-1, early 21 Dec), Topaz Tobol (likely). AT THE EDGE: Manali (her 24 hours end about 15:15 on 21 Dec) and Pioneer Harmony (25,000 MT at 25K → about 17:00 on 21 Dec); Star Unity (6,428 MT left on 19 Dec → 21 Dec morning — DPR 20.12 to say). NOT: Lanna Naree, El Matador, Marina L, Bos Costa, V Pacific. "
              "HP / QUOTE: Darya Tiana. Alisios (coal 82,839 MT, 14.1 m, GFPL, \"RDY\", 11:00 on 20 Dec, asks CJ-7, 8, 9) and Amalfi (coal 72,435 MT, 14.6 m, 18:00 on 20 Dec) are HP Y too — at that draught the board sees no berth for them inside this window; the engine has Alisios at CJ-7 behind Manali at 17:15 on 21 Dec, on a quote in the vacant Coastal place. "
              "NORM + 15 %: Spica Eternity, Sarocha Naree, Singan, Zhe Hai 1, Nesreena; Sarocha Naree and Eva Shanghai have withdrawn 6.5K (revised list). "
              "DECLINE: Manali's remark reads \"NOT READY TO PAY SHFTING CHARGES\" while programme 20.12 puts V Pacific's shift on Crosstrade's account — if her agent refuses, CJ-7 and CJ-4 both change. "
              "WATCH: Tug Dimitra + barge AF 281 (project cargo 1,049 MT, due 22:00 on 20 Dec, asks CJ-13 to 16) — if the list of 20 Dec gives her a Coastal or 24-hours mark she takes a short stretch, as Sea Gautam did. To be scored against programme 21.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")
B.wrow('Spica Eternity', q('ADVANCE CALL for the meeting of 20 Dec (sent 03:01 on 20 Dec): CJ-14 behind Erna Oldendorff, SAAGAR 1 — the engine has her at CJ-15A'))
B.wrow('Darya Tiana', q('ADVANCE CALL for the meeting of 20 Dec (sent 03:01 on 20 Dec): CJ-15A behind Sea Gautam, on her 30K/25K quote in the vacant Govt place — the engine has her at CJ-14'))
B.wrow('Singan', q('ADVANCE CALL for the meeting of 20 Dec (sent 03:01 on 20 Dec): CJ-1 behind Team Bravo, the second SAAGAR place (Sarocha Naree\'s 10.65 m does not fit CJ-1) — the weakest of the four'))
B.wrow('Nesreena', q('ADVANCE CALL for the meeting of 20 Dec (sent 03:01 on 20 Dec): CJ-13 behind Topaz Tobol, STL 1 — only if Topaz Tobol is declared'))
B.wrow('Zhe Hai 1', q('NOT in the advance call for 20 Dec — she takes CJ-1 only if the port holds the SAAGAR place for Sarocha Naree; she is alone on the 6.5K line'))

# ---------------- open question: Sr. No. 7 ----------------
k = "\n {d:'18 Dec · Sr. No. 7 — who gets a berth that no priority line takes',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]; assert ln.count("act:'") == 1
ln = ln.replace("act:'", "act:'" + q("20 Dec — PROGRAMME 20.12 gave no berth on Sr. No. 7: the three vessels of a higher line that came in on 19 Dec (a 25K quote, 24 hours, Coastal) took every berth, and V Pacific, berthed on Sr. No. 7 the day before, is shifted from CJ-7 to CJ-4 to make room for the 24-hours vessel. Sr. No. 7 stands below every priority line. "))
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- signal sheets ----------------
MVN = [SN + ' — African Pheasant out, Sea Gautam in at CJ-15A. Programme 20.12 prints African Pheasant outward against 11:00 on 20 Dec; the signal hour stands', [
 ['22:00', 'OUT', 'African Pheasant', 'CJ-15A · 161½–173 → OTB', 'Sud', '12-19 22:00', 'pine logs · completion hour from DPR 20.12'],
 ['o/c', 'IN', 'Seagautam', 'OTB → CJ-15A · 163–168½', 'Sud', '12-20 00:30', 'limestone 1,522 MT · "ETA" · "SPEED 6.5 KTS" · Coastal on programme 20.12 — est'],
 ['01:00', 'OUT', 'Hong Da Xin 768', 'CJ-11 · 87–96 → OTB', 'Sud', '12-20 01:00', 'container · programme 20.12: night sailing; Konara follows, ETA 12:00 on 20 Dec']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('African Pheasant', [], SN + ": OUT 22:00 on 19 Dec · CJ-15A → OTB · pilot Sud — she has left the berth (programme 20.12 prints 11:00 on 20 Dec; the signal stands). Completion hour and the last day's figures from DPR 20.12")
tl('Team Bravo', [], P + ": SHIFTS from CJ-16 to CJ-1 (7¾–N) behind New Faith (OUT 14:00 on 20 Dec), \"on port convenience\" — CJ-16 is cleared for Pioneer Harmony (25K quote). About 1,800 CBM to finish at CJ-1, early on 21 Dec, est")
tl('Erna Oldendorff', [], P + ": NOT printed outward — not declared at the meeting of 19 Dec · " + L + ": ETC 22 Dec 12:02")
tl('Spica Eternity', [], P + ": NOT berthed — no SAAGAR place came free · ADVANCE CALL for the meeting of 20 Dec: CJ-14 behind Erna Oldendorff (SAAGAR 1)")
tl('Singan', [], P + ": NOT berthed — CJ-1 behind New Faith goes to Team Bravo's shift · ADVANCE CALL for the meeting of 20 Dec: CJ-1 behind Team Bravo (the second SAAGAR place), 21 Dec")
tl('Zhe Hai 1', [], P + ": NOT berthed — CJ-4 behind Yara J goes to V Pacific's shift · " + L + ": 8K 2 (was 3) · SGR 4 — alone on the 6.5K line")
tl('Sarocha Naree', [], L + ": her 6.5K rank is withdrawn — SGR 2 · GEN 5 · \"SR NO 7\"")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 19.12, the signal sheets to the night sheet of 19 Dec, list 19.12 (revised) and programme 20.12',", ln); assert 'programme 20.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties ----------------
exec(open('/home/claude/work/seg142_liq.py').read())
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
 {'b': 'OJ-1', 'prev': prev('Inspire', 'CDSBO', 15740, 'Interocean', '12-18 19:00', D + ': COMPLETED 18:00, left the berth 19:00 on 18 Dec — 15,740 MT'),
  'now': now('Kruibeke (LPG/C)', 'Propane & butane', 21181.73, 181.7, '12-18 21:42', 'Atlantic Shg', D + ': made fast 21:42 on 18 Dec · 5,728 MT off by 07:00 on 19 Dec; 15,454 left · ' + L + ': norm 775 · ETC 20 Dec 07:01', '775', '12-20 07:01'),
  'out': '12-20 06:00', 'outBy': P + ': OUT 20 Dec 06:00 · draft 7.1 m', 'next': nxt('Chem Star', P + ': IN at OJ-1 behind Kruibeke · "STARBOARD"')},
 {'b': 'OJ-2', 'prev': prev('Sky Winner', 'Chemicals', 3961, 'Nexwave', '12-18 22:30', D + ': COMPLETED 20:36, left the berth 22:30 on 18 Dec — 3,961 MT'),
  'now': now('NCC Maha', 'Methanol', 15300, 183.22, '12-18 23:48', 'Interocean', D + ': made fast 23:48 on 18 Dec · 2,300 MT off by 07:00 on 19 Dec; 13,000 left · ' + L + ': norm 475 · ETC 20 Dec 12:00', '475', '12-20 12:00'),
  'out': '12-20 05:30', 'outBy': P + ': OUT 20 Dec 05:30 · draft 8.4 m · "NIGHT SAILING. NIGHT BERTHING."', 'next': nxt('T Procyon', P + ': IN at OJ-2 behind NCC Maha · night berthing')},
 {'b': 'OJ-3', 'prev': prev('Western Carnation', 'CPO', 17500.75, 'JM Baxi', '12-19 12:00', 'HM SIGNAL 19 Dec day sheet: OUT 12:00 on 19 Dec · pilot Omesh'),
  'now': now('Niseko Galaxy', 'CPO / PFAD', 20202, 160, '12-19 12:30', 'Atlantic Shg', 'HM SIGNAL 19 Dec day sheet: IN 10:00 (pilot\'s hour) · pilot Sachin — alongside about 12:30 on 19 Dec, est · ' + L + ': quantity now printed 20,202 MT · "OJ 1,3,7" · ' + P + ': not printed outward', est=True)},
 {'b': 'OJ-4', 'prev': prev('Woojin Kelly', 'Chemicals', 7110, 'GAC Shg', '12-19 10:00', 'HM SIGNAL 19 Dec day sheet: OUT 10:00 on 19 Dec · pilot Pankaj'),
  'now': now('Tong Young', 'Chemicals', 6885.18, 126.5, '12-19 13:00', 'JM Baxi', 'HM SIGNAL 19 Dec day sheet: IN 11:00 (pilot\'s hour) · pilot Pankaj — alongside about 13:00 on 19 Dec, est · ' + L + ': norm now printed 360', '360', est=True),
  'out': '12-20 14:00', 'outBy': P + ': OUT 20 Dec 14:00 · draft 4.5 m', 'next': nxt('DS Rosa', P + ': IN at OJ-4 behind Tong Young')},
 {'b': 'OJ-5', 'prev': prev('Volga', 'Chemicals', 7482.81, 'Victory Shg', '12-17 17:40', 'DPR 18.12: COMPLETED 15:12, left the berth 17:40 on 17 Dec — 7,482 MT'),
  'now': now('Rawan', 'Chemicals', 23990, 182.8, '12-17 21:00', 'Nexwave', D + ': 14,827 MT loaded, 9,163 left at 07:00 on 19 Dec · ' + L + ': norm 200 · ETC 23 Dec 00:57 — the programme has her out three days ahead of it', '200', '12-23 00:57', ie='EXP'),
  'out': '12-20 14:00', 'outBy': P + ': OUT 20 Dec 14:00 · draft 9.5 m', 'next': nxt('Lady Yasso', P + ': IN at OJ-5 behind Rawan (printed "Lady Yasoo") · "STARBOARD"')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31877, 'Victory Shg', '12-18 03:30', 'DPR 18.12: COMPLETED 23:30 on 17 Dec, left the berth 03:30 on 18 Dec — 31,877 MT'),
  'now': now('Dawn Madurai', 'Naphtha + ATF', 10419, 183.26, '12-19 08:15', 'Malara', 'HM SIGNAL 19 Dec day sheet: IN 05:45 · pilot Pankaj · "FLOOD" — alongside about 08:15 on 19 Dec, est · ' + L + ': naphtha 5,419 MT in, ATF 5,000 MT out · "OJ-6"', est=True, ie='I/E'),
  'out': '12-20 16:00', 'outBy': P + ': OUT 20 Dec 16:00 · draft 7.5 m — nobody is printed behind her (Kashi, MS 21,000 MT, rank 1O, asks OJ-6)'},
 {'b': 'OJ-7', 'prev': prev('ES Peace (LPG/C)', 'Propane', 22000, 'Interocean', '12-19 18:30', SA + ': OUT 18:30 on 19 Dec · pilot Mittal · ' + D + ': 2,277 MT left at 07:00 on 19 Dec'),
  'now': now('Rigel', 'CDSBO', 44000, 182.9, '12-19 21:00', 'Interocean', SA + ': IN on completion behind ES Peace · pilot Mittal · "FLOOD" — alongside about 21:00 on 19 Dec, est · ' + L + ': rank 1E · "OJ-07" · reported 26 Nov, ready 4 Dec', est=True)},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe), [x['n'] for x in ow])
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 20.12: OJ-1 Kruibeke OUT 06:00 → CHEM STAR · OJ-2 NCC Maha OUT 05:30 → T PROCYON (night berthing) · OJ-4 Tong Young OUT 14:00 → DS ROSA · OJ-5 Rawan OUT 14:00 → LADY YASSO · OJ-6 Dawn Madurai OUT 16:00, nobody behind her · OJ-3 Niseko Galaxy and OJ-7 Rigel stay · waiting and expected lines from list 19.12 as revised")
  + "',src:'programme 20.12 · DPA berthing list 19.12.26 (revised) · DPR 19.12 (0700) · HM signal sheets of 19 Dec to the night sheet (disp 1915)',asOf:'12-20 02:47',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
B.rep("const UPDATED='19 Dec 2026 · 12:28 IST';", "const UPDATED='20 Dec 2026 · 03:03 IST';")
B.save(); print('saved 142d')
