#!/usr/bin/env python3
# apply101b — v305 part 2 (Mihir 30 Nov 11:10, no text): DPR 30.11 (xlsx) + HM signal 30 Nov night sheet (disp 00:10, 02:40) + HM "day signal" 30 Nov (disp 07:55, 08:05) + list 30.11 ETCs.
import sys, re, json, subprocess, datetime as DT
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 30.11'); q = B.q
BASE = DT.datetime(2026, 11, 30, 7, 0)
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
D = 'DPR 30.11'; L = 'LIST 30.11'; SN = 'HM SIGNAL 30 Nov night sheet (disp 00:10, 02:40)'; SD = 'HM DAY SIGNAL 30 Nov (disp 07:55, 08:05)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
# ---------------- V ----------------
vedit("{b:'1',n:'Manta Sena',", [], D + ': 5,438 MT in 24 h on 15 hooks — 21,384 loaded, 8,786 LEFT. ' + SD + ': SHIFT 14:00 · Capt Pathak · 7½–N → OTB · "agent request" — she goes out with that cargo left.')
vedit("{b:'2',n:'DSM London',", [], D + ': rice 2,263 MT in 24 h — only 201 MT of rice left (flour now shown complete at 3,238). ' + SD + ': RT OUT 14:00 · Capt Karan.')
vedit("{b:'4',n:'Safi Alfa',", [("q:24750,", "q:39100,")], D + ': 1,773 MT in 24 h on 13 hooks — 33,962 loaded and the balance is now 5,138 MT (it was 911 yesterday: the quantity has been raised to 39,100) → about ' + eta(5138, 1773) + ' at this rate. ' + L + ': ETC still 30 Nov 01:58 — already past. That is why she was not declared on 29 Nov.')
vedit("{b:'5',n:'AG Varvara',", [], D + ': 32,000 pcs / 4,352 CBM in 24 h on 12 hooks — 20,369 CBM off, 18,743 left → about ' + eta(18743, 4352) + ' at this rate; list ETC 5 Dec 08:52.')
vedit("{b:'6',n:'Katerina K',", [], D + ': bentonite 1,485 J-bags / 2,281 MT in 24 h on 12 hooks — 11,688 MT loaded; left: kaolin 4,981 + bentonite 9,704 + soya bean meal 20,600 = 35,285 → about ' + eta(35285, 2281) + ' at this rate.')
vedit("{b:'7',n:'Jumbo Kinetic',", [("t:'11-29 16:45',est:1,", "t:'11-29 17:00',")], D + ': COMPLETED 11:30, LEFT THE BERTH 17:00 on 29 Nov — 2 units / 843 MT.')
vedit("{b:'7',n:'Propel Success',", [("f:'11-29 18:45',t:'11-30 15:00'", "f:'11-29 19:54',t:'11-30 13:30'")], D + ': MADE FAST 19:54, COMMENCED 21:45 on 29 Nov at CJ-7 — 10,640 MT off by 07:00 on 6 hooks; 44,118 left · stevedore RLL. ' + SD + ': RT SHIFT 13:30 · Capt Omesh · 50–57 → 8¼–N · "a/c Alap Carriers".')
vedit("{b:'1',n:'Propel Success',", [("{b:'1',n:'Propel Success',p:", "{b:'1',n:'Propel Success',nm:18400,p:"), ("f:'11-30 16:30',t:'12-04 08:00'", "f:'11-30 15:30',t:'12-02 21:19'")], L + ': COASTAL · norm 18,400 a day · ETC 2 DEC 21:19 · printed at CJ-1 "8 /14 - N", "S1 50–57". ' + SD + ': RT SHIFT 13:30 from 50–57 to 8¼–N — after Manta Sena shifts out at 14:00 as written; taken alongside CJ-1 about 15:30, est.')
vedit("{b:'7',n:'Princess Manissa',", [("f:'11-30 17:00',t:'12-01 17:00'", "f:'11-30 15:30',t:'12-01 15:30'")], SD + ': IN on completion · Capt Karan (after DSM London, RT OUT 14:00) · OTB → 51¾–57 → alongside about 15:30 on 30 Nov, est; 24 hours → about 15:30 on 1 Dec. ' + L + ': at berth sheet "24 HRS · B\'TODAY".')
vedit("{b:'2',n:'Crystal Land',", [("f:'11-30 16:00',t:'12-05 13:00'", "f:'11-30 14:30',t:'12-05 11:30'")], SD + ': IN 12:30 · Capt Madaan · OTB → 9½–18 — written an hour and a half before DSM London leaves the same panels (RT OUT 14:00); taken alongside about 14:30, est. ' + D + ': "berthing today" · stevedore TSAS.')
vedit("{b:'8',n:'Zheng Run',", [("t:'11-30 06:00'", "t:'11-30 04:00'")], D + ': 48,858 MT in her last day — COMPLETED 02:00, LEFT THE BERTH 04:00 on 30 Nov, 66,100 MT in about 23 hours of work (' + SN + ': OUT 04:00). Six hours ahead of the programme.')
vedit("{b:'8',n:'Tai Keystone',", [("{b:'8',n:'Tai Keystone',p:", "{b:'8',n:'Tai Keystone',nm:8050,p:"), ("f:'11-30 08:00',t:'12-04 08:00'", "f:'11-30 07:00',t:'12-06 04:00'")], SN + ': IN on completion · Capt Yadav · OTB → 58–67¾. ' + D + ': "under berthing" at 07:00 on 30 Nov · 69,817 MT with the transhipment cargo · stevedore RSIPL. ' + L + ': norm 8,050 a day → 47,250 MT takes about 5.9 days → about 6 Dec 04:00, est (longer if the 22,617 MT of transhipment cargo is worked here too).')
vedit("{b:'13',n:'Xin Bo',", [], D + ': 23,500 MT in 24 h on 12 hooks — 24,210 loaded, 25,790 left → about ' + eta(25790, 23500) + ' at this rate; list ETC 1 Dec 09:50 — on her norm.')
vedit("{b:'14',n:'Blue Shark',", [("p:[126.25,139.25]", "p:[127,139.75]")], D + ': rice 1,520 + flour 1,000 + sugar 500 = 3,020 MT in 24 h on 15 hooks — 15,963 loaded, 10,519 left → about ' + eta(10519, 3020) + ' at this rate; list ETC 30 Nov 13:00.')
vedit("{b:'15',n:'Xin Hai Tong 71',", [], D + ': 656 packages / 1,518 MT in 24 h — only 57 packages / 115 MT left; programme: OUT 17:30 on 30 Nov.')
vedit("{b:'15A',n:'Tug Marigold + barge Alaacrity 666',", [("f:'11-29 09:00',t:'11-30 15:00',est:1,", "f:'11-29 09:30',t:'11-30 12:00',est:1,")], D + ': MADE FAST 09:30, COMMENCED 12:00 on 29 Nov — 648 pipes / 1,634 MT loaded by 07:00 on 30 Nov; 46 pipes / 116 MT left → done in the morning; taken out about 12:00, est. ' + L + ': printed at 15A · 156¼–159¼ · "SPACE A/C" — a space berthing, as the board had carried her.')
vedit("{b:'15A',n:'Meghna Prestige (salt, next call)',", [("f:'11-29 10:45',t:'12-01 15:30',est:1,", "f:'11-29 12:54',t:'12-01 19:37',")], D + ': MADE FAST 12:54, COMMENCED 14:20 on 29 Nov ("CJ-15 B") — 17,650 MT by 07:00 on 8 hooks; 42,351 left · stevedore Jeel-Kandla. ' + L + ': berth "15B" · 160½–171¾ · GOVT (30K) · ETC 1 DEC 19:37.')
vedit("{b:'16',n:'Pacific Apex',", [("f:'11-29 11:00',t:'11-30 17:35',est:1,", "f:'11-29 11:42',t:'11-30 20:16',")], D + ': MADE FAST 11:42, COMMENCED 12:50 on 29 Nov — 42,800 MT in 18 hours on 19 hooks; 20,900 left → about 16:00 on 30 Nov at this rate. ' + L + ': ETC 30 NOV 20:16.')
vedit("{b:'15',n:'Rex',", [], L + ': at-berth sheet "HP · 141–155 · norm 50,000 · B\'TODAY".')
# ---------------- DPR const from the xlsx ----------------
J = json.load(open('/home/claude/in30/dpr30.json')); rows = J[list(J.keys())[0]]
NM = {'MANTA SENA': 'Manta Sena', 'DSM LONDON': 'DSM London', 'CRYSTAL LAND': 'Crystal Land', 'SAFI ALFA': 'Safi Alfa', 'AG VARVARA': 'AG Varvara', 'KATERINA K': 'Katerina K', 'JUMBO KINETIC': 'Jumbo Kinetic', 'PROPEL SUCCESS': 'Propel Success', 'ZHENG RUN': 'Zheng Run', 'TAI KEYSTONE': 'Tai Keystone', 'PIONEER FORTUNE': 'Pioneer Fortune', 'XIN BO': 'Xin Bo', 'BLUE SHARK': 'Blue Shark', 'XIN HAI TONG 71': 'Xin Hai Tong 71', 'TUG MARIGOLD + BARGE ALAACRITY 666': 'Tug Marigold + barge Alaacrity 666', 'MEGHNA PRESTIGE': 'Meghna Prestige (salt, next call)', 'PACIFIC APEX': 'Pacific Apex',
      'ABOUDI': 'Aboudi D', 'DARYA PRIYA': 'Dariya Priya', 'MK LAMIS': 'MK Lamis', 'AFRICAN LOON ( MV )': 'African Loon', 'SHENG TAI ( DV )': 'Sheng Tai', 'CAPTAINANNIS L': 'Captainannis L', 'LPG/C KRUIBEKE': 'Kruibeke (LPG/C)', 'NO. 5 OCEAN PIONEER': 'No.5 Ocean Pioneer', 'YC AZALEA': 'YC Azalea', 'SC DRACO': 'SC Draco', 'SHREE KRISHNA IX': 'Shree Krishna IX'}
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
    n = NM.get(nm, ' '.join(w.capitalize() for w in nm.split()))
    k = (loc, n)
    if k not in agg: agg[k] = dict(loc=loc, n=n, ie=p[2], c=[], l24=0, upto=0, bal=0, g=[0, 0, 0], hk=0, rem=[]); order.append(k)
    a = agg[k]; a['c'].append(p[3].title()); a['l24'] += num(p[6]); a['upto'] += num(p[9]); a['bal'] += num(p[12])
    for i in range(3): a['g'][i] += int(num(p[13 + i]))
    a['hk'] += int(num(p[16]))
    if p[20]: a['rem'].append(re.sub(r'\s+', ' ', p[20]))
X = {'Propel Success': dict(partial=1, comm='11-29 21:45', rate=18400), 'Meghna Prestige (salt, next call)': dict(partial=1, comm='11-29 14:20', rate=25400), 'Pacific Apex': dict(partial=1, comm='11-29 12:50', rate=56500),
     'Tug Marigold + barge Alaacrity 666': dict(partial=1, comm='11-29 12:00'), 'Tai Keystone': dict(partial=1, comm=None), 'Crystal Land': dict(partial=1, comm=None)}
CN = {'Manta Sena': 'Rice bags', 'DSM London': 'Rice bags + wheat flour + sugar bags', 'Katerina K': 'Kaolin + bentonite J-bags + soya bean meal', 'Blue Shark': 'Rice bags + wheat flour + sugar bags', 'AG Varvara': 'Pine logs', 'Xin Hai Tong 71': 'Packaged steel & project cargo', 'Jumbo Kinetic': '2 harbour mobile cranes + 19 packages', 'Tug Marigold + barge Alaacrity 666': 'Coated steel pipes', 'Zheng Run': 'Oxide pellets'}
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
print(len(ROWS), 'DPR rows'); print([ (r['loc'], r['n'], r['l24'], r['bal']) for r in ROWS if r['loc'].startswith('CJ')])
a = B.s.index("const DPR={d:'29.11.2026'"); e = B.s.index("\n ]};\n", a) + len("\n ]};")
old = B.s[a:e].split('\n'); ri = next(i for i, l in enumerate(old) if l.startswith(' rows:[')); keep = old[2:ri]
B.s = B.s[:a] + ("const DPR={d:'30.11.2026',asOf:'11-30 07:00',src:'DPA Traffic Dept Daily Performance Report, position 0700 hrs 30 Nov (xlsx from Mihir, 30 Nov 11:10)',\n"
 " tot:{dry:174824,dryL:156908,dryU:17916,ms:13784,kict:35001,tuna:28120,oj:68491,vad:326720,all:646940,gangs:'PR 28 · TR 1 · 43 + 12W gangs demanded / 43 + 12W supplied',rakes:'2 released (indent 2, balance 2)',wb:702,sail:'MSC Magali · CJ-16 · 09:30'},\n"
 + "\n".join(keep) + ("\n" if keep else "") + " rows:[\n  " + ",\n  ".join(js(r) for r in ROWS) + "\n ]};") + B.s[e:]
out = subprocess.run(['python3', '-I', '/home/claude/berth-board/tools/barge_from_dpr.py', '/home/claude/in30/dpr30.txt', '30.11', '11-30 07:00'], capture_output=True, text=True).stdout.rstrip('\n')
assert out.startswith("  {d:'30.11'") and out.endswith("]},"), out[-300:]
out = out.replace("n:'Aboudi',", "n:'Aboudi D',").replace("ag:'Jm Baxi'", "ag:'JM Baxi'").replace("n:'Darya Priya'", "n:'Dariya Priya'").replace("n:'Mk Lamis'", "n:'MK Lamis'")
B.rep("const MSWORK={days:[\n", "const MSWORK={days:[\n" + out + "\n")
# ---------------- movements ----------------
MVN = [SN + ' and ' + SD + ', with the hours of DPR 30.11 — cargo berths', [
 ['17:00', 'OUT', 'Jumbo Kinetic', 'CJ-7 · 52–57 → OTB', 'Deepak', '11-29 17:00', 'completed 11:30, left the berth 17:00'],
 ['o/c', 'IN', 'Propel Success', 'OTB → CJ-7 · 50–57', 'Deepak', '11-29 19:54', 'made fast 19:54, commenced 21:45'],
 ['04:00', 'OUT', 'Zheng Run', 'CJ-8 · 58–67¾ → OTB', 'Pankaj', '11-30 04:00', 'completed 02:00, left the berth 04:00 — programme 10:00'],
 ['o/c', 'IN', 'Tai Keystone', 'OTB → CJ-8 · 58–67¾', 'Yadav', '11-30 07:00', 'Govt · under berthing at 07:00'],
 ['12:30', 'IN', 'Crystal Land', 'OTB → CJ-2 · 9½–18', 'Madaan', '11-30 14:30', '6.5K · written before DSM London leaves — est'],
 ['13:30', 'SHIFT', 'Propel Success', 'CJ-7 · 50–57 → CJ-1 · 8¼–N', 'Omesh', '11-30 15:30', 'RT · a/c Alap Carriers — est'],
 ['14:00', 'SHIFT', 'Manta Sena', 'CJ-1 · 7½–N → OTB', 'Pathak', '11-30 14:00', 'agent request · 8,786 MT left at 07:00'],
 ['14:00', 'OUT', 'DSM London', 'CJ-2 · 8½–16½ → OTB', 'Karan', '11-30 14:00', 'RT'],
 ['o/c', 'IN', 'Princess Manissa', 'OTB → CJ-7 · 51¾–57', 'Karan', '11-30 15:30', '24 hrs — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
# ---------------- stevedores (29.11 was a PDF: carried by hand; today the same way to keep that day) ----------------
i0 = B.s.index("const STV={"); i1 = B.s.index("\n", i0); stv = B.s[i0:i1]; n = 0
keys = set(re.sub(r'[^A-Z0-9]', '', re.sub(r'\(.*?\)', '', r['n'].upper())) for r in ROWS)
def ext(m):
    global n
    if m.group(1) in keys or m.group(1) in ('DARYAPRIYA', 'ABOUDID', 'TUGMARIGOLDBARGEALAACRITY666', 'MEGHNAPRESTIGE'): n += 1; return m.group(0)[:-len("'11-29','" + m.group(3) + "']]")] + "'11-30','" + m.group(3) + "']]"
    return m.group(0)
stv = re.sub(r"'([A-Z0-9]+)':\[(?:\[[^\]]*\],?)*\['(\d\d-\d\d)','11-29','((?:[^'\\]|\\.)*)'\]\]", ext, stv)
stv = stv[:-2] + ",'PROPELSUCCESS':[['11-30','11-30','RLL']],'MEGHNAPRESTIGE':[['11-30','11-30','Jeel-Kandla']],'TAIKEYSTONE':[['11-30','11-30','RSIPL']],'CRYSTALLAND':[['11-30','11-30','TSAS']]};"
B.s = B.s[:i0] + stv + B.s[i1:]; print('STV extended', n)
# ---------------- header ----------------
B.rep("const NOW=h('11-29 23:01');", "const NOW=h('11-30 11:10');")
B.rep("<i>List</i><b>29.11</b>", "<i>List</i><b>30.11</b>"); B.rep("<i>DPR</i><b>29.11</b>", "<i>DPR</i><b>30.11</b>")
B.rep('<i>Signals to</i><b>29 Nov night sheet (disp 1940)</b>', '<i>Signals to</i><b>30 Nov day signal (disp 0805)</b>')
B.rep("berthing list 29.11 (no list came for 22.11 or 24.11) · programme 30.11 ·", "berthing list 30.11 (no list came for 22.11 or 24.11) · programme 30.11 ·")
B.rep("const BOARD_SRC='", "const BOARD_SRC='list 30.11 · DPR 30.11 (0700) · HM day signal 30 Nov (disp 0755, 0805) · HM signal 30 Nov night sheet (disp 0010, 0240) · ")
B.save(); print('saved 101b')
