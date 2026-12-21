#!/usr/bin/env python3
# apply144b_temp — v347: puts DPR 20.12 into the data book's DPR days. Run on a TEMPORARY copy of the untrimmed board (never published): it swaps the DPR table to 20.12
# so that tools/build_db.js files that day; the real board (DPR 21.12) is built after it and stays on top.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board(sys.argv[1], list_tag='DPR 20.12'); q = B.q
BASE = DT.datetime(2026, 12, 20, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, t.strftime('%b'), t.hour, t.minute)
exec(open('/home/claude/work/seg144_dpr20.py').read())
B.save(); print('saved temp')
