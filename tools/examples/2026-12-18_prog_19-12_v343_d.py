#!/usr/bin/env python3
# apply140d — v343 part 4: the Sr. No. 7 line on the "Agli meeting" cards (one more group, only where the berth's own line has no vessel it suits); agents of list 18.12 placed after the older agent lines.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 18.12'); q = B.q
k = "}}}}  // the one after it — only when the same priority has no vessel this berth suits\n"
assert B.s.count(k) == 1, B.s.count(k)
B.s = B.s.replace(k, k + "    if(!(r.same&&r.same.ws.some(suits))){const s7=W.filter(w=>ready(w)&&SR7(w)&&suits(w)&&!(w.dr&&B.dr&&w.dr>B.dr+(B.tide||0))).sort((a,z)=>(a.rep||0)-(z.rep||0)).slice(0,3);if(s7.length)r.s7={L:'SR7',ws:s7};} // v343: Sr. No. 7 — a berth no line takes goes to the senior-most ready vessel carrying \"SR NO 7\" (programme 19.12)\n")
k = "    if(r.next)h+=grp('Uske baad',r.next,r,"
assert B.s.count(k) == 1
a = B.s.index(k); e = B.s.index("\n", a)
B.s = B.s[:e + 1] + "    if(r.s7)h+=grp('Koi line na le to',r.s7,r,'· norm + 15 % · reporting seniority se');\n" + B.s[e + 1:]
B.rep("STL:'Steel / Project',BIT:'Bitumen',GEN:'General'};\nconst MB_HOLD=", "STL:'Steel / Project',BIT:'Bitumen',GEN:'General',SR7:'Sr. No. 7'};\nconst MB_HOLD=")
# agents: the list-18.12 line must come after every older Object.assign(AG, …) line
old = re.search(r"\nObject\.assign\(AG,\{'Pioneer Harmony':[^\n]*// list 18\.12", B.s); assert old
line = old.group(0); B.s = B.s.replace(line, '')
last = [m.start() for m in re.finditer(r"\nObject\.assign\(AG,\{", B.s)][-1]; e = B.s.index("\n", last + 1)
B.s = B.s[:e] + line + B.s[e:]
B.save(); print('saved 140d')
