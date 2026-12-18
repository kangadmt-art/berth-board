#!/usr/bin/env python3
# apply140a — v343 part 1 (Mihir 18 Dec 16:57, no text, AFTER the meeting of 18 Dec): DAILY BERTHING LIST 18.12.2026 (as at 0700; saved 14:56 on 18 Dec) — ranks, readiness, new names. (Head re-used.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 18.12'); q = B.q
DRY = len(sys.argv) > 1
board = {}
a = B.s.index('const WRAW=['); e = B.s.index('\n];', a)
for ln in B.s[a:e].split('\n')[1:]:
    m = re.match(r"\s*\['((?:[^'\\]|\\.)*)','((?:[^'\\]|\\.)*)',([^,]+),'([^']*)',([^,]+),([^,]+),('[^']*'|null),\{([^}]*)\},", ln)
    if m: board[m.group(1)] = dict(q=m.group(3), rdy=m.group(7).strip("'"), rk=m.group(8))
def norm(x):
    x = x.upper(); x = re.sub(r"\(GL\)|\(MV\)|\(DV\)|\(SALT, NEXT CALL\)|\(LPG/C\)|\(PELLETS, NEXT CALL\)", '', x); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip()); return re.sub(r'[^A-Z0-9]', '', x)
ALI = {'TUGDIMITRADBAF281': 'TUGDIMITRABARGEAF281', 'PAIWANACE': 'PAIWANACERICENEXTCALL', 'MONDALCOSMOS': 'MONDIALCOSMOS', 'TUGCHANDRANEPTUNEALAACRITY99': 'TUGCHANDRANEPTUNEBARGEALAACRITY99', 'PRINCESSMANISSA': 'PRINCESSMANISSASUGARNEXTCALL', 'TUGVARAHIBARGEAKG11': 'TUGVARAHIBARGEAKG11NEXTCALL', 'MANTASENA': 'MANTASENABALANCE', 'STARUNITY': 'STARUNITYBALANCE', 'PAIWANICE': 'PAIWANACE', 'ERNAOLDENDROFF': 'ERNAOLDENDORFF', 'LANNANAREE': 'LANNANAREERELOAD', 'YARAJ': 'YARAJNEXTCALL', 'TUGCANARAJOGWITHBARGERMG254': 'TUGCANARAJOGBARGERMG254'}
bn = {norm(k): k for k in board}; bn['LANNANAREERELOAD'] = 'Lanna Naree (reload)'; bn['YARAJNEXTCALL'] = 'Yara J (next call)'
LJ = json.load(open('/home/claude/work/in30/list1812.json'))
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
    L = 'LIST 18.12'
    def W(n, c, qty, u, loa, dr, rdy, rk, note): return " ['%s','%s',%s,'%s',%s,%s,%s,{%s},'%s']," % (q(n), q(c), qty, u, loa, dr if dr else 'null', ("'%s'" % rdy) if rdy else 'null', rk, q(note))
    for n in ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa'): B.wdel(n)   # programme 19.12 berths them — they go to V
    B.wrow('Haj Ali', q('she is now the senior-most ready vessel in the General line without a berth (Marina L, GEN 1, is berthed by programme 19.12) · draught printed 5.2 m · no "SR NO 7" in her remark, so she is not in the Sr. No. 7 line — she waits for one of the three General places (Lanna Naree, El Matador, Marina L hold them)'), dr='5.2')
    B.wrow('True Mariner', q('GEN 3 — Haj Ali (reported 19 Nov, made ready 18 Dec) now stands above her · "WORKING AT MRG 03 CJ 1-4, 13-16" · PROGRAMME 19.12: CJ-15, inside her ask, went to Bos Costa under "SR.NO 07" — her remark carries no Sr. No. 7, and the three General places are held'))
    B.wrow('Nesreena', q('STL 2 · GEN 9 · "CJ 13-16, SR NO 7" — with Topaz Tobol (STL 1) berthed at CJ-13 by programme 19.12 she is the next steel vessel'))
    B.wrow('Spica Eternity', q('SGR 1 · GEN 5 · "SR.NO 07 WORKING AT MS" — unchanged · with Bos Costa and V Pacific berthed she is the senior-most ready vessel carrying "SR NO 7" (reported 3 Dec 16:30)'))
    B.wrow('Zhe Hai 1', q('ON THE WAITING SHEET — reported 17 Dec 10:00 · draught 10.4 m · readiness N/A · SGR Y · 8K Y · "SR NO.7. LC : 08:10"'), dr='10.4')
    B.wrow('NJ Diamond', q('ON THE WAITING SHEET — reported 17 Dec 09:20 · readiness N/A · "TWO SHORE BERTH, LC : 08:46"'))
    B.wrow('Vortex Bulk', q('SENIORITY SWAP WITH LOLO GATE (both BS Shg): the reporting column now prints 25 Nov 19:25 for her (it was 14 Dec 15:15) · readiness N/A · "Part docs ready. Reporting date 14-Dec-26 15:15. Seniority swap with MV LOLO GATE"'))
    B.wrow('Lolo Gate', q('SENIORITY SWAP WITH VORTEX BULK: the reporting column now prints 14 Dec 15:15 for her (it was 25 Nov 19:25) · readiness N/A (the revised list of 17.12 printed "RDY") · "WORKING AT MS SR.NO 07 ( CR : 11-Dec-26 11:00) SENIORITY LOSE FOR 3 DAYS AS MOVEMENT CANCELLED AFTER BERTH ALLOTMENT. OWNER DISPUTE."'))
    B.wrow('Manali', q('(ETA sheet) ETA PUT BACK again to 19 Dec 18:00 (was 19 Dec 00:00) · N/A · 24H Y · "10K/8K"'))
    NEW = [
     W('Pioneer Harmony', 'Clay & feldspar', 25000, 'MT', 157.03, None, None, "'24H':98", L + ': (ETA sheet) NEW · clay & feldspar 25,000 MT EXP · 157.03 m · ETA 19 Dec 10:00 · N/A · 24H Y · "SR NO.7, 8K" · agent Crosstrade'),
     W('Darya Tiana', 'Millscale', 59500, 'MT', 199.98, 4.5, None, '', L + ': (ETA sheet) NEW · millscale 59,500 MT EXP · 199.98 m · arrival draught 4.5 m · ETA 20 Dec 00:00 · N/A · "[DEP DR:13.10M]" · agent Rajvi Logitrade'),
     W('Amalfi', 'Coal', 72435, 'MT', 225, 14.6, None, '', L + ': (ETA sheet) NEW · coal 72,435 MT IMP · 225 m · draught 14.6 m · ETA 20 Dec 12:00 · N/A · agent Dariya Shg'),
     W('Alisios', 'Coal', 82839, 'MT', 229.2, 14.1, None, 'HP:98', L + ': (ETA sheet) NEW · coal 82,839 MT IMP · 229.2 m · draught 14.1 m · ETA 20 Dec 14:00 · N/A · HP Y · "REQ-CJ-7,8,9 , 30K/25K8K" · agent GFPL'),
     W('Vishva Vijay', 'Coal', 73494, 'MT', 229, 13.9, None, '', L + ': (ETA sheet) NEW · coal 73,494 MT IMP · 229 m · draught 13.9 m · ETA 21 Dec 00:00 · N/A · agent Dariya Shg'),
    ]
    a = B.s.index("\n ['Xin Hai Tong 67',"); B.s = B.s[:a + 1] + "\n".join(NEW) + "\n" + B.s[a + 1:]
    eta.update({'Pioneer Harmony': '12-19 10:00', 'Darya Tiana': '12-20 00:00', 'Amalfi': '12-20 12:00', 'Alisios': '12-20 14:00', 'Vishva Vijay': '12-21 00:00'})
    a = B.s.index("const ETA={"); e = B.s.index("\n", a)
    B.s = B.s[:a] + "const ETA={" + ','.join("'%s':'%s'" % (q(k), v) for k, v in eta.items() if v) + "}; // expected sheet, list 18.12" + B.s[e:]
    rp = {k: v for k, v in REPN.items() if v and k not in ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa')}; rp.update({'True Mariner': '11-19 17:00', 'Adam A': '12-15 08:15'})   # Vortex Bulk / Lolo Gate: the columns as printed — the list has swapped their seniority
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "Object.assign(REP,{" + ','.join("'%s':'%s'" % (q(k), v) for k, v in rp.items()) + "}); // reporting hours, list 18.12 — placed last so that it wins\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    # the Sr. No. 7 line: every vessel still waiting whose list remark carries "SR NO 7" — REBUILT WITH EVERY LIST (the engine reads SR7N; rule 35)
    gone = ('Marina L', 'V Pacific', 'Topaz Tobol', 'Bos Costa'); s7 = []
    for r in cj('WAITING LIST') + cj('ETA'):
        if re.search(r'SR\.?\s*NO\.?\s*0?7', r[21], re.I):
            nm = norm(r[3]); nm = ALI.get(nm, nm); b = bn.get(nm) or {'PIONEERHARMONY': 'Pioneer Harmony'}.get(nm)
            if not b: print('SR7: not on board —', r[3]); continue
            if b not in gone and "B'TODAY" not in r[21].upper() and b not in s7: s7.append(b)
    print('SR7N', s7)
    B.rep("W.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});", "const SR7N=new Set([" + ','.join("'%s'" % q(x) for x in s7) + "]); // \"SR NO 7\" in the list remark — list 18.12 (rebuilt with every list)\nW.forEach(w=>{w.rep=REP[w.n]?h(REP[w.n]):w.rdy;});")
    B.rep("Object.assign(AG,{'Kadhim':'Nexwave'});IE['Kadhim']='EXP'; // list 28.11 (revised)", "Object.assign(AG,{'Kadhim':'Nexwave'});IE['Kadhim']='EXP'; // list 28.11 (revised)\nObject.assign(AG,{'Pioneer Harmony':'Crosstrade','Darya Tiana':'Rajvi Logitrade','Amalfi':'Dariya Shg','Alisios':'GFPL','Vishva Vijay':'Dariya Shg','Bos Costa':'Kashmira','V Pacific':'Excel Infra','Topaz Tobol':'JM Baxi','Marina L':'Arnav Shg','Haj Ali':'DBC'});Object.assign(IE,{'Pioneer Harmony':'EXP','Darya Tiana':'EXP','Amalfi':'IMP','Alisios':'IMP','Vishva Vijay':'IMP','V Pacific':'EXP','Topaz Tobol':'EXP','Marina L':'EXP','Bos Costa':'EXP'}); // list 18.12")
    B.rep("Object.assign(SAILDR,{'Sea Postman':10.5,", "Object.assign(SAILDR,{'Darya Tiana':13.1,'V Pacific':10.55,'Sea Postman':10.5,")
    B.save(); print('saved 140a')
