#!/usr/bin/env python3
# apply157b — v360 part 2: ENGINE — the 36-hour staleness of the DPR. The rule of 9 Nov ("a DPR older than 36 h: a list ETC still ahead stands — the port has re-stated it since") assumes a list
# newer than the DPR. On 25 Dec (Christmas Day) neither a list nor a DPR came: at 23:01 the DPR of 24 Dec was 40 h old, the list no newer, and the engine dropped every DPR pace — El Matador
# (17,170 MT left at 7,102 a day → about 17:00 on 26 Dec) went back to her norm ETC of 5 Jan and CJ-16 never opened. Now the DPR counts as stale only when a list at least 12 h newer is on the board.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
B.rep("const NOW=h('12-25 23:01');", "const NOW=h('12-25 23:01');\nconst LIST_ASOF=h('12-24 14:59'); // the hour of the latest berthing list on the board (list 24.12 as revised, saved 14:59 on 24 Dec) — SET WITH EVERY LIST. Used only to judge whether the DPR is stale (v360)")
B.rep("  if(NOW-h(DPR.asOf)>36&&v.T>NOW)return;", "  if(DPR_STALE&&v.T>NOW)return;")
B.rep("const ok=first.F<=NOW&&r&&NOW-h(DPR.asOf)<=36&&/^CJ/.test(r.loc||'')", "const ok=first.F<=NOW&&r&&!DPR_STALE&&/^CJ/.test(r.loc||'')")
B.rep("\nconst dprOf=n=>DPR.rows.find(r=>r.n===n);", "\nconst dprOf=n=>DPR.rows.find(r=>r.n===n);\nconst DPR_STALE=NOW-h(DPR.asOf)>36&&LIST_ASOF-h(DPR.asOf)>12; // v360 (25 Dec): the DPR is stale only when it is over 36 h old AND a list at least 12 h newer is on the board (that list has re-stated the ETCs). With no newer list — a holiday, as on 25 Dec — the DPR pace is still the best paper there is.")
B.save(); print('saved 157b')
