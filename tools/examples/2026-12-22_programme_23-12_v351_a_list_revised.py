#!/usr/bin/env python3
# apply148a — v351 part 1 (Mihir 22 Dec 15:04, no text, AFTER the meeting of 22 Dec): DAILY BERTHING LIST 22.12.2026 REVISED after the meeting (saved 14:30 on 22 Dec) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 22.12 (revised)'); q = B.q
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
LJ = json.load(open('/home/claude/work/in38/list2212b.json'))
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
    L = 'LIST 22.12 (revised)'; P = 'PROGRAMME 23.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    for n in ('Vishva Vijay', 'Orient Glory', 'Nesreena'): B.wdel(n)   # programme 23.12 berths them — they go to the quay
    B.wrow('CSSC Cape Town', q('BACK ON THE HP COLUMN after the meeting — HP 2 (Vishva Vijay, HP 1, is berthed on programme 23.12, so she is now first) · she asks for CJ-6 to 8 on a 30K / 25K quote · 14.12 m, 254 m'))
    B.wrow('Sarocha Naree', q(P + ': NOT berthed — CJ-8 went to Vishva Vijay "CSTL (25K)", CJ-15 to Orient Glory "BIT (6.5K)", CJ-13 to Nesreena "STL/PROJ". She is SGR 1 and the senior Sr. No. 7 vessel; her next chance is a SAAGAR place (Amalfi, Spica Eternity — both about 25 Dec)'))
    B.wrow('Singan', q(P + ': NOT berthed — Lanna Naree (CJ-5) is not printed outward'))
    B.wrow('Eva Shanghai', q('8K/6.5K column now carries Y — the remark still says "SR NO 7. 6.5K WITHDRAWN"; as printed'))
    B.wrow('Lolo Gate', q('READY now — commercial readiness 11:00 on 21 Dec is printed (was N/A); 445 MT left at midstream on DPR 22.12'))
    NEW = [
     W('Rova', 'Guar meal in bulk', 1600, 'MT', 89.9, 3.8, None, '', L + ': (ETA sheet) NEW · guar meal in bulk 1,600 MT EXP · 89.9 m · draught 3.8 m · ETA 08:00 on 23 Dec · N/A · "REQUIRE CLEAN & SHORE CRANE BERTH." · agent Marcons'),
     W('Tug Canara Jog + barge RMG 254', 'Coated pipes', 4000, 'MT', 76.2, 4, None, 'COASTAL:98,STL:98', L + ': (ETA sheet) NEW · coated pipes 4,000 MT EXP · 76.2 m · draught 4 m · ETA 22:00 on 23 Dec · N/A · CSTL Y · STL Y · agent JM Baxi'),
     W('Ri Yun', 'Scrap', 30057, 'MT', 171.59, 10.45, None, "'8K':98", L + ': (ETA sheet) NEW · scrap 30,057 MT IMP · 171.59 m · draught 10.45 m · ETA 22:00 on 23 Dec · N/A · 8K/6.5K Y · "SR NO.7" · agent Genesis'),
     W('Leya', 'Iron ore pellet feed', 55367, 'MT', 235, 7.1, None, 'HP:98', L + ': (ETA sheet) NEW · iron ore pellet feed 55,367 MT EXP · 235 m · draught 7.1 m · ETA 12:00 on 24 Dec · N/A · HP Y · "30K/25K/10K/8K. SR NO.7. TRANSHIPMENT." · agent Genesis'),
     W('Aquavita Air', 'Iron ore pellets', 79860, 'MT', 228.96, 14.5, None, '', L + ': (ETA sheet) NEW · iron ore pellets 79,860 MT IMP · 228.96 m · draught 14.5 m · ETA 25 Dec · N/A · agent Dariya Shg'),
     W('Tan Binh 267', 'Ball clay / feldspar', 56000, 'MT', 190, 6.5, None, '', L + ': (ETA sheet) NEW · ball clay / feldspar 56,000 MT EXP · 190 m · draught 6.5 m · ETA 26 Dec · N/A · agent OTA Kandla'),
     W('DSM Ferro', 'Rice bags', 42500, 'MT', 189.8, 6.5, None, '', L + ': (ETA sheet) NEW · rice bags 42,500 MT EXP · 189.8 m · draught 6.5 m · ETA 26 Dec · N/A · agent BS Shg'),
     W('Kurobe', 'Steel cargo', 4023, 'MT', 174.43, 7.8, None, 'STL:98', L + ': (ETA sheet) NEW · steel cargo 4,023 MT IMP · 174.43 m · draught 7.8 m · ETA 27 Dec · N/A · STL Y · agent DBC'),
     W('BBC Wisconsin', 'Project cargo', 775, 'MT', 138.07, 6.9, None, '', L + ': (ETA sheet) NEW · project cargo 775 MT EXP (53 packages) · 138.07 m · draught 6.9 m · ETA 27 Dec · N/A · "CJ-13 TO 16 (PORTSIDE)" · agent Parekh Marine'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Rova': '12-23 08:00', 'Tug Canara Jog + barge RMG 254': '12-23 22:00', 'Ri Yun': '12-23 22:00', 'Leya': '12-24 12:00', 'Aquavita Air': '12-25 00:00', 'Tan Binh 267': '12-26 00:00', 'DSM Ferro': '12-26 00:00', 'Kurobe': '12-27 00:00', 'BBC Wisconsin': '12-27 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 22.12 (revised)" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa', 'Pioneer Harmony', 'Manali', 'Seagautam (next call)', 'Kadhim', 'Rider', 'Zhe Hai 1', 'Alisios', 'TB Pisces (salt, next call)', 'Spica Eternity', 'Amalfi', 'Yasa Mimosa', 'Darya Tiana', 'Vishva Vijay', 'Orient Glory', 'Nesreena')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 22.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    bn.update({'ROVA': 'Rova', 'TUGCANARAJOGBARGERMG254': 'Tug Canara Jog + barge RMG 254', 'RIYUN': 'Ri Yun', 'LEYA': 'Leya', 'AQUAVITAAIR': 'Aquavita Air', 'TANBINH267': 'Tan Binh 267', 'DSMFERRO': 'DSM Ferro', 'KUROBE': 'Kurobe', 'BBCWISCONSIN': 'BBC Wisconsin'})
    s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b: print('SR7: not on the waiting board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 22.12 revised (rebuilt with every list)\n" + B.s[m.end():]
    k = "Object.assign(AG,{'Tan Binh 359':'Gautam Freight','Kypros Bravery':'Gautam Freight'});"; assert B.s.count(k) == 1
    B.s = B.s.replace(k, "Object.assign(AG,{'Rova':'Marcons','Tug Canara Jog + barge RMG 254':'JM Baxi','Ri Yun':'Genesis','Leya':'Genesis','Aquavita Air':'Dariya Shg','Tan Binh 267':'OTA Kandla','DSM Ferro':'BS Shg','Kurobe':'DBC','BBC Wisconsin':'Parekh Marine'});Object.assign(IE,{'Rova':'EXP','Tug Canara Jog + barge RMG 254':'EXP','Ri Yun':'IMP','Leya':'EXP','Aquavita Air':'IMP','Tan Binh 267':'EXP','DSM Ferro':'EXP','Kurobe':'IMP','BBC Wisconsin':'EXP'}); // list 22.12 (revised)\n" + k)
    B.save(); print('saved 148a')
