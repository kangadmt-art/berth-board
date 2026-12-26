#!/usr/bin/env python3
# apply158a — v361 part 1 (Mihir 26 Dec 10:59, meeting day, before the meeting): DPR 26.12 (0700) into the DPR table and the midstream work, then the quay from DPR 26.12,
# the at-berth sheet of list 26.12 and the signal sheets (25 Dec evening sheet, last issue; 26 Dec day sheet, disp 08:48 and 10:35). On the untrimmed v360.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 26.12'); q = B.q
BASE = DT.datetime(2026, 12, 26, 7, 0)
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
exec(open('/home/claude/work/seg158_dpr.py').read())
n = B.s.count('<i>DPR</i><b>24.12</b>'); assert n >= 1; B.s = B.s.replace('<i>DPR</i><b>24.12</b>', '<i>DPR</i><b>26.12</b>')

D = 'DPR 26.12'; L = 'LIST 26.12'; SE = 'HM SIGNAL 25 Dec evening sheet, last issue (disp 17:20, 21:00, 21:15; signed 03:20 on 26 Dec)'; SD = 'HM SIGNAL 26 Dec day sheet (disp 08:48, amended 10:35)'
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
vrow("{b:'1',n:'Hasoonlit',", "cat:'8K'", [("f:'12-24 22:45',t:'12-30 06:30',est:1,", "f:'12-24 23:05',t:'12-29 14:00',lt:'12-29 05:04',est:1,")], D + ": 6,197 MT in 24 h on 12 hooks — just under her 6,500; 14,090 loaded, 20,410 left → about 14:00 on 29 Dec at this rate. " + L + ": \"6.5K / 8K\" · MADE FAST 23:05 on 24 Dec, commenced 01:10 on 25 Dec · 27,082 MT for the berth (total 34,616) · norm 6,500 · ETC 29 Dec 05:04.")
vrow("{b:'2',n:'True Mariner',", "cat:'GEN'", [("f:'12-25 10:30',t:'12-26 18:00',est:1,", "f:'12-25 11:50',t:'12-27 06:25',lt:'12-26 14:48',est:1,")], D + ": left Mooring 3 at 11:00, MADE FAST 11:50, commenced 13:20 on 25 Dec · 1,802 MT in the day on 11 hooks; 27,613 loaded, 2,387 MT LEFT at 07:00 on 26 Dec → about 06:25 on 27 Dec at her pace since commencing (2,450 a day), about 21:00 on 26 Dec at her norm. " + L + ": GENERAL · 4,189 MT for the berth (total 30,100) · norm 4,025 · ETC 26 DEC 14:48. She is on neither sheet of 26 Dec yet.")
vrow("{b:'3',n:'Haj Ali',", "cat:'GEN'", [("f:'12-24 18:30',t:'12-27 06:00',est:1,", "f:'12-24 19:35',t:'12-29 05:15',lt:'12-27 19:08',est:1,")], D + ": 2,440 MT in 24 h on 6 hooks — below her 3,450; 2,854 loaded, 7,146 left → about 05:15 on 29 Dec at this rate. " + L + ": GENERAL · MADE FAST 19:35, commenced 23:40 on 24 Dec · norm 3,450 · ETC 27 Dec 19:08.")
vrow("{b:'4',n:'Manami Coral',", "slot:'SPACE'", [("f:'12-24 19:15',t:'12-25 21:30',est:1,", "f:'12-24 19:15',t:'12-25 21:40',est:1,")], D + ": COMPLETED 19:25, LEFT THE BERTH 21:40 on 25 Dec — 638 units / 4,945 MT, 3,134 of it in the last day.")
vrow("{b:'4',n:'Rova',", "slot:'SPACE'", [("f:'12-25 23:00',t:'12-27 06:00',est:1,", "f:'12-25 23:00',t:'12-27 12:00',est:1,")], D + ": MADE FAST 23:00 on 25 Dec, NOT COMMENCED by 07:00 on 26 Dec · 1,500 MT of guar meal in jumbo bags to load, 1 hook. " + L + ": OTHERS · \"SPACE A/C\" · 1,500 MT + 52 MT project cargo · no norm, no ETC — the hour here is the board's guess.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-26 03:00',lt:'12-23 19:50',est:1,", "t:'12-26 00:20',lt:'12-23 19:50',")], D + ": COMPLETED 19:40 on 25 Dec, LEFT THE BERTH 00:20 on 26 Dec — her project cargo done (2,000 MT, 1,282 of it in the last day), rice / silicon manganese ore 28,237 MT (90 MT short-loaded), cement 350 MT. " + SE + ": OUT re-timed to 00:01 on 26 Dec, pilot Verma.")
vrow("{b:'5',n:'Sarocha Naree',", "cat:'SAAGAR'", [("f:'12-26 05:15',t:'01-05 07:25',est:1,", "f:'12-26 02:50',t:'01-05 06:59',")], D + ": MADE FAST 02:50, commenced 04:50 on 26 Dec · 1,001 pieces / 248 CBM off by 07:00 on 8 hooks; 40,111 CBM left · stevedore Mihir & Co. " + L + ": SAAGAR · 29¾–38½ · 40,359 CBM · norm 4,000 · ETC 5 Jan 06:59.")
vrow("{b:'6',n:'Haje Nafela',", "slot:'SPACE'", [("f:'12-25 07:15',t:'12-31 21:00',est:1,", "f:'12-25 07:35',t:'12-31 23:35',")], SD + ": WARP 10:30 on 26 Dec · 40½–48 → 39½–47 · pilot Sachin. " + D + ": MADE FAST 07:35, commenced 12:15 on 25 Dec · 3,412 MT by 07:00 on 26 Dec on 12 hooks (about 4,370 a day since commencing); 23,088 left. " + L + ": OTHERS · \"SPACE A/C W1 - 40½–48\" · 39½–47 · norm 4,025 · ETC 31 Dec 23:35.")
vrow("{b:'7',n:'Amalfi',", "cat:'SAAGAR'", [("t:'12-25 12:00',lt:'12-25 09:12',", "t:'12-25 14:00',lt:'12-25 09:12',")], D + ": COMPLETED 12:30, LEFT THE BERTH 14:00 on 25 Dec — 72,435 MT, 3,041 of it in the last day; two hours after the signal hour.")
vrow("{b:'7',n:'Darya Tiana',", "f:'12-25 14:15'", [("f:'12-25 14:15',t:'12-26 15:00',est:1,", "f:'12-25 15:18',t:'12-26 13:30',lt:'12-26 19:42',")], SD + ": OUT 13:30 on 26 Dec · 50–57 → OTB · pilot Sandeep (programme 26.12 had 15:00). " + D + ": left OTB 13:36, RE-MADE FAST 15:18, recommenced 15:40 on 25 Dec · 22,300 MT loaded by 07:00 on 26 Dec on 12 hooks — about 35,000 a day, well above her quoted 25,000; 55,300 loaded, 5,200 left → done about 10:35 on 26 Dec. " + L + ": GOV · \"GOV (25K)\" · 27,500 MT for this berth · ETC 26 Dec 19:42 — she goes six hours before it.")
vrow("{b:'7',n:'Eva Shanghai',", "slot:'SR7'", [("f:'12-26 17:15',t:'01-06 16:00',est:1,", "f:'12-26 14:45',t:'01-06 13:30',est:1,")], SD + ": IN 12:30 on 26 Dec · OTB → 48–55½ · pilot Karan — the pilot's hour; Darya Tiana leaves the berth at 13:30, so alongside about 14:45, est (programme 26.12 gave about 17:15). " + L + ": \"SR. NO. 07\" · at 7 · 48–55½ · \"B'TODAY\" · no norm, no ETC printed yet.")
vrow("{b:'8',n:'Vishva Vijay',", "cat:'COASTAL'", [("t:'12-26 14:00',", "t:'12-26 13:00',lt:'12-27 02:15',")], SD + ": OUT 13:00 on 26 Dec · \"RT\" · 58–67¾ → OTB · pilot Bali (programme 26.12 had 14:00). " + D + ": 27,941 MT in 24 h on 12 hooks — above her quoted 25,000; 71,541 off, 1,953 left at 07:00 → done about 08:40 on 26 Dec. " + L + ": ETC still 27 Dec 02:15 — she goes thirteen hours before it.")
vrow("{b:'8',n:'CSSC Cape Town',", "cat:'HP'", [("f:'12-26 16:15',t:'12-28 22:20',est:1,", "f:'12-26 15:15',t:'12-28 21:20',est:1,")], SD + ": IN on completion · OTB → 56¾–67¼ · pilot Bali — behind Vishva Vijay (out 13:00) → alongside about 15:15 on 26 Dec, est; 111,605 MT at 49,500 a day → about 21:20 on 28 Dec, est. " + L + ": HP · at 8 · \"B'TODAY\" · norm 49,500 · 254 m.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("t:'12-26 00:00',lt:'12-22 10:52',est:1,", "t:'12-25 23:45',lt:'12-22 10:52',")], D + ": COMPLETED 17:30, LEFT THE BERTH 23:45 on 25 Dec — 25,136 MT loaded, 807 of it in the last day.")
vrow("{b:'9',n:'Ri Yun',", "cat:'PPP'", [("nm:8000,", "nm:20000,"), ("f:'12-26 02:15',t:'12-29 20:30',est:1,", "f:'12-26 02:42',t:'12-27 16:46',")], D + ": MADE FAST 02:42, commenced 05:20 on 26 Dec · 300 MT off by 07:00 on 5 hooks; 29,757 left. " + L + ": GFPL · NORM 20,000 a day · ETC 27 DEC 16:46 — the board had guessed 8,000 a day and 29 Dec; corrected.")
vrow("{b:'10',n:'Rider',", "cat:'PPP'", [("t:'12-27 02:25',lt:'12-22 05:31',est:1,", "t:'12-27 14:45',lt:'12-22 05:31',est:1,")], D + ": 1,450 MT in 24 h on 5 hooks; 7,580 loaded, 1,920 left → about 14:45 on 27 Dec at this rate.")
vrow("{b:'13',n:'Nesreena',", "cat:'STL'", [], D + ": 520 units, 3,459 MT in 24 h on 12 hooks — above her 2,875; 8,033 MT loaded, 601 units / 4,056 MT left → about 11:10 on 27 Dec at this rate. " + L + ": ETC 27 Dec 10:00.")
vrow("{b:'14',n:'V Pacific',", "f:'12-22 23:30'", [("t:'12-29 19:55',lt:'12-29 03:36',est:1,", "t:'01-01 01:40',lt:'12-29 03:36',est:1,")], D + ": 3,001 MT in 24 h on 13 hooks — well below her 4,629; 25,458 loaded, 17,342 left → about 01:40 on 1 Jan at this rate. " + L + ": \"SR. NO. 07\" · ETC 29 Dec 03:36.")
vrow("{b:'15',n:'Orient Glory',", "cat:'BIT'", [], D + ": 18,530 pieces / 5,892 CBM in 24 h on 12 hooks — below her 6,500; 15,449 off, 16,706 CBM left → about 03:05 on 29 Dec at this rate. " + L + ": BITUMEN · ETC 28 Dec 16:34.")
vrow("{b:'15A',n:'Spica Eternity',", "cat:'SAAGAR'", [("t:'12-25 17:55',lt:'12-25 23:31',", "t:'12-25 12:50',lt:'12-25 23:31',")], D + ": COMPLETED 09:40, LEFT THE BERTH 12:50 on 25 Dec — 35,980 CBM (249,742 pieces); five hours before the programme hour.")
vrow("{b:'15A',n:'Singan',", "cat:'SAAGAR'", [("f:'12-25 20:10',t:'01-03 00:10',est:1,", "f:'12-25 15:24',t:'01-02 21:21',")], D + ": MADE FAST 15:24, commenced 17:50 on 25 Dec — five hours before the board's hour · 19,641 pieces / 2,107 CBM off by 07:00 on 26 Dec on 8 hooks (about 3,840 a day since commencing); 30,552 CBM left. " + L + ": SAAGAR · 161¾–171¾ · norm 4,000 · ETC 2 Jan 21:21.")
vrow("{b:'16',n:'El Matador',", "f:'12-21 00:18'", [("t:'12-26 17:00',lt:'01-05 13:10',est:1,", "t:'12-26 21:55',lt:'01-05 13:10',est:1,")], D + ": 5,978 MT in 24 h on 12 hooks; 48,283 loaded, ONLY 3,717 MT LEFT at 07:00 on 26 Dec → done about 21:55 on 26 Dec at this rate. " + L + ": GENERAL · ETC still printed 5 Jan. She will be declared at the meeting of 26 Dec.")
B.rep("'CSSC Cape Town':255,", "'CSSC Cape Town':254,")
B.rep("const PROG_SAIL=new Set(['Manami Coral','Predator',", "const PROG_SAIL=new Set(['Lanna Naree (reload)','Manami Coral','Predator',") if "'Lanna Naree (reload)'" not in B.s[B.s.index("const PROG_SAIL=new Set(["):B.s.index("\n", B.s.index("const PROG_SAIL=new Set(["))] else None
B.save(); print('saved 158a')
