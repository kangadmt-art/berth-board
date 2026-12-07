#!/usr/bin/env python3
# apply112c — v316 part 3: our vessels (Paiwan Ace SGR 1 / 6.5K 1, HTK Fortune, Cleantec ready, PVT Aroma), timber rows, oil jetties + Tuna from list 07.12 / DPR 07.12 / signal 7 Dec.
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 07.12'; D = 'DPR 07.12'; S = 'HM SIGNAL 7 Dec (amended 07:44)'
# ---- our vessels
a = B.s.index("const OPTS={'Paiwan Ace':{fixed:[],"); e = B.s.index("}]}};", a) + len("}]}};")
def route(label, only, rk, note): return "{label:'%s',only:'%s',rk:{%s},note:'%s'}" % (q(label), only, rk, q(note))
B.s = B.s[:a] + ("const OPTS={'Paiwan Ace':{fixed:[],\n routes:[" + ",\n  ".join([
   route('SAAGAR', 'SAAGAR', 'SAAGAR:1', 'SGR 1 on list 07.12 — the head of her line. Both SAAGAR places are taken: African Tiger at CJ-13 from tonight (about six days) and Dariya Priya at CJ-16, who finishes about 8 Dec 22:30 on her DPR pace (list ETC 10 Dec 13:50). Dariya Priya\'s place is hers.'),
   route('6.5K / 8K', '8K', "'8K':1", '6.5K / 8K 1 on list 07.12. Porto Fiscardo holds the 6.5K place till 14 Dec; the Bitumen place (Glimlit, CJ-4, list ETC 8 Dec 04:09) goes to this line for break bulk when Glimlit is taken out — this is how Glimlit herself got it.'),
   route('General · by seniority', 'GEN', 'GEN:7', 'GEN 7 (list 07.12) — six ahead.')]) + "]},\n"
  " 'HTK Fortune':{fixed:[],\n routes:[" + ",\n  ".join([
   route('HP · 30K line', 'HP', 'HP:5', 'HP 5 (list 07.12): Century Zhengzhou 1, Jen LR 2, Lem Gladiolus 3, Sea Aascend 4 are ahead; salt needs a clean berth (CJ-13 to 16), draft 10.30 m.'),
   route('24 hours', '24H', "'24H':4", '24H 4 (list 07.12): Kerem 1, Lem Gladiolus 2, Sea Aascend 3 ahead. 32,050 MT of salt will not load in 24 hours at an ordinary rate — she would go back to the waiting sheet with a balance.'),
   route('SAAGAR', 'SAAGAR', 'SAAGAR:8', 'SGR 8 (list 07.12) — the end of the SAAGAR line; programme 07.12 nevertheless printed her at CJ-13 under SGR.')]) + "]},\n"
  " 'Cleantec':{fixed:[],\n routes:[" + ",\n  ".join([
   route('SAAGAR', 'SAAGAR', 'SAAGAR:7', 'SGR 7 (list 07.12) — ready 6 Dec 11:00; six log / SAAGAR vessels ahead.'),
   route('6.5K / 8K', '8K', "'8K':7", '6.5K / 8K 7 (list 07.12).'),
   route('General · by seniority', 'GEN', 'GEN:20', 'GEN 20 (list 07.12).')]) + "]}};") + B.s[e:]
def add(key, d, exp, b, slot, why, new=False):
    ent = "{d:'" + q(d) + "',exp:" + (("'" + exp + "'") if exp else 'null') + ",b:" + (("'" + b + "'") if b else 'null') + ",slot:'" + q(slot) + "',why:'" + q(why) + "'}"
    if new:
        a = B.s.index("\n 'Paiwan Ace':[\n"); e = B.s.index("\n ]", a) + 3
        B.s = B.s[:e] + ",\n '" + q(key) + "':[\n  " + ent + "\n ]" + B.s[e:]
    else:
        a = B.s.index("\n '" + key + "':[\n"); e = B.s.index("\n ]", a); B.s = B.s[:e] + ",\n  " + ent + B.s[e:]
T = '7 Dec 10:15 · list 07.12 + DPR 07.12, before the meeting (board v316)'
add('CD Glory', T, '12-04 12:30', '13', 'AT CJ-13 — 4,226 CBM left at 07:00; OUT 17:45 today (programme 07.12)', 'DPR 07.12: 3,518 pcs / 9,103 CBM in 24 hours; 24,932 CBM off, 4,226 left — done about 18:00 today at that pace, on her declared hour. List 07.12 prints her in brackets and African Tiger behind her. The same ship is on the ETA sheet for 11 Dec to load 31,000 MT of salt (agent BS Shg).')
add('Paiwan Ace', T, '12-08 08:30', '7', 'CALL SENT 10:15 — CJ-7 on 8 Dec through the Bitumen place (6.5K line no. 1), behind Magda P · the weakest line of the call', 'List 07.12: SGR 1 · 6.5K/8K 1 · GEN 7. Glimlit (Bitumen place on the 6.5K line, CJ-4) reaches her list ETC at 04:09 on 8 Dec with 11,993 MT left; by the team\'s rule a bag vessel under priority gets no extension and is taken out. The vacant Bitumen place then goes to the 6.5K line, where Paiwan Ace is now first. Two berths open on 8 Dec morning (CJ-4 behind Glimlit, CJ-7 behind Magda P); the board gives the first to Kerem (24 hours) and the second to her. IF GLIMLIT GETS AN EXTENSION, this does not happen and her way in is Dariya Priya\'s SAAGAR place at CJ-16, about 9 Dec. The engine\'s own run puts her later (10 Dec) — the call is the board\'s judgment on top of it.')
add('HTK Fortune', T, '12-09 01:00', '16', 'WAITING — HP 5 · SGR 8 · 24H 4 · the papers disagree about CJ-13', 'Programme 07.12 (6 Dec) printed her at CJ-13 under SGR behind CD Glory. List 07.12, issued this morning, prints African Tiger on those panels "B\'TODAY" and keeps HTK Fortune on the waiting sheet with her numbers. The board follows the list; Mihir has been asked which is right. If she is waiting, the engine seats her about 9 Dec at CJ-16 on the 24-hours place — a weak reading.', new=True)
add('Cleantec', T, None, None, 'WAITING — ready 6 Dec 11:00 · SGR 7 · 6.5K/8K 7 · GEN 20', 'Reported 4 Dec 03:48; her readiness is now on the list. Six SAAGAR vessels are ahead of her; nothing for her inside the board\'s horizon.', new=True)
# ---- timber rows
def tl(prefix, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' · ') + ln[i:] + B.s[b:]
tl('CD Glory', D + ": 9,103 CBM in 24 h; 24,932 off, 4,226 left at 07:00 on 7 Dec — out 17:45 today")
tl('African Tiger', L + ": AT CJ-13 \"B'TODAY\" · SAAGAR · 36,328 CBM — behind CD Glory this evening (programme 07.12 had printed HTK Fortune there)")
tl('Dariya Priya', D + ": 5,383 CBM in 24 h; 36,117 off, 8,851 left → about 8 Dec 22:30")
tl('Blue Cecil', D + ": 11,767 CBM in 24 h; 26,123 off, 4,149 left → about 7 Dec 15:30")
tl('Spica Eternity', D + ": 1,066 CBM at midstream in 24 h; 33,387 left · " + L + ": SGR 6 · GEN 19")
tl('Paiwan Ace', L + ": SGR 1 · 6.5K/8K 1 · GEN 7")
tl('African Pheasant', L + ": SGR 2 · 6.5K/8K 2 · GEN 8")
tl('Erna Oldendorff', L + ": SGR 3 · GEN 9")
tl('Paiwan Wisdom', L + ": SGR 4 · 6.5K/8K 4 · GEN 13")
tl('Team Bravo', L + ": SGR 5 · 6.5K/8K 5 · GEN 15")
tl('Cleantec', L + ": READY 6 DEC 11:00 · SGR 7 · 6.5K/8K 7 · GEN 20")
B.rep("upto:'7 Dec 1800 — programme 07.12; berth facts from list 05.12 (revised) and DPR 06.12',", "upto:'7 Dec 1800 — programme 07.12; berth facts from list 07.12 and DPR 07.12',")
# ---- LIQ
exec(open('/home/claude/work/seg112_liq.py').read())
P = 'PROGRAMME 07.12'
BER = [
 {'b': 'OJ-1', 'prev': {'n': 'Ahinos', 'c': 'CPO', 'q': 16609.19, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-05 07:10', 'outBy': 'DPR 05.12: left the berth 07:10 on 5 Dec'},
  'now': {'n': 'Southern Anoa', 'c': 'CPO', 'q': 17998.97, 'u': 'MT', 'ie': 'IMP', 'loa': 145.53, 'f': '12-05 11:54', 'nm': '300', 'rank': '', 'ag': 'Interocean', 'etc': '12-08 05:53', 'note': L + ': norm 300 · ETC 8 Dec 05:53 · ' + D + ': 7,119 MT in 24 h — 13,598 off, 4,400 left'}},
 {'b': 'OJ-2', 'prev': {'n': 'Mandala', 'c': 'Vinyl acetate monomer', 'q': 1502.37, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-07 10:00', 'outBy': S + ': OUT 10:00 on 7 Dec · Capt Madaan · ' + L + ': made fast 6 Dec 23:40 · ETC 7 Dec 10:20 · before her NCC Danah (methanol 25,150 MT) left 21:45 on 6 Dec (DPR)'},
  'now': {'n': 'Ocean Charites', 'c': 'Chemicals', 'q': 18000, 'u': 'MT', 'ie': 'IMP', 'loa': 145.3, 'f': '12-07 11:30', 'est': 1, 'nm': '', 'rank': '', 'ag': 'GAC Shg', 'note': S + ': IN 09:30 · Capt Rawat · OTB → OJ-2, behind Mandala (OUT 10:00) — as programme 07.12 has it. LIST 07.12 PRINTS SOUTHERN QUOKKA AT OJ-2 "B\'TODAY" INSTEAD; the harbour master\'s sheet is followed. Alongside about 11:30, est.'}},
 {'b': 'OJ-3', 'prev': {'n': 'Pacific Horizon II', 'c': 'Chemicals', 'q': 25821.99, 'u': 'MT', 'ie': 'IMP', 'ag': 'JM Baxi', 'out': '12-06 10:35', 'outBy': D + ' (sailing table): left OJ-3 10:35 on 6 Dec'},
  'now': {'n': 'CT Bright', 'c': 'Chemicals', 'q': 12399.99, 'u': 'MT', 'ie': 'IMP', 'loa': 159.62, 'f': '12-06 11:48', 'nm': '225 / 250', 'rank': '', 'ag': 'Nexwave', 'etc': '12-08 05:24', 'note': L + ': made fast 6 Dec 11:48 · two parcels (3,000 + 9,400 MT) · ETC 8 Dec 05:24 · ' + D + ': first parcel done 04:15; 5,614 MT left'}},
 {'b': 'OJ-4', 'prev': {'n': 'Huang Huai', 'c': 'Chemicals', 'q': 4133.61, 'u': 'MT', 'ie': 'IMP', 'ag': 'Atlantic Shg', 'out': '12-05 11:55', 'outBy': 'DPR 06.12: left the berth 11:55 on 5 Dec'},
  'now': {'n': 'Maritime Guardian', 'c': 'Chemicals', 'q': 32993.78, 'u': 'MT', 'ie': 'IMP', 'loa': 183, 'f': '12-05 13:54', 'nm': '550', 'rank': '', 'ag': 'Atlantic Shg', 'etc': '12-08 05:53', 'note': L + ': norm 550 · ETC 8 Dec 05:53 · ' + D + ': 17,848 MT in 24 h — 30,374 off, 2,619 left'}},
 {'b': 'OJ-5', 'prev': {'n': 'Ocean Pioneer', 'c': 'Chemicals', 'q': 975, 'u': 'MT', 'ie': 'IMP', 'ag': 'Wilhelmsen', 'out': '12-04 21:15', 'outBy': 'DPR 05.12: left the berth 21:15 on 4 Dec — the jetty stood vacant till 7 Dec'},
  'now': {'n': 'Nymph Thetis', 'c': 'Dimethylformamide (DMF)', 'q': 2001.13, 'u': 'MT', 'ie': 'IMP', 'loa': 139.7, 'f': '12-07 09:30', 'nm': '', 'rank': '', 'ag': 'Atlantic Shg', 'note': S + ': IN 09:30 on 7 Dec · Capt Pankaj · on the flood · ' + L + ': "B\'TODAY" · DMF 2,001 MT · ready 6 Dec 23:00'}},
 {'b': 'OJ-6', 'prev': {'n': 'Chelsea Providence', 'c': 'HSD / MS', 'q': 31625.07, 'u': 'MT', 'ie': 'IMP', 'ag': 'Victory Shg', 'out': '12-06 05:55', 'outBy': 'DPR 06.12: left the berth 05:55 on 6 Dec'},
  'now': {'n': 'Dawn Mansarovar', 'c': 'VLSFO', 'q': 22700, 'u': 'MT', 'ie': 'IMP', 'loa': 184.6, 'f': '12-06 09:18', 'nm': '', 'rank': '', 'ag': 'Malara Shg', 'note': L + ': made fast 6 Dec 09:18, commenced 11:30 · VLSFO 22,700 MT · no ETC · ' + D + ': 14,128 MT off; 17,497 left on the DPR'}},
 {'b': 'OJ-7', 'prev': {'n': 'Bochem Shanghai', 'c': 'CPO', 'q': 23999.99, 'u': 'MT', 'ie': 'IMP', 'ag': 'Interocean', 'out': '12-07 05:00', 'outBy': D + ': work stopped 03:30, LEFT THE BERTH 05:00 on 7 Dec — 21,523 MT off, 2,477 not discharged'},
  'now': {'n': 'Winner', 'c': 'CPO', 'q': 15481.93, 'u': 'MT', 'ie': 'IMP', 'loa': 144.71, 'f': '12-07 08:00', 'est': 1, 'nm': '', 'rank': '', 'ag': 'JM Baxi', 'note': P + ': IN at OJ-7 behind Bochem Shanghai · ' + D + ': "BERTHING TODAY" · LIST 07.12 PRINTS OJ-7 VACANT and she is on no signal sheet the board has — alongside about 08:00 on 7 Dec, est, NOT CONFIRMED'}},
]
ow = [x for x in ow if x['n'] not in ('Ocean Charites', 'Winner')]
a = B.s.index("const LIQ={prog:'"); e = B.s.index("\n moves:[", a)
B.s = B.s[:a] + ("const LIQ={prog:'" + q(S + " + " + P + ": OJ-2 Mandala OUT 10:00 → OCEAN CHARITES · OJ-5 NYMPH THETIS IN 09:30 · OJ-7 WINNER behind Bochem Shanghai (out 05:00) · rebuilt from list 07.12 and DPR 07.12") + "',src:'DPR 07.12 (0700) · DPA berthing list 07.12.26 · HM signal 7 Dec (amended 0744) · programme 07.12',asOf:'12-07 10:11',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in BER) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in ow) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in oe) + "\n ],") + B.s[e:]
# ---- Tuna
tw = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'TT')]; te = [ent(r, 'eta') for r in rows('ETA', None, 'TT')]
TB = [
 {'b': 'TT-1', 'n': 'YM Theresa', 'c': 'Sugar in bulk', 'q': 76531, 'u': 'MT', 'ie': 'IMP', 'loa': 228.99, 'f': '12-06 01:00', 'ag': 'Interocean', 'prev': 'vacant', 'next': 'nobody named', 'note': D + ': 10,983 MT in her first day; 65,548 left.'},
 {'b': 'TT-3', 'n': 'HL Balikpapan', 'c': 'Steam coal in bulk', 'q': 107250, 'u': 'MT', 'ie': 'IMP', 'loa': 255.26, 'f': '12-06 13:18', 'ag': 'Genesis', 'prev': 'RB Leah (coal 78,263 MT) — left 06:06 on 5 Dec', 'next': 'nobody named', 'note': L + ' / ' + D + ': MADE FAST 13:18, commenced 18:00 on 6 Dec · 16,300 MT off; 90,950 left.'},
 {'b': 'TT-2', 'n': 'HPC Horizon', 'c': 'Wheat in bulk', 'q': 34168, 'u': 'MT', 'ie': 'EXP', 'loa': 189.94, 'f': '12-03 04:06', 'ag': 'Gautam Freight', 'prev': 'Agia Fotini (lentils 16,193 MT)', 'next': 'nobody named', 'note': D + ': 7,168 MT in 24 h — 29,568 loaded, 4,600 left → about 7 Dec 22:30 at this rate.'},
]
a = B.s.index("const TUNA={src:'"); e = B.s.index("\n ]};", a) + len("\n ]};")
B.s = B.s[:a] + ("const TUNA={src:'" + q("DPR 07.12 · DPA berthing list 07.12.26 · TT-1 YM Theresa 65,548 MT left · TT-2 HPC Horizon 4,600 MT left · TT-3 HL Balikpapan made fast 6 Dec 13:18 · TT-4 vacant") + "',\n berths:[\n  "
  + ",\n  ".join(js(x) for x in TB) + "\n ],\n wait:[\n  " + ",\n  ".join(js(x) for x in tw) + "\n ],\n eta:[\n  " + ",\n  ".join(js(x) for x in te) + "\n ]};") + B.s[e:]
B.save(); print('saved 112c')
