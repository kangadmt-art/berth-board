#!/usr/bin/env python3
# apply141a — v344 part 1 (Mihir 19 Dec 12:17, no text, BEFORE the programme of the meeting of 19 Dec): DPR 19.12 (0700) into the DPR table and the midstream work, then the hours of the vessels alongside from
# DPR 19.12, the HM day sheet of 19 Dec (first issued 21:00 on 18 Dec, amended 06:05; re-written 06:10, amended 07:00 and 09:00) and the HM afternoon sheet of 19 Dec (disp 11:55). On the untrimmed v343.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 19.12'); q = B.q
BASE = DT.datetime(2026, 12, 19, 7, 0)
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
exec(open('/home/claude/work/seg141_dpr.py').read())
n = B.s.count('<i>DPR</i><b>18.12</b>'); assert n >= 1; B.s = B.s.replace('<i>DPR</i><b>18.12</b>', '<i>DPR</i><b>19.12</b>')

D = 'DPR 19.12'; L = 'LIST 19.12'; SD = 'HM SIGNAL 19 Dec day sheet (disp 06:10, amended 07:00, 09:00)'; SD0 = 'HM SIGNAL 19 Dec day sheet, first issue (disp 21:00 on 18 Dec, amended 06:05)'; SA = 'HM SIGNAL 19 Dec afternoon sheet (disp 11:55)'
def vrow(prefix, must, subs, note):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    a, b = hits[0]; ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]

vrow("{b:'1',n:'New Faith',", "f:'12-15 15:00'", [], D + ": 6,111 MT in 24 h on 12 hooks; 22,951 loaded, 6,349 LEFT → done about 08:00 on 20 Dec at this rate. " + L + ": ETC 20 Dec 05:11 — unchanged. Inside the window of today's meeting either way — she will be declared.")
vrow("{b:'2',n:'Royal O',", "f:'12-15 10:57'", [("t:'12-19 16:30',", "t:'12-19 16:00',")], SA + ": OUT 16:00 · 8½–15½ → OTB · pilot Pathak (the programme had 16:30). " + D + ": 1,500 MT in 24 h; 21,021 loaded, 407 left.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 18:30'", [("f:'12-19 18:30',t:'12-24 18:30',est:1,", "f:'12-19 18:00',t:'12-25 02:00',est:1,")], SA + ": SHIFT 16:00 · MRG → 8¼–15¾ · pilot Mittal · \"AGNT A/C\" — alongside about 18:00 on 19 Dec, est. " + D + ": at mooring 2 nothing in 24 h — 7,560 loaded, 18,440 left → at 3,450 a day at the berth about 25 Dec, est. " + L + ": printed at CJ-2 \"B'TODAY\" under GENERAL.")
vrow("{b:'4',n:'Yara J (next call)',", "f:'12-17 11:12'", [], D + ": 7,385 MT in 24 h on 15 hooks (5 gangs a shift); 24,396 loaded, 8,704 LEFT → done about 11:15 on 20 Dec at this rate — the DPR rate now AGREES with the list ETC (20 Dec 12:21). Inside the window of today's meeting: she will be declared — the board had said not. " + L + ": 6.5K / 8K · ETC 20 Dec 12:21.")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-21 19:10',est:1,", "t:'12-22 03:20',est:1,")], D + ": 4,518 MT in 24 h; 12,138 loaded, 12,862 left → done about 03:20 on 22 Dec at this rate. " + L + ": GENERAL · ETC now 23 Dec 19:50 (was 24 Dec 15:15).")
vrow("{b:'6',n:'Star Unity',", "slot:'SPACE'", [("t:'12-21 07:40',", "t:'12-21 08:30',")], D + ": 3,119 MT in 24 h; 35,572 loaded, 6,428 left → done about 08:30 on 21 Dec at this rate. " + L + ": OTHERS · \"SPACE A/C\" · ETC 19 Dec 15:04.")
vrow("{b:'7',n:'Yangtze Impression',", "f:'12-17 08:26'", [], SA + ": OUT 17:45 · 51½–58¼ → OTB · pilot Verma — as programmed. " + D + ": 32,000 MT in 24 h (16 hooks) — 52,018 off, 8,000 left at 07:00: she beat her 25,000 quote by 7,000 on her last full day.")
vrow("{b:'7',n:'V Pacific',", "slot:'SR7'", [("q:42000,", "q:42800,"), ("t:'12-30 06:00',", "t:'12-30 11:00',")], SA + ": IN on completion · OTB → 52–58¼ · pilot Verma, behind Yangtze Impression (out 17:45) — alongside about 19:45 on 19 Dec, est. " + L + ": on the line \"SR. NO. 07\" at CJ-7 \"B'TODAY\" · quantity now 42,800 MT · readiness printed 18 Dec 11:00 · \"SR NO 7 CJ-2,3,4\".")
vrow("{b:'8',n:'El Matador',", "f:'12-18 08:30'", [("f:'12-18 08:30',t:'12-31 06:30',est:1,", "f:'12-18 09:05',t:'12-30 06:00',est:1,")], D + ": MADE FAST 09:05, commenced 11:50 on 18 Dec · 3,533 MT loaded by 07:00 on 19 Dec (19 hours' work, 12 hooks); 48,467 left → at about 4,400 a day some 11 days, est. " + L + ": GENERAL · norm 2,875 · ETC 5 Jan 13:10.")
vrow("{b:'9',n:'TB Pisces',", "f:'12-16 08:36'", [], D + ": COMPLETED 12:20, LEFT THE BERTH 16:00 on 18 Dec — 54,517 MT (8,986 in the last 24 h). The signal hour held. " + L + ": she is back on the waiting sheet for a SALT export — 52,000 MT, reported 18:54 on 18 Dec, agent Trueblue.")
vrow("{b:'9',n:'Predator',", "cat:'PPP'", [("f:'12-18 18:00',t:'12-26 01:00',est:1,", "f:'12-18 18:24',t:'12-26 01:00',lt:'12-22 10:52',est:1,")], D + ": MADE FAST 18:24, commenced 23:15 on 18 Dec · 578 MT loaded by 07:00 on 19 Dec (two shifts, 8 hooks); 24,643 left. " + L + ": GFPL · CJ-9 · 69–76½ · norm 7,000 · ETC 22 Dec 10:52 — bag vessels at the GFPL berths have loaded about 2,500 a day (rule 32), so the board keeps its own estimate.")
vrow("{b:'10',n:'Coral Bay',", "f:'12-14 04:36'", [("t:'12-18 18:30',", "t:'12-18 23:30',")], D + ": COMPLETED 14:15, LEFT THE BERTH 23:30 on 18 Dec — five hours after the signal hour (18:30) · 6,596 MT in 5,404 jumbo bags on the DPR, balance nil. " + L + ": CJ-10 VACANT.")
vrow("{b:'13',n:'Al Jimi',", "f:'12-13 21:36'", [("t:'12-19 10:00',", "t:'12-19 16:00',")], SA + ": OUT 16:00 · 112½–125½ → OTB · pilot Omesh. " + SD0 + ": her OUT at 10:00 was struck out — \"POSTPONED BY AGENT DUE TO DELAY IN CARGO OPERATION\". " + D + ": 2,569 MT of pipes in 24 h; 18,069 loaded, 37 MT (26 pipes) left at 07:00 · project cargo 148 MT loaded on 18 Dec (09:25 to 14:50). Declared for 10:00, sailing 16:00 — six hours late on the agent's account.")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 12:00'", [("f:'12-19 12:00',t:'12-20 12:00',est:1,", "f:'12-19 17:15',t:'12-20 17:15',est:1,")], SA + ": IN 14:45 (pilot's hour; 16:00 struck out) · OTB → 113–121 · pilot Verma — behind Al Jimi, out 16:00; alongside about 17:15 on 19 Dec, est. " + SD0 + ": her IN on the day sheet was CANCELLED when Al Jimi was postponed. " + L + ": PROJECT/STEEL · CJ-13 · \"B'TODAY\".")
vrow("{b:'14',n:'Erna Oldendorff',", "f:'12-13 19:30'", [("t:'12-20 07:05',est:1,", "t:'12-20 02:40',est:1,")], D + ": 5,984 CBM in 24 h (35,620 pieces); 29,515 off, 4,909 LEFT → done about 02:40 on 20 Dec at this rate. Inside the window of today's meeting — she will be declared. " + L + ": SAAGAR · ETC 22 Dec 12:02.")
vrow("{b:'15',n:'SN Opal',", "f:'12-18 05:48'", [("t:'12-19 05:48',", "t:'12-19 05:50',")], D + ": COMPLETED 03:00, LEFT THE BERTH 05:50 on 19 Dec — 21,000 MT of salt in her 24 hours (20,800 on this DPR). " + SD + ": OUT 05:48 · pilot Bali.")
vrow("{b:'15',n:'Bos Costa',", "slot:'SR7'", [("f:'12-19 08:15',t:'12-23 11:00',est:1,", "f:'12-19 07:30',t:'12-23 18:30',est:1,")], D + ": \"UNDER BERTHING\" at CJ-15 at 07:00 on 19 Dec — alongside about 07:30, est · at midstream 3,037 MT on board, 15,384 left (4,275 MT had been put on barges) → at 3,450 a day about 23 Dec, est. " + SD + ": IN on completion · OTB → 143–155¼ · pilot Bali. " + L + ": on the line \"SR. NO. 07\" at CJ-15 \"B'TODAY\".")
vrow("{b:'15A',n:'African Pheasant',", "f:'12-17 07:36'", [("nm:4000,", "nm:4600,"), ("t:'12-19 22:10',est:1,", "t:'12-19 18:55',est:1,")], D + ": 7,022 CBM in 24 h (24,230 pieces) — her first day above 6,500; 41,813 off, 3,487 LEFT → done about 18:55 on 19 Dec at this rate; she sails tonight and will be declared at today's meeting. " + L + ": \"SR. NO. 07\" · norm now printed 4,600 (4,000 + 15 %) · ETC 21 Dec 03:20.")
vrow("{b:'16',n:'Team Bravo',", "f:'12-17 10:12'", [("t:'12-20 20:40',est:1,", "t:'12-20 21:35',est:1,")], D + ": 6,028 CBM in 24 h (6,934 pieces); 11,030 off, 9,692 LEFT → done about 21:35 on 20 Dec at this rate — 3½ hours past the window of today's meeting (it ends 18:00 on 20 Dec). At the edge: declared only if her agent counts on about 6,650 a day. " + L + ": SAAGAR · ETC 22 Dec 16:31.")
B.save(); print('saved 141a')
