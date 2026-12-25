#!/usr/bin/env python3
# apply156a — v359 part 1 (Mihir 25 Dec 13:24): the LAST ISSUE of the evening amendment sheet (disp 18:40, 20:15, 20:30, 21:15 on 24 Dec; signed again 05:30 on 25 Dec; date corrected to 25/12) —
# LANNA NAREE's sailing at 11:00 on 25 Dec is CANCELLED "due to non completion cargo", so SAROCHA NAREE's berthing at CJ-5 is cancelled and she goes back to the waiting board;
# Zhe Hai 1 OUT (not SHIFT), Yasa Mimosa SHIFT, Bow Lynx 03:00, True Mariner 09:00, Hermeez to Bandar Basin 03:30. Only what the sheet says — no call, no judgment, in this part.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 25.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
SL = 'HM SIGNAL 24 Dec evening amendment, last issue (disp 21:15 on 24 Dec; signed again 05:30 on 25 Dec)'; P = 'PROGRAMME 25.12'
def find(prefix, must):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    return hits[0]
def vrow(prefix, must, subs, note):
    a, b = find(prefix, must); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' ') + tail[6:] + B.s[b:]
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-25 11:00',lt:'12-23 19:50',", "t:'12-26 11:00',lt:'12-23 19:50',est:1,")], SL + ": HER SAILING AT 11:00 ON 25 DEC IS CANCELLED — \"Cancelled due to non completion cargo\". She stays at CJ-5 (31–39). No new hour is given; the hour here, a day later, is the board's guess until a paper says more. (DPR 24.12 had 1,532 MT of project cargo and 1,014 MT of rice still to load at 07:00 on 24 Dec.)")
a, b = find("{b:'5',n:'Sarocha Naree',", "cat:'SAAGAR'"); B.s = B.s[:a] + B.s[b + 1:]   # her berthing at CJ-5 is cancelled — off the quay
vrow("{b:'2',n:'True Mariner',", "cat:'GEN'", [("f:'12-25 10:45',t:'12-26 02:00',est:1,", "f:'12-25 10:30',t:'12-26 02:00',est:1,")], SL + ": SHIFT 09:00 on 25 Dec (09:15 on the earlier issue) · Mooring 3 → 8¾–16¾ · pilot Sandeep → alongside about 10:30, est.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [], SL + ": the move at 05:00 on 25 Dec is re-written from OUT to SHIFT → OTB · pilot Verma.")
vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [], SL + ": the move at 20:30 on 24 Dec is re-written from SHIFT to OUT.")
B.rep("Object.assign(LOA,{'True Mariner':179.97,'Hasoonlit':179.92,'Haj Ali':113.22,'Manami Coral':119.93,'Sarocha Naree':199.9,", "Object.assign(LOA,{'True Mariner':179.97,'Hasoonlit':179.92,'Haj Ali':113.22,'Manami Coral':119.93,")

# ---------------- Sarocha Naree back on the waiting board; Hermeez off it (she is in Bandar Basin) ----------------
W = " ['Sarocha Naree','Pine logs',40360,'CBM',199.9,10.65,'12-07 01:12',{SAAGAR:1,GEN:5},'" + q(SL + ": HER BERTHING AT CJ-5 IS CANCELLED — Lanna Naree's sailing at 11:00 on 25 Dec was cancelled \"due to non completion cargo\". She is back in the queue. PROGRAMME 25.12 had her at CJ-5 · 31½–40¼ · \"SGR\" behind Lanna Naree. LIST 24.12 (revised): SGR 1 · GEN 5 · \"SR NO 7\" · 199.9 m · 10.65 m · agent Synergy · reported 01:12 on 7 Dec.") + "'],"
a = B.s.index("\n ['Bell Bay',"); B.s = B.s[:a + 1] + W + "\n" + B.s[a + 1:]
B.rep("const SR7N=new Set(['Eva Shanghai','Bell Bay',", "const SR7N=new Set(['Sarocha Naree','Eva Shanghai','Bell Bay',")
B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{'Sarocha Naree':'12-07 01:12'}); // back on the waiting board, 25 Dec\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
B.wdel('Hermeez')   # IN 03:30 on 25 Dec, OTB → Bandar Basin (steel plates 2,082 MT) — berthed, and not at a cargo jetty

# ---------------- header ----------------
B.rep("const NOW=h('12-24 23:53');", "const NOW=h('12-25 13:24');")
B.rep('<i>Signals to</i><b>24 Dec evening (disp 2015)</b>', '<i>Signals to</i><b>24 Dec evening, last issue (disp 2115)</b>')
B.rep("HM signal sheets to the evening sheet of 24 Dec (disp 15:25, amended 18:40 and 20:15) ·", "HM signal sheets to the last issue of the evening amendment of 24 Dec (disp 21:15; signed again 05:30 on 25 Dec) ·")
B.rep("const BOARD_SRC='HM signal 24 Dec evening sheet (disp 1525) and its amendment (disp 1840, 2015) ·", "const BOARD_SRC='HM signal 24 Dec evening amendment, last issue (disp 2030, 2115; signed 0530 on 25 Dec) · HM signal 24 Dec evening sheet (disp 1525) and its amendment (disp 1840, 2015) ·")

# ---------------- signal sheet page: the entry replaced by its last issue ----------------
k = "\n ['HM SIGNAL 24 Dec evening sheet (disp 15:25) with its amendment (disp 18:40, 20:15) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a)
E24 = ['HM SIGNAL 24 Dec evening sheet (disp 15:25) with its amendment (disp 18:40, 20:15, 20:30, 21:15; signed again 05:30 on 25 Dec, date corrected to 25/12) — MARINA L OUT and TRUE MARINER in at CJ-2; Darya Tiana off CJ-4, HAJ ALI and MANAMI CORAL in; Zhe Hai 1 out, HASOONLIT in; Yasa Mimosa out, HAJE NAFELA in; LANNA NAREE OUT and SAROCHA NAREE IN — CANCELLED. Planned hours; the real ones come with the DPRs', [
  ['16:00', 'OUT', 'Marina L', 'CJ-2 · 8¾–16¼ → OTB', 'Yadav', '12-24 16:00', 'rice in bags · "RT" · on no programme — she sails on this sheet'],
  ['o/c', 'IN', 'Haj Ali', 'OTB → CJ-3 · 17¾–22¾', 'Yadav', '12-24 18:30', 'rice bags · "GEN" on programme 25.12 · alongside about 18:30, est'],
  ['17:00', 'SHIFT', 'Darya Tiana', 'CJ-4 · 21¼–30 → OTB', 'Bali', '12-24 17:00', 'millscale · "RT" · written OUT, corrected to SHIFT · programme 25.12 had 18:00 · she waits for CJ-7 behind Amalfi'],
  ['o/c', 'IN', 'Manami Coral', 'OTB → CJ-4 · 24–29¼', 'Bali', '12-24 19:15', 'steel coils · "SPACE A/C" on programme 25.12 · alongside about 19:15, est'],
  ['19:30', 'IN', 'Lady Yasso', 'OTB → OJ-5', 'Yadav', '12-24 21:30', 'CSFO / CDSBO for export · "FLOOD" · written "LADY YASOO" · alongside about 21:30, est'],
  ['20:30', 'OUT', 'Zhe Hai 1', 'CJ-1 · 7¾–N → OTB', 'Bali', '12-24 20:30', 'timber logs · written SHIFT, corrected to OUT on the last issue · 23:00 on the 15:25 sheet and on programme 25.12'],
  ['o/c', 'IN', 'Hasoonlit', 'OTB → CJ-1 · 7¾–N', 'Bali', '12-24 22:45', 'sugar in bags · "6.5K" on programme 25.12 · "FLOOD" · alongside about 22:45, est'],
  ['01:00', 'IN', 'Sepelu', 'OTB → CJ-12 · 102–109½', 'G. Raj', '12-25 01:00', 'container · "FLOOD"'],
  ['03:00', 'OUT', 'Bow Lynx', 'OJ-2 → OTB', 'G. Raj', '12-25 03:00', 'chemicals · 07:10 with pilot Verma on the earlier issue and on programme 25.12'],
  ['o/c', 'IN', 'Bangkok Chemi', 'OTB → OJ-2', 'G. Raj', '12-25 05:00', 'chemicals · behind Bow Lynx — est'],
  ['03:30', 'IN', 'Hermeez', 'OTB → Bandar Basin', 'Verma', '12-25 03:30', 'steel plates 2,082 MT · added on the last issue · programme 25.12: Bandar Basin, north side'],
  ['05:00', 'SHIFT', 'Yasa Mimosa', 'CJ-6 · 40–48 → OTB', 'Verma', '12-25 05:00', 'urea and ammonium sulphate · written OUT, corrected to SHIFT · the programme hour'],
  ['o/c', 'IN', 'Haje Nafela', 'OTB → CJ-6 · 40½–48', 'Verma', '12-25 07:15', 'rice bags · "SPACE A/C" on programme 25.12, which had 41¼–48¾ · alongside about 07:15, est'],
  ['09:00', 'SHIFT', 'True Mariner', 'Mooring 3 → CJ-2 · 8¾–16¾', 'Sandeep', '12-25 10:30', 'rice bags · GEN 2 · into the space Marina L left · on no programme · 09:15 on the earlier issue · alongside about 10:30, est'],
  ['11:00', 'CANCELLED', 'Lanna Naree', 'CJ-5 · 31–39 → OTB', 'Verma', '12-25 11:00', 'OUT — struck through: "Cancelled due to non completion cargo" · she stays at CJ-5'],
  ['o/c', 'CANCELLED', 'Sarocha Naree', 'OTB → CJ-5 · 30¾–39½', 'Verma', '12-25 13:15', 'IN — struck through: "Cancelled" · she stays in the queue']]]
B.s = B.s[:a] + " " + js(E24) + "," + B.s[e:]
B.save(); print('saved 156a')
