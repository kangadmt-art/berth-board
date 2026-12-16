#!/usr/bin/env python3
# apply128c — v332 part 3: meeting log (advance call of 14 Dec scored against programme 16.12; the call for 16 Dec, sent 10:01), movements, DPR 16.12 (+ 15.12 into the midstream days),
# timber, open questions, oil jetties and Tuna. On the board after apply128a (list) and apply128b (berths).
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 16.12'); q = B.q
BASE = DT.datetime(2026, 12, 16, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, t.strftime('%b'), t.hour, t.minute)
D5 = 'DPR 15.12'; D = 'DPR 16.12'; P = 'PROGRAMME 16.12'; L = 'LIST 15.12 (revised)'
S5D = 'HM SIGNAL 15 Dec day sheet (disp 06:45)'; S5N = 'HM SIGNAL 15 Dec night sheet (disp 17:28 / 17:45)'; S6N = 'HM SIGNAL 16 Dec night signal (disp 01:35 / 07:01)'; S6A = 'HM SIGNAL 16 Dec amendment (disp 07:25)'

# ---------------- timber berths: counted free at the DPR rate, not at the list ETC (rule 25 d) — the list ETC stays in the note ----------------
for a, b in [("t:'12-17 10:30',lt:'12-18 21:56',est:1,", "t:'12-17 10:30',est:1,"), ("t:'12-20 00:15',lt:'12-22 12:02',est:1,", "t:'12-20 00:15',est:1,"), ("t:'12-20 13:40',lt:'12-22 14:47',est:1,", "t:'12-20 13:40',est:1,")]: B.rep(a, b)

# ---------------- meeting log ----------------
k = "\n {d:'12-15',at:'12-14 21:51',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("prog:'',", "prog:'16.12',"), ("got:[],", "got:[['Lanna Naree (reload)','7'],['Yasa Uranus','8'],['TB Pisces','9'],['Elim Inspire','15'],['Tug Chandra Neptune + barge Alaacrity 99','15A']],"),
             ("note:'ADVANCE CALL SENT 21:51 on 14 Dec:", "note:'" + q("SCORED AGAINST PROGRAMME 16.12 — 0 OF 2 WITH THE BERTH. TB Pisces: right vessel, wrong berth — she got CJ-9 (\"GFPL\"), the berth her own list remark asked for on 15 Dec, not CJ-8. Marina L: not called — CJ-15 went to Elim Inspire (salt, \"GOVT (25K)\"). MISSED: Yasa Uranus CJ-8 (\"24 (25K)\"), Elim Inspire CJ-15, Tug Chandra Neptune + barge CJ-15A (\"CSTL\") — all three arrived or became ready on 15 Dec itself, after the call was sent — and Lanna Naree CJ-7 (GENERAL), whose standing the call had left open. Completions: 5 of 5 declared (Bao Nice, Amyntor, the barge, Mondial Cosmos — out 19:30 on 15 Dec, earlier than called — and Ulsan, 16 Dec 17:45). HP: none printed as HP — right. LESSON: an evening-before call cannot see the vessels that report on the meeting morning; it is good for completions, not for names. ") + "ADVANCE CALL SENT 21:51 on 14 Dec:")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]
ML = {'d': '12-16', 'at': '12-16 10:01', 'basis': 'DPR 16.12 + programme 16.12 + list 15.12 (revised) + HM sheets to 07:25 on 16 Dec — sent to Mihir at 10:01, before the meeting. No list for 16.12 was on hand, so vessels reporting ready on 16 Dec are not seen. The board\'s judgment on top of the engine', 'prog': '',
      'call': [['Team Bravo', '16']], 'got': [],
      'note': "CALL SENT 10:01 on 16 Dec: TEAM BRAVO → CJ-16 behind Paiwan Wisdom, SAAGAR 1 (Paiwan Wisdom 6,086 CBM left at 07:00 on 16 Dec at some 5,750 a day → done about 08:30 on 17 Dec; both Synergy; 180 m in a 12¾-panel run — fits). "
              "DECLARE: Paiwan Wisdom (17 Dec morning), Tug Chandra Neptune + barge Alaacrity 99 (early on 17 Dec). Ulsan is already printed (OUT 16 Dec 17:45 → Lanna Naree CJ-7). "
              "HP / 30K: Yangtze Impression (petcoke 60,018 MT, HP Y, ETA 12:00 on 16 Dec, \"CJ-6 TO 9\") will bid, but CJ-6 to CJ-9 are all taken; she is NOT in the call — she gets a berth today only if Yasa Uranus is declared done by the evening of 17 Dec (→ CJ-8) or if the port takes CJ-7 back from Lanna Naree as it did on programme 15.12. Decline: none seen. "
              "The engine alone, with the list ETC of Paiwan Wisdom (18 Dec 21:56), named nobody; with her DPR rate it names Team Bravo CJ-16. To be scored against programme 17.12."}
B.rep("const MEETLOG=[\n", "const MEETLOG=[\n " + js(ML) + ",\n")

# ---------------- movements ----------------
MV6A = [S6A + ' — oil jetties, 16 Dec', [
 ['08:00', 'OUT', 'Chase Ocean', 'OJ-1 → OTB', 'G. Raj', '12-16 08:00', 'RT'],
 ['11:45', 'IN', 'Inspire', 'OTB → OJ-1', 'Mittal', '12-16 11:45', 'flood'],
 ['o/c', 'OUT', 'Avantika', 'OJ-6 → OTB', 'Mittal', '12-16 13:30', 'the night signal had 09:00 — est'],
 ['o/c', 'IN', 'Diwakar', 'OTB → OJ-6', 'Mittal', '12-16 15:00', 'flood — est'],
 ['12:00', 'OUT', 'Stolt Breland', 'OJ-5 → OTB', 'Madaan', '12-16 12:00', 'RT'],
 ['o/c', 'IN', 'Volga', 'OTB → OJ-5', 'Madaan', '12-16 13:30', 'flood — est']]]
MV6N = [S6N + ' — moves of the early hours of 16 Dec (re-issue of the later rows of the 15 Dec night sheet)', [
 ['02:00', 'OUT', 'Bao Nice', 'CJ-15 · 142½–155½ → OTB', 'Goel', '12-16 02:50', 'RT · DPR: left 02:50'],
 ['o/c', 'IN', 'Elim Inspire', 'OTB → CJ-15 · 142½–155½', 'Goel', '12-16 05:00', 'salt · DPR: made fast 05:00'],
 ['04:00', 'IN', 'DP World Thamirabarani', 'OTB → CJ-11 · 87–95', 'Sachin', '12-16 07:30', 'container · ETA · flood · DPR at 07:00: under berthing — est'],
 ['06:30', 'OUT', 'Al Mothanna', 'CJ-12 · 97–103½ → OTB', 'Sachin', '12-16 06:38', 'container · DPR: left 06:38'],
 ['04:00', 'IN', 'Asia Unity', 'OTB → OJ-7', 'Verma', '12-16 07:00', 'flood · behind Stolt Endurance — est'],
 ['09:00', 'OUT', 'Avantika', 'OJ-6 → OTB', 'Verma', None, 'RT · changed on the amendment to "on completion"'],
 ['05:40', 'OUT', 'TCI Express', 'CJ-11 · 87–95 → OTB', 'Pankaj', '12-16 05:38', 'container · DPR: left 05:38'],
 ['o/c', 'IN', 'TB Pisces', 'OTB → CJ-9 · 69–77¼', 'Pankaj', '12-16 08:00', 'steam coal · on the ebb — est'],
 ['05:30', 'OUT', 'Stolt Endurance', 'OJ-7 → OTB', 'G. Raj', '12-16 05:40', 'DPR: left 05:40'],
 ['08:00', 'OUT', 'Chase Ocean', 'OJ-1 → OTB', 'G. Raj', '12-16 08:00', 'RT']]]
MV5N = [S5N + ' — moves of the night of 15–16 Dec', [
 ['19:30', 'OUT', 'Mondial Cosmos', 'CJ-8 · 58–67¾ → OTB', 'Sud', '12-15 19:30', 'RT · DPR: left 19:30'],
 ['o/c', 'IN', 'Yasa Uranus', 'OTB → CJ-8 · 59¼–68', 'Sud', '12-15 21:54', 'pig iron · DPR: made fast 21:54'],
 ['22:30', 'OUT', 'Bochem Morengo', 'OJ-3 → OTB', 'Sud', '12-15 22:30', 'DPR: left 22:30'],
 ['o/c', 'IN', 'Oriental Tulip', 'OTB → OJ-3', 'Sud', '12-16 01:00', 'DPR: made fast 01:00'],
 ['23:30', 'OUT', 'Tug Sagar 5 + barge Victoria 250', 'CJ-15A · 165¾–171 → OTB', 'Goel', '12-16 00:40', 'DPR: left 00:40'],
 ['o/c', 'IN', 'Tug Chandra Neptune + barge Alaacrity 99', 'OTB → CJ-15A · 165¾–171', 'Goel', '12-16 02:15', 'coated pipes · DPR: made fast 02:15'],
 ['02:45', 'OUT', 'Bao Nice', 'CJ-15 · 142½–155½ → OTB', 'Goel', '12-16 02:50', 'RT · re-issued 02:00 · DPR: left 02:50'],
 ['o/c', 'IN', 'DP World Thamirabarani', 'OTB → CJ-11 · 87–95', 'Goel', None, 'container · flood · re-issued 04:00 with Capt Sachin'],
 ['23:15', 'OUT', 'Amyntor', 'CJ-9 · 69–76½ → OTB', 'Sachin', '12-15 23:35', 'RT · DPR: left 23:35'],
 ['02:30', 'IN', 'Elim Inspire', 'OTB → CJ-15 · 142½–155½', 'Verma', None, 're-issued "on completion" with Capt Goel'],
 ['05:00', 'OUT', 'TCI Express', 'CJ-11 · 87–95 → OTB', 'Verma', None, 'container · re-issued 05:40 with Capt Pankaj'],
 ['o/c', 'IN', 'TB Pisces', 'OTB → CJ-9 · 69–77¼', 'Verma', None, 'on the ebb · re-issued with Capt Pankaj'],
 ['04:00', 'IN', 'Asia Unity', 'OTB → OJ-7', 'Pankaj', None, 'flood · first written Capt G. Raj · re-issued with Capt Verma'],
 ['05:30', 'OUT', 'Stolt Endurance', 'OJ-7 → OTB', 'G. Raj', '12-16 05:40', 'first written Capt Pankaj · DPR: left 05:40'],
 ['05:40', 'OUT', 'Al Mothanna', 'CJ-12 · 97–103½ → OTB', 'Sachin', None, 'container · re-issued 06:30']]]
MV5D = [S5D + ' — moves of 15 Dec', [
 ['10:00', 'SHIFT', 'Royal O', 'CJ-3 · 14½–21½ → CJ-2 · 8–15', 'Pathak', '12-15 10:30', 'PORT C · DPR: left 10:30, re-made fast 10:57'],
 ['09:00', 'OUT', 'Arrabbiata', 'CJ-2 · written "7½ N" → OTB', 'Omesh', '12-15 09:30', 'DPR: sailed 09:30'],
 ['o/c', 'IN', 'Yara J (next call)', 'OTB → CJ-3 · 16–24¾', 'Omesh', '12-15 12:12', 'DPR: made fast 12:12'],
 ['12:00', 'IN', 'Al Mothanna', 'OTB → CJ-12 · 103–109½', 'Madaan', '12-15 14:50', 'container · flood · DPR: made fast 14:50']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MV6A) + ",\n " + js(MV6N) + ",\n " + js(MV5N) + ",\n " + js(MV5D) + ",\n")

exec(open('/home/claude/work/seg128_dpr.py').read())

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Paiwan Wisdom', [], D + ": 5,749 CBM in 24 h (6,224 the day before); 13,234 off, 6,086 left → done about " + eta(6086, 5749) + " at this rate")
tl('Erna Oldendorff', [], D + ": 5,745 CBM in 24 h (5,523 the day before); 13,057 off, 21,367 left → about " + eta(21367, 5745) + " at this rate")
tl('African Pheasant', [], D + ": 5,421 CBM in 24 h (5,462 the day before); 22,105 off, 23,195 left → about " + eta(23195, 5421) + " at this rate")
tl('Spica Eternity', [], D + ": 1,728 CBM by barge at midstream in 24 h (1,656 the day before) — 19,976 CBM by barge so far, 16,004 left on board (bunder: 15,866 CBM landed) · " + L + ": SGR 2 · GEN 7 · \"SR.NO 07 WORKING AT MS\"")
tl('Team Bravo', [], L + ": SGR 1 · 6.5K/8K 1 · GEN 5 · \"SR.NO 07\" — CALLED for CJ-16 behind Paiwan Wisdom (call of 16 Dec)")
tl('Sarocha Naree', [], L + ": SGR 3 · 6.5K/8K 3 · GEN 8")
tl('Singan', [("eta:'12-16',", "eta:'12-16 12:00',")], L + ": (expected sheet) ETA and readiness 16 Dec 12:00 · SGR Y")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 16.12, list 15.12 (revised), programme 16.12 and the HM sheets to 07:25 on 16 Dec',", ln); assert 'programme 16.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- open questions ----------------
k = "\n {d:'14 Dec · Lanna Naree — CJ-4 on programme 14.12, not printed on programme 15.12',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("act:'Not berthed; her panels go to Yara J on programme 15.12.'", "act:'" + q("Programme 16.12 gives her CJ-7 behind Ulsan, GENERAL; list 15.12 prints her GEN 1, readiness 28 Nov, with no penalty remark.") + "'"),
             ("fix:'MIHIR TO SAY. Till then the board keeps her waiting with no rank (the list prints none) and does not place her.'", "fix:'" + q("ANSWERED BY THE PAPERS (16 Dec): she did not decline and was not dropped — an agent's cancellation is printed with a 3-day loss of seniority (Lolo Gate, list 15.12) and she carries none. She kept the head of General and took the next General berth. Why programme 15.12 passed her over is still on no paper. Rule 27(a) stands: a programme berth behind a vessel still alongside is not secure.") + "'"),
             ("st:'open'", "st:'adopted'")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]
k = "\n {d:'14 Dec · Marina L — does \"LP: Karachi – Pakistan\" keep her off the berths?',"; assert B.s.count(k) == 1, B.s.count(k)
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
o = "act:'Not known yet — programme 16.12 will show.'"; assert ln.count(o) == 1
ln = ln.replace(o, "act:'" + q("Programme 16.12: NOT called — CJ-15 went to Elim Inspire (salt, 25K quote) and the one General berth to Lanna Naree (GEN 1). That alone does not answer it: she was simply not first. Elim Inspire herself carries \"PORT QASIM\" in the list remark and was berthed, so a Pakistan port in the remark is not by itself a bar. Still open: she is now the first unberthed General vessel (GEN 2).") + "'")
B.s = B.s[:a] + ln + B.s[e:]
B.save(); print('saved 128c')
