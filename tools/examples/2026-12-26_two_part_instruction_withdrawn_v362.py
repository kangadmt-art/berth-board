#!/usr/bin/env python3
# apply159a — v362 (Mihir 26 Dec 12:00: the two-part instruction of 25 Dec is WITHDRAWN): the accuracy page no longer shows "the engine alone" — its row in each meeting card and its tile are switched off.
# The `eng` / `engAt` figures already written stay in the meeting log as a record; none is added from now on.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
B.rep("engR=m.eng?m.eng.map(c=>({n:c[0],b:c[1],g:got.get(c[0])||null})):null;", "engR=SHOW_ENG&&m.eng?m.eng.map(c=>({n:c[0],b:c[1],g:got.get(c[0])||null})):null;")
B.rep("const MEETLOG=[ // v358 (25 Dec): eng = THE ENGINE'S OWN CALL", "const SHOW_ENG=false; // v362 (26 Dec): Mihir withdrew the two-part instruction of 25 Dec — the engine's own call is no longer recorded or shown; rows of 24 to 26 Dec keep theirs as a record\nconst MEETLOG=[ // v358 (25 Dec), WITHDRAWN 26 Dec: eng = THE ENGINE'S OWN CALL")
B.save(); print('saved 159a')
