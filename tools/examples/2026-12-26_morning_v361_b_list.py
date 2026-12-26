#!/usr/bin/env python3
# apply158b — v361 part 2 (Mihir 26 Dec 10:59, meeting day): DAILY BERTHING LIST 26.12.2026 (as at 0700) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 26.12'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'ORIENTGLORY': 'ORIENTGLORYNEXTCALL', 'YASAMIMOSA': 'YASAMIMOSARELOAD', 'ABOUDID': 'ABOUDIDNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254', 'TUGBOURBONLIBERTY239WITHBARGEGLOBO1801': 'TUGBOURBONLIBERTY239BARGEGLOBO1801', 'SEAGAUTAM': 'SEAGAUTAMNEXTCALL', 'TUGDIMITRADBAF281': 'TUGDIMITRABARGEAF281', 'PAIWANACE': 'PAIWANACERICENEXTCALL', 'MONDALCOSMOS': 'MONDIALCOSMOS', 'TUGCHANDRANEPTUNEALAACRITY99': 'TUGCHANDRANEPTUNEBARGEALAACRITY99', 'PRINCESSMANISSA': 'PRINCESSMANISSASUGARNEXTCALL', 'TUGVARAHIBARGEAKG11': 'TUGVARAHIBARGEAKG11NEXTCALL', 'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/work/in46/list2612.json'))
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
    L = 'LIST 26.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    B.wrow('Saturn J', q('NOW GEN 1 — the senior General vessel waiting and ready · rice bags 32,500 MT · 197.5 m · 6.3 m · reported 23 Nov, ready from 11:00 on 23 Dec · agent DBC'))
    B.wrow('Tug Dimitra + barge AF 281', q('STL 1 · GEN 2 · "CJ-13 TO 16" · project cargo 1,049 MT'))
    B.wrow('Tug Bourbon Liberty 239 + barge Globo 1801', q('NOW READY — readiness 11:00 on 26 Dec · CSTL 1 · GEN 3 · "CJ-16. 2 PKGS." · project cargo 380 MT EXP · 59.78 m · agent Shantilal'))
    B.wrow('Bell Bay', q('NOW SGR 1 · GEN 4 · "SR NO.7" · the list prints 175 m and 4.9 m (the board keeps 10.2 m)'))
    B.wrow('Kypros Bravery', q('NOW HP 1 · 8K 1 · GEN 5 · "30K/25K/8K.SR NO.7.CJ 07 TO 09" · steam coal 74,786 MT · 225 m · 14.3 m · agent Gautam Freight'))
    B.wrow('Royal Chiba', q('NOW 24H 1 · 8K 2 · GEN 6 · reported and ready 01:30 on 25 Dec (the last list had 15:00 on 24 Dec) · draught 10.42 m · "CJ-09. 30K/25K/10K/8K." · agent Seascape'), dr=10.42)
    B.wrow('JSW Manikgad', q('NOW ON THE WAITING SHEET — reported 05:20, ready from 11:00 on 25 Dec · CSTL 2 · GEN 7 · "SPACE A/C. REQUIRE SHORE CRANES BERTH." · bentonite 7,800 MT EXP · 120 m · 3.4 m · agent Atlantic Shg'), loa=120, dr=3.4)
    B.wrow('Sword', q('NOW GEN 8 · reported and ready 09:25 on 25 Dec · "CJ-01 TO 04. WORKING IN MS" · the list now prints 170 m and 6 m · DPR 26.12: 1,924 MT loaded at midstream, 13,076 left'), loa=170, dr=6)
    B.wrow('Aquavita Air', q('ARRIVED — reported and ready 12:10 on 25 Dec · HP 2 · 8K 3 · GEN 9 · "30K/25K/10K/8K. SR NO 7" · iron ore pellets 79,860 MT · 229 m · 14.5 m · agent Dariya Shg'), loa=229)
    B.wrow('Safesea Neha', q('ARRIVED — reported and ready 15:42 on 25 Dec · 24H 2 · 8K 4 · GEN 10 · "30K/25K/10K/8K. CJ-06 TO CJ-08" · coal 32,600 MT · 179.9 m · 11.2 m · agent Seascape'), dr=11.2)
    B.wrow('Leya', q('ARRIVED — reported and ready 01:00 on 26 Dec · HP 3 · 8K 5 · GEN 11 · "30K/25K/10K/8K. SR NO.7. TRANSHIPMENT. COURT ARRESTED" · iron ore pellet feed 55,367 MT EXP · 235 m · 7.2 m · agent Genesis'), dr=7.2)
    B.wrow('Tan Binh 267', q('(ETA sheet) ETA and readiness 11:00 on 26 Dec · HP Y · 8K Y · "30K/25K/8K, SR NO.7" · ball clay / feldspar 56,000 MT EXP · 190 m · 6.5 m · agent OTA Kandla'))
    NEW = [
     W('Yasa Mimosa (reload)', 'Rice bags / steel slabs', 32000, 'MT', 179.9, 6.7, None, '', L + ': NEW on the waiting sheet — her NEXT CALL, to load rice bags 31,000 MT and steel slabs 1,000 MT for export after her urea and ammonium sulphate (she left CJ-6 for OTB at 05:00 on 25 Dec) · 179.9 m · draught 6.7 m · reported 08:30 on 25 Dec · N/A · agent BS Shg'),
     W('Xin Hai Tong 801', 'Coal', 75630, 'MT', 229, None, None, '', L + ': (ETA sheet) NEW · coal 75,630 MT IMP · 229 m · ETA 28 Dec · N/A · agent Delta Water'),
     W('Aboudi D (next call)', 'Rice & sugar bags', 8150, 'MT', 111.7, 4.56, None, '', L + ': (ETA sheet) NEW · rice and sugar bags 8,150 MT EXP · 111.7 m · draught 4.56 m · ETA 28 Dec · N/A · agent DBC'),
     W('Al Wathba', 'Steel pipes', 17500, 'MT', 199.98, 6, None, '', L + ': (ETA sheet) NEW · steel pipes 17,500 MT EXP · 199.98 m · draught 6 m · ETA 12:00 on 29 Dec · N/A · agent Ben Line'),
     W('Zinovia', 'Potash', 36719, 'MT', 199.9, 13.3, None, '', L + ': (ETA sheet) NEW · potash 36,719 MT IMP · 199.9 m · draught 13.3 m · ETA 30 Dec · N/A · agent DBC'),
     W('Yasa Ros', 'Project cargo / magnesium oxide (jumbo bags)', 6108, 'MT', 179.9, 7.78, None, '', L + ': (ETA sheet) NEW · project cargo 5,467 MT and magnesium oxide in jumbo bags 641 MT IMP · 179.9 m · draught 7.78 m · ETA 30 Dec · N/A · agent JM Baxi'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Orient Glory (next call)': '12-28 00:00', 'Xin Hai Tong 801': '12-28 00:00', 'Aboudi D (next call)': '12-28 00:00', 'Al Wathba': '12-29 12:00', 'Zinovia': '12-30 00:00', 'Yasa Ros': '12-30 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 26.12" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Rider', 'Zhe Hai 1', 'Spica Eternity', 'Amalfi', 'Yasa Mimosa', 'Darya Tiana', 'Vishva Vijay', 'Orient Glory', 'Nesreena', 'Lolo Gate', 'Haj Ali', 'Hasoonlit', 'Manami Coral', 'Sarocha Naree', 'Haje Nafela', 'Singan', 'Rova', 'Eva Shanghai', 'CSSC Cape Town', 'Ri Yun', 'True Mariner', 'Hermeez')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'Yasa Mimosa (reload)': '12-25 08:30'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 26.12 — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    bn.update({'YASAMIMOSARELOAD': 'Yasa Mimosa (reload)', 'XINHAITONG801': 'Xin Hai Tong 801', 'ABOUDIDNEXTCALL': 'Aboudi D (next call)', 'ALWATHBA': 'Al Wathba', 'ZINOVIA': 'Zinovia', 'YASAROS': 'Yasa Ros'})
    s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b: print('SR7: not on the waiting board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 26.12 (rebuilt with every list)\n" + B.s[m.end():]
    k = "Object.assign(AG,{'Tan Binh 359':'Gautam Freight','Kypros Bravery':'Gautam Freight'});"; assert B.s.count(k) == 1
    B.s = B.s.replace(k, "Object.assign(AG,{'Yasa Mimosa (reload)':'BS Shg','Xin Hai Tong 801':'Delta Water','Aboudi D (next call)':'DBC','Al Wathba':'Ben Line','Zinovia':'DBC','Yasa Ros':'JM Baxi','Royal Chiba':'Seascape','Safesea Neha':'Seascape','Aquavita Air':'Dariya Shg','Leya':'Genesis','Tan Binh 267':'OTA Kandla','Tug Bourbon Liberty 239 + barge Globo 1801':'Shantilal','Ri Yun':'Genesis','Rova':'Marcons'});Object.assign(IE,{'Yasa Mimosa (reload)':'EXP','Xin Hai Tong 801':'IMP','Aboudi D (next call)':'EXP','Al Wathba':'EXP','Zinovia':'IMP','Yasa Ros':'IMP'}); // list 26.12\n" + k)
    # header: list and its hour
    B.rep("const LIST_ASOF=h('12-24 14:59');", "const LIST_ASOF=h('12-26 10:03');")
    B.save(); print('saved 158b')
