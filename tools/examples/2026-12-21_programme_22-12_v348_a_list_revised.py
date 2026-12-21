#!/usr/bin/env python3
# apply145a — v348 part 1 (Mihir 21 Dec 17:59, no text, AFTER the meeting of 21 Dec): DAILY BERTHING LIST 21.12.2026 REVISED after the meeting (saved 15:11 on 21 Dec) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 21.12 (revised)'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'TUGBOURBONLIBERTY239WITHBARGEGLOBO1801': 'TUGBOURBONLIBERTY239BARGEGLOBO1801', 'SEAGAUTAM': 'SEAGAUTAMNEXTCALL', 'TUGDIMITRADBAF281': 'TUGDIMITRABARGEAF281', 'PAIWANACE': 'PAIWANACERICENEXTCALL', 'MONDALCOSMOS': 'MONDIALCOSMOS', 'TUGCHANDRANEPTUNEALAACRITY99': 'TUGCHANDRANEPTUNEBARGEALAACRITY99', 'PRINCESSMANISSA': 'PRINCESSMANISSASUGARNEXTCALL', 'TUGVARAHIBARGEAKG11': 'TUGVARAHIBARGEAKG11NEXTCALL', 'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/work/in35/list2112b.json'))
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
    L = 'LIST 21.12 (revised)'; P = 'PROGRAMME 22.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    for n in ('Amalfi', 'Yasa Mimosa', 'Darya Tiana'): B.wdel(n)   # programme 22.12 berths them — they go to the quay
    B.wrow('Nesreena', q(P + ': NOT berthed — Topaz Tobol is not printed outward for the third day · STL 1 · GEN 6 · "CJ 13-16, SR NO 7"'))
    B.wrow('Sarocha Naree', q(P + ': NOT berthed — the second SAAGAR place went to AMALFI, coal, printed "SGR" at CJ-7: with a log vessel (Spica Eternity) on one place, the other is the BULK place (rules 41 to 43) · SGR 2 · GEN 4'))
    B.wrow('Singan', q(P + ': NOT berthed — Lanna Naree is not printed outward (she is warped to 31–39), so CJ-5 did not come up; the second SAAGAR place went to Amalfi (bulk) · SGR 3 · GEN 7'))
    B.wrow('Haj Ali', q(P + ': NOT berthed — no General place came free (Lanna Naree not declared) · GEN 1 · "2SC"'))
    B.wrow('Vishva Vijay', q('(ETA sheet) ETA and readiness now 03:00 on 21 Dec · HP Y · SGR Y · "30K,25K,8K. SR NO7" · still on the expected sheet after the meeting — ' + P + ' gives her nothing'))
    B.wrow('CSSC Cape Town', q('(ETA sheet) ETA and readiness now 06:00 on 22 Dec (was 02:00, N/A) · HP Y · SGR Y · "30K/25K/ SR NO.7" · US steam coal 111,605 MT · 255 m · draught 14.12 m'), rdy='12-22 06:00')
    B.wrow('Orient Glory', q('(ETA sheet) ETA and readiness now 01:00 on 22 Dec'), rdy='12-22 01:00')
    B.wrow('Sword', q('(ETA sheet) ETA and readiness put back to 12:00 on 23 Dec (was 20:00 on 22 Dec)'), rdy='12-23 12:00')
    B.wrow('Lolo Gate', q('remark now "SR.NO 07. . Seniority swap with MV VORTEX BULK" — the words "owner-charterer dispute" are gone · still N/A'))
    NEW = [
     W('Tan Binh 359', 'Anthracite (jumbo bags)', 10000, 'MT', 149.81, 6.5, None, '', L + ': (ETA sheet) NEW · anthracite in jumbo bags 10,000 MT EXP · 149.81 m · draught 6.5 m · ETA 18:00 on 22 Dec · N/A · agent Gautam Freight'),
     W('Kypros Bravery', 'Steam coal', 74786, 'MT', 225, 14.3, None, 'HP:98', L + ': (ETA sheet) NEW · steam coal 74,786 MT IMP · 225 m · draught 14.3 m · ETA 20:00 on 23 Dec · N/A · HP Y · "30K/25K/8K. CJ 07 TO 09" · agent Gautam Freight'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Tan Binh 359': '12-22 18:00', 'Kypros Bravery': '12-23 20:00'})
    for n in ('Yasa Mimosa',): eta.pop(n, None)
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 21.12 (revised)" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa', 'Pioneer Harmony', 'Manali', 'Seagautam (next call)', 'Kadhim', 'Rider', 'Zhe Hai 1', 'Alisios', 'TB Pisces (salt, next call)', 'Spica Eternity', 'Amalfi', 'Yasa Mimosa', 'Darya Tiana')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 21.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b: print('SR7: not on the waiting board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 21.12 revised (rebuilt with every list)\n" + B.s[m.end():]
    k = "'Orient Glory':'IMP','Sword':'EXP','NJ Mars':'EXP'}); // list 21.12"; assert B.s.count(k) == 1
    B.s = B.s.replace(k, k + "\nObject.assign(AG,{'Tan Binh 359':'Gautam Freight','Kypros Bravery':'Gautam Freight'});Object.assign(IE,{'Tan Binh 359':'EXP','Kypros Bravery':'IMP'}); // list 21.12 (revised)")
    B.save(); print('saved 145a')
