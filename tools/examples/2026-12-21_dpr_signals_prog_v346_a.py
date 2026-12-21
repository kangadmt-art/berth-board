#!/usr/bin/env python3
# apply143a — v346 part 1 (Mihir 21 Dec 11:33, no text, BEFORE the meeting of 21 Dec): DPR 21.12 (0700; the DPR of 20 Dec did not come) into the DPR table and the midstream work,
# then the quay from DPR 21.12, the five signal sheets of 20–21 Dec and PROGRAMME 21.12 (meeting of 20 Dec). On the untrimmed v345.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 21.12'); q = B.q
BASE = DT.datetime(2026, 12, 21, 7, 0)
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
exec(open('/home/claude/work/seg143_dpr.py').read())
n = B.s.count('<i>DPR</i><b>19.12</b>'); assert n >= 1; B.s = B.s.replace('<i>DPR</i><b>19.12</b>', '<i>DPR</i><b>21.12</b>')

D = 'DPR 21.12'; L = 'LIST 21.12'; P = 'PROGRAMME 21.12'
S1 = 'HM SIGNAL 20 Dec day sheet (disp 06:20, 07:48)'; S2 = 'HM SIGNAL 20 Dec second day sheet (disp 09:58, 10:30, 13:05, 15:50)'; S3 = 'HM SIGNAL 20 Dec evening sheet (disp 17:25, 17:42, 18:12)'; S4 = 'HM SIGNAL 21 Dec day sheet (disp 22:25 on 20 Dec, 00:50, 06:25)'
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
def vdel(prefix, must):
    a, b = find(prefix, must); B.s = B.s[:a] + B.s[b + 1:]
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None, slot=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%s%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("slot:'%s'," % slot) if slot else '', ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

vrow("{b:'1',n:'New Faith',", "f:'12-15 15:00'", [("t:'12-20 14:00',", "t:'12-20 14:15',")], D + ": COMPLETED 13:00, LEFT THE BERTH 14:15 on 20 Dec — 29,300 MT. The programme hour (14:00) held. " + S2 + ": OUT 14:00 \"RT\" · pilot Bali.")
vdel("{b:'1',n:'Team Bravo',", "f:'12-20 16:30'")   # the shift to CJ-1 printed on programme 20.12 was not carried out
vrow("{b:'16',n:'Team Bravo',", "f:'12-17 10:12'", [("t:'12-20 14:30',est:1,", "t:'12-20 20:18',")], D + ": COMPLETED 17:30, LEFT THE BERTH 20:18 on 20 Dec AT CJ-16 — 20,722 CBM, 23,832 pieces (3,414 CBM in the last 24 h). THE SHIFT TO CJ-1 PRINTED ON PROGRAMME 20.12 WAS NOT CARRIED OUT: she finished where she lay, and CJ-1 went to Zhe Hai 1. " + S3 + ": OUT 20:00 · 175–188 → OTB · pilot Mittal. " + P + ": OUT 20 DEC 20:00.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 18:00'", [("p:[8.25,15.75],", "p:[8.75,16.25],"), ("f:'12-19 18:00',t:'12-25 02:00',est:1,", "f:'12-19 17:24',t:'12-24 11:35',lt:'12-24 09:21',est:1,")], D + ": 4,224 MT in 24 h on 12 hooks; 12,518 loaded, 13,482 left → done about 11:35 on 24 Dec at this rate. " + L + ": GENERAL · 8¾–16¼ · made fast 17:24 on 19 Dec · norm 4,025 · ETC 24 Dec 09:21.")
vrow("{b:'4',n:'Yara J (next call)',", "f:'12-17 11:12'", [("t:'12-20 12:21',", "t:'12-20 21:20',lt:'12-20 12:21',")], D + ": COMPLETED 18:15, LEFT THE BERTH 21:20 on 20 Dec — 30,900 MT of rice and 1,100 MT of wheat flour. NINE HOURS after the hour printed on programme 20.12 (12:21): the berth behind her moved with it. " + S3 + ": OUT 21:30 (20:30 struck out) · pilot Karan.")
vrow("{b:'7',n:'V Pacific',", "f:'12-19 19:45'", [("f:'12-19 19:45',t:'12-20 12:45',est:1,", "f:'12-19 19:42',t:'12-20 22:00',")], D + ": work stopped 20:00, LEFT THE BERTH 22:00 on 20 Dec, shifted to CJ-4 — 565 MT loaded at CJ-7 in a day. " + L + ": made fast 19:42, commenced 23:05 on 19 Dec. " + S3 + ": SHIFT 21:30 · 52–58¼ → 21¾–30½ · pilot Mittal.")
vrow("{b:'4',n:'V Pacific',", "f:'12-20 14:45'", [("f:'12-20 14:45',t:'12-30 14:00',est:1,", "f:'12-20 22:45',t:'12-29 15:00',lt:'12-29 03:36',est:1,")], D + ": RE-MADE FAST 22:45 on 20 Dec, re-commenced 00:50 on 21 Dec · 3,616 MT in the 24 h (a shift day), 4,181 loaded, 38,619 left → at her norm of 4,629 about 29 Dec. " + L + ": \"SR. NO. 07\" · norm 4,629 (4,025 + 15 %) · ETC 29 Dec 03:36.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-22 03:20',est:1,", "t:'12-22 09:45',lt:'12-23 19:50',est:1,")], D + ": 5,073 MT in 24 h on 11 hooks; 21,351 loaded, 5,649 LEFT → done about 09:45 on 22 Dec at this rate — inside the window of today's meeting. " + L + ": GENERAL · ETC 23 Dec 19:50.")
vrow("{b:'6',n:'Star Unity',", "slot:'SPACE'", [("t:'12-21 08:30',lt:'12-19 15:04',est:1,", "t:'12-21 03:40',lt:'12-19 15:04',")], D + ": COMPLETED 01:30, LEFT THE BERTH 03:40 on 21 Dec — 40,296 MT. " + P + ": OUT 21 DEC 02:00 · \"NIGHT SAILING\" — nobody printed behind her; CJ-6 has stood empty since. " + S3 + ": OUT 02:00 · 40½–48¾ → OTB · pilot Karan.")
vrow("{b:'7',n:'Manali',", "cat:'24H'", [("p:[52,57.75],", "p:[51.25,57],"), ("f:'12-20 15:15',t:'12-21 15:15',est:1,", "f:'12-20 23:50',t:'12-22 03:00',lt:'12-21 23:50',est:1,")], D + ": MADE FAST 23:50 on 20 Dec, commenced 04:10 on 21 Dec · 1,950 MT off by 07:00 (three hours, 3 hooks); 13,002 left → at that pace about 03:00 on 22 Dec, est. " + L + ": 24 HRS · 51¼–57 · ETC 21 Dec 23:50 (her 24 hours). " + S3 + ": IN on completion · OTB → 51¼–57 · pilot Karan, behind V Pacific's shift. She berthed 8½ hours later than the board had put her — Yara J sailed nine hours late and V Pacific's shift waited for it.")
vrow("{b:'8',n:'El Matador',", "f:'12-18 09:05'", [("t:'12-30 06:00',est:1,", "t:'12-20 22:50',")], D + ": work stopped 21:00, LEFT THE BERTH 22:50 on 20 Dec — SHIFTED TO CJ-16 · 10,159 MT loaded at CJ-8. " + P + ": \"NIGHT SHIFTING FROM CJ-08. PORT C[ONVENIENCE]\" — CJ-8 is cleared for Alisios, \"HP (41.5K)\". " + S3 + ": SHIFT · 59¼–68 → 173½–188 · pilot G. Raj.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("t:'12-26 01:00',lt:'12-22 10:52',est:1,", "t:'12-26 03:00',lt:'12-22 10:52',est:1,")], D + ": 3,584 MT in 24 h on 12 hooks; 7,653 loaded, 17,312 left → done about 03:00 on 26 Dec at this rate. " + L + ": GFPL · norm 7,000 · ETC 22 Dec 10:52 — the board keeps the DPR rate.")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", [("t:'12-20 19:00',est:1,", "t:'12-22 02:00',est:1,")], D + ": commenced 11:50 on 20 Dec — eighteen hours after she made fast · 9 piles (586 MT) loaded by 07:00 on 21 Dec, 9 piles (650 MT) LEFT → at that pace about 02:00 on 22 Dec, est. " + L + ": PROJECT/STEEL · made fast 17:15 on 19 Dec · no ETC printed. " + P + ": not printed outward — she was rightly not declared on 20 Dec.")
vrow("{b:'14',n:'Erna Oldendorff',", "f:'12-13 19:30'", [("t:'12-20 19:00',est:1,", "t:'12-21 06:30',")], D + ": COMPLETED 03:15, LEFT THE BERTH 06:30 on 21 Dec — 34,424 CBM, 267,663 pieces. She took 44 hours over the 4,909 CBM that were left at 07:00 on 19 Dec: the last of a log cargo goes far slower than the DPR rate. " + P + ": OUT 21 DEC 09:00 → TB PISCES \"HP (41.5K)\". " + S4 + ": OUT 06:15 \"RT\" · 126¾–140¾ → OTB · pilot Deepak.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [("f:'12-19 07:30',t:'12-23 18:30',est:1,", "f:'12-19 08:15',t:'12-23 14:15',lt:'12-23 13:46',est:1,")], D + ": 4,075 MT in 24 h on 12 hooks; 9,245 loaded, 9,376 left → done about 14:15 on 23 Dec at this rate. " + L + ": \"SR. NO. 07\" · made fast 08:15 on 19 Dec · norm 3,306 · ETC 23 Dec 13:46 — the two agree.")
vrow("{b:'15A',n:'Seagautam (next call)',", "cat:'COASTAL'", [("t:'12-20 10:30',est:1,", "t:'12-20 10:45',")], D + " (sailing table): LEFT CJ-15A at 10:45 on 20 Dec — fifteen minutes from the board's estimate. " + S1 + ": OUT 10:00 · 163–168½ → OTB · pilot Bali · \"SPEED 7.0 KTS\". Her made-fast hour stays an estimate (the DPR of 20 Dec did not come).")
vrow("{b:'16',n:'Pioneer Harmony',", "cat:'GOV'", [("{b:'16',n:'Pioneer Harmony',nm:25000,p:[176.5,188],", "{b:'15A',n:'Pioneer Harmony',nm:25000,p:[162.5,171.25],"), ("f:'12-20 17:00',t:'12-21 17:00',est:1,", "f:'12-20 13:30',t:'12-21 17:30',lt:'12-21 15:30',"), ("CJ-16 cleared for her by shifting Team Bravo", "printed for CJ-16, berthed at CJ-15A")],
     D + ": SHE BERTHED AT CJ-15A, NOT CJ-16 — made fast 13:30, commenced 15:15 on 20 Dec · 22,600 MT loaded by 07:00 on 21 Dec (under 16 hours, 14 hooks), 2,430 left. " + S1 + " / " + S2 + ": IN 10:30 · OTB → 161¾–170¼, re-written 162½–171¼ · pilot Deepak — behind Sea Gautam (out 10:45); Team Bravo was left at CJ-16. " + L + ": GOV · [15A] · \"GOV (25K)\" · ETC 21 Dec 15:30. " + P + ": OUT 21 DEC 17:30 → SPICA ETERNITY \"SGR\".")
vrow("{b:'15A',n:'African Pheasant',", "f:'12-17 07:36'", [], "The DPR of 20 Dec did not come — her completion hour and last day's figures are not on record; the signal hour (out 22:00 on 19 Dec) stands.")

NEWV = [
 V('1', 'Zhe Hai 1', (0, 7.75), 'Timber logs', 28716, 'CBM', '8K', '12-20 17:00', '12-25 09:00', D + ": MADE FAST 17:00, commenced 20:00 on 20 Dec · 2,898 CBM (1,212 pieces) off by 07:00 on 21 Dec in eleven hours on 8 hooks — a rate of about 6,300 a day; 25,818 CBM left → about 09:00 on 25 Dec, est. " + S2 + ": IN on completion · OTB → 7¾ N · pilot Bali, behind New Faith (out 14:15). NOT ON PROGRAMME 20.12 — that printed Team Bravo's shift into CJ-1; the shift was dropped on the day and the berth given to her. " + L + ": line \"6.5K / 8K\" · norm printed 5,750 (5,000 + 15 %) · ETC 25 Dec 18:51 · agent Synergy.", nm=5750, via='6.5K line — alone on it; berthed on the day sheet of 20 Dec behind New Faith, not on a programme', lt='12-25 18:51'),
 V('3', 'Kadhim', (17.25, 20.75), 'Rice in bags', 2748, 'MT', 'GEN', '12-20 17:45', '12-22 12:00', D + ": MADE FAST 17:45 on 20 Dec, commenced 00:35 on 21 Dec · gearless · 169 MT loaded by 07:00 on 2 hooks; 2,579 left — her hour out is a guess. " + S2 + ": IN on completion · OTB → 17¼–20¾ · pilot Bali. NOT ON A PROGRAMME: an 80 m vessel in the gap between Marina L and V Pacific. " + L + ": line \"OTHERS\" · CJ-3 · norm 3,450 · ETC 21 Dec 14:51 · agent Nexwave.", via='"OTHERS" on the list — a short vessel in the CJ-3 gap, outside the priority lines; berthed on the day sheet of 20 Dec', lt='12-21 14:51', slot='SPACE'),
 V('8', 'Alisios', (58, 67.75), 'Coal', 82839, 'MT', 'HP', '12-21 01:20', '12-23 03:14', D + ": MADE FAST 01:20, commenced 03:20 on 21 Dec · 8,700 MT off by 07:00 (under four hours, 5 hooks); 74,139 left. " + P + ": IN at CJ-8 · 58–67¾ · \"HP (41.5K)\" · \"NIGHT BERTHING\" — El Matador is shifted to CJ-16 to clear the berth. " + S3 + ": IN 22:30 · OTB → 58–67¾ · pilot Mittal. " + L + ": HP · norm 41,500 · ETC 23 Dec 03:14 · agent Gautam Freight (the DPR writes GFPL) · she drew 14.1 m on arrival. THE BOARD had said no berth for her in this window at that draught — wrong.", nm=41500, via='HP — 41,500 a day; CJ-8 cleared for her by shifting El Matador to CJ-16', est=False),
 V('10', 'Rider', (79.5, 84.5), 'Rice & sugar in bags', 9500, 'MT', 'PPP', '12-20 18:57', '12-25 02:00', D + ": MADE FAST 18:57, commenced 22:20 on 20 Dec · 75 MT loaded by 07:00 on 4 hooks; 9,425 left → at about 2,500 a day (rule 32) some four days, est. " + P + ": IN at CJ-10 · 79½–84½ · \"GFPL\". " + S3 + ": IN 17:00 · OTB → 79½–84½ · pilot G. Raj. " + L + ": GFPL · norm 7,000 · ETC 22 Dec 05:31 · agent DBC, stevedore GFPL.", via='GFPL berth — "GFPL" on the programme', lt='12-22 05:31'),
 V('14', 'TB Pisces (salt, next call)', (125.75, 140), 'Salt in bulk', 52000, 'MT', 'HP', '12-21 08:45', '12-22 17:30', P + ": IN at CJ-14 · 125¾–140 · \"HP (41.5K)\" · sailing draft 12.7 m — behind Erna Oldendorff. " + S4 + ": IN on completion · OTB → 125¾–140 · pilot Deepak, behind Erna Oldendorff (left 06:30) — alongside about 08:45 on 21 Dec, est. " + D + ": \"BERTHING TODAY\" at 07:00. 52,000 MT at 41,500 a day is thirty hours of loading → about 17:30 on 22 Dec, est — the edge of the window of today's meeting. " + L + ": HP · reported 18:54 on 18 Dec, ready 11:00 on 20 Dec · \"30K/25K. SR NO.7.\" · agent and stevedore Trueblue. SHE WAS NOT IN THE ADVANCE CALL: on the revised list of 19 Dec she was N/A.", nm=41500, via='HP — 41,500 a day; made ready at 11:00 on the meeting day'),
 V('16', 'El Matador', (173.5, 188), 'Rice in bags', 52000, 'MT', 'GEN', '12-21 00:18', '12-29 02:00', D + ": RE-MADE FAST 00:18, re-commenced 01:30 on 21 Dec · 5,021 MT in the 24 h (a shift day), 15,180 loaded, 36,820 left → at about 4,700 a day 29 Dec, est. " + P + ": SHIFT from CJ-8 · 173½–188 · \"NIGHT SHIFTING FROM CJ-08. PORT C[ONVENIENCE]\" — behind Team Bravo (out 20:18 on 20 Dec). " + L + ": GENERAL · CJ-16 · norm 2,875 · ETC 5 Jan 13:10. A bag vessel on the General line at CJ-16, the deepest clean berth.", via="General 3 — shifted from CJ-8 for the port's convenience, to clear CJ-8 for an HP vessel"),
 V('15A', 'Spica Eternity', (161.75, 171.75), 'Pine logs', 35980, 'CBM', 'SAAGAR', '12-21 19:30', '12-24 14:00', P + ": IN at CJ-15A · 161¾–171¾ · \"SGR\" — behind Pioneer Harmony (OUT 17:30 on 21 Dec) → alongside about 19:30 on 21 Dec, est. " + D + ": at midstream 20,840 CBM (149,250 pieces) are off; 15,140 CBM LEFT for the berth → at about 5,500 a day 24 Dec, est. " + L + ": SAAGAR · 15A · \"B'TODAY\" · norm 4,000 · agent DBC. THE ADVANCE CALL had her at CJ-14 behind Erna Oldendorff — right vessel, wrong berth; the engine had said CJ-15A.", nm=4000, via='SAAGAR 1 — "SGR" on programme 21.12'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.rep("Object.assign(LOA,{'Manali':174.7,'Pioneer Harmony':157.03,", "Object.assign(LOA,{'Kadhim':79.99,'Rider':113.12,'Alisios':229.2,'TB Pisces (salt, next call)':190,'Zhe Hai 1':179.9,'Spica Eternity':179.99,'Manali':174.7,'Pioneer Harmony':157.03,")
B.rep("const PROG_SAIL=new Set(['New Faith','Yara J (next call)','African Pheasant',", "const PROG_SAIL=new Set(['Pioneer Harmony','Erna Oldendorff','Star Unity','Team Bravo','New Faith','Yara J (next call)','African Pheasant',")
k = "Object.assign(IE,{'Manali':'IMP','Pioneer Harmony':'EXP','Seagautam (next call)':'EXP'}); // programme 20.12"; assert B.s.count(k) == 1
B.s = B.s.replace(k, k + "\nObject.assign(AG,{'Kadhim':'Nexwave','Rider':'DBC','Alisios':'Gautam Freight','TB Pisces (salt, next call)':'Trueblue','Zhe Hai 1':'Synergy','Spica Eternity':'DBC'});Object.assign(IE,{'Kadhim':'EXP','Rider':'EXP','Alisios':'IMP','TB Pisces (salt, next call)':'EXP','Zhe Hai 1':'IMP','Spica Eternity':'IMP'}); // programme 21.12 / DPR 21.12")
B.save(); print('saved 143a')
