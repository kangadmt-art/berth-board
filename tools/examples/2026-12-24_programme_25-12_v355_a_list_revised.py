#!/usr/bin/env python3
# apply152a — v355 part 1 (Mihir 24 Dec 15:35, no text, AFTER the meeting of 24 Dec): DAILY BERTHING LIST 24.12.2026 REVISED after the meeting (saved 14:59 on 24 Dec) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 24.12 (revised)'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254', 'TUGBOURBONLIBERTY239WITHBARGEGLOBO1801': 'TUGBOURBONLIBERTY239BARGEGLOBO1801', 'SEAGAUTAM': 'SEAGAUTAMNEXTCALL', 'TUGDIMITRADBAF281': 'TUGDIMITRABARGEAF281', 'PAIWANACE': 'PAIWANACERICENEXTCALL', 'MONDALCOSMOS': 'MONDIALCOSMOS', 'TUGCHANDRANEPTUNEALAACRITY99': 'TUGCHANDRANEPTUNEBARGEALAACRITY99', 'PRINCESSMANISSA': 'PRINCESSMANISSASUGARNEXTCALL', 'TUGVARAHIBARGEAKG11': 'TUGVARAHIBARGEAKG11NEXTCALL', 'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/work/in42/list2412b.json'))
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
    L = 'LIST 24.12 (revised)'; P = 'PROGRAMME 25.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    for n in ('Haj Ali', 'Hasoonlit', 'Manami Coral', 'Sarocha Naree', 'Haje Nafela', 'Singan'): B.wdel(n)   # programme 25.12 berths them — they go to the quay
    B.wrow('Saturn J', q(P + ': NOT berthed. GEN 3, but no berth that came free takes her 197.5 m: the two gaps left over went "SPACE A/C" to Manami Coral (120 m, CJ-4) and Haje Nafela (169.5 m, CJ-6), and Lanna Naree\'s berth went to the SAAGAR line (Sarocha Naree)'))
    B.wrow('Eva Shanghai', q('8K 1 · GEN 6 · ' + P + ': NOT berthed — the 6.5K place at CJ-1 went to HASOONLIT, made ready at the meeting with an 8K "Y": reported 3 Dec, she stands before Eva Shanghai (reported 10 Dec) by her reporting date'))
    B.wrow('CSSC Cape Town', q('HP 1 · SGR 4 · GEN 11 · ' + P + ': NOT berthed — CJ-7 went to DARYA TIANA\'s shift from CJ-4 and CJ-6 "SPACE A/C" to Haje Nafela. THE BOARD HAD CALLED HER for CJ-6 / 7 at about 60 % — wrong. Two berths side by side next come free at CJ-7 and CJ-8, about 27 Dec'))
    B.wrow('Kypros Bravery', q('HP 2 · GEN 15 · ' + P + ': not berthed — CJ-7 went to Darya Tiana\'s shift'))
    B.wrow('Bell Bay', q('SGR 3 · GEN 10 · now the senior log vessel waiting: Sarocha Naree and Singan are berthed on programme 25.12'))
    B.wrow('Royal Chiba', q('(ETA sheet) ETA and readiness now 15:00 on 24 Dec · 24-HOURS Y · "CJ-09. 30K/25K/10K/8K."'))
    B.wrow('Hermeez', q('(ETA sheet) ETA and readiness now 23:00 on 24 Dec · remark now "CJ-7,8,13 TO 16, BANDAR BASIN. NORTH" · ' + P + ': BANDAR BASIN, north side — on arrival, arrival draft 3.60 m'))
    B.wrow('Aquavita Air', q('(ETA sheet) ETA and readiness now 11:00 on 25 Dec · HP Y · "30K/25K/10K/8K. SR NO 7" · iron ore pellets 79,860 MT · 228.96 m · 14.5 m'))
    B.wrow('Sword', q('(ETA sheet) ETA and readiness now 10:30 on 25 Dec (was 12:00 on 24 Dec) · "CJ-01 TO 04"'))
    B.wrow('Leya', q('(ETA sheet) ETA now 00:00 on 25 Dec (was 12:00 on 24 Dec) · N/A'))
    NEW = [
     W('JSW Manikgad', 'Bentonite', 7800, 'MT', 122, None, None, 'COASTAL:98', L + ': (ETA sheet) NEW · bentonite 7,800 MT EXP · 122 m · ETA 09:00 on 25 Dec · N/A · COASTAL Y · agent Atlantic Shg'),
     W('Bomustafa O', 'Rice bags', 24000, 'MT', 157.26, 6, None, '', L + ': (ETA sheet) NEW · rice bags 24,000 MT EXP · 157.26 m · draught 6 m · ETA 27 Dec · N/A · agent DBC'),
     W('Haj Mohamad', 'Rice bags', 21500, 'MT', 164.5, 5.5, None, '', L + ': (ETA sheet) NEW · rice bags 21,500 MT EXP · 164.5 m · draught 5.5 m · ETA 27 Dec · N/A · agent DBC'),
     W('Orient Glory (next call)', 'Rice bags', 26500, 'MT', 177, None, None, '', L + ': (ETA sheet) NEW · her NEXT CALL, to load rice bags 26,500 MT for export after her logs · 177 m · ETA printed 28 Dec · N/A · agent BS Shg'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'JSW Manikgad': '12-25 09:00', 'Bomustafa O': '12-27 00:00', 'Haj Mohamad': '12-27 00:00', 'Orient Glory (next call)': '12-28 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 24.12 (revised)" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa', 'Pioneer Harmony', 'Manali', 'Seagautam (next call)', 'Kadhim', 'Rider', 'Zhe Hai 1', 'Alisios', 'TB Pisces (salt, next call)', 'Spica Eternity', 'Amalfi', 'Yasa Mimosa', 'Darya Tiana', 'Vishva Vijay', 'Orient Glory', 'Nesreena', 'Lolo Gate',
            'Haj Ali', 'Hasoonlit', 'Manami Coral', 'Sarocha Naree', 'Haje Nafela', 'Singan')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 24.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    bn.update({'JSWMANIKGAD': 'JSW Manikgad', 'BOMUSTAFAO': 'Bomustafa O', 'HAJMOHAMAD': 'Haj Mohamad'})
    s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b: print('SR7: not on the waiting board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 24.12 revised (rebuilt with every list)\n" + B.s[m.end():]
    k = "Object.assign(AG,{'Tan Binh 359':'Gautam Freight','Kypros Bravery':'Gautam Freight'});"; assert B.s.count(k) == 1
    B.s = B.s.replace(k, "Object.assign(AG,{'JSW Manikgad':'Atlantic Shg','Bomustafa O':'DBC','Haj Mohamad':'DBC','Orient Glory (next call)':'BS Shg','Hasoonlit':'GAC Shg','Haje Nafela':'Excel Infra'});Object.assign(IE,{'JSW Manikgad':'EXP','Bomustafa O':'EXP','Haj Mohamad':'EXP','Orient Glory (next call)':'EXP','Hasoonlit':'EXP','Haje Nafela':'EXP'}); // list 24.12 (revised)\n" + k)
    B.save(); print('saved 152a')
