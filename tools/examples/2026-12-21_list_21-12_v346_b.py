#!/usr/bin/env python3
# apply143b — v346 part 2 (Mihir 21 Dec 11:33, no text, BEFORE the meeting of 21 Dec): DAILY BERTHING LIST 21.12.2026 (as at 0700) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 21.12'); q = B.q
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
LJ = json.load(open('/home/claude/work/in33/list2112.json'))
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
    L = 'LIST 21.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    for n in ('Kadhim', 'Rider', 'Zhe Hai 1', 'Alisios', 'TB Pisces (salt, next call)', 'Spica Eternity'): B.wdel(n)   # berthed — they are on the quay
    B.wrow('Haj Ali', q('GEN 1 — the three General places are held (Lanna Naree, Marina L, El Matador); Lanna Naree has 5,649 MT left and is done about 09:45 on 22 Dec — her place is the one that comes free · remark still "2SC"'))
    B.wrow('Sarocha Naree', q('SGR 2 · GEN 4 · "SR NO 7" — the second SAAGAR place has been vacant since Team Bravo left (20:18 on 20 Dec), but programme 21.12 gave her no berth: CJ-1 (10.5 m) does not take her 10.65 m and CJ-6 was left empty'))
    B.wrow('Singan', q('SGR 3 · GEN 7 · "SR NO.7" — the berth the board called for her on 19 and 20 Dec (CJ-1) went to Zhe Hai 1 on the 6.5K line'))
    B.wrow('Nesreena', q('STL 1 · GEN 6 · "CJ 13-16, SR NO 7" — Topaz Tobol was not declared on 20 Dec (9 of her 18 piles were still to load at 07:00 on 21 Dec)'))
    B.wrow('Amalfi', q('NOW ON THE WAITING SHEET — reported and ready 17:40 on 20 Dec (after the meeting) · HP 1 · SGR 4 · GEN 9 · draught 14.5 m · "30K,25K,8K. SR NO7 WORKING IN MS" · DPR 21.12: at OTB 18:00 on 20 Dec, commenced at midstream 05:30 on 21 Dec, 711 MT off, 71,724 left'), dr=14.5, rdy='12-20 17:40')
    B.wrow('Darya Tiana', q('NOW ON THE WAITING SHEET — reported and ready 00:42 on 21 Dec, twelve hours after her ETA and after the meeting of 20 Dec: she was not in that meeting · HP 2 · GEN 10 · arrival draught 7 m · "[DEP DR:13.10M]. 30K/25K,8K" · agent Rajvi Logitrade'), dr=7, rdy='12-21 00:42')
    B.wrow('Yasa Mimosa', q('(ETA sheet) ETA and readiness now 23:00 on 21 Dec (was 16:00) · GOV Y · "CJ 1-8, 13-16" — CJ-6, where the urea and DAP vessels have lain, has stood empty since 03:40 on 21 Dec'), rdy='12-21 23:00')
    B.wrow('Vishva Vijay', q('(ETA sheet) ETA and readiness 00:00 on 21 Dec · HP Y · SGR Y · "30K,25K,8K. SR NO7" · draught 13.9 m'), rdy='12-21 00:00')
    B.wrow('Tug Dimitra + barge AF 281', q('NOW ON THE WAITING SHEET — reported 14:52 on 20 Dec · N/A · no Coastal or 24-hours mark · "CJ-13 TO 16"'))
    NEW = [
     W('Tug Bourbon Liberty 239 + barge Globo 1801', 'Project cargo', 380, 'MT', 59.78, 4.9, None, '', L + ': NEW on the waiting sheet · project cargo 380 MT EXP (2 packages) · 59.78 m · draught 4.9 m · reported 00:06 on 21 Dec · N/A · "CJ-16. 2 PKGS." · agent Shantilal'),
     W('Bell Bay', 'Pine logs', 31114, 'CBM', 175.53, 10.2, '12-21 21:00', 'SAAGAR:98', L + ': (ETA sheet) NEW · Australian pine logs 31,114 CBM IMP · 175.53 m · draught 10.2 m · ETA and readiness 21:00 on 21 Dec · SGR Y · "SR NO.7" · agent DBC'),
     W('Orient Glory', 'Pine logs', 32155, 'CBM', 177, 10.2, '12-22 00:00', "SAAGAR:98,'8K':98", L + ': (ETA sheet) NEW · JAS pine logs 32,155 CBM IMP · 177 m · draught 10.2 m · ETA and readiness 00:00 on 22 Dec · SGR Y · 8K/6.5K Y · "SR NO.7" · agent DBC'),
     W('Sword', 'Rice bags (jumbo bags)', 15000, 'MT', 162.45, 5.2, '12-22 20:00', '', L + ': (ETA sheet) NEW · rice bags (JB) 15,000 MT EXP · 162.45 m · draught 5.2 m · ETA and readiness 20:00 on 22 Dec · no priority mark · "CJ-01 TO 04" · agent Indo Global'),
     W('NJ Mars', 'Sugar bags', 33000, 'MT', 179.8, 7.2, None, '', L + ': (ETA sheet) NEW · sugar bags 33,000 MT EXP · 179.8 m · draught 7.2 m · ETA 23 Dec 00:00 · N/A · agent DBC'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Bell Bay': '12-21 21:00', 'Orient Glory': '12-22 00:00', 'Sword': '12-22 20:00', 'NJ Mars': '12-23 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 21.12" + B.s[e:]
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa', 'Pioneer Harmony', 'Manali', 'Seagautam (next call)', 'Kadhim', 'Rider', 'Zhe Hai 1', 'Alisios', 'TB Pisces (salt, next call)', 'Spica Eternity')
    rp = {k: v for k, v in REPN.items() if v and k not in gone}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15', 'Tug Bourbon Liberty 239 + barge Globo 1801': '12-21 00:06'})
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 21.12 — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    s7 = ['Bell Bay', 'Orient Glory'] if False else []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm)
            if not b:
                nb = {'BELLBAY': 'Bell Bay', 'ORIENTGLORY': 'Orient Glory'}.get(nm)
                if nb: b = nb
                else: print('SR7: not on board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    m = re.search(r"const SR7N=new Set\(\[[^\n]*\n", B.s); assert m and len(re.findall(r"const SR7N=new Set\(\[", B.s)) == 1
    B.s = B.s[:m.start()] + "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 21.12 (rebuilt with every list)\n" + B.s[m.end():]
    k = "'Zhe Hai 1':'IMP','Spica Eternity':'IMP'}); // programme 21.12 / DPR 21.12"; assert B.s.count(k) == 1
    B.s = B.s.replace(k, k + "\nObject.assign(AG,{'Tug Bourbon Liberty 239 + barge Globo 1801':'Shantilal','Bell Bay':'DBC','Orient Glory':'DBC','Sword':'Indo Global','NJ Mars':'DBC','Darya Tiana':'Rajvi Logitrade'});Object.assign(IE,{'Tug Bourbon Liberty 239 + barge Globo 1801':'EXP','Bell Bay':'IMP','Orient Glory':'IMP','Sword':'EXP','NJ Mars':'EXP'}); // list 21.12")
    B.save(); print('saved 143b')
