#!/usr/bin/env python3
# apply95d — v299: the declaration rule, tuned on the papers of 29 Nov.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
B.rep("n:'Mk Lamis',ie:'EXP',c:'Rice bags',loc:'MS',l24:0,upto:1710", "n:'MK Lamis',ie:'EXP',c:'Rice bags',loc:'MS',l24:0,upto:1710")
# (a) "work over" = over before the WINDOW opens (2 hours' margin), not before the meeting hour: a vessel finishing in the afternoon is declared at 11:00 (28 Nov: Zheng Hui, pace 12:55; all eight cases still fit). A bare estimate keeps the stricter test.
B.rep("const win=(x,why)=>{for(let k=0;k<60;k++){if(x<=S(k)-7)return{T:S(k),k,why:'done'};", "const win=(x,why)=>{for(let k=0;k<60;k++){if(x<=S(k)-2)return{T:S(k),k,why:'done'};")
# (b) both inside the window: the hour given at the meeting ran about 4 hours behind the pace finish (Asian Summit 20:00, Zheng Hui 23:30, MSC Magali 05:00) — not as late as the list ETC
B.rep("if(e<=perm+6){for(let k=0;k<60&&!d;k++){if(e<=S(k)-7)d={T:S(k),k,why:'done'};else if(perm<=S(k)+24-MG)d={T:Math.max(perm,S(k)),k,why:'etc'};} if(!d)d={T:perm,k:60,why:'etc'};}",
      "if(e<=perm+6){for(let k=0;k<60&&!d;k++){if(e<=S(k)-2)d={T:S(k),k,why:'done'};else if(perm<=S(k)+24-MG)d={T:Math.max(S(k),Math.min(perm,e+4)),k,why:'etc'};} if(!d)d={T:perm,k:60,why:'etc'};}")
# (c) a vessel alongside with a norm but no day's rate yet (just berthed, not on the DPR): her norm estimate, like a vessel coming in
B.rep("  else if(perm!=null)d=win(perm,'etconly');\n", "  else if(perm!=null)d=win(perm,'etconly');\n  else if(v.nm)d=win(x0,'norm');\n")
B.rep("    coming:''}[d.why]||'';", "    norm:'no day\\'s rate on the DPR yet — at her norm about '+fmt(x0)+'; declared at the meeting of '+M,\n    coming:''}[d.why]||'';")
B.rep("etc:'DPR '+DPR.d+': '+bl+'; list ETC '+fmt(perm||0)+' — the agent declares her at the meeting of '+M+', when the list ETC too falls inside the window; berth free at the list ETC',",
      "etc:'DPR '+DPR.d+': '+bl+'; list ETC '+fmt(perm||0)+' — the agent declares her at the meeting of '+M+', when the list ETC too falls inside the window; berth free about '+fmt(T),")
B.rep("done:'DPR '+DPR.d+': '+bl+' — the work is over before the meeting of '+M+', so her completion is declared there and the berth is free from '+fmt(T)",
      "done:(bl?'DPR '+DPR.d+': '+bl+' — ':'')+'the work is over before the window of the meeting of '+M+' opens, so her completion is declared there and the berth is free from '+fmt(T)")
B.rep("coming:'abhi lagni hai — norm se andaza'}", "coming:'abhi lagni hai — norm se andaza',norm:'abhi lagi hai — norm se andaza'}")
B.rep("done:'kaam meeting se pehle khatam',", "done:'kaam shaam 6 baje se pehle khatam',")
B.save(); print('saved 95d')
# (d) meeting board: an hour with minutes (30 Nov 00:07) gave the HP bidders' meeting a rounding crumb, and the exact test c.mt===M dropped them all from the "same priority" names
B = Board('/home/claude/work/dpa-berth-board.html')
B.rep("const winMeet=t=>{const d=dt(t);const hod=d.getUTCHours()+d.getUTCMinutes()/60;const day0=t-hod;return hod>=18?day0+11:day0-24+11;};",
      "const winMeet=t=>{const d=dt(t);const hod=d.getUTCHours()+d.getUTCMinutes()/60;const day0=Math.round(t-hod);return hod>=18?day0+11:day0-24+11;};")
B.save(); print('saved 95d-2')
