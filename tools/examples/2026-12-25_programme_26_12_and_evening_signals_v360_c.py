#!/usr/bin/env python3
# apply157c — v360 part 3: the firm call of 25 Dec SCORED against programme 26.12 and the evening signal sheet; the ADVANCE CALL for the meeting of 26 Dec (sent 23:10 on 25 Dec) with the engine's own call;
# waiting-board notes; timber; oil jetties; Tuna.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 26.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 26.12'; S = 'HM SIGNAL 25 Dec evening sheet (disp 17:20)'

# ---------------- meeting log: the firm call of 25 Dec scored ----------------
k = "\n {d:'12-25',at:'12-25 13:29',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 26.12 AND THE EVENING SIGNAL SHEET OF 25 DEC (disp 17:20) — 1 OF THE 3 GOT A BERTH, AT THE BERTH NAMED; THE ENGINE 0 OF 2. Five vessels are berthed: ROVA CJ-4 (SPACE A/C) · RI YUN CJ-9 · CSSC CAPE TOWN CJ-8 (HP 49.5K) · EVA SHANGHAI CJ-7 (SR NO.7) · and, by the signal sheet only, SAROCHA NAREE CJ-5 behind Lanna Naree. "
      "(1) SATURN J CJ-2 — WRONG: True Mariner is not printed outward. "
      "(2) ROYAL CHIBA CJ-9 — WRONG: the berth went to RI YUN, who reported before her (18:00 on 23 Dec against 15:00 on 24 Dec). The board had gone by the \"CJ-09\" of Royal Chiba's remark; the engine's CJ-5 for her was wrong too. "
      "(3) SAROCHA NAREE CJ-5 — RIGHT, at the berth named: the sailing of Lanna Naree cancelled on the morning of 25 Dec came back on the evening sheet, and the pairing held. The engine did not have her. "
      "NOT NAMED AND BERTHED: CSSC CAPE TOWN and EVA SHANGHAI — the board had said no deep berth would open before 27 Dec; Vishva Vijay (14:00) and Darya Tiana (15:00) were declared for 26 Dec, about half a day before the board's hours, which rested on rates two days old (no DPR came for 25 Dec). ROVA — \"SPACE A/C\" into the gap Manami Coral leaves; neither the board nor the engine plans space-account berthings. RI YUN — see (2). "
      "COMPLETIONS: Predator declared, as called; True Mariner called declared — not printed; Lanna Naree \"perhaps\" — she goes, by signal; El Matador \"perhaps\" — not printed. ")
for o, n in [("prog:'',", "prog:'26.12',"), ("got:[],", "got:[['Rova','4'],['Sarocha Naree','5',1],['Eva Shanghai','7'],['CSSC Cape Town','8'],['Ri Yun','9']],"), ("note:'FIRM CALL SENT 13:29 on 25 Dec", "note:'" + q(SC) + "FIRM CALL SENT 13:29 on 25 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
ML = {'d': '12-26', 'at': '12-25 23:10', 'basis': 'ADVANCE CALL — programme 26.12 + the evening signal sheet of 25 Dec (disp 17:20) + list 24.12 (revised) + DPR 24.12; no list and no DPR came for 25 Dec. Sent to Mihir at 23:10 on 25 Dec (the message says 23:20, written ahead of the clock); to be made firm when list / DPR 26.12 come', 'prog': '',
      'call': [['Royal Chiba', '16'], ['Saturn J', '2']], 'eng': [['Saturn J', '2'], ['Royal Chiba', '16']], 'engAt': '12-25 23:08', 'got': [],
      'note': "ADVANCE CALL SENT 23:10 on 25 Dec — two berths, the same two the engine names: "
              "(1) ROYAL CHIBA → CJ-16 behind El Matador — about 45 %. El Matador had 17,170 MT left at 07:00 on 24 Dec at 7,102 a day (done about 17:00 on 26 Dec); she is not on programme 26.12, so she should be declared at this meeting. The Govt place falls vacant when Darya Tiana sails (15:00 on 26 Dec) and goes to a 30K / 25K quote: Kypros Bravery is senior but needs CJ-7 to 9, so Royal Chiba (coal 38,250 MT, 190 m) takes it. Checked by hand: 190 m vessels have lain at 174–188 with CJ-15A occupied to 171¾. "
              "(2) SATURN J → CJ-2 behind True Mariner — about 50 %. True Mariner came to CJ-2 to finish and is not printed outward; she can go at this meeting or on a signal. Checked by hand: Saturn J's 197.5 m needs about 8½ panels between Hasoonlit (to 7¾) and Haj Ali (from 17¾) — ¾ panel either side; the port has kept ½ panel there (Star Unity / Crystal Land, 3 Dec). Easier if Haj Ali sails first. "
              "DECLARE: True Mariner, El Matador, Nesreena (CJ-13 — Tug Dimitra + barge AF 281, STL 1, comes in behind her; tug-and-barge calls are not counted), Haj Ali, Rova. "
              "TOLD TO MIHIR AS ONE TO WATCH, NOT IN THE COUNT: Bell Bay → CJ-3 / 4 if Haj Ali and Rova both sail before 18:00 on 27 Dec — about 30 % (the engine has her there at 20:00 on 27 Dec). "
              "NOT EXPECTED: Kypros Bravery and Aquavita Air — CJ-8 is CSSC Cape Town's to about 22:20 on 28 Dec; CJ-16 does not take Aquavita Air's 229 m while Singan lies at CJ-15A to 171¾ (HN Doris, 229 m, needed 171¼–188) — the engine does not know this and has her there on 28 Dec. 30K / 25K QUOTES: Royal Chiba, Kypros Bravery, Aquavita Air. NORM + 15 %: Bell Bay. HP BID: Kypros Bravery (HP 2), Aquavita Air (HP Y) — no HP berth opens in the window. To be scored against programme 27.12."}
B.s = B.s[:a] + " " + js(ML) + ",\n" + ln + B.s[e:]

# ---------------- waiting board ----------------
B.wrow('Royal Chiba', q('ADVANCE CALL for the meeting of 26 Dec (sent 23:10 on 25 Dec): CJ-16 behind El Matador — about 45 % · PROGRAMME 26.12: NOT berthed — CJ-9, which her remark asks for, went to RI YUN (reported 18:00 on 23 Dec, before her). The board had called her for CJ-9; the engine for CJ-5'))
B.wrow('Saturn J', q('ADVANCE CALL for the meeting of 26 Dec (sent 23:10 on 25 Dec): CJ-2 behind True Mariner — about 50 % · PROGRAMME 26.12: NOT berthed — True Mariner is not printed outward. The board and the engine had both called her for CJ-2'))
B.wrow('Bell Bay', q('NOT in the advance call for 26 Dec, told to Mihir as one to watch: CJ-3 / 4 if Haj Ali and Rova both sail before 18:00 on 27 Dec — about 30 % · PROGRAMME 26.12: not berthed; Sarocha Naree (SGR 1) is berthed by signal at CJ-5, so both SAAGAR places stay taken'))
B.wrow('Kypros Bravery', q('NOT in the advance call for 26 Dec: CJ-7 and CJ-8 are taken — CJ-8 by CSSC CAPE TOWN (HP 1, "HP (49.5K)") to about 22:20 on 28 Dec, CJ-7 by Eva Shanghai ("SR NO.7") · PROGRAMME 26.12: not berthed'))
B.wrow('Aquavita Air', q('NOT in the advance call for 26 Dec: no berth takes her 229 m — CJ-8 is CSSC Cape Town\'s, and CJ-16 needs 171¼–188 for her length while Singan lies at CJ-15A to 171¾ · PROGRAMME 26.12: not berthed. No list came for 25 Dec, so her arrival (ETA 11:00 on 25 Dec) is not confirmed on paper'))
B.wrow('Sword', q('PROGRAMME 26.12: not berthed. Ready from 10:30 on 25 Dec by the last list; no rank is printed for her yet, so the engine does not place her'))

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Sarocha Naree', [("etb:null,", "etb:'12-26',")], S + ": IN on completion · OTB → CJ-5 · 29¾–38½ · pilot Verma — behind Lanna Naree (out on completion, about 03:00 on 26 Dec) → alongside about 05:15 on 26 Dec, est. By signal; programme 26.12 does not print her. The firm call of 25 Dec had her here")
tl('Bell Bay', [], P + ": not berthed — now the only log vessel waiting and ready; both SAAGAR places are taken (Sarocha Naree CJ-5, Singan CJ-15A). Advance call for 26 Dec: one to watch for CJ-3 / 4 under General, about 30 %")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 24.12 and DPR 23.12, the signal sheets to the evening sheet of 25 Dec (disp 17:20), list 24.12 (revised) and programme 26.12',", ln); assert 'programme 26.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties: the berth lines re-written in place (no list came; names from the waiting / expected lines already on the board) ----------------
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a); blk = B.s[a:e]
def take(name):          # a vessel leaves the waiting / expected lines of the block
    global blk
    m = re.search(r"\n  \{n:'" + re.escape(name) + r"',[^\n]*", blk)
    if not m: B.die('LIQ: not on the lines: ' + name)
    ln = m.group(0); d = {}
    for f in ('c', 'ie', 'rank', 'ag', 'rem'):
        mm = re.search(r"\b" + f + r":'((?:[^'\\]|\\.)*)'", ln); d[f] = mm.group(1) if mm else ''
    for f in ('q', 'loa'):
        mm = re.search(r"\b" + f + r":([0-9.]+)", ln); d[f] = float(mm.group(1)) if mm else None
    rest = blk[:m.start()] + blk[m.end():]
    blk = re.sub(r",(\n \],)", r"\1", rest) if re.search(r",\n \],", rest) else rest
    return d
def berth(b):
    m = re.search(r"\n  \{b:'" + b + r"',[^\n]*", blk); assert m, b; return m
def now_of(ln):
    i = ln.index(",now:{") + 5; depth = 0
    for j in range(i, len(ln)):
        if ln[j] == '{': depth += 1
        elif ln[j] == '}':
            depth -= 1
            if depth == 0: return ln[i:j + 1]
def fld(obj, f, num=False):
    mm = re.search(r"\b" + f + (r":([0-9.]+)" if num else r":'((?:[^'\\]|\\.)*)'"), obj); return (float(mm.group(1)) if num else mm.group(1)) if mm else None
def raw(x): return x   # text already escaped inside the block
def setb(b, text):
    global blk
    m = berth(b); tail = ',' if m.group(0).rstrip().endswith(',') else ''
    blk = blk[:m.start()] + "\n  " + text + tail + blk[m.end():]
def prev_from(nowobj, out, by):
    return "prev:{n:'%s',c:'%s',q:%s,u:'MT',ie:'%s',ag:'%s',out:'%s',outBy:'%s'}" % (fld(nowobj, 'n'), fld(nowobj, 'c'), ('%g' % fld(nowobj, 'q', True)), fld(nowobj, 'ie'), fld(nowobj, 'ag'), out, q(by))
def now_new(name, d, f, note):
    return "now:{n:'%s',c:'%s',q:%s,u:'MT',ie:'%s',loa:%s,f:'%s',est:1,nm:'',rank:'%s',ag:'%s',note:'%s'}" % (q(name), d['c'], ('%g' % d['q']), d['ie'] or 'IMP', ('%g' % d['loa']) if d['loa'] else 'null', f, d['rank'], d['ag'], q(note) + ' · ' + d['rem'])
def nxt(name, d, how):
    return "next:{n:'%s',rank:'%s',c:'%s',q:%s,u:'MT',ag:'%s',how:'%s'}" % (q(name), d['rank'], d['c'], ('%g' % d['q']), d['ag'], q(how) + ' · ' + d['rem'])
def keep_now(b, out, by, nx=None):      # the vessel alongside is signalled out at an hour still to come (or just past), the next one named
    ln = berth(b).group(0).strip().rstrip(','); o = now_of(ln); i = ln.index(o) + len(o)
    pre = ln[:i]; setb(b, pre + ",out:'%s',outBy:'%s'" % (out, q(by)) + ((',' + nx) if nx else '') + "}")
# OJ-1 Xena out 09:00 on 26 Dec → Bristol Trader
d = take('Bristol Trader'); keep_now('OJ-1', '12-26 09:00', P + ': OUT 26 Dec 09:00 · ' + S + ': OUT 09:00 · "RT" · pilot Deepak', nxt('Bristol Trader', d, S + ': IN on completion · OTB → OJ-1 · "FLOOD" · pilot Deepak · ' + P + ': IN at OJ-1 behind Xena · starboard'))
# OJ-4 Bow Neon out 19:30 on 25 Dec → Aurelian alongside about 21:30
ln = berth('OJ-4').group(0).strip().rstrip(','); o = now_of(ln); d = take('Aurelian')
setb('OJ-4', "{b:'OJ-4'," + prev_from(o, '12-25 19:30', S + ': OUT 19:30 on 25 Dec · pilot Yadav · ' + P + ': OUT 25 Dec 19:30 · draft 9.0 m · night sailing') + "," + now_new('Aurelian', d, '12-25 21:30', S + ': IN on completion · OTB → OJ-4 · pilot Yadav — behind Bow Neon (out 19:30), alongside about 21:30 on 25 Dec, est · ' + P + ': IN at OJ-4 · night berthing') + "}")
# OJ-5 Lady Yasso out 23:00 on 25 Dec → Vari Trader
d = take('Vari Trader'); keep_now('OJ-5', '12-25 23:00', S + ': OUT 23:00 on 25 Dec · pilot Yadav (programme 26.12 had 05:30 on 26 Dec · draft 7.5 m) — the signal hour', nxt('Vari Trader', d, S + ': IN on completion · OTB → OJ-5 · "FLOOD" · pilot Yadav — about 01:00 on 26 Dec, est; the name is hard to read on the sheet · ' + P + ': "MT PRELUDE / MT VARI TRADER — whichever is ready to berth"'))
# OJ-6 Culture out 06:00 on 26 Dec
keep_now('OJ-6', '12-26 06:00', S + ': OUT 06:00 on 26 Dec · "RT" · pilot Deepak (programme 26.12 had 04:00 · draft 10.1 m · night sailing) — the signal hour; nobody is named behind her')
# OJ-7 Seaconger out 22:00 on 25 Dec → Esteem Houston
m = berth('OJ-7'); ln = m.group(0).strip().rstrip(','); o = now_of(ln); i = ln.index(o) + len(o); d = take('Esteem Houston')
setb('OJ-7', ln[:i] + ",out:'12-25 22:00',outBy:'" + q(S + ': OUT 22:00 on 25 Dec · pilot Verma · ' + P + ': OUT 25 Dec 22:00 · draft 7.8 m · night sailing — the earlier programme had 17:15 and named "BANGKOK TRADER" behind her; Bristol Trader goes to OJ-1 instead') + "'," + nxt('Esteem Houston', d, S + ': IN on completion · OTB → OJ-7 · "FLOOD" · pilot G. Raj — about 02:15 on 26 Dec, est · ' + P + ': IN at OJ-7 · night berthing, starboard (the programme spells her "ESTEEM HOUSTAN")') + "}")
i = blk.index("',src:'"); j = blk.index("\n berths:[")
blk = ("const LIQ={prog:'" + q("PROGRAMME 26.12 and the EVENING SHEET of 25 Dec: OJ-4 Bow Neon OUT 19:30 on 25 Dec → AURELIAN · OJ-7 Seaconger OUT 22:00 → ESTEEM HOUSTON · OJ-5 Lady Yasso OUT 23:00 → VARI TRADER (programme: \"Prelude / Vari Trader, whichever is ready\") · OJ-6 Culture OUT 06:00 on 26 Dec · OJ-1 Xena OUT 09:00 on 26 Dec → BRISTOL TRADER · TRADE NOTICE 3246 of 24 Dec: OJ-3 WITHDRAWN 28 to 30 DEC (Phase-II pipeline revamping), after the working vessel sails · waiting and expected lines are still those of list 24.12 as revised — no list came for 25 Dec")
       + "',src:'HM signal 25 Dec evening sheet (disp 1720) · programme 26.12 · DPA berthing list 24.12.26 (revised) · DPR 24.12 (0700)',asOf:'12-25 23:01'," + blk[j:])
B.s = B.s[:a] + blk + B.s[e:]

# ---------------- Tuna ----------------
o = "{b:'TT-4',n:'Star Norita',"; assert B.s.count(o) == 1
a = B.s.index(o); e = B.s.index("\n", a); ln = B.s[a:e]
assert ln.count("next:'nobody named',note:'") == 1
ln = ln.replace("next:'nobody named',note:'", "next:'nobody named',note:'" + q(P + ": OUT 26 DEC 07:00 · draft 6.5 m — nobody is named behind her. "))
B.s = B.s[:a] + ln + B.s[e:]
B.rep("· programme 25.12 prints nothing for Tuna ·", "· PROGRAMME 26.12: STAR NORITA OUT of TT-4 at 07:00 on 26 Dec, nobody named behind her ·")
B.save(); print('saved 157c')
