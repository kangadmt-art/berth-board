#!/usr/bin/env python3
# apply110a — v312 part 1 (Mihir 3 Dec 00:25, no text): DAILY BERTHING LIST 07.12.2026 — ranks, readiness, new names.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 07.12'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/in05/L07.json'))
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
    L = 'LIST 07.12'
    a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return "['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(L + ': ' + note))
    NEWW = [
     W('HTK Fortune', 'Salt in bulk', 32050, 'MT', 177, 6, '12-06 06:30', "HP:5,SAAGAR:8,'24H':4,GEN:26", 'OURS (agent MIHIR) · ON THE WAITING SHEET — salt 32,050 MT EXP · reported / ready 6 Dec 06:30 · HP 5 · SGR 8 · 24H 4 · GEN 26 · "30K/25K/10K SR. NO 07 DD- 10.30 M" · 177 m. PROGRAMME 07.12 PRINTED HER AT CJ-13 (SGR) BEHIND CD GLORY; THIS LIST, ISSUED THE NEXT MORNING, PRINTS AFRICAN TIGER THERE ("B\'TODAY") AND STILL GIVES HTK FORTUNE HER WAITING NUMBERS. The board follows the list, the later paper — TO BE CONFIRMED BY MIHIR, it is his vessel.'),
     W('Seagautam', 'Steam coal in bulk', 6200, 'MT', 109.8, 4.45, '12-06 11:30', 'GEN:27', 'NEW ON THE WAITING SHEET · steam coal 6,200 MT IMP · reported / ready 6 Dec 11:30 · GEN 27 · agent Gautam Freight'),
     W('PVT Aroma', 'Salt in bulk', 26000, 'MT', 165.5, 6.1, '12-08 00:00', "SAAGAR:98,'24H':98", '(ETA sheet) NEW · OURS (agent MIHIR) · salt in bulk 26,000 MT EXP · ETA / readiness 8 Dec · SGR Y · 24H Y · "DD- 10M 13 TO 16 25K/10K/ SR.NO 07"'),
     W('CD Glory (salt, next call)', 'Salt in bulk', 31000, 'MT', 179, None, '12-11 00:00', '', '(ETA sheet) NEW · salt in bulk 31,000 MT EXP · ETA / readiness 11 Dec · no flag · agent BS Shg — the same ship, back to load salt after her logs'),
    ]
    B.s = B.s[:e] + (',' if B.s[e - 1] == ']' else '') + "\n " + "\n ".join(NEWW) + B.s[e:]
    o = "['Princess Manissa (sugar, next call)','Sugar in bags',21300,'MT',157.6,null,'12-05 00:55',{},'"
    B.rep(o, "['Princess Manissa (sugar, next call)','Sugar in bags',21300,'MT',157.6,null,'12-05 00:55',{GEN:24},'" + q(L + ': ON THE WAITING SHEET · reported / ready 5 Dec 00:55 · GEN 24 · '))
    eta.update({'PVT Aroma': '12-08 00:00', 'CD Glory (salt, next call)': '12-11 00:00', 'Tug Varahi + barge AKG 11 (next call)': '12-07 00:00'})
    REPN.update({'HTK Fortune': '12-06 06:30', 'Seagautam': '12-06 11:30', 'Princess Manissa (sugar, next call)': '12-05 00:55', 'Haj Abdallah T': '12-06 08:30', 'Tug Chandra Neptune + barge Alaacrity 99': '12-04 08:36'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 07.12" + B.s[e:]
    rp = {k: v for k, v in REPN.items() if v}
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 07.12 — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    B.rep("Object.assign(AG,{'HTK Fortune':'—'});", "Object.assign(AG,{'HTK Fortune':'Mihir & Company','PVT Aroma':'Mihir & Company','Seagautam':'Gautam Freight','CD Glory (salt, next call)':'BS Shg'});Object.assign(IE,{'Seagautam':'IMP'}); // list 07.12\n")
    for n in ['Ariston Bulker', 'Aboudi D']: B.wdel(n)
    B.save(); print('saved 112a')
