#!/usr/bin/env python3
# apply142c — v345 part 3: (1) "Agli meeting" card: a vessel's berthing hour is the start of THIS call (a shift chain), not of an older call of the same name
# (Seagautam showed 7 Dec); (2) Alisios is printed "RDY" on the revised list — ready on her ETA; (3) Darya Tiana's arrival draught as the list prints it.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 19.12 (revised)'); q = B.q
B.rep("const vdet=v=>{const F0=Math.min(...V.filter(x=>base(x.n)===base(v.n)).map(x=>x.F)), d=DPR.rows.find(",
      "const vdet=v=>{let F0=v.F;for(let ch=true;ch;){ch=false;V.forEach(x=>{if(base(x.n)===base(v.n)&&x.F<F0&&x.T>=F0-12){F0=x.F;ch=true;}});} /* v345: this call only — back along a chain of shifts, not to an older call of the same name */ const d=DPR.rows.find(")
B.wrow('Alisios', q('readiness "RDY" is read as ready on her ETA, 11:00 on 20 Dec (as Sea Gautam, printed RDY, was berthed on her ETA by programme 20.12)'), rdy='12-20 11:00')
B.wrow('Darya Tiana', q('arrival draught printed 6.5 m (the board had 4.5) · ETA and readiness 20 Dec 12:00 · HP Y · "[DEP DR:13.10M]. 30K/25K,8K" — the quote vessel for the meeting of 20 Dec; one Govt place is vacant'), dr=6.5)
B.save(); print('saved 142c')
