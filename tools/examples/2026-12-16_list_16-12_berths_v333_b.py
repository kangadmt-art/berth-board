#!/usr/bin/env python3
# apply129b — v333 (Mihir 16 Dec 11:09, no text, before the meeting): DAILY BERTHING LIST 16.12 (as at 07:00) — berths, header, meeting log, timber. On the untrimmed v332 after apply129a (list).
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 16.12'); q = B.q
L = 'LIST 16.12'
def line(prefix, nth):
    k = "\n " + prefix; idx = -1
    for _ in range(nth + 1): idx = B.s.index(k, idx + 1)
    a = idx + 1; return a, B.s.index("\n", a)
def vrow(prefix, nth, subs, note):
    a, b = line(prefix, nth); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VROW %s[%d]: %d x %r' % (prefix, nth, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vrow("{b:'1',n:'New Faith',", 0, [("t:'12-20 07:45',est:1,", "t:'12-20 05:11',")], L + ": BITUMEN place · \"BIT (6.5K)\" · norm 6,500 · made fast 15 Dec 15:00, commenced 17:05 · ETC 20 Dec 05:11.")
vrow("{b:'3',n:'Yara J (next call)',", 0, [("t:'12-20 15:00',est:1,", "t:'12-20 12:21',")], L + ": 6.5K / 8K place · norm 6,500 · made fast 15 Dec 12:12, commenced 15:30 · ETC 20 Dec 12:21.")
vrow("{b:'7',n:'Lanna Naree (reload)',", 0, [("q:25000,", "q:31238,"), ("t:'12-23 17:00',est:1,", "t:'12-25 12:00',est:1,")],
     L + ": GENERAL · CJ-7 · 51–57¼ · \"B'TODAY\" · quantity now printed rice 29,281 + project cargo 1,957 MT (was 27,073 + 1,600) · \"DD 9.97M\". 1,300 MT are on board → some 29,900 MT to load at 3,450 a day → about 25 Dec, est.")
vrow("{b:'8',n:'Yasa Uranus',", 0, [("t:'12-17 20:30',est:1,", "t:'12-17 20:30',lt:'12-18 08:32',est:1,")], L + ": 24 HRS place · \"24HRS (25K)\" · norm 25,000 · ETC 18 Dec 08:32 (quantity ÷ norm from commencement).")
vrow("{b:'9',n:'TB Pisces',", 0, [], L + ": GFPL block · CJ-9 · 69–77¼ · \"B'TODAY\" · reported and ready 16 Dec 04:16.")
vrow("{b:'15',n:'Elim Inspire',", 0, [("q:52800,", "q:52850,"), ("t:'12-18 08:30',est:1,", "t:'12-18 09:44',")], L + ": GOV place · \"GOV (25K)\" · salt 52,850 MT · norm 25,000 · ETC 18 Dec 09:44.")
vrow("{b:'15A',n:'Tug Chandra Neptune + barge Alaacrity 99',", 0, [("p:[165.75,171],", "nm:2875,p:[165.75,171],"), ("t:'12-17 08:00',est:1,", "t:'12-17 09:28',")], L + ": COASTAL place · coated pipes 3,500 MT · norm 2,875 · ETC 17 Dec 09:28.")
vrow("{b:'7',n:'Ulsan',", 0, [], L + ": printed [7] — outgoing · ETC 16 Dec 09:20.")
B.wrow('Team Bravo', q('SGR 1 · 8K 1 · GEN 4 · "SR.NO 07" — CALLED for CJ-16 behind Paiwan Wisdom (call of 16 Dec, sent 10:01; kept after this list)'))
B.wrow('Yangtze Impression', q('(ETA sheet) unchanged — HP Y · ETA and readiness 16 Dec 12:00 · "30K/25K/8K, SR NO 7. CJ-6 TO 9". CJ-6 to CJ-9 are all taken; Yasa Uranus (CJ-8) is printed ETC 18 Dec 08:32'))

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('Team Bravo', [], L + ": SGR 1 · 6.5K/8K 1 · GEN 4")
tl('Spica Eternity', [], L + ": SGR 2 · GEN 6")
tl('Sarocha Naree', [], L + ": SGR 3 · 6.5K/8K 3 · GEN 7")
tl('Paiwan Wisdom', [], L + ": ETC still printed 18 Dec 21:56 (norm 4,000)")
k = "\n {n:'Singan',"; a = B.s.index(k) + 1; b = B.s.index("\n", a)
B.s = B.s[:b + 1] + " {n:'Zhe Hai 1',cbm:28716,from:'',lp:'',lpn:'',c:'Timber logs',eta:'12-17',etb:null,note:'" + q(L + ": (expected sheet) NEW · timber logs 28,716 CBM · ETA 17 Dec · SGR Y · 6.5K/8K Y · \"SR NO.7\" · agent Synergy · country of the cargo not printed") + "'},\n" + B.s[b + 1:]

# ---------------- meeting log: the call was kept after the list ----------------
k = "\n {d:'12-16',at:'12-16 10:01',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
o = "To be scored against programme 17.12."; assert ln.count(o) == 1
ln = ln.replace(o, q("LIST 16.12 CAME AT 11:09 — CALL KEPT, told to Mihir at 11:12: Team Bravo is still SGR 1. New on that list, told as possibles and NOT in the call: SN OPAL (salt 21,000 MT, reported 03:24 on 16 Dec, N/A, \"CJ 13-16\") — CJ-15A behind the pipe barge (list ETC 17 Dec 09:28) if she is made ready today on a 25K quote · HORIZON CHASER (bitumen tanker, ready 17:00 on 16 Dec) — a bitumen tanker lies at CJ-3 only, Yara J is there and New Faith holds the Bitumen place · Yangtze Impression unchanged (Yasa Uranus ETC 18 Dec 08:32). Marina L is GEN 1 but the three General places are taken (Royal O, Star Unity, Lanna Naree). ") + o)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- header ----------------
B.rep("const NOW=h('12-16 09:52');", "const NOW=h('12-16 11:09');")
B.rep("const UPDATED='16 Dec 2026 · 10:05 IST';", "const UPDATED='16 Dec 2026 · 11:13 IST';")
B.rep('<i>List</i><b>15.12 (revised)</b>', '<i>List</i><b>16.12</b>')
B.rep("berthing list 15.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12; none yet for 16.12) · programme 16.12 ·", "berthing list 16.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 16.12 ·")
B.rep("const BOARD_SRC='programme 16.12 (meeting of 15 Dec)", "const BOARD_SRC='berthing list 16.12 (as at 0700) · programme 16.12 (meeting of 15 Dec)")
B.save(); print('saved 129b')
