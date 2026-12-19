#!/usr/bin/env python3
# apply142e — v345 part 5: Sea Gautam's third call is named "Seagautam (next call)" on the quay (as Yara J's was), so that the record of her
# earlier calls (CJ-10 on 7 Dec in the CJ-9/10 record) is not taken for a vessel still alongside when the board is trimmed.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 20.12'); q = B.q
B.rep(" {b:'15A',n:'Seagautam',p:[163,168.5],", " {b:'15A',n:'Seagautam (next call)',p:[163,168.5],")
B.rep("Object.assign(LOA,{'Manali':174.7,'Pioneer Harmony':157.03,", "Object.assign(LOA,{'Manali':174.7,'Pioneer Harmony':157.03,'Seagautam (next call)':109,")
B.rep("Object.assign(AG,{'Manali':'Crosstrade','Pioneer Harmony':'Crosstrade','Seagautam':'Gautam Freight'});Object.assign(IE,{'Manali':'IMP','Pioneer Harmony':'EXP','Seagautam':'EXP'}); // programme 20.12",
      "Object.assign(AG,{'Manali':'Crosstrade','Pioneer Harmony':'Crosstrade','Seagautam (next call)':'Gautam Freight'});Object.assign(IE,{'Manali':'IMP','Pioneer Harmony':'EXP','Seagautam (next call)':'EXP'}); // programme 20.12")
B.save(); print('saved 142e')

# Sea Gautam's hour out: an estimate from her own record — 2,500 MT of limestone took 13½ hours on 11–12 Dec; 1,522 MT pro rata, with the fixed time, is about 10 hours.
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 20.12'); q = B.q
k = "\n {b:'15A',n:'Seagautam (next call)',p:[163,168.5],"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("t:'12-20 18:00',", "t:'12-20 10:30',"), (q("She takes 5½ panels of CJ-15A; her hour out is a guess."), q("She takes 5½ panels of CJ-15A. Her hour out — about 10:30 on 20 Dec — is the board's estimate from her own record: 2,500 MT of limestone took 13½ hours at CJ-15 on 11–12 Dec."))]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]
B.save(); print('saved 142e-2')
