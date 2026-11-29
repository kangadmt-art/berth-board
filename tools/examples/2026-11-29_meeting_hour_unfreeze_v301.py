#!/usr/bin/env python3
# apply97 — v301 (Mihir 29 Nov 11:21): "this sheet came BEFORE the meeting — the meeting has no exact time, it is held after 11". The freeze of v300 is taken back; "meeting held" is shown only when a paper written after the meeting is on the board.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html')
a = B.s.index("const CALL_FROZEN={d:'11-29'"); b = B.s.index("};", a) + 2
B.s = B.s[:a] + "const CALL_FROZEN=null;" + B.s[b:]
B.rep("const CALL_FROZEN=null; //", "const CALL_FROZEN=null; // Mihir, 29 Nov 11:21: the meeting has NO exact hour — it is held some time after 11:00. A paper is \"after the meeting\" only when it is the programme, a list revised after the meeting, an afternoon / evening signal sheet, or Mihir says the meeting is over; the clock alone does not freeze the call. //")
n = 0
for old, new in [("sub.innerHTML=`${PEND?'<b style=\"color:var(--warn)\">Meeting held</b> — ':'Meeting of '}", "sub.innerHTML=`${(PEND&&MEET_HELD)?'<b style=\"color:var(--warn)\">Meeting held</b> — ':'Meeting of '}"),
                 ("if(hs)hs.innerHTML=(PEND?'<b style=\"color:var(--warn)\">Meeting ho chuki</b>", "if(hs)hs.innerHTML=((PEND&&MEET_HELD)?'<b style=\"color:var(--warn)\">Meeting ho chuki</b>"),
                 ("if(hd)hd.innerHTML=`${PEND?'<b style=\"color:var(--warn)\">Meeting held</b> — ':'Meeting of '}", "if(hd)hd.innerHTML=`${(PEND&&MEET_HELD)?'<b style=\"color:var(--warn)\">Meeting held</b> — ':'Meeting of '}"),
                 ("<small>· ${PEND?'held — programme awaited':'still to come'} · window to", "<small>· ${(PEND&&MEET_HELD)?'held — programme awaited':'still to come'} · window to")]:
    B.rep(old, new)
B.s = B.s.replace("18:00 → ${fday(we)} 18:00</b>${PEND?' — <b>programme sheet awaited;", "18:00 → ${fday(we)} 18:00</b>${(PEND&&MEET_HELD)?' — <b>programme sheet awaited;").replace("18:00 → ${fday(end)} 18:00</b>${PEND?' — <b>programme awaited;", "18:00 → ${fday(end)} 18:00</b>${(PEND&&MEET_HELD)?' — <b>programme awaited;")
B.rep("const UPDATED='29 Nov 2026 · 11:20 IST';", "const UPDATED='29 Nov 2026 · 11:25 IST';")
B.rep("const NOW=h('11-29 11:15');","const NOW=h('11-29 11:15');\nconst MEET_HELD=false; // Mihir, 29 Nov 11:21: the meeting has no exact hour — it is held some time after 11:00. Set true (together with CALL_FROZEN) only when a paper written AFTER the meeting is on the board before the programme, or Mihir says it is over; back to false with the programme.")
B.save(); print('saved 97')
