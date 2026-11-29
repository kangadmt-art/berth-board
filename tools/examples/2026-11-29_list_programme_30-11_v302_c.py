#!/usr/bin/env python3
# apply98c — v302 part 3: the declaration rule after the meeting of 29 Nov.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
# (a) slow last day, but the list ETC falls inside the window and no more than a day's work at her norm is left → declared at the list ETC (DSM London: 2,463 MT left, norm 3,000, list ETC 13:50 → out 14:00). Comes before the bag extension.
B.rep("else if(bagGen)d=win(Math.min(e,perm+48),'bagext');",
      "else if(r&&v.nm&&r.bal<=v.nm&&(()=>{for(let k=0;k<60;k++){if(perm<=S(k)+24-MG){d={T:Math.max(perm,S(k)),k,why:'etcout'};return true;}}return false;})()){}\n    else if(bagGen)d=win(Math.min(e,perm+48),'bagext');")
# (b) far past her time: she is taken out in the window in which her list ETC falls, late in it (Manta Sena: list ETC 30 Nov 04:03, out 14:00 = window start + 20 h, "shifting to OTB, agent's request") — not a meeting later
B.rep("else{let k=0;while(S(k)-7<perm-6&&k<60)k++;const f=S(k)+12;d=e<=f?win(e,'pace'):{T:f,k,why:'forced'};}}",
      "else{let k=0;while(S(k)+24-MG<perm&&k<60)k++;const f=Math.max(perm,S(k)+20);d=e<=f?win(e,'pace'):{T:f,k,why:'forced'};}}")
B.rep("    norm:'no day\\'s rate on the DPR yet", "    etcout:'DPR '+DPR.d+': '+bl+' — a slow day, but under a day\\'s work at her norm is left and the list ETC '+fmt(perm||0)+' falls inside the window of the meeting of '+M+': declared at the list ETC (DSM London, 29 Nov)',\n    norm:'no day\\'s rate on the DPR yet")
B.rep("far past her list ETC '+fmt(perm||0)+', so not declared; the port can move her out at the meeting of '+M+', the first after her time is over (Karpathos Dawn, 9 Nov) → taken as '+fmt(T),",
      "far past her list ETC '+fmt(perm||0)+'; she is taken out in the window in which her time ends, late in it (Manta Sena, 30 Nov 14:00 — to OTB with cargo left) → taken as '+fmt(T),")
B.rep("norm:'abhi lagi hai — norm se andaza'};", "norm:'abhi lagi hai — norm se andaza',etcout:'thoda hi baki — list ETC par'};")
B.rep("forced:'list ETC ke baad port hata sakta hai',", "forced:'list ETC nikal gaya — is window mein OTB ja sakti hai',")
B.rep("const UPDATED='29 Nov 2026 · 11:25 IST';", "const UPDATED='29 Nov 2026 · 16:20 IST';")
B.save(); print('saved 98c')
