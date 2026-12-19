#!/usr/bin/env python3
# apply142a — v345 part 1 (Mihir 20 Dec 02:47, no text, AFTER the meeting of 19 Dec): DAILY BERTHING LIST 19.12.2026 REVISED after the meeting (saved 15:55 on 19 Dec) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 19.12 (revised)'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'SEAGAUTAM': 'SEAGAUTAMNEXTCALL', 'TUGDIMITRADBAF281': 'TUGDIMITRABARGEAF281', 'PAIWANACE': 'PAIWANACERICENEXTCALL', 'MONDALCOSMOS': 'MONDIALCOSMOS', 'TUGCHANDRANEPTUNEALAACRITY99': 'TUGCHANDRANEPTUNEBARGEALAACRITY99', 'PRINCESSMANISSA': 'PRINCESSMANISSASUGARNEXTCALL', 'TUGVARAHIBARGEAKG11': 'TUGVARAHIBARGEAKG11NEXTCALL', 'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/work/in32/list1912b.json'))
K = ['GOV', 'COASTAL', 'HP', 'SAAGAR', '24H', '8K', 'STL', 'GEN']; LBL = {'GOV': 'GOV', 'COASTAL': 'CSTL', 'HP': 'HP', 'SAAGAR': 'SGR', '24H': '24H', '8K': '8K', 'STL': 'STL', 'GEN': 'GEN'}
def cj(sheet):
    out, sec = [], None
    for r in LJ[sheet]:
        r = [('' if x is None else str(x).strip()) for x in r] + [''] * 25
        if r[3] == 'CARGO JETTY VESSELS': sec = 'CJ'; continue
        if r[3] in ('OIL TANKERS', 'CONTAINERS', 'TUNA VESSELS', 'VADINAR'): sec = r[3]; continue
        if sec == 'CJ' and r[1] == 'CJ': out.append(r)
    return out
def dm(x):
    m = re.match(r'\d{4}-(\d\d)-(\d\d) (\d\d):(\d\d)', x or ''); return '%s-%s %s:%s' % m.groups() if m else ''
def say(t): return '%d %s %s' % (int(t[3:5]), 'Nov' if t[:2] == '11' else 'Dec', t[6:])
SKIP = set(); seen = set(); done = []; REPN = {}
for r in cj('WAITING LIST'):
    nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
    if not b: print('NEW on waiting sheet, not on board:', r[3:12], r[12:22]); continue
    if b not in board: print('ON WAITING SHEET, AT BERTH ON BOARD:', b, r[10:22]); continue
    seen.add(b)
    if b in SKIP: continue
    o = board[b]; rk = {}
    for i, k in enumerate(K):
        v = r[12 + i]
        if re.fullmatch(r'\d+(\.0)?', v): rk[k] = int(float(v))
        elif v == 'Y' and k != 'STL': rk[k] = 98
    rks = ','.join(("'%s'" % k if k[0].isdigit() else k) + ':' + str(v) for k, v in rk.items())
    rdy = dm(r[11]); rep = dm(r[10]); REPN[b] = rep
    same = (rks.replace(' ', '') == o['rk'].replace(' ', '')) and ((rdy or 'null') == o['rdy'])
    if same: continue
    bits = []
    if o['rdy'] == 'null' and rdy: bits.append('READY — readiness ' + say(rdy) + (' · reported ' + say(rep) if rep else ''))
    elif (rdy or 'null') != o['rdy']: bits.append(('readiness now ' + say(rdy)) if rdy else 'readiness N/A')
    bits.append(' · '.join(LBL[k] + ' ' + ('Y' if v == 98 else str(v)) for k, v in rk.items()) or 'no rank printed')
    if r[21]: bits.append('"' + re.sub(r'\s+', ' ', r[21]) + '"')
    if DRY: print('CHG', b, '|', o['rk'], o['rdy'], '=>', rks, rdy)
    else: B.wrow(b, q(' · '.join(bits)), rk=rks, rdy=rdy)
    done.append(b)
print('W rows updated:', len(done))
eta = {}; edone = []
for r in cj('ETA'):
    nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm); seen.add(b) if b else None
    if not b: print('NEW on ETA sheet:', r[3:12], r[12:22]); continue
    if b not in board: print('ON ETA SHEET, AT BERTH ON BOARD:', b); continue
    eta[b] = dm(r[10])
    # 1 Dec (Kurushima): the Y flags and the readiness printed on the EXPECTED sheet are carried too — she got the steel place before she had arrived
    o = board[b]; rk = {}
    for i, k in enumerate(K):
        v = r[12 + i]
        if re.fullmatch(r'\d+(\.0)?', v): rk[k] = int(float(v))
        elif v == 'Y' and not (k == 'STL' and 'SPACE' in r[21].upper()): rk[k] = 98
    rks = ','.join(("'%s'" % k if k[0].isdigit() else k) + ':' + str(v) for k, v in rk.items())
    rdy = dm(r[11])
    if (rks.replace(' ', '') == o['rk'].replace(' ', '')) and ((rdy or 'null') == o['rdy']): continue
    bits = ['(ETA sheet) ETA ' + say(eta[b])]
    bits.append(('readiness ' + say(rdy)) if rdy else 'readiness N/A')
    bits.append(' · '.join(LBL[k] + ' ' + ('Y' if v == 98 else str(v)) for k, v in rk.items()) or 'no flag printed')
    if r[21]: bits.append('"' + re.sub(r'\s+', ' ', r[21]) + '"')
    if DRY: print('ECHG', b, '|', o['rk'], o['rdy'], '=>', rks, rdy)
    else: B.wrow(b, q(' · '.join(bits)), rk=rks, rdy=rdy)
    edone.append(b)
print('ETA rows updated:', len(edone))
print('ETA', eta)
print('ON BOARD, NOT ON LIST:', [k for k in board if k not in seen])
if not DRY:
    L = 'LIST 19.12 (revised)'
    for n in ('Pioneer Harmony', 'Manali', 'Seagautam (next call)'): B.wdel(n)   # programme 20.12 berths them — they go to V
    B.wrow('Sarocha Naree', q('her 8K/6.5K rank is GONE (it was 8K 1) — SGR 2 · GEN 5 · "SR NO 7" stay · she is off the 6.5K line'))
    B.wrow('Eva Shanghai', q('"SR NO 7. 6.5K WITHDRAWN" — her 8K rank is gone (it was 8K 2) · GEN 6 stays'))
    B.wrow('Zhe Hai 1', q('8K 2 (was 3) · SGR 4 — with Sarocha Naree and Eva Shanghai off the 6.5K line no 8K 1 is printed'))
    B.wrow('Alisios', q('(ETA sheet) readiness now "RDY" · ETA 20 Dec 11:00 (was 14:00) · HP Y · agent GFPL · "REQ-CJ-7,8,9 , 30K/25K8K. SR NO 7" — an HP bidder for the meeting of 20 Dec; her 14.1 m is over what CJ-7 / 8 take'))
    B.wrow('Amalfi', q('(ETA sheet) ETA and readiness put back to 20 Dec 18:00 (was 12:00) · HP Y · SGR Y · "30K,25K,8K. SR NO7"'))
    B.wrow('Tug Dimitra + barge AF 281', q('(ETA sheet) ETA brought forward to 20 Dec 22:00 (was 22 Dec 12:00) · project cargo 1,049 MT · "CJ-13 TO 16" · N/A'))
    B.wrow('Spica Eternity', q('PROGRAMME 20.12: NOT berthed — Erna Oldendorff is not printed outward, so no SAAGAR place came free · SGR 1 · GEN 4'))
    B.wrow('Singan', q('PROGRAMME 20.12: NOT berthed — CJ-1 behind New Faith goes to Team Bravo, shifted from CJ-16 on port convenience · SGR 3'))
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    eta.pop('Pioneer Harmony', None); eta.pop('Manali', None); eta.pop('Seagautam (next call)', None)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 19.12 (revised)" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa', 'Pioneer Harmony', 'Manali', 'Seagautam (next call)')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 19.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b: continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 19.12 revised (rebuilt with every list)\n" + B.s[m.end():]
    B.save(); print('saved 142a')
