#!/usr/bin/env python3
# apply103f — v307 part 6: TIMBER DESK SHEET of 30 Nov 12:00 ("updated up to 01.12.26 1800 hrs, after today's berthing meeting") — the desk's ETBs, new names.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='TIMBER DESK 30 Nov'); q = B.q
T = 'TIMBER DESK 30 Nov'
B.rep("d:'24 Nov 1200',upto:'25 Nov 1800, after the berthing meeting of 24 Nov',", "d:'30 Nov 1200',upto:'1 Dec 1800, after the berthing meeting of 30 Nov',")
B.rep(" asOf:'11-24 12:00',etaFromDesk:false,waiting:45,", " asOf:'11-30 12:00',etaFromDesk:false,waiting:0,")
def row(n, subs, note):
    a, b = B.line_of(" {n:'%s',cbm:" % n); ln = B.s[a:b]
    for o, nn in subs:
        if ln.count(o) != 1: B.die('TROW %s: %d x %r' % (n, ln.count(o), o))
        ln = ln.replace(o, nn)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(T + ': ' + note + ' · ') + ln[i:] + B.s[b:]
row('AG Varvara', [], 'working at berth — berthed 25 Nov 12:12 under SAAGAR')
row('CD Glory', [("etb:'11-27'", "etb:'12-03'")], 'ETB 3 DEC under SAAGAR (27 Nov on the sheet of 24 Nov)')
row('Dariya Priya', [("etb:'12-01'", "etb:'12-03'")], 'ETB 3 Dec under SAAGAR')
row('African Tiger', [("etb:'12-02'", "etb:'12-05'")], 'ETB 5 Dec under 6,500 CBM')
row('Paiwan Ace', [("etb:'12-07'", "etb:'12-06'")], 'ETB 6 Dec under SAAGAR')
row('Erna Oldendorff', [("etb:'12-12'", "etb:'12-08'")], 'ETB 8 Dec under SAAGAR')
row('African Pheasant', [("etb:'12-08'", "etb:'12-10'"), ("cbm:45282,", "cbm:45300,")], 'ETB 10 Dec under 6,500 CBM · 45,300 CBM on the sheet (45,299.5 on the DPA list)')
row('Paiwan Wisdom', [("etb:'12-17'", "etb:'12-13'")], 'ETB 13 Dec under 6,500 CBM')
row('Team Bravo', [("etb:null", "etb:'12-15'")], 'ETB 15 Dec under 6,500 CBM')
NEW = [
 "{n:'Spica Eternity',cbm:35981,from:'Australia',lp:'',lpn:'',c:'Pine logs',eta:'12-01',etb:'12-15',note:'" + q(T + ": ETA 1 Dec · ETB 15 Dec under SAAGAR · 35,981 CBM, Australia. LIST 30.11 (revised): on the expected sheet — ETA / readiness 3 Dec 00:00 · SGR Y · agent DBC") + "'},",
 "{n:'Blue Cecil',from:'Malaysia',lp:'',lpn:'',c:'Logs',eta:'12-03',etb:'12-16',note:'" + q(T + ": ETA 3 Dec · ETB 16 Dec under 6,500 CBM · Malaysia · quantity not given on the sheet · not on the DPA list yet") + "'},",
 "{n:'Cleantec',from:'Uruguay',lp:'',lpn:'',c:'Logs',eta:'12-04',etb:'12-16',note:'" + q(T + ": ETA 4 Dec · ETB 16 Dec under 6,500 CBM, or 18 Dec under SAAGAR · Uruguay · quantity not given on the sheet · not on the DPA list yet") + "'},",
 "{n:'Sarocha Naree',cbm:40360,from:'New Zealand',lp:'',lpn:'',c:'Logs',eta:'12-07',etb:null,note:'" + q(T + ": ETA 7 Dec · no ETB given · 40,360 CBM, New Zealand · not on the DPA list yet") + "'},",
]
a, b = B.line_of(" {n:'Team Bravo',cbm:"); B.s = B.s[:b] + ("" if B.s[b - 1] == "," else ",") + B.s[b:]; a, b = B.line_of(" {n:'Team Bravo',cbm:"); B.s = B.s[:b + 1] + "\n".join(" " + x for x in NEW) + "\n" + B.s[b + 1:]
B.save(); print('saved 103f')
