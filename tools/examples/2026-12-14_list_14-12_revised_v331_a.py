#!/usr/bin/env python3
# apply119a — v323 part 1 (Mihir 11 Dec 17:01, no text): DAILY BERTHING LIST 11.12.2026 as revised after the meeting — ranks, readiness, new names.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 14.12 (revised)'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'MONDALCOSMOS': 'MONDIALCOSMOS', 'TUGCHANDRANEPTUNEALAACRITY99': 'TUGCHANDRANEPTUNEBARGEALAACRITY99', 'PRINCESSMANISSA': 'PRINCESSMANISSASUGARNEXTCALL', 'TUGVARAHIBARGEAKG11': 'TUGVARAHIBARGEAKG11NEXTCALL', 'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/in18/list1412r.json'))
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
    L = 'LIST 14.12 (revised)'
    for n in ['Kibo', 'Star Nina', 'Rui Yuan']: B.wdel(n)   # transhipment pairs working at midstream — on the list's MS block, not on the waiting sheet
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    NEW = [
     W('Paiwan Ace (rice, next call)', 'Rice bags', 37000, 'MT', 182.93, 6.2, None, '', L + ': NEW ON THE WAITING SHEET — her NEXT CALL, to load · rice bags 37,000 MT EXP · reported 13 Dec 23:00 (2½ hours after she left CJ-13) · N/A · "CJ-1 TO 4, CJ-13 TO 16" · agent ACT Infraport'),
     W('Nesreena', 'Steel pipes', 11850, 'MT', 179.9, 5.75, None, '', L + ': NEW ON THE WAITING SHEET (printed twice: reported 12 Dec 18:40 and 13 Dec 21:30) · steel pipes 11,850 MT EXP · N/A · agent AML'),
     W('Lucky Gate', 'Rice bags', 22000, 'MT', 157.26, 5.5, None, '', L + ': NEW ON THE WAITING SHEET · rice bags 22,000 MT EXP · reported 13 Dec 14:40 · N/A · agent Excel Infra'),
     W('Singan', 'JAS Australian logs', 32659, 'CBM', 179.97, 10.35, '12-16 00:00', 'SAAGAR:98', L + ': (ETA sheet) NEW · JAS Australian logs 32,659 CBM IMP · ETA 16 Dec · readiness printed 14 Dec 11:00 · SGR Y · "SR NO.7" · agent DBC'),
     W('Yangtze Impression', 'Petcoke', 60018, 'MT', 199.9, 13.23, None, 'HP:98', L + ': (ETA sheet) NEW · petcoke 60,018 MT IMP · ETA 16 Dec 16:00 · N/A · HP Y · "30K/25K, SR NO 7." · agent Ambica'),
     W('Yasa Mimosa', 'Prilled urea + ammonium sulphate', 35000, 'MT', 179.9, 10.9, None, '', L + ': (ETA sheet) NEW · prilled urea 30,000 + ammonium sulphate 5,000 MT · ETA 20 Dec · N/A · "CJ 1-8, 13-16"'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Singan': '12-16 00:00', 'Yangtze Impression': '12-16 16:00', 'Yasa Mimosa': '12-20 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 14.12 (revised)" + B.s[e:]
    rp = {k: v for k, v in REPN.items() if v}; rp.update({'Marina L': '11-10 20:30', 'Paiwan Ace (rice, next call)': '12-13 23:00', 'Nesreena': '12-12 18:40', 'Lucky Gate': '12-13 14:40'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 14.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    B.rep("Object.assign(AG,{'Lanna Naree':'ACT Infraport',", "Object.assign(AG,{'Paiwan Ace (rice, next call)':'ACT Infraport','Nesreena':'AML','Lucky Gate':'Excel Infra','Singan':'DBC','Yangtze Impression':'Ambica','Lolo Gate':'BS Shg','Yara J':'DBC','Tug Sagar 5 + barge Victoria 250':'JM Baxi','Lanna Naree (reload)':'ACT Infraport','Lanna Naree':'ACT Infraport',")
    B.rep("Object.assign(IE,{'Xin Hai Tong 67':'EXP',", "Object.assign(IE,{'Paiwan Ace (rice, next call)':'EXP','Nesreena':'EXP','Lucky Gate':'EXP','Singan':'IMP','Yangtze Impression':'IMP','Yasa Mimosa':'IMP','Xin Hai Tong 67':'EXP',")
    B.save(); print('saved 127a')
