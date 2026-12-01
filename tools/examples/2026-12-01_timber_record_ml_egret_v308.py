#!/usr/bin/env python3
# apply104 — v308 (Mihir 1 Dec 08:37: "ML Egret to lag ke pura ho gaya hai, kya kar rahe ho tum"): ML Egret and Uni Blossom had completed on 24 / 25 Nov but were still in TIMBER.rows;
# once the trim took their berth rows out, the Timber tab showed them as WAITING with demurrage running. Both go into the completed record. Guards added in tools/trim_board.js and tools/check.js.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='x'); q = B.q
for n in ('ML Egret', 'Uni Blossom'):
    a, b = B.line_of(" {n:'%s',cbm:" % n); B.s = B.s[:a] + B.s[b + 1:]
DONE = [
 " {n:'ML Egret',cbm:42886,pcs:122980,from:'New Zealand',c:'Pine logs',ag:'Cross Trade',berth:'15',pri:'SAAGAR',nor:'11-06 14:24',mf:'11-18 21:45',comm:'11-18 23:35',done:'11-24 18:50',out:'11-24 22:30',note:'" + q("stevedore Mihir & Co · DPA out-turn 42,885 · best day 7,863 (DPR 20.11) · 3½ days inside her list ETC (28 Nov 07:30)") + "'},",
 " {n:'Uni Blossom',cbm:34870,pcs:107405,from:'Uruguay',c:'Pine logs',ag:'Synergy',berth:'13',pri:'SAAGAR',nor:'11-09 11:36',mf:'11-21 02:00',comm:'11-21 03:45',done:'11-25 06:45',out:'11-25 10:35',note:'" + q("DPA out-turn 34,869 · best day 9,097 (DPR 24.11) · 3½ days inside her list ETC (28 Nov 17:58)") + "'},",
]
i = B.s.index(" done:[\n", B.s.index('const TIMBER=')) + len(" done:[\n")
B.s = B.s[:i] + "\n".join(DONE) + "\n" + B.s[i:]
B.save(); print('saved 104')
