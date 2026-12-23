#!/usr/bin/env python3
# apply150c — v353 part 3: ENGINE — a 'Y' with a readiness hour stands in her line BY HER REPORTING DATE, not last (Saturn J: reported 23 Nov, made ready at the meeting
# of 23 Dec, GEN "Y" on the revised list — Haj Ali, reported 19 Nov and made ready on 18 Dec, was numbered GEN 1 above True Mariner the next morning).
# Display: a 'Y' is shown as Y, not as "#98". Saturn J's length and draught as the list prints them.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 23.12 (revised)'); q = B.q
B.rep("const rkv=(w,k)=>{const r=w.rk[k];return r>=98?1000+(w.rep||0)/1e4:r;};",
      "const rkv=(w,k)=>{const r=w.rk[k];if(r<98)return r; // v353 (23 Dec): a 'Y' made ready at the meeting takes her place BY REPORTING DATE — just above the first numbered vessel of that line that reported after her (Haj Ali, 18 Dec; Saturn J, 23 Dec). With no later-reported number on the line she stays last, as before.\n"
      "  const later=(w.rep!=null&&w.rdy!=null)?W.filter(x=>x!==w&&x.rk&&x.rk[k]<98&&x.rep!=null&&x.rep>w.rep).map(x=>x.rk[k]):[];return later.length?Math.min(...later)-0.5+(w.rep||0)/1e9:1000+(w.rep||0)/1e4;};")
B.rep("`${CL[k]} (fertiliser · by seniority)`:`${CL[k]} #${w.rk[k]}`)", "`${CL[k]} (fertiliser · by seniority)`:`${CL[k]} ${w.rk[k]>=98?'Y':'#'+w.rk[k]}`)")
B.wrow('Saturn J', q('length 197.5 m and draught 6.3 m, as the list prints them (the board carried 179.5 m / 3.6 m from an older list) · THE BOARD NOW COUNTS HER ON THE GENERAL LINE BY HER REPORTING DATE (23 Nov): after Haj Ali and True Mariner, before Sarocha Naree — the list should number her GEN 3 on 24 Dec; to be checked then'), loa=197.5, dr=6.3)
B.save(); print('saved 150c')

# --- part 2: the General queue has its own key — the same rule there
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 23.12 (revised)')
B.rep("    const genKey=w=>(w.rk.GEN||900+(w.rep||0)/1e4);", "    const genKey=w=>(w.rk.GEN?Math.min(rkv(w,'GEN'),98):900+(w.rep||0)/1e4); // v353: a GEN 'Y' made ready at the meeting stands by her reporting date (rkv)")
n = B.s.count(".sort((a,z)=>(a.rk.GEN||900+(a.rep||0)/1e4)-(z.rk.GEN||900+(z.rep||0)/1e4))"); assert n == 2, n
B.s = B.s.replace(".sort((a,z)=>(a.rk.GEN||900+(a.rep||0)/1e4)-(z.rk.GEN||900+(z.rep||0)/1e4))", ".sort((a,z)=>(a.rk.GEN?Math.min(rkv(a,'GEN'),98):900+(a.rep||0)/1e4)-(z.rk.GEN?Math.min(rkv(z,'GEN'),98):900+(z.rep||0)/1e4))")
B.rep("${w.n}${w.rk.GEN?' (GEN '+w.rk.GEN+')':''}`).join(' · ')}${genReady.length>6", "${w.n}${w.rk.GEN?' (GEN '+(w.rk.GEN>=98?'Y':w.rk.GEN)+')':''}`).join(' · ')}${genReady.length>6")
B.save(); print('saved 150c part 2')
