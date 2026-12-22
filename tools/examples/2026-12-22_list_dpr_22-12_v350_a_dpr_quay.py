#!/usr/bin/env python3
# apply147a — v350 part 1 (Mihir 22 Dec 09:58, no text, BEFORE the meeting of 22 Dec): DPR 22.12 (0700) into the DPR table and the midstream work,
# then the quay from DPR 22.12, list 22.12 (at-berth sheet) and the later issues of the evening signal sheet of 21 Dec. On the untrimmed v349.
# The list and the DPR came as sheet TEXT (.xlsx.txt), not as xlsx: in37/*.json were built from the text in the shape tools/parse_xlsx.py gives.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 22.12'); q = B.q
BASE = DT.datetime(2026, 12, 22, 7, 0)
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
exec(open('/home/claude/work/seg147_dpr.py').read())
n = B.s.count('<i>DPR</i><b>21.12</b>'); assert n >= 1; B.s = B.s.replace('<i>DPR</i><b>21.12</b>', '<i>DPR</i><b>22.12</b>')

D = 'DPR 22.12'; L = 'LIST 22.12'; P = 'PROGRAMME 22.12'; SE = 'HM SIGNAL 21 Dec evening sheet (disp 16:50, 19:50)'; SD = 'HM SIGNAL 22 Dec day sheet (disp 06:40)'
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

vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [("t:'12-25 09:00',lt:'12-25 18:51',est:1,", "t:'12-25 06:05',lt:'12-25 18:51',est:1,")], D + ": 6,517 CBM (2,725 pieces) in 24 h on 12 hooks; 9,415 off, 19,301 left → done about 06:05 on 25 Dec at this rate. " + L + ": norm 5,750 · ETC 25 Dec 18:51.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [("t:'12-24 11:35',lt:'12-24 09:21',est:1,", "t:'12-24 13:20',lt:'12-24 09:21',est:1,")], D + ": 4,132 MT in 24 h on 12 hooks; 16,650 loaded, 9,350 left → done about 13:20 on 24 Dec at this rate. " + L + ": ETC 24 Dec 09:21.")
vrow("{b:'3',n:'Kadhim',", "slot:'SPACE'", [("t:'12-22 06:00',lt:'12-21 14:51',est:1,", "t:'12-22 18:00',lt:'12-21 14:51',est:1,")], D + ": STILL AT CJ-3 at 07:00 on 22 Dec — 1,149 MT in 24 h on 3 hooks; 1,318 loaded, 1,430 left. " + L + ": her berth is printed \"[3]\", in brackets, as for a vessel that is to leave. " + P + ": \"shifting to OTB at agent's a/c\". She is not on the day sheet of 22 Dec (disp 06:40): no hour anywhere — the end of the programme day is the board's guess.")
vrow("{b:'4',n:'V Pacific',", "f:'12-20 22:45'", [], D + ": 5,012 MT in 24 h on 12 hooks; 9,193 loaded, 33,607 left. " + L + ": already printed at berth 14 · 125¾–140¾ · \"SR. NO. 07\" · remark \"S1,W1 - 22 1/4 - 30 1/2, S2 - 21 3/4 - 30\". She is not on the day sheet yet — she shifts behind TB Pisces this evening.")
vrow("{b:'14',n:'V Pacific',", "f:'12-22 20:15'", [("t:'12-29 21:00',lt:'12-29 03:36',est:1,", "t:'12-29 03:30',lt:'12-29 03:36',est:1,")], D + ": at her DPR rate of 5,012 a day the 33,607 MT left at 07:00 on 22 Dec end, with the shift, about 03:30 on 29 Dec — the list ETC (29 Dec 03:36) says the same.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-22 20:00',lt:'12-23 19:50',est:1,", "t:'12-23 19:50',lt:'12-23 19:50',est:1,")], D + ": RICE 4,539 MT in 24 h on 11 hooks; 25,890 loaded, 1,110 left — the rice is done by about 13:00 on 22 Dec. PROJECT CARGO commenced 13:25 on 21 Dec — 8 units, 190 MT loaded, 1,810 MT LEFT. That is why she was not declared on 21 Dec: the board had counted her rice alone. " + L + ": \"RICE IN BAGS/ PROJECT · 27981+1957\" · ETC 23 Dec 19:50 — the board takes the list hour; it is after 18:00 on 23 Dec, so by the team's rule (0H, question 6) she is not declared today either.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [("{b:'6',n:'Yasa Mimosa',p:[40,48],", "{b:'6',n:'Yasa Mimosa',nm:8050,p:[40,48],"), ("f:'12-22 02:15',t:'12-27 02:00',est:1,", "f:'12-22 02:15',t:'12-26 12:35',")], D + ": MADE FAST 02:15, commenced 06:45 on 22 Dec — the board's hour held to the minute · 100 MT off by 07:00; 34,900 left. " + L + ": GOV · norm 8,050 · ETC 26 Dec 12:35 — taken as printed. " + SE + ": IN on completion · \"ETA\" · pilot Verma.")
vrow("{b:'7',n:'Manali',", "cat:'24H'", [("t:'12-21 23:50',", "t:'12-22 01:05',lt:'12-21 23:50',")], D + ": COMPLETED 22:45 on 21 Dec, LEFT THE BERTH 01:05 on 22 Dec — 14,952 MT, 13,002 of it in the last 24 h on 9 hooks. She finished inside her 24 hours and left 75 minutes after the signal hour. " + SE + ": OUT 23:50 \"RT\" · pilot Mittal (Verma struck out). " + L + " (OTB sheet): re-anchored 03:40 on 22 Dec, waiting for port clearance.")
vrow("{b:'7',n:'Amalfi',", "cat:'SAAGAR'", [("{b:'7',n:'Amalfi',p:[49,57],", "{b:'7',n:'Amalfi',nm:21850,p:[49,57],"), ("f:'12-22 01:45',t:'12-26 02:00',est:1,", "f:'12-22 01:45',t:'12-25 09:12',")], D + ": at OTB 20:06 on 21 Dec, MADE FAST 01:45, commenced 02:40 on 22 Dec — the board's hour held to the minute · 2,633 MT off at the berth by 07:00 on 3 hooks; with 1,923 MT lightened at midstream (stopped 19:30 on 21 Dec) 4,556 are off, 67,879 left. " + L + ": SAAGAR · 49–57 · 70,512 MT for the berth (total 72,435) · norm 21,850 · ETC 25 Dec 09:12 — taken as printed. " + SE + ": IN 23:15 (first \"o/c\", then 23:00) · pilot Karan.")
vrow("{b:'8',n:'Alisios',", "cat:'HP'", [("t:'12-23 03:14',", "t:'12-23 09:35',lt:'12-23 03:14',est:1,")], D + ": 35,164 MT in 24 h on 15 hooks — under her 41,500; 43,864 off, 38,975 left → done about 09:35 on 23 Dec at this rate. " + L + ": HP · ETC 23 Dec 03:14. Either hour is inside the window of today's meeting (22 Dec 18:00 → 23 Dec 18:00).")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("t:'12-26 03:00',lt:'12-22 10:52',est:1,", "t:'12-25 16:30',lt:'12-22 10:52',est:1,")], D + ": 3,936 MT in 24 h on 12 hooks; 11,589 loaded, 13,376 left → done about 16:30 on 25 Dec at this rate.")
vrow("{b:'10',n:'Rider',", "cat:'PPP'", [("t:'12-25 02:00',lt:'12-22 05:31',est:1,", "t:'12-30 12:00',lt:'12-22 05:31',est:1,")], D + ": 1,024 MT in her first full day on 6 hooks; 1,099 loaded, 8,401 left → at this rate about 30 Dec — far slower than the 2,500 a day the board had assumed. " + L + ": GFPL · norm 7,000 · ETC 22 Dec 05:31, already past.")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", [("t:'12-22 20:00',est:1,", "t:'12-23 23:00',est:1,")], D + ": 10 units, 244 MT in 24 h on 6 hooks; 19 units, 830 MT loaded; 406 MT LEFT → about 23:00 on 23 Dec at this rate — after 18:00, so by the team's rule not declared today either (it would be the fourth day). The cargo is more than the 18 piles in her description: 19 units are on board and 406 MT are still to come. " + L + ": PROJECT/STEEL · no ETC printed.")
vrow("{b:'14',n:'TB Pisces (salt, next call)',", "cat:'HP'", [("f:'12-21 08:45',t:'12-22 17:00',", "f:'12-21 08:50',t:'12-22 17:00',lt:'12-22 16:54',")], D + ": MADE FAST 08:50, commenced 10:20 on 21 Dec · 38,628 MT loaded by 07:00 on 22 Dec on 15 hooks — about 1,870 an hour; 13,372 left → loading done about 14:10. " + L + ": HP · ETC 22 Dec 16:54. " + P + ": OUT 17:00.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [("t:'12-23 14:15',lt:'12-23 13:46',est:1,", "t:'12-23 08:30',lt:'12-23 13:46',est:1,")], D + ": 4,549 MT in 24 h on 12 hooks; 13,794 loaded, 4,827 left → done about 08:30 on 23 Dec at this rate. " + L + ": ETC 23 Dec 13:46. Either hour is inside the window of today's meeting.")
vrow("{b:'15A',n:'Pioneer Harmony',", "f:'12-20 13:30'", [("t:'12-21 19:00',lt:'12-21 15:30',", "t:'12-21 19:10',lt:'12-21 15:30',")], D + ": COMPLETED 13:30, LEFT THE BERTH 19:10 on 21 Dec — 25,030 MT.")
vrow("{b:'15A',n:'Spica Eternity',", "cat:'SAAGAR'", [("f:'12-21 21:00',t:'12-24 14:00',est:1,", "f:'12-21 21:24',t:'12-25 18:14',lt:'12-25 18:14',est:1,")], D + ": at OTB 18:18, MADE FAST 21:24, commenced 23:15 on 21 Dec · 1,420 CBM (9,866 pieces) off by 07:00 on 4 hooks; with the 20,840 CBM done at midstream 22,260 are off, 13,720 CBM LEFT. " + L + ": SAAGAR · 15,140 CBM for the berth · norm 4,000 · ETC 25 Dec 18:14 — taken as printed until a full day's rate is seen.")
vrow("{b:'16',n:'El Matador',", "f:'12-21 00:18'", [("t:'12-29 02:00',est:1,", "t:'12-27 17:45',est:1,")], D + ": 5,710 MT in 24 h on 12 hooks; 20,890 loaded, 31,110 left → done about 17:45 on 27 Dec at this rate. " + L + ": norm 2,875 · ETC 5 Jan.")
vrow("{b:'4',n:'Darya Tiana',", "cat:'GOV'", [], L + ": on the at-berth sheet — 4 · 21¼–30 · \"B'TODAY GOV (25K)\" · norm 25,000. She berths behind V Pacific's shift this evening; not on the day sheet yet.")
B.save(); print('saved 147a')
