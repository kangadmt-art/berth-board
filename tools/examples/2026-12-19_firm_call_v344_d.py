#!/usr/bin/env python3
# apply141d — v344 part 4: the FIRM CALL for the meeting of 19 Dec (sent to Mihir 12:24 on 19 Dec, before the programme), the signal sheets of 19 Dec, oil jetties and Tuna, timber notes.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 19.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 19.12'; D = 'DPR 19.12'; P = 'PROGRAMME 19.12'; SD = 'HM SIGNAL 19 Dec day sheet (disp 06:10, amended 07:00, 09:00)'; SA = 'HM SIGNAL 19 Dec afternoon sheet (disp 11:55)'

# ---------------- meeting log: the advance row of 19 Dec becomes the firm call ----------------
k = "\n {d:'12-19',at:'12-18 17:14',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
FIRM = ("FIRM CALL SENT 12:24 on 19 Dec — four berths: (1) PIONEER HARMONY → CJ-15A behind African Pheasant, on the 24-hours line: list 19.12 prints her ETA and readiness as 10:00 on 19 Dec, 24H Y; the 24-hours place is vacant and CJ-15A is the first berth to fall free (African Pheasant: 7,022 CBM in the day, 3,487 left → done about 18:55 on 19 Dec). "
        "(2) SPICA ETERNITY → CJ-14 behind Erna Oldendorff, SAAGAR 1 (Erna: 4,909 CBM left → about 02:40 on 20 Dec). (3) SINGAN → CJ-1 behind New Faith, Sr. No. 7 (New Faith: 6,349 MT left → about 08:00 on 20 Dec; list ETC 05:11). "
        "(4) ZHE HAI 1 → CJ-4 behind Yara J — made ready on the day (19 Dec 11:00, SGR 4, 8K 3): Yara J did 7,385 MT in the day and has 8,704 left → about 11:15 on 20 Dec (list ETC 12:21), so she will be declared; Sarocha Naree (8K 1, 10.65 m) and Eva Shanghai (8K 2, 200 m, 50,700 MT) cannot use CJ-4. THE ENGINE gives the same four. "
        "CHANGED FROM THE ADVANCE CALL: Sarocha Naree is out of CJ-15A — the 24-hours vessel stands ahead of Sr. No. 7 (the condition told to Mihir on 18 Dec) — and Zhe Hai 1 is new. DECLARE: African Pheasant, Erna Oldendorff, New Faith, Yara J. NOT: Lanna Naree, Star Unity, El Matador. "
        "AT THE EDGE, NOT IN THE CALL: Team Bravo (9,692 CBM left at 6,028 a day → 21:35 on 20 Dec, 3½ hours past the window) — if declared, CJ-16 to Sarocha Naree (SAAGAR 2); Topaz Tobol (berthing about 17:15 on 19 Dec, 18 piles) — if her agent declares, CJ-13 to Nesreena (STL 1); the berths of Pioneer Harmony and Spica Eternity may come out the other way round. "
        "HP: no bidder today (Darya Tiana and Amalfi, HP Y, are due 12:00 on 20 Dec). Manali (sulphur, 24H Y, ready 18:00 on 19 Dec) is second for the one 24-hours place. Haj Ali (GEN 1) has no berth: the General places are held and her remark carries no Sr. No. 7. Decline: none seen. "
        "SINCE THE PROGRAMME OF 18 DEC: Al Jimi's sailing was put back by her agent from 10:00 to 16:00 on 19 Dec (\"delay in cargo operation\" on the day sheet) and Topaz Tobol's berthing moved with it; Coral Bay left at 23:30 on 18 Dec, not 18:30. To be scored against programme 20.12. — THE ADVANCE CALL OF 18 DEC, as sent: ")
subs = [("at:'12-18 17:14',", "at:'12-19 12:24',"),
        ("call:[['Spica Eternity','14'],['Sarocha Naree','15A'],['Singan','1']],", "call:[['Pioneer Harmony','15A'],['Spica Eternity','14'],['Singan','1'],['Zhe Hai 1','4']],"),
        ("note:'ADVANCE CALL SENT 17:14 on 18 Dec", "note:'" + q(FIRM) + "ADVANCE CALL SENT 17:14 on 18 Dec")]
for o, n in subs:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
m = re.search(r"basis:'(?:[^'\\]|\\.)*',", ln); assert m
ln = ln[:m.start()] + "basis:'" + q("FIRM CALL — list 19.12 + DPR 19.12 + the day and afternoon signal sheets of 19 Dec; sent to Mihir at 12:24 on 19 Dec, before the programme (the meeting has no fixed hour). The advance call went at 17:14 on 18 Dec. The board's judgment on top of the engine — the two agree") + "'," + ln[m.end():]
B.s = B.s[:a] + ln + B.s[e:]
B.wrow('Pioneer Harmony', q('FIRM CALL for the meeting of 19 Dec (sent 12:24): CJ-15A behind African Pheasant, the 24-hours line — tonight'))
B.wrow('Spica Eternity', q('FIRM CALL for the meeting of 19 Dec (sent 12:24): CJ-14 behind Erna Oldendorff, SAAGAR 1 — about 04:30 on 20 Dec · SGR 1 · GEN 4'))
B.wrow('Singan', q('FIRM CALL for the meeting of 19 Dec (sent 12:24): CJ-1 behind New Faith, Sr. No. 7 — the morning of 20 Dec'))
B.wrow('Zhe Hai 1', q('FIRM CALL for the meeting of 19 Dec (sent 12:24): CJ-4 behind Yara J (6.5K line / Sr. No. 7) — about 13:00 on 20 Dec'))
B.wrow('Sarocha Naree', q('NOT in the firm call of 19 Dec: CJ-15A goes to the 24-hours vessel (Pioneer Harmony), and her 10.65 m does not fit CJ-1 / CJ-4 — CJ-16 only if Team Bravo is declared · SGR 2 · 8K 1 · GEN 5'))

# ---------------- open question: Sr. No. 7 ----------------
k = "\n {d:'18 Dec · Sr. No. 7 — who gets a berth that no priority line takes',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]; assert ln.count("act:'") == 1
ln = ln.replace("act:'", "act:'" + q("19 Dec — LIST 19.12 prints V Pacific and Bos Costa with African Pheasant on the line \"SR. NO. 07\", and African Pheasant's norm as 4,600 — 4,000 + 15 %: the Sr. No. 7 terms as a number. "))
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- signal sheets ----------------
a = B.s.index("['HM SIGNAL 18 Dec evening sheet (disp 15:50, 16:20) — the night of 18 / 19 Dec:"); e = B.s.index("]]]", a) + 3
MVE = ['HM SIGNAL 18 Dec evening sheet (disp 15:50, 16:20) — CJ-9 turns over, CJ-10 falls empty, two oil jetties turn over (the first two moves were on the day sheet, disp 11:05 / 11:20; SN Opal, Bos Costa and ICGS Arush are carried on the day sheet of 19 Dec). Hours from DPR 19.12', [
 ['16:00', 'OUT', 'TB Pisces', 'CJ-9 · 69–77¼ → OTB', 'Mittal', '12-18 16:00', 'RT · GFPL · steam coal · DPR: completed 12:20, left the berth 16:00'],
 ['o/c', 'IN', 'Predator', 'OTB → CJ-9 · 69–76½', 'Mittal', '12-18 18:24', 'GFPL · rice bags · DPR: made fast 18:24, commenced 23:15'],
 ['18:30', 'OUT', 'Coral Bay', 'CJ-10 · 79½–84½ → OTB', 'Mittal', '12-18 23:30', 'GFPL · rice bags · DPR: completed 14:15, left the berth 23:30 — five hours after the signal hour'],
 ['o/c', 'IN', 'Kruibeke (LPG/C)', 'OTB → OJ-1', 'Mittal', '12-18 21:42', '"FLOOD" · DPR: made fast 21:42, commenced 23:42'],
 ['17:45', 'IN', 'Emily', 'OTB → CJ-11 · 88–93¼', 'Sud', '12-18 20:55', 'container · "SPEED 7.5 KTS" · DPR: made fast 20:55'],
 ['21:00', 'OUT', 'Inspire', 'OJ-1 → OTB', 'Sud', '12-18 19:00', 'DPR: completed 18:00, left the berth 19:00 — two hours ahead of the signal hour'],
 ['20:30', 'OUT', 'DP World Godavari', 'CJ-11 · 87½–98 → OTB', 'Deepak', '12-18 20:10', 'container · DPR: left the berth 20:10'],
 ['02:30', 'OUT', 'Sky Winner', 'OJ-2 → OTB', 'Pankaj', '12-18 22:30', 'RT · DPR: completed 20:36, left the berth 22:30 on 18 Dec — four hours ahead of the signal hour'],
 ['o/c', 'IN', 'NCC Maha', 'OTB → OJ-2', 'Pankaj', '12-18 23:48', 'DPR: made fast 23:48 on 18 Dec']]]
B.s = B.s[:a] + js(MVE) + B.s[e:]
MVD = ['HM SIGNAL 19 Dec day sheet (disp 06:10, amended 07:00 and 09:00) — Bos Costa in at CJ-15, two oil jetties turn over. Its first issue (disp 21:00 on 18 Dec, amended 06:05) had Al Jimi OUT 10:00, struck out "POSTPONED BY AGENT DUE TO DELAY IN CARGO OPERATION", and Topaz Tobol IN, "CANCELLED" — both are on the afternoon sheet', [
 ['05:48', 'OUT', 'SN Opal', 'CJ-15 · 143–155 → OTB', 'Bali', '12-19 05:50', 'salt · DPR: completed 03:00, left the berth 05:50'],
 ['o/c', 'IN', 'Bos Costa', 'OTB → CJ-15 · 143–155¼', 'Bali', '12-19 07:30', 'rice in bags · "SR.NO 07" · DPR: "under berthing" at 07:00 — est'],
 ['o/c', 'OUT', 'TCI Anand', 'CJ-12 · 101–109½ → OTB', 'Bali', '12-19 09:00', 'container · DPR: completed 06:35 — est'],
 ['05:45', 'IN', 'Dawn Madurai', 'OTB → OJ-6', 'Pankaj', '12-19 08:15', '"FLOOD" · with Nikhil — est'],
 ['10:30', 'SHIFT', 'Emily', 'CJ-11 · 88–93¼ → OTB', 'G Raj', '12-19 10:30', 'container · "SPEED 7.5 KTS"'],
 ['o/c', 'IN', 'Hong Da Xin 768', 'OTB → CJ-11 · 87–96', 'G Raj', '12-19 13:00', 'container · "PORT SIDE" — est'],
 ['06:45', 'IN', 'TB Qingyuan', 'OTB → CJ-12 · 100–109½', 'G Raj', '12-19 09:15', 'container · "FLOOD" — est'],
 ['11:00', 'IN', 'Tong Young', 'OTB → OJ-4', 'Pankaj', '12-19 13:00', 'behind Woojin Kelly — est'],
 ['12:00', 'OUT', 'Western Carnation', 'OJ-3 → OTB', 'Omesh', '12-19 12:00', '13:45 before the amendment'],
 ['07:15', 'SHIFT', 'ICGS Arush', 'Dry dock → Flotilla jetty', 'Sachin', '12-19 07:15', 'with Nayan · Coast Guard ship · "cold move" on the evening sheet of 18 Dec'],
 ['10:00', 'IN', 'Niseko Galaxy', 'OTB → OJ-3', 'Sachin', '12-19 12:30', '12:00 before the amendment · behind Western Carnation — est'],
 ['10:00', 'OUT', 'Woojin Kelly', 'OJ-4 → OTB', 'Pankaj', '12-19 10:00', '12:15 before the amendment']]]
MVA = ['HM SIGNAL 19 Dec afternoon sheet (disp 11:55) — the berths of programme 19.12: Al Jimi out six hours late, Topaz Tobol, Marina L and V Pacific in', [
 ['14:45', 'IN', 'Topaz Tobol', 'OTB → CJ-13 · 113–121', 'Verma', '12-19 17:15', 'project cargo · 16:00 struck out · behind Al Jimi, out 16:00 — est'],
 ['17:45', 'OUT', 'Yangtze Impression', 'CJ-7 · 51½–58¼ → OTB', 'Verma', '12-19 17:45', 'petcoke · as programmed'],
 ['o/c', 'IN', 'V Pacific', 'OTB → CJ-7 · 52–58¼', 'Verma', '12-19 19:45', 'rice in bags · "SR.NO 07" — est'],
 ['16:00', 'OUT', 'Al Jimi', 'CJ-13 · 112½–125½ → OTB', 'Omesh', '12-19 16:00', 'steel pipes · programmed 10:00 — postponed by her agent'],
 ['16:00', 'OUT', 'Royal O', 'CJ-2 · 8½–15½ → OTB', 'Pathak', '12-19 16:00', 'rice in bags · programmed 16:30'],
 ['16:00', 'SHIFT', 'Marina L', 'MRG → CJ-2 · 8¼–15¾', 'Mittal', '12-19 18:00', 'rice bags · "AGNT A/C" — est'],
 ['18:30', 'OUT', 'ES Peace (LPG/C)', 'OJ-7 → OTB', 'Mittal', '12-19 18:30', ''],
 ['o/c', 'IN', 'Rigel', 'OTB → OJ-7', 'Mittal', '12-19 21:00', '"FLOOD" · CDSBO 44,000 MT — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVA) + ",\n " + js(MVD) + ",\n")

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Erna Oldendorff', [], D + ": 5,984 CBM in 24 h (35,620 pcs); 29,515 off, 4,909 left → about 20 Dec 02:40 at this rate")
tl('African Pheasant', [], D + ": 7,022 CBM in 24 h (24,230 pcs) — her first day above 6,500; 41,813 off, 3,487 left → about 19 Dec 18:55 at this rate · " + L + ": norm now printed 4,600 (4,000 + 15 %)")
tl('Team Bravo', [], D + ": 6,028 CBM in 24 h (6,934 pcs); 11,030 off, 9,692 left → about 20 Dec 21:35 at this rate")
tl('Spica Eternity', [("etb:'12-18',", "etb:'12-20',")], D + ": nothing at the barges in the 24 h — 20,840 CBM off so far, 15,140 left · FIRM CALL for the meeting of 19 Dec: CJ-14 behind Erna Oldendorff (SAAGAR 1), about 04:30 on 20 Dec")
tl('Singan', [], "FIRM CALL for the meeting of 19 Dec: CJ-1 behind New Faith (Sr. No. 7), the morning of 20 Dec")
tl('Zhe Hai 1', [], L + ": READY 19 Dec 11:00 · SGR 4 · 8K 3 · timber logs 28,716 CBM · FIRM CALL for the meeting of 19 Dec: CJ-4 behind Yara J, about 13:00 on 20 Dec")
tl('Sarocha Naree', [], L + ": SGR 2 · 8K 1 · GEN 5 · NOT in the firm call of 19 Dec — CJ-15A goes to the 24-hours vessel (Pioneer Harmony); her 10.65 m does not fit CJ-1 / CJ-4; CJ-16 only if Team Bravo is declared")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 19.12, the signal sheets of 19 Dec, list 19.12 and programme 19.12',", ln); assert 'DPR 19.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties and Tuna ----------------
exec(open('/home/claude/work/seg141_liq.py').read())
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
 {'b': 'OJ-1', 'prev': prev('Inspire', 'CDSBO', 15740, 'Interocean', '12-18 19:00', D + ': COMPLETED 18:00, left the berth 19:00 on 18 Dec — 15,740 MT (the signal had 21:00)'),
  'now': now('Kruibeke (LPG/C)', 'Propane & butane', 21181.73, 181.7, '12-18 21:42', 'Atlantic Shg', D + ': MADE FAST 21:42, commenced 23:42 on 18 Dec · 5,728 MT off by 07:00; 15,454 left · ' + L + ': norm 775 · ETC 20 Dec 07:01', '775', '12-20 07:01')},
 {'b': 'OJ-2', 'prev': prev('Sky Winner', 'Chemicals', 3961, 'Nexwave', '12-18 22:30', D + ': commenced 08:50, COMPLETED 20:36, left the berth 22:30 on 18 Dec — 3,961 MT (the signal had 02:30 on 19 Dec)'),
  'now': now('NCC Maha', 'Methanol', 15300, 183.22, '12-18 23:48', 'Interocean', D + ': MADE FAST 23:48 on 18 Dec, commenced 02:42 · 2,300 MT off by 07:00; 13,000 left · ' + L + ': norm 475 · ETC 20 Dec 12:00', '475', '12-20 12:00')},
 {'b': 'OJ-3', 'prev': prev('Western Carnation', 'CPO', 17500.75, 'JM Baxi', '12-19 12:00', SD + ': OUT 12:00 on 19 Dec · pilot Omesh · ' + D + ': 11,299 MT in 24 h — 16,910 off, 590 left at 07:00'),
  'now': None, 'next': {'n': 'Niseko Galaxy', 'rank': '', 'c': 'CPO / PFAD', 'q': 20000, 'u': 'MT', 'ag': 'Atlantic Shg', 'how': SD + ': IN 10:00 (pilot\'s hour) · pilot Sachin — alongside about 12:30 on 19 Dec, est · ' + L + ': "B\'TODAY" at OJ-3 · "OJ 1,3,7"'}},
 {'b': 'OJ-4', 'prev': prev('Woojin Kelly', 'Chemicals', 7110, 'GAC Shg', '12-19 10:00', SD + ': OUT 10:00 on 19 Dec · pilot Pankaj · ' + D + ': made fast 12:30, commenced 14:40 on 18 Dec — 7,010 MT off, 100 left at 07:00'),
  'now': None, 'next': {'n': 'Tong Young', 'rank': '', 'c': 'Chemicals', 'q': 6885.18, 'u': 'MT', 'ag': 'JM Baxi', 'how': SD + ': IN 11:00 (pilot\'s hour) · pilot Pankaj — alongside about 13:00 on 19 Dec, est · ' + L + ': "B\'TODAY" at OJ-4 · "OJ 2,3,4"'}},
 {'b': 'OJ-5', 'prev': prev('Volga', 'Chemicals', 7482.81, 'Victory Shg', '12-17 17:40', 'DPR 18.12: COMPLETED 15:12, left the berth 17:40 on 17 Dec — 7,482 MT'),
  'now': now('Rawan', 'Chemicals', 23990, 182.8, '12-17 21:00', 'Nexwave', D + ': 13,488 MT in 24 h — 14,827 loaded, 9,163 left · ' + L + ': norm 200 · ETC 23 Dec 00:57', '200', '12-23 00:57', ie='EXP')},
 {'b': 'OJ-6', 'prev': prev('Diwakar', 'HSD + MS', 31877, 'Victory Shg', '12-18 03:30', 'DPR 18.12: COMPLETED 23:30 on 17 Dec, left the berth 03:30 on 18 Dec — 31,877 MT'),
  'now': now('Dawn Madurai', 'Naphtha + ATF', 10419, 183.26, '12-19 08:15', 'Malara', SD + ': IN 05:45 · pilot Pankaj (with Nikhil) · "FLOOD" — alongside about 08:15 on 19 Dec, est · ' + L + ': "B\'TODAY" at OJ-6 · naphtha 5,419 MT in, ATF 5,000 MT out · reported 04:00 on 19 Dec · rank X in the 24H column', est=True, ie='I/E')},
 {'b': 'OJ-7', 'prev': prev('Western Carnation', 'CPO', 17500.75, 'JM Baxi', '12-18 04:30', 'DPR 18.12: left OJ-7 04:30 on 18 Dec for OJ-3 (shifted so that the LPG carrier gets OJ-7)'),
  'now': now('ES Peace (LPG/C)', 'Propane', 22000, 225.27, '12-18 06:12', 'Interocean', D + ': 19,723 MT in 24 h — 2,277 left at 07:00 · ' + L + ': norm 500 · ETC 20 Dec 08:12', '500', '12-20 08:12'),
  'out': '12-19 18:30', 'outBy': SA + ': OUT 18:30 on 19 Dec · pilot Mittal', 'next': nxt('Rigel', SA + ': IN on completion · pilot Mittal · "FLOOD"')},
]
names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {b['next']['n'].replace(' (LPG/C)', '').upper() for b in BER if b.get('next')}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
print('OJ wait after', len(ow), 'eta', len(oe))
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q("The signal sheets of 19 Dec: OJ-3 Western Carnation OUT 12:00 → NISEKO GALAXY (about 12:30) · OJ-4 Woojin Kelly OUT 10:00 → TONG YOUNG (about 13:00) · OJ-6 DAWN MADURAI in from 05:45 · OJ-7 ES Peace OUT 18:30 → RIGEL · OJ-1 Kruibeke, OJ-2 NCC Maha and OJ-5 Rawan stay · waiting and expected lines from list 19.12")
  + "',src:'DPA berthing list 19.12.26 · DPR 19.12 (0700) · HM signal 19 Dec day sheet (disp 0610, 0700, 0900) and afternoon sheet (disp 1155) · programme 19.12',asOf:'12-19 12:17',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT') if r[3].upper() != 'NIL']; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [{'b': 'TT-1', 'n': 'Castillo de Malpica', 'c': 'Coal', 'q': 50000, 'u': 'MT', 'ie': 'IMP', 'loa': 258.9, 'f': '12-18 22:06', 'ag': 'Atlantic Shg', 'prev': 'vacant before her', 'next': 'nobody named', 'note': D + ': MADE FAST 22:06 on 18 Dec, commenced 01:10 on 19 Dec · 3,929 MT off by 07:00; 46,071 left (the list prints 66,000 MT) · programme 19.12 had her for TT-03 — the DPR and list 19.12 print TT-1.'}]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPA berthing list 19.12.26 and DPR 19.12: CASTILLO DE MALPICA (coal) at TT-1 since 22:06 on 18 Dec · TT-2, 3 and 4 vacant · due: Marine (coal 82,762 MT, 18:00 on 19 Dec), Star Altair (coal, 20 Dec), Star Norita (petcoke, 21 Dec)") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.rep("const UPDATED='18 Dec 2026 · 17:17 IST';", "const UPDATED='19 Dec 2026 · 12:28 IST';")
B.save(); print('saved 141d')
