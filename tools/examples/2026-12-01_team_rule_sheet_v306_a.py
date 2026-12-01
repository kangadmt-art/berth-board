#!/usr/bin/env python3
# apply102 — v306 (Mihir 1 Dec 07:53, no text): the 54-rule check sheet, back from the team with corrections on rules 1, 5, 7, 10, 21–24, 27, 29 (the rest left blank).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='TEAM, 1 Dec'); q = B.q
def js(o):
    if isinstance(o, dict): return '{' + ','.join("%s:%s" % (k, js(v)) for k, v in o.items()) + '}'
    return "'" + q(o) + "'"
# ---- HP (rules 21–23): any cargo, parcel 40,000 MT+; bid 40K to 50K, never above the parcel; highest bid first, equal bids by seniority
B.rep("const QUOTE_IN_HP=false;", "const HPBID=w=>Math.min(+w.q||0,50000); // team, 1 Dec: a vessel can bid up to her parcel size, 50,000 at most — a 40,015 MT parcel (Sea Postman) cannot match a 50K bid, which is why she was passed over on 28 and 29 Nov\nconst QUOTE_IN_HP=false;")
B.rep("l=l.filter(w=>BID50(w.c)).concat(l.filter(w=>!BID50(w.c)));", "l=l.slice().sort((a,z)=>HPBID(z)-HPBID(a)); /* highest possible bid first; equal bids keep the column's order */")
B.rep("q=q.filter(w=>BID50(w.c)).concat(q.filter(w=>!BID50(w.c)));", "q=q.slice().sort((a,z)=>HPBID(z)-HPBID(a));")
B.rep("(l=>l.filter(w=>BID50(w.c)).concat(l.filter(w=>!BID50(w.c))))(", "(l=>l.slice().sort((a,z)=>HPBID(z)-HPBID(a)))(")
B.rep("_rd(w)&&!w.noHP).sort((a,z)=>a.rk.HP-z.rk.HP),", "_rd(w)&&!w.noHP).sort((a,z)=>(HPBID(z)-HPBID(a))||(a.rk.HP-z.rk.HP)),")
B.rep("const NOHP=new Set(['Sea Postman','Orion',", "const NOHP=new Set(['Orion',")
B.rep("<b>HP ki bid</b> — parcel 40,000 MT+, tayyar, list ke HP order mein: ", "<b>HP ki bid</b> — parcel 40,000 MT+, tayyar; badi bid pehle (bid parcel se zyada nahi, max 50K), barabar ho to list ka order: ")
B.wrow('Sea Postman', 'HP rule from the team: a vessel can bid only up to her parcel size — hers is 40,015 MT, so she cannot match a 50,000 bid; she is no longer marked "passed over", she simply stands behind every vessel that can bid more')
# ---- 30K / 25K / 10K (rules 7, 27): cargo does not rank the line; one such vessel may take a vacant 24-hours berth
B.rep("const QTIER=c=>/clay|kaolin|feldspar|bentonite/i.test(c||'')?1:0;", "const QTIER=c=>0; /* team, 1 Dec (rule 27): cargo type does not decide the 30K / 25K / 10K line — the senior eligible vessel by her rank in the list. Was: clay behind */")
a = B.s.index("{k:'24H',l:'24-hour',s:'"); b = B.s.index("',max:1},", a) + len("',max:1},")
B.s = B.s[:a] + "{k:'24H',l:'24-hour',s:'1 berth · a vessel that completes and sails in 24 hours, by seniority · with no such vessel: ONE 30K / 25K / 10K vessel may take the berth, and the slot is then full (team, 1 Dec) · else it moves to the next priority',max:1,fb:'HPQ'}," + B.s[b:]
# ---- SAAGAR (rule 24): the vacated place normally goes to the category that is NOT alongside; break bulk takes a bulk place only when no eligible bulk vessel is available
B.rep("            if(occBreak){const bulk=cand.filter(w=>!isBreak(w.c));cand=bulk.length?bulk:cand.filter(w=>isBreak(w.c));} // bulk slot free: bulk first, else cross-fill with break bulk",
      "            if(occBreak){const bulk=cand.filter(w=>!isBreak(w.c)); // bulk slot free: bulk first\n"
      "              if(bulk.length)cand=bulk;\n"
      "              else{const bw=W.filter(w=>!done.has(w.n)&&RKG(w,'SAAGAR')&&!isBreak(w.c)&&!isProj(w)&&w.rdy!=null&&w.rdy<=Math.max(meetOf(e.t),NXM)); // team, 1 Dec (rule 24, case 1 and 2): with break bulk alongside, the vacant place is the BULK place — it waits for the next eligible bulk vessel when a berth she can use comes free in this window; only with no such vessel does the senior break-bulk vessel take it\n"
      "                cand=bw.some(elsW)?[]:cand.filter(w=>isBreak(w.c));}}")
B.save(); print('saved 102')
