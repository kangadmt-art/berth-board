#!/usr/bin/env python3
# apply110a — v312 part 1 (Mihir 3 Dec 00:25, no text): DAILY BERTHING LIST 05.12.2026 — ranks, readiness, new names.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 05.12'); q = B.q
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
LJ = json.load(open('/home/claude/in03/L05_1_2.json'))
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
SKIP = {'Manta Sena (balance)', 'Patmos John'}; seen = set(); done = []; REPN = {}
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
    L = 'LIST 05.12 (revised)'
    a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return "['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(L + ': ' + note))
    NEWW = [
     W('Kibo', 'Soya bean meal (transhipment, daughter vessel)', 21797, 'MT', 182, 6.71, None, '', 'NEW ON THE WAITING SHEET · "(DV)" · SBM 21,796.95 MT EXP · reported 2 Dec 11:15 · N/A · no rank · agent DBC — the pair of Star Nina (MV)'),
     W('Haje Nafela', 'Rice bags', 26500, 'MT', 169.54, 7.9, None, '', 'NEW ON THE WAITING SHEET · rice bags 26,500 MT EXP · reported 3 Dec 21:50 · N/A · "NR" · agent Excel Infra'),
     W('Cleantec', 'Pine logs', 28866, 'CBM', 179.9, 10.13, None, '', 'NEW ON THE WAITING SHEET · OURS (agent MIHIR) · pine logs 28,865.633 IMP (the list prints MT) · reported 4 Dec 03:48 · readiness N/A · "NR" — no rank until her readiness is given'),
     W('Star Nina', 'Soya bean meal (transhipment, mother vessel)', 21797, 'MT', 228.99, 8.16, None, '', 'NEW ON THE WAITING SHEET · "(MV)" · SBM 21,796.95 MT IMP · reported 4 Dec 05:18 · N/A · "TRANSHIPMENT" · agent DBC'),
     W('Tug Chandra Neptune + barge Alaacrity 99', 'Pipes', 3500, 'MT', 76.3, 3.8, None, '', 'NEW ON THE WAITING SHEET · pipe 3,500 MT EXP · reported 4 Dec 08:36 · N/A · "NR" · agent Chandra'),
     W('Star Unity (balance)', 'Rice bags', 31569, 'MT', 189.9, 7.5, '12-04 12:12', "'8K':8,GEN:26", 'BACK ON THE WAITING SHEET after her 24 hours at CJ-1 · 31,569 MT left of 42,000 · reported / ready 4 Dec 12:12 · 8K 8 · GEN 26 · "WORKING AT MS" · agent Excel Infra'),
     W('Tug Sagar 5 + barge Victoria 250', 'Coated pipes', 4000, 'MT', 76.2, 3.8, None, 'COASTAL:98', 'NEW ON THE WAITING SHEET · coated pipes 4,000 MT EXP · reported 4 Dec 15:00 · readiness N/A · CSTL Y · STL Y · "SPACE A/C" · agent JM Baxi'),
     W('Eternal Stars', 'Oxide pellets', 73000, 'MT', 229, 7.5, '12-04 16:24', 'HP:3,GEN:27', 'NEW ON THE WAITING SHEET · oxide pellets 73,000 MT EXP · reported / ready 4 Dec 16:24 · HP 3 · GEN 27 · "30K/25K/10K SR.NO.07 DD-12.59" · 229 m · agent Genesis'),
     W('Jen LR', 'Coal', 30169, 'MT', 228.99, 14.48, '12-04 16:36', 'HP:4,GEN:28', 'NEW ON THE WAITING SHEET · coal 30,169 MT IMP · reported / ready 4 Dec 16:36 · HP 4 · GEN 28 · "30K/25K/10K SR.NO 07 WORKING AT MS" · draft 14.48 m · agent Dariya Shg'),
     W('Neptune J', 'Sugar & rice bags', 23000, 'MT', 154.34, 5.5, None, '', 'NEW ON THE WAITING SHEET · sugar & rice bags 23,000 EXP · reported 5 Dec 03:30 · N/A · agent DBC'),
     W('Princess Manissa (sugar, next call)', 'Sugar in bags', 21300, 'MT', 157.6, None, '12-05 00:55', '', '(ETA sheet) NEW · sugar in bags 21,300 MT EXP · ETA / readiness 5 Dec 00:55 · no flag · agent GAC Shg — back after her rock phosphate (sailed 1 Dec)'),
     W('Sea Aascend', 'Clay in bulk', 53000, 'MT', 190, None, '12-05 16:00', "HP:98,'24H':98", '(ETA sheet) NEW · clay in bulk 53,000 MT EXP · ETA / readiness 5 Dec 16:00 · HP Y · 24H Y · "30K/25K/10K SR. NO 07" · agent Delta'),
     W('Yangtze Alpha', 'Salt + stone chips', 55196, 'MT', 189.99, 6.7, '12-05 23:30', 'HP:98', '(ETA sheet) NEW · salt 37,196 + stone chips 18,000 MT EXP · ETA / readiness 5 Dec 23:30 · HP Y · "30K/25K/10K SR. NO 07 DD- 13.08 M" · agent Mystic'),
     W('Haj Abdallah T', 'Rice bags', 7700, 'MT', 98.17, 2.2, None, '', '(ETA sheet) NEW · rice bags 7,700 MT EXP · ETA 6 Dec 12:00 · N/A · agent DBC'),
     W('Tug Varahi + barge AKG 11 (next call)', 'Coated pipes', 4000, 'MT', 77, 3.5, None, 'COASTAL:98', '(ETA sheet) NEW · coated pipes 4,000 MT EXP · ETA 7 Dec · N/A · CSTL Y · STL Y · "SPACE A/C" · agent JM Baxi'),
     W('Sohar', 'Urea', 53200, 'MT', 199.9, None, None, "GOV:98,'8K':98", '(ETA sheet) NEW · urea 53,200 MT IMP · ETA 7 Dec · N/A · GP Y · 8K Y · "10K" · agent Cross Trade'),
     W('Rider', 'Rice & sugar bags', 10200, 'MT', 113.12, 2.79, None, '', '(ETA sheet) NEW · rice & sugar bags 10,200 MT EXP · ETA 7 Dec · N/A · agent DBC'),
     W('Predator', 'Rice bags', 26000, 'MT', 169.37, 4.81, None, '', '(ETA sheet) NEW · rice bags 26,000 MT EXP · ETA 8 Dec · N/A · agent Arnav Shg'),
     W('Amyntor', 'Manganese ore', 27335, 'MT', 169.37, 10.2, None, '', '(ETA sheet) NEW · manganese ore 27,334.842 MT IMP · ETA 8 Dec · N/A · agent Arnav Shg'),
     W('United ID', 'Rice & sugar bags', 27200, 'MT', 169.03, 4.61, None, '', '(ETA sheet) NEW · rice & sugar bags 27,200 MT EXP · ETA 9 Dec · N/A · agent DBC'),
     W('UM Ehime', 'Coal', 76870, 'MT', 229, 14.09, None, 'HP:98,SAAGAR:98', '(ETA sheet) NEW · coal 76,870 MT IMP · ETA 10 Dec · N/A · HP Y · SGR Y · "30K/25K/10K SR NO 7" · draft 14.09 m · agent Ambica'),
     W('Ulsan', 'NPK', 40000, 'MT', 229, None, None, '', '(ETA sheet) NEW · NPK 40,000 MT IMP · ETA 10 Dec · N/A · no flag · agent Taurus'),
     W('Sarocha Naree', 'Pine logs', 40360, 'CBM', 199, None, None, '', '(ETA sheet) NEW · pine logs 40,360 CBM IMP · ETA 11 Dec · N/A · no flag · agent Synergy'),
     W('Moonlit', 'Rice bags', 28800, 'MT', 170.7, 3, None, '', '(ETA sheet) NEW · rice bags 28,800 MT EXP · ETA 12 Dec · N/A · agent Upasana'),
    ]
    B.s = B.s[:e] + (',' if B.s[e - 1] == ']' else '') + "\n " + "\n ".join(NEWW) + B.s[e:]
    eta.update({'Princess Manissa (sugar, next call)': '12-05 00:55', 'Sea Aascend': '12-05 16:00', 'Yangtze Alpha': '12-05 23:30', 'Haj Abdallah T': '12-06 12:00', 'Tug Varahi + barge AKG 11 (next call)': '12-07 00:00', 'Sohar': '12-07 00:00', 'Rider': '12-07 00:00', 'Predator': '12-08 00:00', 'Amyntor': '12-08 00:00', 'United ID': '12-09 00:00', 'UM Ehime': '12-10 00:00', 'Ulsan': '12-10 00:00', 'Sarocha Naree': '12-11 00:00', 'Moonlit': '12-12 00:00'})
    REPN.update({'Kibo': '12-02 11:15', 'Haje Nafela': '12-03 21:50', 'Cleantec': '12-04 03:48', 'Star Nina': '12-04 05:18', 'Tug Chandra Neptune + barge Alaacrity 99': '12-04 08:36', 'Star Unity (balance)': '12-04 12:12', 'Tug Sagar 5 + barge Victoria 250': '12-04 15:00', 'Eternal Stars': '12-04 16:24', 'Jen LR': '12-04 16:36', 'Neptune J': '12-05 03:30'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 05.12 (revised)" + B.s[e:]
    rp = {k: v for k, v in REPN.items() if v}
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 05.12 (revised) — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    AGN = {'Kibo': 'DBC', 'Haje Nafela': 'Excel Infra', 'Cleantec': 'Mihir & Company', 'Star Nina': 'DBC', 'Tug Chandra Neptune + barge Alaacrity 99': 'Chandra', 'Star Unity (balance)': 'Excel Infra', 'Tug Sagar 5 + barge Victoria 250': 'JM Baxi', 'Eternal Stars': 'Genesis', 'Jen LR': 'Dariya Shg', 'Neptune J': 'DBC', 'Princess Manissa (sugar, next call)': 'GAC Shg', 'Sea Aascend': 'Delta', 'Yangtze Alpha': 'Mystic', 'Haj Abdallah T': 'DBC', 'Tug Varahi + barge AKG 11 (next call)': 'JM Baxi', 'Sohar': 'Cross Trade', 'Rider': 'DBC', 'Predator': 'Arnav Shg', 'Amyntor': 'Arnav Shg', 'United ID': 'DBC', 'UM Ehime': 'Ambica', 'Ulsan': 'Taurus', 'Sarocha Naree': 'Synergy', 'Moonlit': 'Upasana', 'Magda P': 'Cross Trade', 'Gutian Trust': 'Gautam Freight', 'Patmos John': 'Cross Trade'}
    IEN = {k: 'IMP' for k in ['Cleantec', 'Star Nina', 'Jen LR', 'Sohar', 'Amyntor', 'UM Ehime', 'Ulsan', 'Sarocha Naree', 'Magda P']}
    a = B.s.index("Object.assign(AG,{'Blue Cecil':'Synergy'"); b = B.s.index("\n", a)
    B.s = B.s[:b] + "\nObject.assign(AG,{" + ','.join("'%s':'%s'" % (q(k), q(v)) for k, v in AGN.items()) + "});Object.assign(IE,{" + ','.join("'%s':'IMP'" % q(k) for k in IEN) + "}); // list 05.12 (revised)" + B.s[b:]
    json.dump({'eta': eta, 'rep': REPN}, open('/home/claude/in03/l05_maps.json', 'w'))
    B.save(); print('saved 110a')
