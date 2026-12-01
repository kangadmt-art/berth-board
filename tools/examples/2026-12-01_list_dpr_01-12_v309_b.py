#!/usr/bin/env python3
# apply105b — v309 part 2 (Mihir 1 Dec 09:54, no text): DPR 01.12 (xlsx) + list 01.12 at-berth sheet (made fast / ETC / norms).
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 01.12'); q = B.q
BASE = DT.datetime(2026, 12, 1, 7, 0)
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
def eta(bal, l24):
    t = BASE + DT.timedelta(hours=bal / l24 * 24); m = int(round((t.hour * 60 + t.minute) / 5.0) * 5); t = t.replace(hour=0, minute=0) + DT.timedelta(minutes=m)
    return '%d %s %02d:%02d' % (t.day, 'Nov' if t.month == 11 else 'Dec', t.hour, t.minute)
D = 'DPR 01.12'; L = 'LIST 01.12'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---------------- V ----------------
vedit("{b:'1',n:'Manta Sena',", [("t:'11-30 14:00'", "t:'11-30 14:10'")], D + ': WORK STOPPED 12:15, LEFT THE BERTH 14:10 on 30 Nov — SHIFTED TO OTB with 22,703 MT loaded and 7,467 LEFT. ' + L + ': she is back on the waiting sheet for that balance (24H Y, readiness N/A).')
vedit("{b:'2',n:'DSM London',", [], D + ': COMPLETED 10:50, LEFT THE BERTH 13:00 on 30 Nov — rice 22,500 + flour 3,238 + sugar 6,000.')
vedit("{b:'2',n:'Crystal Land',", [("f:'11-30 14:30',t:'12-05 11:30',est:1,", "f:'11-30 15:45',t:'12-05 14:47',")], D + ': MADE FAST 15:45, COMMENCED 17:10 on 30 Nov — 4,044 MT by 07:00 on 11 hooks (about 7,000 a day); 27,656 left · stevedore TSAS / Awad / True Blue. ' + L + ': 6.5K / 8K · norm 6,500 · ETC 5 DEC 14:47.')
vedit("{b:'4',n:'Safi Alfa',", [], D + ': 3,183 MT in 24 h on 11 hooks — 37,145 loaded, 1,955 left → about ' + eta(1955, 3183) + ' at this rate; the programme has her out at 12:00 today. ' + L + ': in brackets at [4].')
vedit("{b:'5',n:'AG Varvara',", [], D + ': 33,100 pcs / 4,501 CBM in 24 h on 12 hooks — 23,812 CBM off, 15,300 left → about ' + eta(15300, 4501) + ' at this rate; list ETC 5 Dec 08:52.')
vedit("{b:'6',n:'Katerina K',", [], D + ': bentonite 3,105 MT in 24 h on 12 hooks — 18,831 loaded; left: kaolin 4,981 + bentonite 2,561 + soya bean meal 20,600 = 28,142 → about ' + eta(28142, 3105) + ' at this rate. ' + L + ': no ETC printed.')
vedit("{b:'7',n:'Propel Success',", [("t:'11-30 13:30',est:1,", "t:'11-30 13:10',")], D + ': WORK STOPPED 12:00, LEFT CJ-7 13:10 on 30 Nov — shifted to CJ-1.')
vedit("{b:'1',n:'Propel Success',", [("f:'11-30 15:30'", "f:'11-30 15:18'")], D + ': RE-MADE FAST 15:18, resumed 15:55 on 30 Nov at CJ-1 — 17,320 MT in the day of the shift on 13 hooks; 27,960 off, 26,798 left → about ' + eta(26798, 18400) + ' at her 18,400 norm. ' + L + ': COASTAL · ETC 2 Dec 21:19.')
vedit("{b:'7',n:'Princess Manissa',", [("f:'11-30 17:45',t:'12-01 17:45',", "f:'11-30 16:00',t:'12-01 17:45',lt:'12-01 16:00',")], D + ': MADE FAST 16:00, COMMENCED 17:15 on 30 Nov — 11,340 MT by 07:00 on 11 hooks; 10,010 left → about 19:00 on 1 Dec at this rate. ' + L + ': 24 HRS · in brackets at [7] · ETC 1 DEC 16:00 (made fast + 24 h); the programme has her out at 17:45.')
vedit("{b:'8',n:'Tai Keystone',", [("f:'11-30 07:00',t:'12-06 04:00',est:1,", "f:'11-30 08:00',t:'12-06 06:52',")], D + ': MADE FAST 08:00, COMMENCED 10:45 on 30 Nov — 13,203 MT by 07:00 on 9 hooks (about 15,650 a day); 56,664 left · stevedore RSIPL. ' + L + ': GOV · norm 8,050 · ETC 6 DEC 06:52.')
vedit("{b:'9',n:'Pioneer Fortune',", [("t:'12-02 05:15',est:1,", "t:'12-02 02:25',est:1,")], D + ': 4,400 MT in 24 h on 12 hooks — 21,523 loaded, 3,557 left → about ' + eta(3557, 4400) + ' at this rate.')
vedit("{b:'10',n:'Marsal',", [("f:'11-30 21:00'", "f:'12-01 00:10'")], D + ' (printed under CJ-9): MADE FAST 00:10, COMMENCED 01:40 on 1 Dec — 150 MT by 07:00 on 3 hooks; 10,850 left · stevedore GFPL · for Djibouti. ' + L + ': GFPL · berth 10 · 79¼–84½ — the board had read the signal right.')
vedit("{b:'13',n:'Xin Bo',", [("t:'12-01 04:00'", "t:'12-01 04:15'")], D + ': 25,790 MT in her last day — COMPLETED 02:30, LEFT THE BERTH 04:15 on 1 Dec · 50,000 MT in 2 days · stevedore Mihir.')
vedit("{b:'13',n:'Bunun Miracle',", [("{b:'13',n:'Bunun Miracle',nm:25000,p:[113,124.75],c:'Salt in bulk',q:32000,u:'MT',cat:'24H',via:'30k/25k quote (Sr No 7)',f:'12-01 05:30',t:'12-02 14:15',est:1,", "{b:'13',n:'Bunun Miracle',p:[113,124.75],c:'Salt in bulk',q:32000,u:'MT',cat:'24H',f:'12-01 06:48',t:'12-02 06:48',")],
      L + ': 24 HRS · MADE FAST 1 DEC 06:48 · no norm · ETC 2 DEC 06:48 — made fast + 24 hours: SHE IS HELD TO 24 HOURS, not to her 25K quote (the board had guessed the quote this morning). ' + D + ': made fast 06:48, not commenced by 07:00 · stevedore GFPL · for Vietnam.')
vedit("{b:'14',n:'Blue Shark',", [], D + ': rice 1,200 + flour 1,154 + sugar 900 = 3,254 MT in 24 h on 12 hooks — 19,217 loaded, 7,265 left → about ' + eta(7265, 3254) + ' at this rate. ' + L + ': GENERAL · ETC still 30 Nov 13:00 — a day and a half past.')
vedit("{b:'15',n:'Xin Hai Tong 71',", [("t:'11-30 16:30'", "t:'11-30 16:25'")], D + ': COMPLETED 12:30, LEFT THE BERTH 16:25 on 30 Nov — 1,800 packages / 5,706 MT.')
vedit("{b:'15',n:'Rex',", [("f:'11-30 19:30',t:'12-02 02:10',est:1,", "f:'11-30 20:30',t:'12-02 05:07',")], D + ': MADE FAST 20:30, COMMENCED 22:30 on 30 Nov — 20,137 MT in 8½ hours on 12 hooks (about 56,900 a day); 43,648 left → about 2 Dec 01:25 at this rate · stevedore OTA Kandla / Samudra. ' + L + ': HP · norm 50,000 · ETC 2 DEC 05:07.')
vedit("{b:'15A',n:'Tug Marigold + barge Alaacrity 666',", [("t:'11-30 10:30'", "t:'11-30 11:00'")], D + ': COMPLETED 08:45, LEFT THE BERTH 11:00 on 30 Nov — 694 pipes / 1,750 MT.')
vedit("{b:'15A',n:'Meghna Prestige (salt, next call)',", [], D + ': 33,600 MT in 24 h on 16 hooks — 51,250 loaded, 8,751 left → about ' + eta(8751, 33600) + ' at this rate. ' + L + ': GOV · "GOVT (30K)" · ETC 1 Dec 19:37.')
vedit("{b:'16',n:'Pacific Apex',", [("t:'11-30 19:30'", "t:'11-30 19:20'")], D + ': 20,900 MT in her last day — COMPLETED 17:30, LEFT THE BERTH 19:20 on 30 Nov · 63,700 MT.')
vedit("{b:'16',n:'KM Jakarta',", [("f:'11-30 21:00',t:'12-02 01:50',est:1,", "f:'11-30 21:42',t:'12-02 04:30',")], D + ': MADE FAST 21:42, COMMENCED 22:30 on 30 Nov — 19,000 MT in 8½ hours on 8 hooks (about 53,600 a day); 44,300 left → about 2 Dec 02:50 at this rate · stevedore True Blue. ' + L + ': HP · norm 50,000 · ETC 2 DEC 04:30.')
vedit("{b:'7',n:'New Joyful',", [("nm:16100,", "nm:21850,"), ("t:'12-05 02:30',est:1,", "t:'12-04 07:45',est:1,")], L + ': SAAGAR · at CJ-7 "B\'TODAY" · NORM 21,850 a day (the board had assumed 16,100) → 53,011 MT takes about 58 hours → about 4 Dec 07:45, est.')
vedit("{b:'4',n:'Kurushima',", [], L + ': PROJECT/STEEL · at CJ-4 "B\'TODAY" · 21¾–29½ · no norm printed.')
# ---------------- DPR const from the xlsx ----------------
J = json.load(open('/home/claude/in01c/dpr01.json')); rows = J[list(J.keys())[0]]
NM = {'MANTA SENA': 'Manta Sena', 'DSM LONDON': 'DSM London', 'CRYSTAL LAND': 'Crystal Land', 'SAFI ALFA': 'Safi Alfa', 'AG VARVARA': 'AG Varvara', 'KATERINA K': 'Katerina K', 'PROPEL SUCCESS': 'Propel Success', 'PRINCESS MANISSA': 'Princess Manissa', 'TAI KEYSTONE': 'Tai Keystone', 'PIONEER FORTUNE': 'Pioneer Fortune', 'MARSAL': 'Marsal', 'XIN BO': 'Xin Bo', 'BUNUN MIRACEL': 'Bunun Miracle', 'BLUE SHARK': 'Blue Shark', 'XIN HAI TONG 71': 'Xin Hai Tong 71', 'REX': 'Rex', 'TUG MARIGOLD + BARGE ALAACRITY 666': 'Tug Marigold + barge Alaacrity 666', 'MEGHNA PRESTIGE': 'Meghna Prestige (salt, next call)', 'PACIFIC APEX': 'Pacific Apex', 'KM JAKARTA': 'KM Jakarta',
      'ABOUDI': 'Aboudi D', 'DARYA PRIYA': 'Dariya Priya', 'MK LAMIS': 'MK Lamis', 'AFRICAN LOON ( MV )': 'African Loon', 'SHENG TAI ( DV )': 'Sheng Tai', 'CAPTAINANNIS L': 'Captainannis L', 'LPG/C KRUIBEKE': 'Kruibeke (LPG/C)', 'NO. 5 OCEAN PIONEER': 'No.5 Ocean Pioneer', 'YC AZALEA': 'YC Azalea', 'NOBLAR': 'Nobler', 'SHREE KRISHNA IX': 'Shree Krishna IX', 'CRYSTAL O': 'Crystal O', 'LOLO GATE': 'Lolo Gate', 'LANNA NAREE': 'Lanna Naree (reload)'}
LOC = {'CJ-15 A': 'CJ-15A', 'CJ-15 B': 'CJ-15A', 'T.T-1': 'TT-1', 'T.T-2': 'TT-2', 'T.T-3': 'TT-3', 'MRG 3': 'MS'}
def num(x):
    try: return float(str(x).replace(',', ''))
    except Exception: return 0.0
agg = {}; order = []
for r in rows:
    p = [('' if x is None else str(x).strip()) for x in r] + [''] * 24
    loc = re.sub(r'\s+', ' ', p[0]); loc = LOC.get(loc, loc)
    if not re.match(r'^(CJ-\d+A?|MS|OJ-\d|TT-\d)$', loc) and not (loc == 'BA' and 'KRISHNA' in p[1]): continue
    nm = re.sub(r'\s+', ' ', re.sub(r'^(MV|MT)\s*-\s*', '', p[1])).strip()
    if not nm or 'VACANT' in nm: continue
    if 'SHIFTED CJ 01' in p[20] or ('SHIFTED TO OTB' in p[20] and loc == 'OJ-3'): continue      # the stale half of a vessel that shifted (Propel Success at CJ-7, YC Azalea at OJ-3)
    n = NM.get(nm, ' '.join(w.capitalize() for w in nm.split()))
    if n == 'Marsal': loc = 'CJ-10'                                                               # printed under CJ-9; she lies at CJ-10 (list 01.12)
    k = (loc, n)
    if k not in agg: agg[k] = dict(loc=loc, n=n, ie=p[2], c=[], l24=0, upto=0, bal=0, g=[0, 0, 0], hk=0, rem=[]); order.append(k)
    a = agg[k]; a['c'].append(p[3].title()); a['l24'] += num(p[6]); a['upto'] += num(p[9]); a['bal'] += num(p[12])
    for i in range(3): a['g'][i] += int(num(p[13 + i]))
    a['hk'] += int(num(p[16]))
    if p[20]: a['rem'].append(re.sub(r'\s+', ' ', p[20]))
X = {'Propel Success': dict(partial=1, comm='11-30 15:55', rate=18400), 'Crystal Land': dict(partial=1, comm='11-30 17:10'), 'Princess Manissa': dict(partial=1, comm='11-30 17:15'), 'Tai Keystone': dict(partial=1, comm='11-30 10:45'),
     'Rex': dict(partial=1, comm='11-30 22:30'), 'KM Jakarta': dict(partial=1, comm='11-30 22:30'), 'Marsal': dict(partial=1, comm='12-01 01:40'), 'Bunun Miracle': dict(partial=1, comm=None)}
CN = {'Manta Sena': 'Rice bags', 'DSM London': 'Rice bags + wheat flour + sugar bags', 'Katerina K': 'Kaolin + bentonite J-bags + soya bean meal', 'Blue Shark': 'Rice bags + wheat flour + sugar bags', 'AG Varvara': 'Pine logs', 'Xin Hai Tong 71': 'Packaged steel & project cargo', 'Tug Marigold + barge Alaacrity 666': 'Coated steel pipes', 'Rex': 'Ball clay', 'Marsal': 'Rice bags & fabric rolls', 'Princess Manissa': 'Rock phosphate'}
ROWS = []
for k in order:
    a = agg[k]; l24, upto, bal = int(round(a['l24'])), int(round(a['upto'])), int(round(a['bal']))
    c = CN.get(a['n'], ' + '.join(dict.fromkeys(a['c'])))
    note = '{:,} in 24 h'.format(l24) + (' on %d hooks' % a['hk'] if a['hk'] else '') + ' — {:,} done, {:,} left'.format(upto, bal)
    x = X.get(a['n'], {})
    if bal > 0 and l24 > 0 and not x.get('partial'): note += ' → about ' + eta(bal, l24) + ' at this rate'
    if x.get('rate') and bal > 0: note += ' → about ' + eta(bal, x['rate']) + ' at ' + '{:,}'.format(x['rate']) + ' a day'
    if a['rem']: note += ' · ' + ' · '.join(a['rem'])
    d = {'loc': a['loc'], 'n': a['n'], 'ie': a['ie'], 'c': c, 'l24': l24, 'upto': upto, 'bal': bal, 'g': '/'.join(str(v) for v in a['g']) if sum(a['g']) else '', 'hk': a['hk']}
    d.update(x); d['note'] = note; ROWS.append(d)
print(len(ROWS), 'DPR rows'); print([(r['loc'], r['n'], r['l24'], r['bal']) for r in ROWS if r['loc'].startswith('CJ')])
a = B.s.index("const DPR={d:'30.11.2026'"); e = B.s.index("\n ]};\n", a) + len("\n ]};")
old = B.s[a:e].split('\n'); ri = next(i for i, l in enumerate(old) if l.startswith(' rows:[')); keep = old[2:ri]
B.s = B.s[:a] + ("const DPR={d:'01.12.2026',asOf:'12-01 07:00',src:'DPA Traffic Dept Daily Performance Report, position 0700 hrs 1 Dec (xlsx from Mihir, 1 Dec 09:54)',\n"
 " tot:{dry:192371,dryL:144975,dryU:47396,ms:11714,kict:22451,tuna:31554,oj:88303,vad:307862,all:654255,gangs:'PR 21 · TR 1 · 42 + 18W gangs demanded / 42 + 18W supplied',rakes:'3 released (indent 4, balance 3)',wb:694,sail:''},\n"
 + "\n".join(keep) + ("\n" if keep else "") + " rows:[\n  " + ",\n  ".join(js(r) for r in ROWS) + "\n ]};") + B.s[e:]
out = subprocess.run(['python3', '-I', '/home/claude/berth-board/tools/barge_from_dpr.py', '/home/claude/in01c/dpr01.txt', '01.12', '12-01 07:00'], capture_output=True, text=True).stdout.rstrip('\n')
assert out.startswith("  {d:'01.12'") and out.endswith("]},"), out[-300:]
out = out.replace("n:'Aboudi',", "n:'Aboudi D',").replace("ag:'Jm Baxi'", "ag:'JM Baxi'").replace("n:'Darya Priya'", "n:'Dariya Priya'").replace("n:'Mk Lamis'", "n:'MK Lamis'")
B.rep("const MSWORK={days:[\n", "const MSWORK={days:[\n" + out + "\n")
# ---------------- stevedores (29.11 was a PDF: still carried by hand) ----------------
i0 = B.s.index("const STV={"); i1 = B.s.index("\n", i0); stv = B.s[i0:i1]; n = 0
keys = set(re.sub(r'[^A-Z0-9]', '', re.sub(r'\(.*?\)', '', r['n'].upper())) for r in ROWS)
def ext(m):
    global n
    if m.group(1) in keys or m.group(1) in ('DARYAPRIYA', 'ABOUDID', 'MEGHNAPRESTIGE'): n += 1; return m.group(0)[:-len("'11-30','" + m.group(3) + "']]")] + "'12-01','" + m.group(3) + "']]"
    return m.group(0)
stv = re.sub(r"'([A-Z0-9]+)':\[(?:\[[^\]]*\],?)*\['(\d\d-\d\d)','11-30','((?:[^'\\]|\\.)*)'\]\]", ext, stv)
stv = stv[:-2] + ",'REX':[['12-01','12-01','OTA Kandla / Samudra']],'KMJAKARTA':[['12-01','12-01','True Blue']],'PRINCESSMANISSA':[['12-01','12-01','Jeel Kandla']],'MARSAL':[['12-01','12-01','GFPL']],'BUNUNMIRACLE':[['12-01','12-01','GFPL']]};"
B.s = B.s[:i0] + stv + B.s[i1:]; print('STV extended', n)
# ---------------- header ----------------
B.rep("const NOW=h('12-01 08:01');", "const NOW=h('12-01 09:54');")
B.rep('<i>List</i><b>30.11 · revised after the meeting</b>', '<i>List</i><b>01.12</b>'); B.rep("<i>DPR</i><b>30.11</b>", "<i>DPR</i><b>01.12</b>")
B.rep('<i>Signals to</i><b>30 Nov night sheet (disp 0435, 1 Dec)</b>', '<i>Signals to</i><b>1 Dec sheet (disp 0645)</b>')
B.rep("berthing list 30.11 as revised after the meeting (no list came for 22.11 or 24.11) · programme 01.12 ·", "berthing list 01.12 (no list came for 22.11 or 24.11) · programme 01.12 ·")
B.rep("const BOARD_SRC='", "const BOARD_SRC='list 01.12 · DPR 01.12 (0700) · HM signal 1 Dec (disp 0645) · ")
B.save(); print('saved 105b')
