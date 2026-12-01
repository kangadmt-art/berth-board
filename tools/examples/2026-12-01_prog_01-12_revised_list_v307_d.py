#!/usr/bin/env python3
# apply103d — v307 part 4: declaration rule — a 24-hours vessel alongside is bound to berthing + 24 h; a vessel still to berth with no norm is a bare estimate; rows.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 01.12'); q = B.q
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
B.rep("  else if(e!=null)d=win(e,'paceonly');\n  else if(first.F>NOW)d=win(x0,'coming');",
      "  else if(e!=null)d=win(e,'paceonly');\n"
      "  else if(v.cat==='24H')d=win(x0,'h24'); // a 24-hours vessel is bound to 24 hours from berthing — programmable from the day she berths (Princess Manissa: in 30 Nov, programme out 1 Dec 17:45)\n"
      "  else if(first.F>NOW&&!v.nm&&(v.cat==='STL'||/project|windmill/i.test(v.c||''))){let k=0;while(x0>S(k)-7&&k<60)k++;d={T:S(k),k,why:'guess'};} // steel / project vessel still to berth, no norm: a bare estimate, as below (Kurushima, 1 Dec)\n"
      "  else if(first.F>NOW)d=win(x0,'coming');")
B.rep("    norm:'no day\\'s rate on the DPR yet — at her norm about '+fmt(x0)+'; declared at the meeting of '+M,",
      "    norm:'no day\\'s rate on the DPR yet — at her norm about '+fmt(x0)+'; declared at the meeting of '+M,\n    h24:'24-hours vessel — she must leave within 24 hours of berthing: about '+fmt(x0),")
B.rep("etcout:'thoda hi baki — list ETC par'};", "etcout:'thoda hi baki — list ETC par',h24:'24-hrs — lagne ke 24 ghante mein nikalna hai'};")
B.rep("const NO={done:1,etc:1,bound:1,hpext:1,pace:1,paceonly:1,etconly:1}", "const NO={done:1,etc:1,bound:1,hpext:1,pace:1,paceonly:1,etconly:1,h24:1}")
vedit("{b:'7',n:'Princess Manissa',", [("f:'11-30 15:30'", "f:'11-30 17:45'")], "PROGRAMME 01.12: out at 17:45 on 1 Dec — 24 hours back puts her alongside about 17:45 on 30 Nov, not 15:30 as the board had taken from the day signal.")
vedit("{b:'1',n:'Propel Success',", [("t:'12-02 21:19',est:1,", "t:'12-02 21:19',lt:'12-02 21:19',")], "Her list ETC (2 Dec 21:19) is now carried as such — it falls outside the window of the meeting of 1 Dec.")
B.save(); print('saved 103d')
# ---- Bunun Miracle is a 30K / 25K vessel on the vacant 24-hours berth (team, 1 Dec) — bound to her quote, not to 24 hours
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 01.12')
B.rep("  else if(v.cat==='24H')d=win(x0,'h24');", "  else if(v.cat==='24H'&&!quote)d=win(x0,'h24');")
vedit("{b:'13',n:'Bunun Miracle',", [("{b:'13',n:'Bunun Miracle',p:[113,124.75],c:'Salt in bulk',q:32000,u:'MT',cat:'24H',f:'12-01 05:30',t:'12-02 05:30',est:1,", "{b:'13',n:'Bunun Miracle',nm:25000,p:[113,124.75],c:'Salt in bulk',q:32000,u:'MT',cat:'24H',via:'30k/25k quote (Sr No 7)',f:'12-01 05:30',t:'12-02 14:15',est:1,")],
      "TEAM, 1 Dec: a vacant 24-hours berth can be taken by ONE 30K / 25K vessel — she is such a vessel (\"25K/8K\"), so she is held to her quote, not to 24 hours: 32,000 MT at 25,000 a day from about 07:30 → about 2 Dec 14:15, est.")
B.save(); print('saved 103d-2')
