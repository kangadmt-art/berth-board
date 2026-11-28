#!/usr/bin/env python3
# apply94b — v298, the engine steps that have to read the new rules the same way.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html')
# 1. the port-convenience shift reads the HP line as the HP place does (40,000 MT+, the 50K cargoes first) and is made only for a vessel that is next for a place of this window
B.rep("        if(C.k==='SAAGAR'){const np=q.filter(w=>!PROJ(w.c));if(np.length)q=np;}\n        if(!q.length)continue;",
      "        if(C.k==='SAAGAR'){const np=q.filter(w=>!PROJ(w.c));if(np.length)q=np;}\n"
      "        if(C.k==='HP'){q=q.filter(w=>(+w.q||0)>=40000);q=q.filter(w=>BID50(w.c)).concat(q.filter(w=>!BID50(w.c))); // v298: the HP line as rkQ('HP') reads it\n"
      "          const nFree=Math.max(1,(C.max-inUseC)+oc.filter(x=>x.T>e.t&&x.T<=WE&&!(x.est&&!x.nm&&x.cat!=='24H')).length);q=q.slice(0,nFree);} // only the vessels that are next for the HP places of this window — no shift for a junior of the line (the engine had moved Blue Shark off CJ-14 for Rex, HP 5)\n"
      "        if(!q.length)continue;")
# 2. the declaration pass is the one authority on when a berth is counted free: the two older "soft estimate → held for the whole next window" steps stand down for a vessel it has dealt with
B.rep("  const slotEnd=(v,t)=>{if(!v.est||v.cat==='24H'||v.nm)return v.T;", "  const slotEnd=(v,t)=>{if(v.decl||!v.est||v.cat==='24H'||v.nm)return v.T;")
B.rep("prevSoft:last?(!!last.est&&!last.nm&&!last.dpr&&last.cat!=='24H'):false,prevProj:", "prevSoft:last?(!last.decl&&!!last.est&&!last.nm&&!last.dpr&&last.cat!=='24H'):false,prevProj:")
# 3. each vessel on the berth that suits her (23 Nov: "the port first counts which priority has a place vacant, then puts each vessel on the berth that suits her")
B.rep("    const o=occ(e.t); let pick=null,cat=null,via=null;",
      "    const o=occ(e.t); let pick=null,cat=null,via=null;\n"
      "    // elsW(x): can x be served at ANOTHER berth that comes free inside this meeting window on a firm sailing? (the test WINDOW_HOLD uses, shared since v298)\n"
      "    const elsW=x=>{const A=allowedBerths(x),WXe=winEnd(e.t);return o.some(y=>{if(y.b===e.b||!A.includes(y.b)||!(y.T>e.t&&y.T<=WXe)||(y.est&&!y.nm&&!y.dpr&&y.cat!=='24H'))return false;if(V.some(v=>v.b===y.b&&v.n!==y.n&&v.F>y.T-0.01))return false;const Bz=BERTHS.find(q=>q.id===y.b)||{};if(Bz.maxLoa&&x.loa>Bz.maxLoa)return false;if(x.dr&&x.dr>maxDr(Bz,y.T))return false;return runOK(x,y.b,y.T+0.01)&&okBerth(x,y.b,o.filter(z=>z.n!==y.n));});};")
#    (a) no port-convenience shift for a junior of a one-place line while a senior of that line can be served in the window (the engine moved Blue Shark off CJ-14 for Bunun Miracle, 24H 2, with Princess Manissa, 24H 1, due at CJ-8)
B.rep("        const cls=q.filter(w=>needsClean(w)&&!reserved.has(w.n)); const cl=C.k==='HP'?hpOrder(cls)[0]:cls[0];",
      "        const cls=q.filter(w=>needsClean(w)&&!reserved.has(w.n)); const cl=C.k==='HP'?hpOrder(cls)[0]:cls[0];\n"
      "        if(cl&&C.max===1&&q.some(x=>x!==cl&&rkv(x,C.k)<rkv(cl,C.k)&&elsW(x)))continue; // v298: the one place of this line is the senior's when a berth she can use frees in the window — no shift for the junior")
#    (b) two HP places in one window, two bidders of the same kind: the first gives way at THIS berth when she can be served at another berth of the window and the next one cannot
B.rep("l=hpOrder(l);l=l.filter(w=>BID50(w.c)).concat(l.filter(w=>!BID50(w.c)));}return l;};",
      "l=hpOrder(l);l=l.filter(w=>BID50(w.c)).concat(l.filter(w=>!BID50(w.c)));"
      "if(l.length>1&&BID50(l[0].c)===BID50(l[1].c)&&!o.some(x=>(x.slot||x.cat)==='HP'&&x.cat!=='GEN'&&x.cat!=='STL'&&!(x.T>e.t&&x.T<=winEnd(e.t)))&&elsW(l[0])&&!elsW(l[1]))l=[l[1],l[0]].concat(l.slice(2)); /* v298: Feng Shou Hai can take CJ-15A two hours later, Propel Fortune only CJ-8 */}return l;};")
# 4. "bagged max 3" is counted on the three GENERAL places — a bag vessel standing in the Bitumen place ("BIT(GEN)", DSM London) or in a vacant HP place holds no General place (today four bag vessels lie under General + Bitumen)
B.rep("    const bagsNow=o.filter(x=>(x.cat==='GEN'||x.cat==='BIT'||x.cat==='STL')&&isBag(x.c)).length;",
      "    const bagsNow=o.filter(x=>(x.slot||x.cat)==='GEN'&&isBag(x.c)).length; // v298: by the place held, not by the category printed")
B.save(); print('saved 94b')
