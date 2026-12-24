#!/usr/bin/env python3
# apply151b — v354 part 2 (Mihir 24 Dec 11:46, meeting day): DAILY BERTHING LIST 24.12.2026 (as at 0700) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 24.12'); q = B.q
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
LJ = json.load(open('/home/claude/work/in41/list2412.json'))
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
    L = 'LIST 24.12'; D = 'DPR 24.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    B.wdel('Lolo Gate')   # DPR 24.12: COMPLETED 16:00 on 23 Dec at midstream, left 01:40 on 24 Dec — 26,000 MT loaded; the list still carries her (GEN 6)
    B.wrow('Saturn J', q('NUMBERED GEN 3 — after Haj Ali and True Mariner, before Sarocha Naree: the place the board gave her by her reporting date (23 Nov). No berth word in her remark'))
    B.wrow('Sarocha Naree', q('SGR 1 · GEN 4 (was GEN 3 — Saturn J is numbered above her) · "SR NO 7"'))
    B.wrow('Eva Shanghai', q('8K 1 · GEN 5 · "SR NO 7."'))
    B.wrow('Singan', q('SGR 2 · GEN 7 · "SR NO.7"'))
    B.wrow('Bell Bay', q('SGR 3 · GEN 9 · the list again prints her draught as 4.9 m — 10.2 m kept, as a loaded log vessel'))
    B.wrow('CSSC Cape Town', q('HP 1 · SGR 4 · GEN 10 · "30K,25K,SR NO7." · 254 m, 14.12 m · the at-berth sheet prints HP: NIL — no HP vessel is alongside'))
    B.wrow('Rova', q('ARRIVED 09:50 on 23 Dec and ready from then — GEN 11 · now "GUAR MEAL / PROJ CARGO 1500 / 52" · 89 m, 3.6 m · "CJ-2,3,4 REQUIRE TWO SHORE CRANES / CJ 13-16. REQUIRE HMCS"'), cargo='Guar meal + project cargo', qty=1552, loa=89, dr=3.6)
    B.wrow('Ri Yun', q('ARRIVED 18:00 on 23 Dec (four hours before her ETA) — 8K 2 · GEN 12 · "SR NO.7" · draught 10.5 m'), dr=10.5)
    B.wrow('Manami Coral', q('ARRIVED 20:30 on 23 Dec — STL 2 · GEN 13 · "Not responded.(Cargo in two holds. Pro-rata)"'))
    B.wrow('Kypros Bravery', q('ARRIVED 23:54 on 23 Dec — HP 2 · GEN 14 · "30K/25K/8K.SR NO.7.CJ 07 TO 09"'))
    B.wrow('Royal Chiba', q('(ETA sheet) readiness 12:00 on 24 Dec · 24-HOURS Y · remark now "CJ-09. 30K/25K/10K/8K." (was "GFPL")'))
    B.wrow('Leya', q('(ETA sheet) remark now "30K/25K/10K/8K. SR NO.7. TRANSHIPMENT. CJ 6-9" · ETA 12:00 on 24 Dec · N/A'))
    B.wrow('True Mariner', q('GEN 2 · list quantity now 30,100 MT · ' + D + ': at Mooring 3 — 2,504 MT in 24 h on 9 hooks; 24,950 loaded, 5,050 LEFT (the "OP/IFFCO" line shows 26,922 loaded, 3,078 left). The quantity here is now what is left: she finishes at the mooring in a day or two and is not expected to take a berth'), qty=5050)
    B.wrow('Sword', q('(ETA sheet) ETA and readiness 12:00 on 24 Dec · "CJ-01 TO 04" · ' + D + ' already carries her at midstream with 15,000 MT to load, nothing done'))
    NEW = [
     W('Hermeez', 'Steel plates', 2082, 'MT', 78.95, 3.6, None, '', L + ': (ETA sheet) NEW · steel plates 2,082 MT IMP · 78.95 m · draught 3.6 m · ETA 07:00 on 25 Dec · N/A · "CJ-7,8,13 TO 16, BANDAR BASIN." · agent Samsara'),
     W('Suvari Bay', 'Rice & sugar bags', 23500, 'MT', 153.5, 4.7, None, '', L + ': (ETA sheet) NEW · rice and sugar bags 23,500 MT EXP · 153.5 m · draught 4.7 m · ETA 26 Dec · N/A · agent DBC'),
     W('Ince Ilgaz', 'Coal', 32000, 'MT', 224.94, 13.9, None, 'HP:98', L + ': (ETA sheet) NEW · coal 32,000 MT IMP · 224.94 m · draught 13.9 m · ETA 06:30 on 27 Dec · N/A · HP Y · "CJ-06 TO 09. 25K/30K." · agent Seascape'),
     W('Nowowiejski', 'Peas in bulk', 25897, 'MT', 189.9, None, None, '', L + ': (ETA sheet) NEW · peas in bulk 25,897 MT IMP · 189.9 m · draught not printed · ETA 28 Dec · N/A · agent Atlantic Shg'),
     W('Marshal', 'Rice bags', 11000, 'MT', 115.33, 4.68, None, '', L + ': (ETA sheet) NEW · rice bags 11,000 MT EXP · 115.33 m · draught 4.68 m · ETA 28 Dec · N/A · "TWO SHORE CRANES." · agent DBC'),
     W('Libra', 'Rice bags', 23000, 'MT', 150.52, 5.28, None, '', L + ': (ETA sheet) NEW · rice bags 23,000 MT EXP · 150.52 m · draught 5.28 m · ETA 28 Dec · N/A · agent DBC'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Hermeez': '12-25 07:00', 'Suvari Bay': '12-26 00:00', 'Ince Ilgaz': '12-27 06:30', 'Nowowiejski': '12-28 00:00', 'Marshal': '12-28 00:00', 'Libra': '12-28 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 24.12" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa', 'Pioneer Harmony', 'Manali', 'Seagautam (next call)', 'Kadhim', 'Rider', 'Zhe Hai 1', 'Alisios', 'TB Pisces (salt, next call)', 'Spica Eternity', 'Amalfi', 'Yasa Mimosa', 'Darya Tiana', 'Vishva Vijay', 'Orient Glory', 'Nesreena', 'Lolo Gate')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 24.12 — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    bn.update({'HERMEEZ': 'Hermeez', 'SUVARIBAY': 'Suvari Bay', 'INCEILGAZ': 'Ince Ilgaz', 'NOWOWIEJSKI': 'Nowowiejski', 'MARSHAL': 'Marshal', 'LIBRA': 'Libra'})
    s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b: print('SR7: not on the waiting board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 24.12 (rebuilt with every list)\n" + B.s[m.end():]
    k = "Object.assign(AG,{'Tan Binh 359':'Gautam Freight','Kypros Bravery':'Gautam Freight'});"; assert B.s.count(k) == 1
    B.s = B.s.replace(k, "Object.assign(AG,{'Hermeez':'Samsara','Suvari Bay':'DBC','Ince Ilgaz':'Seascape','Nowowiejski':'Atlantic Shg','Marshal':'DBC','Libra':'DBC'});Object.assign(IE,{'Hermeez':'IMP','Suvari Bay':'EXP','Ince Ilgaz':'IMP','Nowowiejski':'IMP','Marshal':'EXP','Libra':'EXP'}); // list 24.12\n" + k)
    B.save(); print('saved 151b')
