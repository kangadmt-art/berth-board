#!/usr/bin/env python3
# apply160c — v363 part 3: the firm call of 26 Dec SCORED against programme 27.12 (0 of 3); the ADVANCE CALL for the meeting of 27 Dec (sent 17:00 on 26 Dec); waiting-board notes; timber; oil jetties; Tuna.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 27.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
P = 'PROGRAMME 27.12'; S = 'HM SIGNAL 26 Dec day sheet, last issue (disp 16:20)'; L = 'LIST 26.12 (revised)'; D = 'DPR 26.12'

# ---------------- meeting log ----------------
k = "\n {d:'12-26',at:'12-26 11:07',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
SC = ("SCORED AGAINST PROGRAMME 27.12 — NONE OF THE 3 GOT A BERTH. The port berthed two tug-and-barge calls, both at CJ-16 behind El Matador (Tug Bourbon Liberty 239 + barge, \"CSTL\", 183¼–188; Tug Dimitra + barge AF 281, \"PROJ\", 174½–181), and shifts Rova from CJ-4 to CJ-13 (\"24H\", on her agent's request). "
      "(1) SATURN J CJ-2 — WRONG: True Mariner is not printed outward, for the second day (list ETC now 18:58 on 26 Dec). If Saturn J is berthed by a signal before 18:00 on 27 Dec she is added here and counts. "
      "(2) ROYAL CHIBA CJ-16 — WRONG: the berth went to the two tugs. The risk was written in the call (the coastal tug first) and the board still named Royal Chiba — the Coastal line and the steel / project line come before a quote vessel in the vacant Govt place. "
      "(3) JSW MANIKGAD CJ-4 — WRONG: Rova was not declared; she shifts to CJ-13 and nobody is printed into the gap she leaves. "
      "COMPLETIONS: El Matador (11:00 on 27 Dec), Nesreena (10:00) — declared, as called; Rider (17:30) — declared, called \"perhaps\"; True Mariner — called, not printed; Rova — \"perhaps\", shifted instead. Tan Binh 267, left out of the call, had not arrived (ETA moved to 12:00 on 27 Dec). ")
for o, n in [("prog:'',", "prog:'27.12',"), ("got:[],", "got:[['Tug Bourbon Liberty 239 + barge Globo 1801','16'],['Tug Dimitra + barge AF 281','16']],"), ("note:'FIRM CALL SENT 11:07 on 26 Dec", "note:'" + q(SC) + "FIRM CALL SENT 11:07 on 26 Dec")]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
ML = {'d': '12-27', 'at': '12-26 17:00', 'basis': 'ADVANCE CALL — programme 27.12 + list 26.12 (revised) + DPR 26.12 + the day sheet of 26 Dec to its last issue (disp 16:20). Sent to Mihir at 17:00 on 26 Dec; to be made firm when list / DPR 27.12 come', 'prog': '',
      'call': [['Saturn J', '2'], ['Prince Khaled', '4']], 'got': [],
      'note': "ADVANCE CALL SENT 17:00 on 26 Dec — two berths: "
              "(1) SATURN J → CJ-2 behind True Mariner — about 60 %. True Mariner had 2,387 MT left at 07:00 on 26 Dec and her list ETC is 18:58 on 26 Dec; she is on no programme, but vessels have left and come to this berth on signals (Marina L out, True Mariner in). Saturn J is GEN 1. "
              "(2) PRINCE KHALED → CJ-4, into the gap Rova leaves when she shifts to CJ-13 — about 55 %. He is ready from 11:00 on 26 Dec, GEN 2, rice bags 7,800 MT, 126 m, \"2 SC\" (two shore cranes); a General place is vacant since El Matador is declared, and Saturn J (197.5 m) does not fit the 7 panels between Haj Ali and Sarocha Naree. THE OTHER CLAIMANT for the same gap: JSW Manikgad (CSTL 2, \"SPACE A/C. REQUIRE SHORE CRANES BERTH.\") — the Coastal place is held by the tug Bourbon Liberty until she is done. "
              "TOLD TO MIHIR AS ONES TO WATCH, NOT IN THE COUNT — to be settled with DPR 27.12: KYPROS BRAVERY (HP 1) → CJ-8 if CSSC Cape Town is done before 18:00 on 28 Dec (about 21:20 at her bid of 49,500 a day; quote vessels have been beating their quotes), or → CJ-9 behind Ri Yun; ROYAL CHIBA → CJ-16 once both tugs are done. "
              "DECLARE: True Mariner (unless she has sailed on a signal), Rova (24H at CJ-13), Tug Bourbon Liberty; perhaps Tug Dimitra, Ri Yun, CSSC Cape Town. NOT Haj Ali, and Orient Glory only if she works faster (5,892 CBM a day gives 29 Dec, her list ETC is 16:34 on 28 Dec). To be scored against programme 28.12."}
B.s = B.s[:a] + " " + js(ML) + ",\n" + ln + B.s[e:]
B.wrow('Saturn J', q('ADVANCE CALL for the meeting of 27 Dec (sent 17:00 on 26 Dec): CJ-2 behind True Mariner — about 60 % · PROGRAMME 27.12: NOT berthed — True Mariner is not printed outward, for the second day'))
B.wrow('Prince Khaled', q('ADVANCE CALL for the meeting of 27 Dec (sent 17:00 on 26 Dec): CJ-4, into the gap Rova leaves — about 55 %'))
B.wrow('JSW Manikgad', q('NOT in the advance call for 27 Dec — the other claimant for the CJ-4 gap; the board takes Prince Khaled (GEN 2, a General place vacant) while the Coastal place is the tug\'s · PROGRAMME 27.12: NOT berthed — Rova was not declared; she shifts to CJ-13 and nobody is printed into CJ-4. The firm call of 26 Dec had her there'))
B.wrow('Royal Chiba', q('NOT in the advance call for 27 Dec — one to watch: CJ-16 once both tugs are done · PROGRAMME 27.12: NOT berthed — CJ-16 went to the two tug-and-barge calls (CSTL and PROJ). The firm call of 26 Dec had her there'))
B.wrow('Kypros Bravery', q('NOT in the advance call for 27 Dec — one to watch: CJ-8 if CSSC Cape Town is done before 18:00 on 28 Dec, or CJ-9 behind Ri Yun; to be settled with DPR 27.12'))
B.wrow('Tan Binh 267', q('NOT in the advance call for 27 Dec: still on the expected sheet (ETA 12:00 on 27 Dec); the engine has her at CJ-15 behind Orient Glory, whose DPR rate gives 29 Dec'))

# ---------------- timber ----------------
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 26.12 (no DPR came for 25.12), the signal sheets to the last issue of the day sheet of 26 Dec (disp 16:20), list 26.12 (revised) and programme 27.12',", ln); assert 'programme 27.12' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties: berth lines kept and turned; waiting and expected lines from the revised list ----------------
exec(open('/home/claude/work/seg160_liq.py').read())
def part(name):
    for x in ow + oe:
        if x['n'].upper().replace(' (LPG/C)', '') == name.upper(): return x
    B.die('not on the list: ' + name)
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a); blk = B.s[a:e]
i0 = blk.index("\n berths:[\n") + len("\n berths:[\n"); i1 = blk.index("\n ],\n wait:[")
lines = [x.strip().rstrip(',') for x in blk[i0:i1].split('\n') if x.strip()]; assert len(lines) == 7, len(lines)
def now_end(ln):
    i = ln.index(",now:{") + 5; depth = 0
    for j in range(i, len(ln)):
        if ln[j] == '{': depth += 1
        elif ln[j] == '}':
            depth -= 1
            if depth == 0: return j + 1
def nxt(name, how):
    d = part(name); return "next:{n:'%s',rank:'%s',c:'%s',q:%s,u:'MT',ag:'%s',how:'%s'}" % (q(d['n']), q(d.get('rank') or ''), q(d['c']), ('%g' % d['q']) if d.get('q') else 'null', q(d.get('ag') or ''), q(how + ((' · ' + d['rem']) if d.get('rem') else '')))
def turn(b, out, by, nx=None):
    for i, ln in enumerate(lines):
        if ln.startswith("{b:'%s'," % b):
            j = now_end(ln); lines[i] = ln[:j] + ",out:'%s',outBy:'%s'" % (out, q(by)) + ((',' + nx) if nx else '') + "}"; return
    B.die('no berth ' + b)
turn('OJ-2', '12-26 17:00', S + ': OUT 17:00 on 26 Dec · pilot Bali (18:30 on the 11:59 issue)', nxt('SK Catalonia', S + ': IN on completion · OTB → OJ-2 · pilot Karan — behind Bangkok Chemi, alongside about 19:15 on 26 Dec, est · ' + P + ': SK CATALONIA OUT again at 06:00 on 27 Dec (draft 6.2 m) → EVA GOLD'))
turn('OJ-3', '12-26 17:30', S + ': OUT 17:30 on 26 Dec · pilot Karan', nxt('Saehan Kostar', S + ': IN on completion · OTB → OJ-3 · pilot Bali — behind Mistral Wind, alongside about 19:45 on 26 Dec, est · TRADE NOTICE 3246: OJ-3 is withdrawn from 28 to 30 Dec, after the working vessel sails'))
turn('OJ-4', '12-27 17:30', P + ': AURELIAN OUT 27 Dec 17:30 · draft 10.2 m — the programme prints this row against "OJ-3"; she lies at OJ-4 (list and DPR) · ' + L + ': norm now 250, ETC 29 Dec 06:54', nxt('Sky Joy', P + ': IN behind Aurelian (row printed against "OJ-3")'))
turn('OJ-5', '12-27 12:30', P + ': OUT 27 Dec 12:30 · draft 6 m', nxt('Gas Aqua', P + ': IN at OJ-5 · starboard · ETA 10:00 on 27 Dec · arrival draft 9.90 m'))
d = part('Marvels')
for i, ln in enumerate(lines):
    if ln.startswith("{b:'OJ-6',"):
        assert ln.endswith(",now:null}")
        lines[i] = ln[:-len("now:null}")] + "now:{n:'Marvels',c:'%s',q:%s,u:'MT',ie:'%s',loa:%s,f:'12-26 21:00',est:1,nm:'',rank:'%s',ag:'%s',note:'%s'}}" % (q(d['c']), '%g' % d['q'], d.get('ie') or 'IMP', ('%g' % d['loa']) if d.get('loa') else 'null', q(d.get('rank') or ''), q(d.get('ag') or ''), q(P + ': IN at OJ-6 · "NIGHT STARBOARD" — no hour is printed; about 21:00 on 26 Dec is the board\'s guess' + ((' · ' + d['rem']) if d.get('rem') else '')))
names = {'MARVELS'}
ow = [x for x in ow if x['n'].replace(' (LPG/C)', '').upper() not in names]; oe = [x for x in oe if x['n'].replace(' (LPG/C)', '').upper() not in names]
B.s = B.s[:a] + ("const LIQ={prog:'" + q("PROGRAMME 27.12 and the day sheet of 26 Dec: OJ-2 Bangkok Chemi OUT 17:00 on 26 Dec → SK CATALONIA, who is OUT again at 06:00 on 27 Dec → EVA GOLD · OJ-3 Mistral Wind OUT 17:30 on 26 Dec → SAEHAN KOSTAR · OJ-6 MARVELS in tonight (night berthing) · OJ-5 Vari Trader OUT 12:30 on 27 Dec → GAS AQUA (LPG/C, ETA 10:00) · OJ-4 Aurelian OUT 17:30 on 27 Dec → SKY JOY (the programme prints that row against \"OJ-3\") · TRADE NOTICE 3246: OJ-3 WITHDRAWN 28 to 30 DEC (Phase-II pipeline revamping), after the working vessel sails")
  + "',src:'programme 27.12 · HM signal 26 Dec day sheet (last issue, disp 1620) · DPA berthing list 26.12.26 (revised) · DPR 26.12 (0700)',asOf:'12-26 16:56',\n berths:[\n  "
  + ",\n  ".join(lines) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
print('OJ wait', len(ow), 'eta', len(oe))

# ---------------- Tuna ----------------
o = "{b:'TT-3',n:'Star Altair',"; assert B.s.count(o) == 1
a = B.s.index(o); e = B.s.index("\n", a); ln = B.s[a:e]
assert ln.count("note:'") == 1
ln = ln.replace("note:'", "note:'" + q(P + ": OUT 27 DEC 10:40 · draft 8.5 m → PAN BICORN in behind her. "))
B.s = B.s[:a] + ln + B.s[e:]
B.rep("const TUNA={src:'DPA berthing list 26.12.26 and DPR 26.12:", "const TUNA={src:'PROGRAMME 27.12: STAR ALTAIR OUT of TT-3 at 10:40 on 27 Dec → PAN BICORN · DPA berthing list 26.12.26 and DPR 26.12:")
for o, n in (("'Dl Dahlia'", "'DL Dahlia'"), ("'Sk Catalonia'", "'SK Catalonia'"), ("'Jbu Opal'", "'JBU Opal'"), ("'Gc Beryl'", "'GC Beryl'"), ("'Mtm Kobe'", "'MTM Kobe'")):
    if B.s.count(o): B.s = B.s.replace(o, n)
B.save(); print('saved 160c')
