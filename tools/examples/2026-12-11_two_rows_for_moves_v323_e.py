#!/usr/bin/env python3
# apply119e — v323 part 5: the three vessels that move along the quay on 12 Dec are shown where they lie NOW and, from the move, at the programmed panels (two rows each).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def split(prefix, pnew, pold, at, note2):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    assert ln.count("p:[%s]" % pnew) == 1, prefix
    m = re.search(r"f:'([^']*)',t:'([^']*)',", ln); f, t = m.groups()
    first = ln.replace("p:[%s]" % pnew, "p:[%s]" % pold).replace("f:'%s',t:'%s'," % (f, t), "f:'%s',t:'%s'," % (f, at))
    if 'est:1' not in first: first = first.replace("note:'", "est:1,note:'", 1)
    first = re.sub(r"lt:'[^']*',", '', first)
    i = ln.index("note:'"); second = ln[:i].replace("f:'%s',t:'%s'," % (f, t), "f:'%s',t:'%s'," % (at, t)) + "note:'" + q(note2) + "'},"
    B.s = B.s[:a] + second + "\n" + first + B.s[b:]
split("{b:'3',n:'Royal O',", "15.5,22.5", "17.75,24.75", '12-12 04:00', 'PROGRAMME 12.12: "NIGHT SHIFTING AT PANELS. PORT C." → 15½–22½ on the night of 11–12 Dec, about 04:00, est — she closes up towards CJ-2 so that African Pheasant (199.98 m) fits at 30½–39¼.')
split("{b:'4',n:'Lady Naeima',", "23.5,29.5", "25.75,31.75", '12-12 04:00', 'PROGRAMME 12.12: "NIGHT SHIFTING AT PANELS. PORT C." → 23½–29½ on the night of 11–12 Dec, about 04:00, est. DPR 11.12: 8,076 MT left → about 13 Dec 00:25 at the DPR rate; list ETC 13 Dec 19:03.')
split("{b:'6',n:'Star Unity',", "40.25,48.5", "41.25,49.5", '12-12 14:30', 'PROGRAMME 12.12: "WARPING AT PANELS" → 40¼–48½ on 12 Dec, about 14:30, est — when Arcadia leaves CJ-7 (14:15) and Ulsan comes to 49¾–57.')
B.save(); print('saved 119e')
