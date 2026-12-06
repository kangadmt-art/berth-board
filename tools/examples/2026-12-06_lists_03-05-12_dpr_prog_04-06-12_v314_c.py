#!/usr/bin/env python3
# apply110c — v314 part 3: timber record (AG Varvara completed), our vessels (CD Glory berthed; Paiwan Ace options), oil jetties + Tuna rebuilt from list 05.12 (revised) / DPR 05.12 / programme 06.12, Katerina K rate.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 05.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 05.12 (revised)'; D = 'DPR 05.12'; P = 'PROGRAMME 06.12'
# ---- Katerina K: the day's figure is the tail of her J-bags; the soya bean meal goes at the list norm
B.rep("{loc:'CJ-6',n:'Katerina K',", "{loc:'CJ-6',n:'Katerina K',rate:4600,")
# ---- TIMBER
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('TIMBER %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
a, b = B.line_of(" {n:'AG Varvara',cbm:39113,from:'Australia',"); B.s = B.s[:a] + B.s[b + 1:]
DONE = "{n:'AG Varvara',cbm:39113,pcs:286513,from:'Australia',c:'Pine logs',ag:'DBC',berth:'5',pri:'SAAGAR',nor:'11-12 07:06',mf:'11-25 12:12',comm:'11-25 15:15',done:'12-04 05:30',out:'12-04 11:05',note:'" + q("stevedore RSIPL · began at CJ-13, moved to CJ-5 on 28 Nov · DPA out-turn 39,112 CBM / 286,513 pcs · best day 5,800 (DPR 02.12) · 27 h inside her list ETC (5 Dec 08:52)") + "'},"
a = B.s.index(" done:[\n {n:'ML Egret',"); B.s = B.s[:a] + " done:[\n " + DONE + "\n" + B.s[a + len(" done:[\n"):]
tl('CD Glory', [("etb:'12-03',", "etb:'12-03',comm:'12-04 14:10',")], L + ": AT CJ-13 · SAAGAR · MADE FAST 4 DEC 12:30, commenced 14:10 · norm 5,500 · ETC 9 DEC 21:44 · " + D + ": 1,525 pcs / 3,945 CBM in her first 17 hours on 12 hooks; 25,213 CBM left")
tl('Dariya Priya', [("etb:'12-03',", "etb:'12-03',comm:'12-04 12:40',")], P + ": shifts CJ-7 → CJ-16 on the night of 6 Dec (port's convenience) · " + L + ": AT CJ-7 · SAAGAR · MADE FAST 4 Dec 10:45, commenced 12:40 · norm 4,000 · 24,183 CBM for the berth · ETC 10 Dec 13:50 · " + D + ": 3,829 CBM in her first 18 hours; 20,354 left")
tl('Blue Cecil', [("{n:'Blue Cecil',from:'Malaysia',", "{n:'Blue Cecil',cbm:30272,from:'Malaysia',"), ("eta:'12-03',etb:'12-16',", "eta:'12-02 21:00',etb:'12-16',comm:'12-04 23:10',")], L + ": AT CJ-9 (GFPL berth) · MADE FAST 4 Dec 20:30, commenced 23:10 · 30,272 CBM · agent Synergy — berthed two days after arrival, outside the priority places · " + D + ": 3,000 CBM in her first 8 hours; 27,272 left")
tl('Cleantec', [("{n:'Cleantec',from:'Uruguay',", "{n:'Cleantec',cbm:28866,from:'Uruguay',"), ("eta:'12-04',", "eta:'12-04 03:48',"), ("c:'Logs'", "c:'Pine logs'")], L + ": OURS · ON THE WAITING SHEET — reported 4 Dec 03:48 · pine logs 28,865.633 · readiness N/A · \"NR\" — no rank until her readiness is declared")
tl('Spica Eternity', [("eta:'12-01',", "eta:'12-03 16:30',")], L + ": reported / ready 3 Dec 16:30 · SGR 7 · GEN 25 · \"WORKING AT MS\" · " + D + ": discharging at midstream since 4 Dec 11:35 — 1,008 CBM off; 34,972 left")
tl('Sarocha Naree', [("eta:'12-07',", "eta:'12-11',")], L + " (ETA sheet): ETA 11 Dec · pine logs 40,360 CBM · agent Synergy")
for n, rk in [('African Tiger', 'SGR 1 · 8K 2 · GEN 9'), ('Paiwan Ace', 'SGR 2 · 8K 4 · GEN 12'), ('African Pheasant', 'SGR 3 · 8K 5 · GEN 13'), ('Erna Oldendorff', 'SGR 4 · GEN 14'), ('Paiwan Wisdom', 'SGR 5 · 8K 8 · GEN 18'), ('Team Bravo', 'SGR 6 · 8K 9 · GEN 20')]:
    tl(n, [], L + ": " + rk)
B.rep("d:'30 Nov 1200',upto:'1 Dec 1800, after the berthing meeting of 30 Nov',", "d:'30 Nov 1200',upto:'6 Dec 1800 — programme 06.12; berth facts from list 05.12 (revised) and DPR 05.12',")
# ---- our vessels
ME = {'d': '6 Dec 16:30 · lists 03–05.12, DPR 04 + 05.12, programme 04.12, signal 4 Dec (board v314)', 'exp': '12-04 12:30', 'b': '13',
      'slot': 'BERTHED — CJ-13 · SAAGAR · made fast 4 Dec 12:30, commenced 14:10 · list ETC 9 Dec 21:44',
      'why': 'She is alongside. The board\'s last reading (3 Dec 00:35) was CJ-5 in the early hours of 4 Dec, on AG Varvara being declared at the meeting of 3 Dec: AG Varvara WAS declared (completed 05:30 on 4 Dec, a day ahead of her list ETC) and programme 04.12 DID give CD Glory CJ-5 under SAAGAR. The harbour master then put Deniz ID at CJ-5 and CD Glory at CJ-13 (113–124¾) behind the coastal barge — signal 4 Dec. Day right, 10½ hours later than the board\'s hour, berth changed after the programme. DPR 05.12: 1,525 pcs / 3,945 CBM in the first 17 hours on 12 hooks (stevedore Mihir); 25,213 CBM left — on her norm of 5,500 a day. Waited 19 days 6 hours from reporting (15 Nov 06:42).'}
a = B.s.index("\n 'CD Glory':[\n"); e = B.s.index("\n ]", a); B.s = B.s[:e] + ",\n  " + js(ME) + B.s[e:]
a = B.s.index("const OPTS={'CD Glory':{fixed:[],"); e = B.s.index("}]}};", a) + len("}]}};")
B.s = B.s[:a] + ("const OPTS={'Paiwan Ace':{fixed:[],\n routes:[{label:'SAAGAR',only:'SAAGAR',rk:{SAAGAR:2},note:'" + q("She is SGR 2 (list 05.12) — only African Tiger (SGR 1) is ahead in her own line. The SAAGAR places are held by CD Glory (CJ-13, list ETC 9 Dec 21:44) and Dariya Priya (CJ-7 → CJ-16, list ETC 10 Dec 13:50); the first to finish goes to African Tiger, the second to her.") + "'},\n"
  "  {label:'6.5K / 8K',only:'8K',rk:{'8K':4},note:'" + q("8K 4 (list 05.12): African Tiger 2 and Arrabbiata 3 are ahead; Porto Fiscardo (1) has just taken CJ-2 for about a week. The Bitumen place (Glimlit, CJ-4, list ETC 8 Dec 04:09) goes to this line for break bulk when it falls vacant.") + "'},\n"
  "  {label:'General · by seniority',only:'GEN',rk:{GEN:12},note:'" + q("GEN 12 (list 05.12) — eleven ahead; not her way in.") + "'}]}};") + B.s[e:]
# ---- LIQ + TUNA from the list
LJ = json.load(open('/home/claude/in03/L05_1_2.json'))
def dm(x):
    m = re.match(r'\d{4}-(\d\d)-(\d\d) (\d\d):(\d\d)', x or ''); return '%s-%s %s:%s' % m.groups() if m else None
def num(x):
    m = re.match(r'[\d.]+', str(x).replace(',', '')); return round(float(m.group(0)), 2) if m else 0
def nice(x):
    x = re.sub(r"\(.*?\)", '', x); lpg = 'LPG/C' in x.upper(); x = re.sub(r"^(M\.?V\.?|M\.?T\.?|LPG/C\.?)\s*[-.]?\s*", '', x.strip(), flags=re.I)
    SM = {'II', 'LPG/C', 'NCC', 'YC', 'CT', 'TW', 'TG', 'YM', 'HL', 'RB', 'HPC', 'UM'}
    n = ' '.join(w if w.upper() in SM else w.capitalize() for w in x.split()); return n + (' (LPG/C)' if lpg else '')
CARGO = {'CPO': 'CPO', 'CDSBO': 'CDSBO', 'HSD': 'HSD', 'VLSFO': 'VLSFO', 'CPPO': 'CPPO', 'CPO/PFAD': 'CPO / PFAD', 'HSD / MS': 'HSD / MS'}
def rows(sheet, sec, code):
    out, cur = [], None
    for r in LJ[sheet]:
        r = [('' if x is None else str(x).strip()) for x in r] + [''] * 25
        if r[3] in ('CARGO JETTY VESSELS', 'OIL TANKERS', 'CONTAINERS', 'TUNA VESSELS', 'VADINAR', 'TUNA TEKRA VESSELS', 'PPP VESSELS'): cur = r[3]; continue
        if r[1] == code and r[3]: out.append(r)
    return out
def ent(r, kind):
    rem = re.sub(r'\s+', ' ', r[21]); rk = ' '.join(x for x in r[12:20] if x)
    d = {'n': nice(r[3]), 'c': CARGO.get(r[7].upper(), r[7].capitalize()), 'q': num(r[8]), 'u': 'MT', 'ie': 'EXP' if r[6].upper().startswith('EXP') else 'IMP', 'loa': num(r[5]) or None, 'dr': num(r[4]) or None}
    if kind == 'wait':
        d['rep'] = dm(r[10]); d['rdy'] = dm(r[11]); d['rank'] = '' if rk == 'X' else rk
        bits = ['reported ' + (r[10][5:16] if dm(r[10]) else '—'), ('READY ' + r[11][5:16]) if dm(r[11]) else ('readiness printed "' + r[11] + '" — not ready' if r[11] and r[11] != 'N/A' else 'readiness N/A')]
        if d['rank']: bits.append('rank ' + d['rank'])
    else:
        d['eta'] = dm(r[10]); d['rdy'] = dm(r[11]); bits = ['(ETA sheet) ETA ' + (r[10][5:16] if dm(r[10]) else r[10])]
    d['ag'] = ' '.join(w.capitalize() if len(w) > 3 else w for w in r[20].split())
    if rem: bits.append('"' + rem + '"')
    d['rem'] = L + ': ' + ' · '.join(bits); return d
ow = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'OJ') if "B'TODAY" not in r[21].upper()]
oe = [ent(r, 'eta') for r in rows('ETA', None, 'OJ')]
print('OJ wait', len(ow), 'eta', len(oe), [x['n'] for x in ow][:6])
BER = [
 {'b': 'OJ-1', 'prev': {'n': 'Ahinos', 'c': 'CPO', 'q': 16609.19, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-05 07:10', 'outBy': D + ': shifted to OTB 13:30, made fast again 20:48, COMPLETED 02:00, LEFT THE BERTH 07:10 on 5 Dec — 16,609 MT'},
  'now': {'n': 'Southern Anoa', 'c': 'CPO', 'q': 17998.97, 'u': 'MT', 'ie': 'IMP', 'loa': 145.53, 'f': '12-05 12:00', 'est': 1, 'nm': '', 'rank': '', 'ag': 'Interocean', 'note': L + ': at OJ-1 "B\'TODAY" · CPO 17,998.969 MT · ready 26 Nov 11:00 · "OJ-03,7" — alongside about noon on 5 Dec, est'}},
 {'b': 'OJ-2', 'prev': {'n': 'Saehan Olivia', 'c': 'Chemicals', 'q': 5238.52, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-05 07:15', 'outBy': D + ': made fast 13:45, commenced 16:00 on 4 Dec, COMPLETED 02:15, LEFT THE BERTH 07:15 on 5 Dec — 5,236 MT'},
  'now': {'n': 'NCC Danah', 'c': 'Methanol', 'q': 25150, 'u': 'MT', 'ie': 'IMP', 'loa': 183, 'f': '12-05 12:00', 'est': 1, 'nm': '', 'rank': '', 'ag': 'GAC Shg', 'note': L + ': at OJ-2 "B\'TODAY" · methanol 25,150 MT · ready 2 Dec 11:00 — alongside about noon on 5 Dec, est'}},
 {'b': 'OJ-3', 'prev': {'n': 'Hanyu Camellia', 'c': 'Chemicals', 'q': 7792.13, 'u': 'MT', 'ie': 'IMP', 'ag': 'Wilhelmsen', 'out': '12-04 10:50', 'outBy': D + ' (sailing table): left OJ-3 10:50 on 4 Dec · HM SIGNAL 4 Dec: RT OUT on completion → PACIFIC HORIZON IN · list: made fast 3 Dec 11:30, ETC 4 Dec 13:08'},
  'now': {'n': 'Pacific Horizon II', 'c': 'Chemicals', 'q': 25821.99, 'u': 'MT', 'ie': 'IMP', 'loa': 182.03, 'f': '12-04 13:45', 'nm': '550', 'rank': '', 'ag': 'JM Baxi', 'etc': '12-06 16:41', 'note': P + ': OUT 6 DEC 16:41 · draft 8.0 m → CT BRIGHT. ' + L + ': made fast 4 Dec 13:45, commenced 16:30 · norm 550 · ETC 6 Dec 16:41. ' + D + ': 8,087 MT off; 17,734 left'}},
 {'b': 'OJ-4', 'prev': {'n': 'Huang Huai', 'c': 'Chemicals', 'q': 4133.61, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-05 13:22', 'outBy': L + ': printed in brackets — made fast 4 Dec 15:00, commenced 17:30 · ETC 5 Dec 13:22 (taken as her sailing) · ' + D + ': 3,481 MT off, 652 left at 07:00'},
  'now': {'n': 'Maritime Guardian', 'c': 'Chemicals', 'q': 32993.78, 'u': 'MT', 'ie': 'IMP', 'loa': 183, 'f': '12-05 15:00', 'est': 1, 'nm': '', 'rank': '', 'ag': 'Atlantic Shg', 'note': L + ': at OJ-4 "B\'TODAY" · chemicals 32,993.783 MT · ready 4 Dec 11:00 · "OJ-02,3,4" — alongside about 15:00 on 5 Dec, est'}},
 {'b': 'OJ-5', 'prev': {'n': 'Ocean Pioneer', 'c': 'Chemicals', 'q': 975, 'u': 'MT', 'ie': 'IMP', 'ag': 'Wilhelmsen', 'out': '12-04 21:15', 'outBy': D + ': made fast 09:24, commenced 10:50, COMPLETED 17:45, LEFT THE BERTH 21:15 on 4 Dec — 975 MT · ' + L + ': OJ-5 VACANT'}, 'now': None},
 {'b': 'OJ-6', 'prev': {'n': 'Chelsea Providence', 'c': 'HSD / MS', 'q': 31625.07, 'u': 'MT', 'ie': 'IMP', 'ag': 'Victory Shg', 'out': '12-06 08:00', 'outBy': P + ': OUT 6 Dec 08:00 · draft 6.5 m — nobody programmed behind her · ' + L + ': made fast 4 Dec 21:00, commenced 00:01 on 5 Dec · ' + D + ': 10,176 MT off, 21,824 left at 07:00 on 5 Dec'}, 'now': None},
 {'b': 'OJ-7', 'prev': {'n': 'Green Sanvi (LPG/C)', 'c': 'Propane + butane', 'q': 14164, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-05 06:10', 'outBy': D + ': made fast 08:20 on 4 Dec, propane completed 23:24, butane 18:18, LEFT THE BERTH 06:10 on 5 Dec — 14,164 MT'},
  'now': {'n': 'Bochem Shanghai', 'c': 'CPO', 'q': 23999.99, 'u': 'MT', 'ie': 'IMP', 'loa': 158.9, 'f': '12-05 12:00', 'est': 1, 'nm': '', 'rank': '', 'ag': 'Interocean', 'note': L + ': at OJ-7 "B\'TODAY" · CPO 23,999.994 MT · reported 22 Nov, ready 28 Nov 11:00 · "COMMERCIALY RDY OJ-03,7" — alongside about noon on 5 Dec, est'}},
]
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q(P + ": OJ-3 Pacific Horizon II OUT 6 Dec 16:41 → CT BRIGHT · OJ-6 Chelsea Providence OUT 6 Dec 08:00 · rebuilt from list 05.12 (revised) and DPR 05.12 — the turns of 2 to 4 Dec are in the data book only") + "',src:'DPR 05.12 (0700) · DPA berthing list 05.12.26 (revised) · programme 06.12',asOf:'12-06 16:00',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
print('TT wait', [x['n'] for x in tw], 'eta', [x['n'] for x in te])
TB = [
 {'b': 'TT-3', 'n': 'HL Balikpapan', 'c': 'Steam coal in bulk', 'q': 107250, 'u': 'MT', 'ie': 'IMP', 'loa': 255.26, 'f': '12-06 10:00', 'est': 1, 'ag': 'Genesis', 'prev': 'RB Leah (coal 78,263 MT) — DPR 05.12: completed 23:00 on 4 Dec, left the berth 06:06 on 5 Dec', 'next': 'nobody named', 'note': P + ': IN at TT-03 · ETA 6 Dec 08:00 · arrival draft 14.26 m — taken as alongside about 10:00 on 6 Dec, est; not confirmed by a signal sheet. ' + L + ' (ETA sheet): steam coal 107,250 MT · 255 m.'},
 {'b': 'TT-2', 'n': 'HPC Horizon', 'c': 'Wheat in bulk', 'q': 34168, 'u': 'MT', 'ie': 'EXP', 'loa': 189.94, 'f': '12-03 04:06', 'ag': 'Gautam Freight', 'prev': 'Agia Fotini (lentils 16,193 MT)', 'next': 'nobody named', 'note': D + ': 8,650 MT in 24 h — 14,000 loaded, 20,168 left → about 7 Dec 15:00 at this rate. ' + L + ': at TT-2 · made fast 3 Dec 04:06.'},
]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 05.12 · DPA berthing list 05.12.26 (revised) · programme 06.12 · TT-1 vacant · TT-2 HPC Horizon 20,168 MT left · TT-3 RB Leah out 5 Dec 06:06 → HL Balikpapan 6 Dec · TT-4 vacant") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 110c')
