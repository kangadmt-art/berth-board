#!/usr/bin/env python3
# apply149a — v352 part 1 (Mihir 23 Dec 12:25, BEFORE the meeting of 23 Dec): DPR 23.12 (0700) into the DPR table and the midstream work,
# then the quay from DPR 22.12, list 22.12 (at-berth sheet) and the later issues of the evening signal sheet of 21 Dec. On the untrimmed v349.
# The list and the DPR came as sheet TEXT (.xlsx.txt), not as xlsx: in37/*.json were built from the text in the shape tools/parse_xlsx.py gives.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 23.12'); q = B.q
BASE = DT.datetime(2026, 12, 23, 7, 0)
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
exec(open('/home/claude/work/seg149_dpr.py').read())
n = B.s.count('<i>DPR</i><b>22.12</b>'); assert n >= 1; B.s = B.s.replace('<i>DPR</i><b>22.12</b>', '<i>DPR</i><b>23.12</b>')

D = 'DPR 23.12'; L = 'LIST 23.12'; P = 'PROGRAMME 23.12'; SE = 'HM SIGNAL 22 Dec evening sheet (disp 16:18)'; SN = 'HM SIGNAL 22 Dec night amendment sheet (disp 21:30)'; SD = 'HM SIGNAL 23 Dec day sheet (disp 06:30 to 10:55)'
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

vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [("t:'12-25 06:05',lt:'12-25 05:01',est:1,", "t:'12-24 22:55',lt:'12-25 05:01',est:1,")], D + ": 7,244 CBM (3,029 pieces) in 24 h on 12 hooks — above her 6,500; 16,659 off, 12,057 left → done about 22:55 on 24 Dec at this rate. " + L + ": norm 6,500 · ETC 25 Dec 05:01. Either hour is after 18:00 on 24 Dec — not expected to be declared at the meeting of 23 Dec.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [("t:'12-24 13:20',lt:'12-24 09:21',est:1,", "t:'12-23 23:20',lt:'12-24 09:21',est:1,")], D + ": 5,563 MT in 24 h on 13 hooks; 22,213 loaded, 3,787 left → done about 23:20 on 23 Dec at this rate. " + L + ": ETC 24 Dec 09:21. Either hour is inside the window of the meeting of 23 Dec — she will be declared.")
vrow("{b:'3',n:'Kadhim',", "slot:'SPACE'", [("t:'12-22 18:00',lt:'12-21 14:51',est:1,", "t:'12-22 23:50',lt:'12-21 14:51',")], D + ": COMPLETED 21:30, LEFT THE BERTH 23:50 on 22 Dec — 2,131 MT loaded (2,748 MT on the list), 813 of it in the last day. She did not go to the anchorage half-loaded: she finished and sailed. " + SE + ": SHIFT on completion \"RT\" · 17¼–20¾ → OTB · pilot G. Raj.")
vrow("{b:'4',n:'V Pacific',", "f:'12-20 22:45'", [("t:'12-22 18:30',est:1,", "t:'12-22 22:30',")], D + ": work stopped 20:00, LEFT CJ-4 at 22:30 on 22 Dec — shifted to CJ-14. " + SE + ": SHIFT 22:15 · 21¾–30 → 125¾–140¾ · pilot G. Raj.")
vrow("{b:'14',n:'V Pacific',", "f:'12-22 20:15'", [("f:'12-22 20:15',t:'12-29 03:30',lt:'12-29 03:36',est:1,", "f:'12-22 23:30',t:'12-29 09:20',lt:'12-29 03:36',est:1,")], D + ": from CJ-4 — RE-MADE FAST 23:30 on 22 Dec; re-commencement not printed · 3,049 MT in the day of the shift; 12,242 loaded, 30,558 left → at her full-day rate of 5,012 about 09:20 on 29 Dec. " + L + ": \"SR. NO. 07\" · ETC 29 Dec 03:36.")
vrow("{b:'4',n:'Darya Tiana',", "cat:'GOV'", [("f:'12-22 21:00',t:'12-25 06:00',est:1,", "f:'12-23 01:30',t:'12-25 13:34',lt:'12-25 13:34',est:1,")], D + ": MADE FAST 01:30, commenced 03:30 on 23 Dec · 1,535 MT loaded by 07:00 on 4 hooks; 58,965 left. " + L + ": GOV · norm 25,000 · ETC 25 Dec 13:34. THE TEAM (23 Dec), on her 13.53 m sailing draught at this 10.5 m berth: \"She will load as per the permissible draft at berth and balance cargo she will load from CJ 7 to 8.\" So she will leave CJ-4 part-loaded and finish at CJ-7 or 8 — the tonnage and the hour are not known; the list ETC is shown until a shift is printed. " + SN + ": IN on completion · OTB → 21¼–30 · pilot Karan · \"FLOOD\".")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-23 19:50',lt:'12-23 19:50',est:1,", "t:'12-24 20:00',lt:'12-23 19:50',est:1,")], D + ": RICE 2,110 MT in 24 h on 8 hooks; 26,050 loaded, 1,950 LEFT (the total has gone up: 1,110 were left a day ago). PROJECT CARGO: 3 units, 35 MT in 24 h; 11 units, 225 MT loaded; 1,775 MT LEFT. At this pace she is not done by 18:00 on 24 Dec — the board does not expect her to be declared at the meeting of 23 Dec; its hour is a guess. " + L + ": ETC still 23 Dec 19:50.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [("t:'12-26 12:35',", "t:'12-24 15:00',lt:'12-26 12:35',est:1,")], D + ": 14,957 MT in her first full day on 12 hooks — nearly twice her norm of 8,050; 15,057 off, 19,943 left → done about 15:00 on 24 Dec at this rate. " + L + ": GOV · ETC 26 Dec 12:35. By the rate she ends three hours inside the window of the meeting of 23 Dec; by the list two days later.")
vrow("{b:'7',n:'Amalfi',", "cat:'SAAGAR'", [("t:'12-25 09:12',", "t:'12-24 18:30',lt:'12-25 09:12',est:1,")], D + ": 27,367 MT in her first full day on 9 hooks — above her 21,850; 31,923 off, 40,512 left → done about 18:30 on 24 Dec at this rate, half an hour past the window of the meeting of 23 Dec. " + L + ": SAAGAR · ETC 25 Dec 09:12.")
vrow("{b:'8',n:'Alisios',", "cat:'HP'", [], D + ": 26,036 MT in 24 h on 9 hooks; 69,900 off, 12,939 left → about 18:55 on 23 Dec at this rate; the programme has her out at 17:45.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("t:'12-25 16:30',lt:'12-22 10:52',est:1,", "t:'12-25 21:20',lt:'12-22 10:52',est:1,")], D + ": 3,717 MT in 24 h on 12 hooks; 15,306 loaded, 9,659 left → done about 21:20 on 25 Dec at this rate.")
vrow("{b:'10',n:'Rider',", "cat:'PPP'", [("t:'12-30 12:00',lt:'12-22 05:31',est:1,", "t:'12-28 02:00',lt:'12-22 05:31',est:1,")], D + ": 1,451 MT in 24 h on 6 hooks; 2,550 loaded, 6,950 left → about 02:00 on 28 Dec at this rate. " + SN + ": TURN AROUND 01:30 on 23 Dec · 79½–84½ · pilot Karan · \"EBB\".")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", [("t:'12-23 16:30',", "t:'12-23 00:55',")], D + ": COMPLETED 16:50 on 22 Dec, LEFT THE BERTH 00:55 on 23 Dec — 22 units, 1,236 MT; the last 3 units weighed 406 MT. The hour on programme 23.12 (\"23 Dec 16:30\") was the completion hour of 22 Dec with the wrong date: she was finishing on the meeting day itself. " + SN + ": OUT on completion · 113–121 → OTB · pilot Verma.")
vrow("{b:'13',n:'Nesreena',", "cat:'STL'", [("{b:'13',n:'Nesreena',p:[113,124.75],", "{b:'13',n:'Nesreena',nm:2875,p:[113,124.75],"), ("f:'12-23 18:45',t:'12-28 02:00',est:1,", "f:'12-23 03:06',t:'12-27 10:00',")], D + ": MADE FAST 03:06, commenced 06:00 on 23 Dec — fifteen hours before the board's hour, because Topaz Tobol left on the night of 22 Dec · 10 units, 110 MT loaded by 07:00; 1,807 units, 11,979 MT left. " + L + ": PROJECT/STEEL · norm 2,875 · ETC 27 Dec 10:00 — taken as printed. " + SN + ": IN on completion · OTB → 113–124¾ · pilot Verma.")
vrow("{b:'14',n:'TB Pisces (salt, next call)',", "cat:'HP'", [("q:52000,", "q:54200,"), ("t:'12-22 17:00',lt:'12-22 16:54',", "t:'12-22 22:50',lt:'12-22 16:54',")], D + ": COMPLETED 20:00, LEFT THE BERTH 22:50 on 22 Dec — 54,200 MT of salt loaded (52,000 on the list), 15,572 of it in the last day. She finished three hours after her list ETC and left nearly six hours after the programme hour (17:00). " + SE + ": OUT 22:45 · 125¾–140 → OTB · pilot Karan.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [], D + ": 3,503 MT in 24 h on 12 hooks; 17,297 loaded, 1,324 left → done about 16:05 on 23 Dec at this rate — the programme hour (16:00).")
vrow("{b:'15A',n:'Spica Eternity',", "cat:'SAAGAR'", [("t:'12-25 18:14',lt:'12-25 18:14',est:1,", "t:'12-25 18:05',lt:'12-25 23:31',est:1,")], D + ": 3,964 CBM (24,933 pieces) in her first full day on 12 hooks — her norm is 4,000; 26,224 off, 9,756 CBM left → done about 18:05 on 25 Dec at this rate. " + L + ": 16,021 CBM for the berth · ETC 25 Dec 23:31.")
vrow("{b:'16',n:'El Matador',", "f:'12-21 00:18'", [("t:'12-27 17:45',est:1,", "t:'12-26 20:10',est:1,")], D + ": 6,838 MT in 24 h on 12 hooks; 27,728 loaded, 24,272 left → done about 20:10 on 26 Dec at this rate.")
vrow("{b:'8',n:'Vishva Vijay',", "cat:'COASTAL'", [], L + ": on the at-berth sheet — COASTAL · 8 · 58–67¾ · \"B'TODAY CSTL (25K)\". " + D + ": at midstream, \"COMM\" printed but nothing discharged by 07:00 on 23 Dec — she comes to the berth with her full 73,494 MT. Not on a signal sheet yet (the evening sheet of 23 Dec).")
vrow("{b:'15',n:'Orient Glory',", "cat:'BIT'", [("t:'12-28 19:00',est:1,", "t:'12-28 10:00',est:1,")], L + ": on the at-berth sheet — BITUMEN · 15 · \"B'TODAY\". " + D + ": WORKING AT MIDSTREAM since 13:30 on 22 Dec — 4,600 pieces / 1,465 CBM off by 07:00 on 23 Dec on 3 hooks; 30,690 CBM left. With a little more off before she berths, about 29,800 CBM at 6,500 a day → about 10:00 on 28 Dec, est.")
B.save(); print('saved 149a')
