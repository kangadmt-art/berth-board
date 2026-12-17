#!/usr/bin/env python3
# apply132b — v336 part 2 (Mihir 17 Dec 10:33, no text, before the meeting): DAILY BERTHING LIST 17.12 (as at 07:00; saved 09:52) — what it prints for the vessels alongside, header.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 17.12'); q = B.q
L = 'LIST 17.12'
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
vrow("{b:'7',n:'Yangtze Impression',", 0, [("cat:'HP',", "cat:'GOV',")], L + ": printed under GOV at CJ-7 · 51½–58¼ · \"GOV (25K) B'TODAY\" — the programme had said \"HP (25K)\" at CJ-8; on the list she holds a Government place. Reported and ready 16 Dec 10:18.")
vrow("{b:'5',n:'Lanna Naree (reload)',", 0, [("nm:3450,", "nm:4025,")], L + ": GENERAL · CJ-5 · 31½–39½ · \"SHIFTING FROM CJ-7 TO CJ-5. 51 – 57¼\" · made fast 16 Dec 19:00, commenced 21:35 · norm 4,025 · ETC 24 Dec 15:15 · rice 29,281 + project cargo 1,957 MT.")
vrow("{b:'15A',n:'African Pheasant',", 0, [], L + ": SR. NO. 07 · CJ-15A · 161½–173 · \"S1, W1, SHIFTING FROM CJ-5 TO CJ-15A\" · ETC still 22 Dec 14:47.")
vrow("{b:'4',n:'Yara J (next call)',", 0, [], L + ": 6.5K / 8K · CJ-4 · 21¾–30½ · \"S1 – 16½–25¼\" · ETC 20 Dec 12:21.")
vrow("{b:'3',n:'Horizon Chaser',", 0, [], L + ": printed under OTHERS at CJ-3 · 16½–20¾ · \"B'TODAY\" · reported and ready 16 Dec 20:20 — not under BITUMEN, where New Faith is still printed \"BIT (6.5K)\".")
vrow("{b:'9',n:'TB Pisces',", 0, [("n:'TB Pisces',p:", "n:'TB Pisces',nm:20000,p:")], L + ": GFPL · norm 20,000 · made fast 16 Dec 08:36, commenced 10:50 · ETC 19 Dec 04:01 (the DPR rate says about 12:30 on 18 Dec).")
vrow("{b:'16',n:'Team Bravo',", 0, [], L + ": SAAGAR · CJ-16 · 175–188 · \"B'TODAY\".")
vrow("{b:'6',n:'Star Unity',", 0, [], L + ": OTHERS · 40½–48¾ · \"W1, W2\" · ETC 19 Dec 15:04.")
vrow("{b:'2',n:'Royal O',", 0, [], L + ": GENERAL · ETC still printed 18 Dec 00:45.")
vrow("{b:'8',n:'Yasa Uranus',", 0, [], L + ": 24 HRS · \"24HRS (25K)\" · ETC still printed 18 Dec 08:32 · nobody printed for CJ-8 behind her.")
B.wrow('SN Opal', q('STILL ON THE WAITING SHEET — 24H 1 · readiness 16 Dec 11:00 · "CJ 13-16 SR NO 7" · not marked B\'TODAY: the list gives her no berth after the morning\'s shifts'))
B.wrow('Marina L', q('GEN 1 · printed at MRG 02 on the at-berth sheet · "LP: KARACHI - PAKISTAN. MRG -02, SR.NO 07"'))
B.rep("const NOW=h('12-17 10:12');", "const NOW=h('12-17 10:33');")
B.rep('<i>List</i><b>16.12 (revised)</b>', '<i>List</i><b>17.12</b>')
B.rep("berthing list 16.12, revised (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 17.12 ·", "berthing list 17.12 (no list came for 22.11, 24.11, 06.12 or 13.12) · programme 17.12 ·")
B.rep("const BOARD_SRC='DPR 17.12 (0700)", "const BOARD_SRC='berthing list 17.12 (as at 0700) · DPR 17.12 (0700)")
B.save(); print('saved 132b')
