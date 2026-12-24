#!/usr/bin/env python3
# apply154a — v357 part 1 (Mihir 24 Dec 23:53, no text): the EVENING signal sheet of 24 Dec (disp 15:25) and its amendment (disp 18:40, 20:15) into the quay —
# Marina L sailed at 16:00 on a signal; True Mariner shifts from Mooring 3 to CJ-2 at 09:15 on 25 Dec; hours and panels of the night's movements; header; the signal sheet page.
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
SE = 'HM SIGNAL 24 Dec evening sheet (disp 15:25)'; SA = 'HM SIGNAL 24 Dec evening amendment (disp 18:40, 20:15)'; P = 'PROGRAMME 25.12'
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
def V(b, n, p, c, qty, u, cat, f, t, note, nm=None, via=None, est=True, lt=None, slot=None):
    return " {b:'%s',n:'%s',%sp:[%s,%s],c:'%s',q:%s,u:'%s',cat:'%s',%s%sf:'%s',t:'%s',%s%snote:'%s'}," % (b, q(n), ('nm:%d,' % nm) if nm else '', p[0], p[1], q(c), qty, u, cat, ("slot:'%s'," % slot) if slot else '', ("via:'%s'," % q(via)) if via else '', f, t, ("lt:'%s'," % lt) if lt else '', 'est:1,' if est else '', q(note))

vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [("t:'12-25 18:00',lt:'12-24 09:21',est:1,", "t:'12-24 16:00',lt:'12-24 09:21',")], SE + ": OUT 16:00 on 24 Dec · 8¾–16¼ → OTB · pilot Yadav · \"RT\". SHE SAILED ON A SIGNAL, NOT ON A PROGRAMME — neither programme 24.12 nor 25.12 printed her; the sheet was issued at 15:25, after the meeting. " + SA + ": her space goes to TRUE MARINER, from Mooring 3, at 09:15 on 25 Dec.")
vrow("{b:'4',n:'Darya Tiana',", "f:'12-23 01:30'", [("t:'12-24 18:00',lt:'12-25 13:34',", "t:'12-24 17:00',lt:'12-25 13:34',")], SE + ": SHIFT 17:00 on 24 Dec · 21¼–30 → OTB · pilot Bali · \"RT\" (written OUT, corrected to SHIFT) — an hour before the programme hour.")
vrow("{b:'1',n:'Zhe Hai 1',", "f:'12-20 17:00'", [("t:'12-24 23:00',lt:'12-25 05:01',", "t:'12-24 20:30',lt:'12-25 05:01',")], SA + ": SHIFT 20:30 on 24 Dec · 7¾–N → OTB · pilot Bali — two and a half hours before the programme hour (the 15:25 sheet still had OUT 23:00).")
vrow("{b:'1',n:'Hasoonlit',", "cat:'8K'", [("f:'12-25 01:15',t:'12-30 09:00',est:1,", "f:'12-24 22:45',t:'12-30 06:30',est:1,")], SA + ": IN on completion · OTB → 7¾–N · pilot Bali · \"FLOOD\" — behind Zhe Hai 1 (out 20:30) → alongside about 22:45 on 24 Dec, est; 34,616 MT at 6,500 a day → about 06:30 on 30 Dec, est.")
vrow("{b:'3',n:'Haj Ali',", "cat:'GEN'", [("f:'12-24 21:30',t:'12-27 09:00',est:1,", "f:'12-24 18:30',t:'12-27 06:00',est:1,")], SE + ": IN on completion · OTB → 17¾–22¾ · pilot Yadav, after he takes Marina L out at 16:00 (Darya Tiana leaves 21¼–30 at 17:00) → alongside about 18:30 on 24 Dec, est.")
vrow("{b:'4',n:'Manami Coral',", "slot:'SPACE'", [("f:'12-24 20:30',t:'12-26 20:30',est:1,", "f:'12-24 19:15',t:'12-26 19:15',est:1,")], SE + ": IN on completion · OTB → 24–29¼ · pilot Bali, after he takes Darya Tiana out at 17:00 → alongside about 19:15 on 24 Dec, est.")
vrow("{b:'6',n:'Yasa Mimosa',", "cat:'GOV'", [], SA + ": OUT 05:00 on 25 Dec · 40–48 → OTB · pilot G. Raj — the programme hour.")
vrow("{b:'6',n:'Haje Nafela',", "slot:'SPACE'", [("p:[41.25,48.75],", "p:[40.5,48],")], SA + ": IN on completion · OTB → 40½–48 · pilot G. Raj (the programme had 41¼–48¾) — behind Yasa Mimosa (out 05:00 on 25 Dec).")
vrow("{b:'5',n:'Lanna Naree (reload)',", "f:'12-17 08:54'", [("t:'12-25 10:00',lt:'12-23 19:50',", "t:'12-25 11:00',lt:'12-23 19:50',")], SA + ": OUT 11:00 on 25 Dec · 31–39 → OTB · pilot Verma — an hour after the programme hour.")
vrow("{b:'5',n:'Sarocha Naree',", "cat:'SAAGAR'", [("p:[31.5,40.25],", "p:[30.75,39.5],"), ("f:'12-25 12:15',t:'01-04 14:25',est:1,", "f:'12-25 13:15',t:'01-04 15:25',est:1,")], SA + ": IN on completion · OTB → 30¾–39½ · pilot Verma (the programme had 31½–40¼; the last figure is hard to read on the sheet) — behind Lanna Naree (out 11:00 on 25 Dec) → alongside about 13:15, est.")
NEWV = [
 V('2', 'True Mariner', (8.75, 16.75), 'Rice bags', 30100, 'MT', 'GEN', '12-25 10:45', '12-26 02:00', SA + ": SHIFT 09:15 on 25 Dec · Mooring 3 → 8¾–16¾ · pilot Sandeep → alongside about 10:45, est. She comes to CJ-2 to FINISH: DPR 24.12 had 24,950 MT loaded at Mooring 3 and 5,050 left at 07:00 on 24 Dec (its \"OP/IFFCO\" line: 3,078 left), and she works there another day before the shift — so only a few hundred to about 2,500 MT is left for the berth. The board's hour, 02:00 on 26 Dec, is a guess until DPR 25.12. LIST 24.12 (revised): GEN 2 · \"WORKING AT MRG 03 CJ 1-4, 13-16\" · 179.97 m · agent JM Baxi. NOT ON A PROGRAMME — berthed by the signal sheet. THE ENGINE HAD HER at CJ-2 behind Marina L; the board's advance call named Saturn J there and said she would finish at the mooring: wrong.", nm=4025, via='GEN 2 — the General place Marina L left; shifted in from Mooring 3 by the signal sheet of 24 Dec, not by a programme'),
]
a, b = B.line_of(" {b:'15',n:'Josco Taicang',"); B.s = B.s[:b + 1] + "\n".join(NEWV) + "\n" + B.s[b + 1:]
B.wdel('True Mariner')
B.rep("Object.assign(LOA,{'Hasoonlit':179.92,", "Object.assign(LOA,{'True Mariner':179.97,'Hasoonlit':179.92,")
B.rep("const PROG_SAIL=new Set(['Zhe Hai 1',", "const PROG_SAIL=new Set(['Marina L','Zhe Hai 1',")

# ---------------- header ----------------
B.rep("const NOW=h('12-24 15:35');", "const NOW=h('12-24 23:53');")
B.rep('<i>Signals to</i><b>24 Dec day (disp 0835)</b>', '<i>Signals to</i><b>24 Dec evening (disp 2015)</b>')
B.rep("HM signal sheets to the day sheet of 24 Dec (disp 06:40, amended 08:35) ·", "HM signal sheets to the evening sheet of 24 Dec (disp 15:25, amended 18:40 and 20:15) ·")
B.rep("const BOARD_SRC='programme 25.12 (meeting of 24 Dec) ·", "const BOARD_SRC='HM signal 24 Dec evening sheet (disp 1525) and its amendment (disp 1840, 2015) · programme 25.12 (meeting of 24 Dec) ·")

# ---------------- signal sheet page ----------------
k = "\n ['HM SIGNAL 24 Dec day sheet (disp 06:40, amended 08:35) — "; assert B.s.count(k) == 1
a = B.s.index(k) + 1
E24 = ['HM SIGNAL 24 Dec evening sheet (disp 15:25) with its amendment (disp 18:40, 20:15) — MARINA L OUT and TRUE MARINER in at CJ-2 from Mooring 3; Darya Tiana off CJ-4, HAJ ALI and MANAMI CORAL in; Zhe Hai 1 out, HASOONLIT in; then the movements of programme 25.12. Planned hours; the real ones come with the DPRs', [
  ['16:00', 'OUT', 'Marina L', 'CJ-2 · 8¾–16¼ → OTB', 'Yadav', '12-24 16:00', 'rice in bags · "RT" · on no programme — she sails on this sheet'],
  ['o/c', 'IN', 'Haj Ali', 'OTB → CJ-3 · 17¾–22¾', 'Yadav', '12-24 18:30', 'rice bags · "GEN" on programme 25.12 · alongside about 18:30, est'],
  ['17:00', 'SHIFT', 'Darya Tiana', 'CJ-4 · 21¼–30 → OTB', 'Bali', '12-24 17:00', 'millscale · "RT" · written OUT, corrected to SHIFT · programme 25.12 had 18:00 · she waits for CJ-7 behind Amalfi'],
  ['o/c', 'IN', 'Manami Coral', 'OTB → CJ-4 · 24–29¼', 'Bali', '12-24 19:15', 'steel coils · "SPACE A/C" on programme 25.12 · alongside about 19:15, est'],
  ['19:30', 'IN', 'Lady Yasso', 'OTB → OJ-5', 'Yadav', '12-24 21:30', 'CSFO / CDSBO for export · "FLOOD" · written "LADY YASOO" · alongside about 21:30, est'],
  ['20:30', 'SHIFT', 'Zhe Hai 1', 'CJ-1 · 7¾–N → OTB', 'Bali', '12-24 20:30', 'timber logs · the amendment · OUT 23:00 "RT" on the 15:25 sheet and on programme 25.12'],
  ['o/c', 'IN', 'Hasoonlit', 'OTB → CJ-1 · 7¾–N', 'Bali', '12-24 22:45', 'sugar in bags · "6.5K" on programme 25.12 · "FLOOD" · alongside about 22:45, est'],
  ['01:00', 'IN', 'Sepelu', 'OTB → CJ-12 · 102–109½', 'G. Raj', '12-25 01:00', 'container · "FLOOD" · the amendment — she was to come in on the afternoon of 24 Dec'],
  ['05:00', 'OUT', 'Yasa Mimosa', 'CJ-6 · 40–48 → OTB', 'G. Raj', '12-25 05:00', 'urea and ammonium sulphate · the programme hour'],
  ['o/c', 'IN', 'Haje Nafela', 'OTB → CJ-6 · 40½–48', 'G. Raj', '12-25 07:15', 'rice bags · "SPACE A/C" on programme 25.12, which had 41¼–48¾ · alongside about 07:15, est'],
  ['07:10', 'OUT', 'Bow Lynx', 'OJ-2 → OTB', 'Verma', '12-25 07:10', 'chemicals · "RT" · the programme hour'],
  ['o/c', 'IN', 'Bangkok Chemi', 'OTB → OJ-2', 'Verma', '12-25 09:15', 'chemicals · behind Bow Lynx — est'],
  ['09:15', 'SHIFT', 'True Mariner', 'Mooring 3 → CJ-2 · 8¾–16¾', 'Sandeep', '12-25 10:45', 'rice bags · GEN 2 · into the space Marina L left · on no programme · alongside about 10:45, est'],
  ['11:00', 'OUT', 'Lanna Naree', 'CJ-5 · 31–39 → OTB', 'Verma', '12-25 11:00', 'rice in bags and other cargo · programme 25.12 had 10:00'],
  ['o/c', 'IN', 'Sarocha Naree', 'OTB → CJ-5 · 30¾–39½', 'Verma', '12-25 13:15', 'pine logs · "SGR" on programme 25.12, which had 31½–40¼ · alongside about 13:15, est']]]
B.s = B.s[:a] + " " + js(E24) + ",\n" + B.s[a:]
B.save(); print('saved 154a')
