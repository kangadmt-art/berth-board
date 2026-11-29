#!/usr/bin/env python3
# apply95f — v299: the "kaun berth chhodegi" table reads plainly — one reason a row, no repeated words.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html')
a = B.s.index(" const WHY={done:"); b = B.s.index(" root.getElementById('dcl').innerHTML=", a)
new = """ const WHY={done:'kaam shaam 6 baje se pehle khatam',etc:'speed aur list ETC dono is window mein',bound:'30K / 24-hrs — list ETC par',bagext:'bag vessel — list ETC ke baad 2 din ki chhoot',hpext:'HP — list ETC + 10 ghante tak',pace:'list ETC nikal gaya — speed se khatam',forced:'list ETC ke baad port hata sakta hai',paceonly:'list mein ETC nahi',etconly:'DPR speed nahi — list ETC se',guess:'list ETC / DPR speed nahi — sirf andaza',coming:'abhi lagni hai — norm se andaza',norm:'abhi lagi hai — norm se andaza'};
 const NO={done:1,etc:1,bound:1,hpext:1,pace:1,paceonly:1,etconly:1}, why=r=>(!r.on&&NO[r.why])?'is window mein khatam nahi hogi':(WHY[r.why]||'');
 const rows=D.decl.slice().sort((a,b)=>ord.indexOf(a.b)-ord.indexOf(b.b)).map(r=>{const ex=[why(r)];if(r.e!=null)ex.push('speed se ~'+ft(r.e));if(r.perm!=null)ex.push('list ETC '+ft(r.perm));
   return `<tr class="${r.mine?'me':''}"><td class="bj"${r.on?'':' style="color:var(--dim)"'}>CJ-${r.b}</td><td class="l"><b>${esc(short(r.n))}</b>${r.mine?' <span class="mini m">Mihir</span>':''}<small>${esc(r.c)}</small></td><td class="l"><b style="color:var(--${r.on?'warn':'dim'})">${r.on?'DECLARE':'NAHI'}</b> <span style="white-space:nowrap">${r.on?'khali ~'+ft(r.T):'~'+ft(r.T)+' tak'}</span><small>${ex.filter(Boolean).join(' · ')}</small></td></tr>`;}).join('');
"""
B.s = B.s[:a] + new + B.s[b:]
B.save(); print('saved 95f')
