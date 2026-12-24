#!/usr/bin/env python3
# apply151a — v354 part 1 (Mihir 24 Dec 11:46, meeting day; papers came after 11:00): DPR 24.12 (0700) into the DPR table and the midstream work,
# then the quay from DPR 24.12, the at-berth sheet of list 24.12 and the signal sheets. On the untrimmed v353.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 24.12'); q = B.q
BASE = DT.datetime(2026, 12, 24, 7, 0)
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
exec(open('/home/claude/work/seg151_dpr.py').read())
n = B.s.count('<i>DPR</i><b>23.12</b>'); assert n >= 1; B.s = B.s.replace('<i>DPR</i><b>23.12</b>', '<i>DPR</i><b>24.12</b>')

D = 'DPR 24.12'; L = 'LIST 24.12'; SE = 'HM SIGNAL 23 Dec evening sheet (disp 14:08, re-issued 18:12 and 20:25)'; SD = 'HM SIGNAL 24 Dec day sheet (disp 06:40, amended 08:35)'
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
NOSIG = " She is on neither day sheet of 24 Dec (disp 06:40, 08:35) — the board has her out with the evening sheet."
vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [("t:'12-24 22:55',lt:'12-25 05:01',est:1,", "t:'12-24 16:20',lt:'12-25 05:01',est:1,")], D + ": 8,680 CBM (3,629 pieces) in 24 h on 12 hooks — a third above her 6,500; 25,339 off, 3,377 CBM left → done about 16:20 on 24 Dec at this rate. " + L + ": 6.5K / 8K · ETC still 25 Dec 05:01. She will be declared at the meeting of 24 Dec.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [], D + ": 3,366 MT in 24 h on 10 hooks; 25,579 loaded, ONLY 421 MT LEFT at 07:00 on 24 Dec → done about 10:00. " + L + ": ETC 24 Dec 09:21." + NOSIG)
vrow("{b:'4',n:'Darya Tiana',", "cat:'GOV'", [], D + ": 19,205 MT in her first full day on 12 hooks — BELOW her 25,000; 20,740 loaded, 39,760 left → about 08:40 on 26 Dec at this rate, if she could finish here. She cannot: the board puts the berth's draught limit at roughly 40,000 to 42,000 MT loaded (its own estimate) — about midday on 25 Dec at this rate. " + L + ": no priority word printed · norm 25,000 · ETC still 25 Dec 13:34.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-24 20:00',lt:'12-23 19:50',est:1,", "t:'12-30 14:00',lt:'12-23 19:50',est:1,"), ("c:'Rice in bags + project cargo',", "c:'Rice in bags / silicon manganese ore + cement bags + project cargo',")], D + ": THREE CARGO LINES NOW — RICE / SILICON MANGANESE ORE 2,187 MT in 24 h; 28,237 loaded, 1,014 left (done today) · CEMENT BAGS 295 units, 350 MT — loaded in the day, none left · PROJECT CARGO 13 units, 243 MT in 24 h; 468 MT loaded, 1,532 MT LEFT. The project cargo sets her pace: at 243 a day it runs to about 30 Dec — the board's hour is that arithmetic, a guess until the pace changes. " + L + ": GENERAL · ETC still 23 Dec 19:50, a day past. NOT expected to be declared at the meeting of 24 Dec.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [("t:'12-24 15:00',lt:'12-26 12:35',est:1,", "t:'12-24 18:00',lt:'12-26 12:35',est:1,")], D + ": 16,751 MT in 24 h on 12 hooks — twice her norm; 31,808 off, 3,192 left → done about 11:35 on 24 Dec. " + L + ": GOV · ETC still 26 Dec 12:35 — two days behind her real pace." + NOSIG)
vrow("{b:'7',n:'Amalfi',", "cat:'SAAGAR'", [("t:'12-24 18:30',lt:'12-25 09:12',est:1,", "t:'12-24 19:50',lt:'12-25 09:12',est:1,")], D + ": 26,421 MT in 24 h on 12 hooks; 58,344 off, 14,091 left → done about 19:50 on 24 Dec at this rate. " + L + ": SAAGAR · ETC 25 Dec 09:12. She will be declared at the meeting of 24 Dec.")
vrow("{b:'8',n:'Alisios',", "cat:'HP'", [("t:'12-23 17:45',lt:'12-23 03:14',", "t:'12-24 01:05',lt:'12-23 03:14',")], D + ": COMPLETED 14:55 on 23 Dec — 82,839 MT, 12,939 of it in the last day; \"LB 0105 HRS\" — left the berth 01:05 on 24 Dec, seven hours after the signal hour (17:45). The DPR prints the same \"LB 0105\" against Kashi at OJ-6 — one of the two may be a slip; taken as printed.")
vrow("{b:'8',n:'Vishva Vijay',", "cat:'COASTAL'", [("f:'12-24 01:30',t:'12-27 01:30',est:1,", "f:'12-24 04:06',t:'12-27 02:15',")], D + ": at OTB 20:12 on 23 Dec, MADE FAST 04:06, commenced 04:55 on 24 Dec · 4,910 MT off at the berth by 07:00 on 4 hooks; with 2,500 MT discharged at midstream on 23 Dec, 7,410 off and 66,084 left. " + L + ": COASTAL · \"CSTL (25K)\" · 70,994 MT for the berth (total 73,494) · norm 25,000 · ETC 27 Dec 02:15 — taken as printed. " + SE + ": IN \"o/c\" · pilot Verma, his second job; sixth in the night's order.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("t:'12-25 21:20',lt:'12-22 10:52',est:1,", "t:'12-25 19:05',lt:'12-22 10:52',est:1,")], D + ": 3,858 MT in 24 h on 12 hooks; 19,164 loaded, 5,801 left → done about 19:05 on 25 Dec at this rate.")
vrow("{b:'10',n:'Rider',", "cat:'PPP'", [("t:'12-28 02:00',lt:'12-22 05:31',est:1,", "t:'12-27 02:25',lt:'12-22 05:31',est:1,")], D + ": 1,825 MT in 24 h on 6 hooks; 4,375 loaded, 5,125 left → about 02:25 on 27 Dec at this rate.")
vrow("{b:'13',n:'Nesreena',", "cat:'STL'", [], D + ": 302 units, 3,002 MT in her first full day on 12 hooks — just above her 2,875; 3,112 MT loaded, 1,505 units / 8,977 MT left → about 06:45 on 27 Dec at this rate. " + L + ": ETC 27 Dec 10:00.")
vrow("{b:'14',n:'V Pacific',", "f:'12-22 23:30'", [("t:'12-29 09:20',lt:'12-29 03:36',est:1,", "t:'12-29 19:55',lt:'12-29 03:36',est:1,")], D + ": 4,674 MT in 24 h on 12 hooks; 16,916 loaded, 25,884 left → about 19:55 on 29 Dec at this rate. " + L + ": \"SR. NO. 07\" · ETC 29 Dec 03:36.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [("t:'12-23 20:30',lt:'12-23 13:46',", "t:'12-23 20:44',lt:'12-23 13:46',")], D + ": COMPLETED 17:10, LEFT THE BERTH 20:44 on 23 Dec — 18,350 MT loaded (18,621 on the list), 1,053 of it in the last day. " + SE + ": the move was re-written from OUT to SHIFT at 20:30 — she went to OTB.")
vrow("{b:'15',n:'Orient Glory',", "cat:'BIT'", [("f:'12-23 22:45',t:'12-28 14:00',est:1,", "f:'12-23 22:54',t:'12-28 16:34',")], D + ": work at midstream stopped 14:45, at OTB 21:35, MADE FAST 22:54 on 23 Dec, commenced 00:20 on 24 Dec · 5,216 pieces / 1,661 CBM off at the berth by 07:00 on 4 hooks; with 1,911 CBM discharged at midstream, 3,572 off and 28,583 CBM left. " + L + ": BITUMEN · 30,244 CBM for the berth (total 32,155) · norm 6,500 · ETC 28 Dec 16:34 — taken as printed.")
vrow("{b:'15A',n:'Spica Eternity',", "cat:'SAAGAR'", [("t:'12-25 18:05',lt:'12-25 23:31',est:1,", "t:'12-25 10:25',lt:'12-25 23:31',est:1,")], D + ": 4,552 CBM (28,633 pieces) in 24 h on 12 hooks — above her 4,000; 30,776 off, 5,204 CBM left → done about 10:25 on 25 Dec at this rate. " + L + ": SAAGAR · ETC 25 Dec 23:31. By the rate she ends well inside the window of the meeting of 24 Dec — the board expects her to be declared.")
vrow("{b:'16',n:'El Matador',", "f:'12-21 00:18'", [("t:'12-26 20:10',est:1,", "t:'12-26 17:00',est:1,")], D + ": 7,102 MT in 24 h on 11 hooks; 34,830 loaded, 17,170 left → done about 17:00 on 26 Dec at this rate. " + L + ": ETC printed 5 Jan 2027.")
B.save(); print('saved 151a')
