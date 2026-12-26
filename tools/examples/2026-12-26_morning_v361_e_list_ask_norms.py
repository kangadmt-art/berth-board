#!/usr/bin/env python3
# apply158e — v361 part 5: LIST_ASK brought up to list 26.12 (the berths the list remark names) — done AFTER the firm call was sent; the engine's call recorded in the meeting log is the one of 11:06, before this change.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
B.rep("const LIST_ASK={'True Mariner':['1','2','3','4','13','14','15','15A','16'],", "const LIST_ASK={'Tug Bourbon Liberty 239 + barge Globo 1801':['16'],'Tug Dimitra + barge AF 281':['13','14','15','15A','16'],'Kypros Bravery':['7','8'],'Sword':['1','2','3','4'],'Safesea Neha':['6','7','8'],/* list 26.12: \"CJ-16. 2 PKGS.\" · \"CJ-13 TO 16\" · \"CJ 07 TO 09\" · \"CJ-01 TO 04\" · \"CJ-06 TO CJ-08\" */'True Mariner':['1','2','3','4','13','14','15','15A','16'],")
for o, n in (("'Chnag Chang Dong Hai'", "'Chang Chang Dong Hai'"), ("'Nvl. Jupiter'", "'NVL Jupiter'"), ("'Gc Beryl'", "'GC Beryl'"), ("'Mtm Kobe'", "'MTM Kobe'")):
    if B.s.count(o): B.s = B.s.replace(o, n)
B.save(); print('saved 158e')
# norms as list 26.12 prints them: El Matador 2,875 (none was on the board — without a norm the engine did not count her estimated sailing as a berth coming free, and moved her to CJ-2 "for port convenience" to seat the coastal tug at CJ-16); Haj Ali 3,450 (the board had 4,025)
B = Board('/home/claude/work/dpa-berth-board.html')
B.rep(" {b:'16',n:'El Matador',p:[173.5,188],", " {b:'16',n:'El Matador',nm:2875,p:[173.5,188],")
B.rep(" {b:'3',n:'Haj Ali',nm:4025,p:[17.75,22.75],", " {b:'3',n:'Haj Ali',nm:3450,p:[17.75,22.75],")
B.save(); print('saved 158e-2')
# the engine, once the coastal tug is kept to CJ-16, proposed to move SINGAN off CJ-15A on 29 Dec "for port convenience" — no paper prints that; she is taken out of the shift rule until she sails or a programme prints a shift
B = Board('/home/claude/work/dpa-berth-board.html')
B.rep("const NO_SHIFT=new Set(['ML Egret']);", "const NO_SHIFT=new Set(['ML Egret','Singan']);")
B.save(); print('saved 158e-3')
# the meeting preview by berth: a berth's row shows the vessel berthed AT it, not a longer-staying neighbour whose panels reach into it (CJ-6 showed Eva Shanghai, who lies at CJ-7, instead of Haje Nafela)
B = Board('/home/claude/work/dpa-berth-board.html')
B.rep("const r={b:B.id}, occ=V.filter(v=>v.cat!=='SPACE'&&v.T>NOW&&lies(v,B)).sort((a,z)=>eff(a)-eff(z)), last=occ[occ.length-1]||null;", "const r={b:B.id}, occ=V.filter(v=>v.cat!=='SPACE'&&v.T>NOW&&lies(v,B)).sort((a,z)=>eff(a)-eff(z)), own=occ.filter(v=>v.b===B.id), last=(own.length?own:occ).slice(-1)[0]||null; // v361: her own berth's vessel first")
B.save(); print('saved 158e-4')
