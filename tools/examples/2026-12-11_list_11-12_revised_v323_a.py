#!/usr/bin/env python3
# apply119a — v323 part 1 (Mihir 11 Dec 17:01, no text): DAILY BERTHING LIST 11.12.2026 as revised after the meeting — ranks, readiness, new names.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 11.12 (revised)'); q = B.q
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
LJ = json.load(open('/home/claude/in11/list1112_1.json'))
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
    L = 'LIST 11.12 (revised)'
    B.wdel('Royal O'); B.wdel('African Pheasant')
    # Marina L back on the waiting sheet: she did not shift to CJ-15A (African Pheasant took it on the night)
    old = open('/home/claude/work/bak_v321_untrimmed.html').read(); a = old.index("\n ['Marina L','Rice bags',26000,"); e = old.index("\n", a + 1); row = old[a + 1:e]
    row = row.replace("'11-27 11:00',{GEN:3},'", "'11-27 11:00',{GEN:3},'" + q(L + ': STILL WAITING — GEN 3 · "LP: KARACHI - PAKISTAN. MRG -02, SR.NO 07" · working at mooring 02 (353 MT in 24 h on DPR 11.12; 22,025 left). The harbour master\'s sheet of 10 Dec 20:35 had her shifting to CJ-15A; the 23:30 sheet gave the berth to African Pheasant instead · '))
    assert L in row
    a = B.s.index("\n ['Coral Bay','Rice bags',"); B.s = B.s[:a + 1] + row + "\n" + B.s[a + 1:]
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    NEW = [
     W('Maya', 'Rice in bags', 29000, 'MT', 176.5, 5.3, None, '', L + ': NEW ON THE WAITING SHEET · rice in bags 29,000 MT EXP · reported 9 Dec 13:40 · N/A · agent Excel Infra'),
     W('Eva Bright', 'Manganese sulphate in jumbo bags', 5800, 'MT', 179.9, 7.4, None, '', L + ': NEW ON THE WAITING SHEET · manganese sulphate in J-bags 5,800 MT EXP · reported 9 Dec 12:24 · readiness blank · "WORKING AT MS" · agent Ambica — DPR 11.12: 2,114 MT loaded in 24 h at the bunder and midstream; about 8,300 left on the DPR\'s count'),
     W('Adam A', 'Coal', 27000, 'MT', 170, 5.2, None, '', L + ': (ETA sheet) NEW · coal 27,000 MT EXP · ETA 11 Dec 12:00 · N/A · "DD-10.5M 25K/10K" · agent Dariya'),
     W('Bao Nice', 'Salt', 51048, 'MT', 189.99, 6.77, None, 'HP:98', L + ': (ETA sheet) NEW · SALT 51,048 MT EXP · ETA 12 Dec 12:00 · N/A · HP Y · "CJ-13 TO 16, 30K/25K/10K SR NO.7, DD-12.60, LP: KARACHI" · agent Gautam'),
     W('Rui Yuan', 'Prilled urea in bulk', 22617, 'MT', 177, 5.96, None, '', L + ': (ETA sheet) NEW · prilled urea in bulk 22,617 MT EXP · ETA 13 Dec 04:00 · N/A · agent DBC'),
     W('Vortex Bulk', 'Rice bags', 36500, 'MT', 194.94, 7, None, '', L + ': (ETA sheet) NEW · rice bags 36,500 MT EXP · ETA 13 Dec 08:00 · N/A · agent BS Shg'),
     W('Valentina Sea', 'Rice bags', 39000, 'MT', 185.73, 5.8, None, '', L + ': (ETA sheet) BACK ON THE LIST · rice bags 39,000 MT EXP · ETA 18 Dec · N/A · agent Excel Infra'),
    ]
    a = B.s.index("\n ['Mondial Cosmos','Steam coal',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    B.wdel('Momentum Phonix')
    eta.update({'Mondial Cosmos': '12-11 13:00', 'Adam A': '12-11 12:00', 'Bao Nice': '12-12 12:00', 'Rui Yuan': '12-13 04:00', 'Vortex Bulk': '12-13 08:00', 'Valentina Sea': '12-18 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 11.12 (revised)" + B.s[e:]
    rp = {k: v for k, v in REPN.items() if v}; rp.update({'Marina L': '11-10 20:30', 'Maya': '12-09 13:40', 'Eva Bright': '12-09 12:24', 'Tug Varahi + barge AKG 11 (next call)': '12-08 00:06', 'Princess Manissa (sugar, next call)': '12-05 00:55'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 11.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    B.rep("Object.assign(AG,{'Royal O':'DBC','Star Unity':'Excel Infra','Marina L':'Arnav Shg'});", "Object.assign(AG,{'Royal O':'DBC','Star Unity':'Excel Infra','Marina L':'Arnav Shg','Maya':'Excel Infra','Eva Bright':'Ambica','Adam A':'Dariya','Bao Nice':'Gautam Freight','Rui Yuan':'DBC','Vortex Bulk':'BS Shg','Valentina Sea':'Excel Infra','Coral Bay':'Liladhar Pasoo','Ulsan':'Taurus','Predator':'Arnav Shg'});Object.assign(IE,{'Maya':'EXP','Eva Bright':'EXP','Adam A':'EXP','Bao Nice':'EXP','Rui Yuan':'EXP','Vortex Bulk':'EXP','Valentina Sea':'EXP','Ulsan':'IMP','Predator':'EXP','Coral Bay':'EXP'});")
    B.save(); print('saved 119a')
