# ---------------- DPR const from the xlsx ----------------
J = json.load(open('/home/claude/in22/dpr1712.json')); rows = J[list(J.keys())[0]]
NM = {'BLUE CECIL': 'Blue Cecil (salt, next call)', 'ROYAL O': 'Royal O', 'UM EHIME': 'UM Ehime', 'MK LAMIS': 'MK Lamis', 'TCI ANAND': 'TCI Anand', 'YC PANSY': 'YC Pansy', 'NANI K': 'Nani K', 'STAR UNITY': 'Star Unity', 'JIA XIN': 'Jiaxin', 'SEA POSTMAN': 'Sea Postman', 'NEW JOYFUL': 'New Joyful', 'KURUSHIMA': 'Kurushima', 'JOSCO TAICANG': 'Josco Taicang', 'FENG SHOU HAI': 'Feng Shou Hai', 'ASIAN ARORA': 'Asian Aurora', 'GC ARGON': 'GC Argon', 'TPT MIND': 'TPT Mind', 'RB LEAH': 'RB Leah', 'TRUE MARINER': 'True Mariner', 'ARISTON BULKER': 'Ariston Bulker', 'LOLO GATE': 'Lolo Gate', 'MANTA SENA': 'Manta Sena', 'DSM LONDON': 'DSM London', 'CRYSTAL LAND': 'Crystal Land', 'SAFI ALFA': 'Safi Alfa', 'AG VARVARA': 'AG Varvara', 'KATERINA K': 'Katerina K', 'PROPEL SUCCESS': 'Propel Success', 'PRINCESS MANISSA': 'Princess Manissa', 'TAI KEYSTONE': 'Tai Keystone', 'PIONEER FORTUNE': 'Pioneer Fortune', 'MARSAL': 'Marsal', 'XIN BO': 'Xin Bo', 'BUNUN MIRACEL': 'Bunun Miracle', 'BLUE SHARK': 'Blue Shark', 'XIN HAI TONG 71': 'Xin Hai Tong 71', 'REX': 'Rex', 'TUG MARIGOLD + BARGE ALAACRITY 666': 'Tug Marigold + barge Alaacrity 666', 'MEGHNA PRESTIGE': 'Meghna Prestige (salt, next call)', 'PACIFIC APEX': 'Pacific Apex', 'KM JAKARTA': 'KM Jakarta',
      'ABOUDI': 'Aboudi D', 'SEA AASCEND': 'Sea Aascend', 'AFRICAN TIGER': 'African Tiger', 'PAIWAN ACE': 'Paiwan Ace', 'LADY NAEIMA': 'Lady Naeima', 'KANG QI FU HUA': 'Kang Qi Fu Hua', 'LEM GLADIOLUS': 'Lem Gladiolus', 'HAJ ABDALLAH T': 'Haj Abdallah T', 'ARRABBIATA': 'Arrabbiata', 'HTK FORTUNE': 'HTK Fortune', 'CLEANTEC': 'Cleantec', 'KEREM': 'Kerem', 'CENTURY ZHENGZHOU': 'Century Zhengzhou', 'SEA GAUTAM': 'Seagautam', 'PORTO FISCARDO': 'Porto Fiscardo', 'SOHAR': 'Sohar', 'ETERNAL STARS': 'Eternal Stars', 'ETERNAL STARS ( GL )': 'Eternal Stars', 'ZHENG HUI ( GL )': 'Zheng Hui (pellets, next call)', 'YANGTZE ALPHA': 'Yangtze Alpha', 'MAGDA P': 'Magda P', 'HL BALIKPAPAN': 'HL Balikpapan', 'MANDALA': 'Mandala', 'CT BRIGHT': 'CT Bright', 'DAWN MANSAROVAR': 'Dawn Mansarovar', 'WINNER': 'Winner', 'MARITIME GUARDIAN': 'Maritime Guardian', 'MAGDA': 'Magda P', 'PATMOS JOHN': 'Patmos John', 'BOA': 'Boa', 'HORIZON CHASER': 'Horizon Chaser', 'YM THERESA': 'YM Theresa', 'SOUTHERN ANOA': 'Southern Anoa', 'NCC DANAH': 'NCC Danah', 'MARITIME GAUARDIAN': 'Maritime Guardian', 'BOCHEM SHANGHAI': 'Bochem Shanghai', 'JSW MANIGAD': 'JSW Manikgad', 'ZHENG HUI': 'Zheng Hui (pellets, next call)', 'DENIZ ID': 'Deniz ID', 'CD GLORY': 'CD Glory (salt, next call)', 'BLUE CECIL': 'Blue Cecil', 'GLIMLIT': 'Glimlit', 'STAR NEW LONDON': 'Star New London', 'GUTIAN TRUST': 'Gutian Trust', 'TOMKAR': 'Tomkar', 'PROPEL FORTUNE': 'Propel Fortune', 'SPICA ETERNITY': 'Spica Eternity', 'STAR UNITY': 'Star Unity (balance)', 'JEN LR': 'Jen LR', 'FORTUNELIT': 'Fortunelit', 'TCI ANAND': 'TCI Anand', 'PACIFIC HARMONY': 'Pacific Harmony', 'ARISTA': 'Arista', 'SSL KRISHNA': 'SSL Krishna', 'HPC HORIZON': 'HPC Horizon', 'LPG/C. GREEN BHAVISHYA': 'Green Bhavishya (LPG/C)', 'AHINOS': 'Ahinos', 'SAEHAN OLIVIA': 'Saehan Olivia', 'PACIFIC HORIZON II': 'Pacific Horizon II', 'HUANG HUAI': 'Huang Huai', 'OCEAN PIONEER': 'Ocean Pioneer', 'CHELSEA PROVIDENCE': 'Chelsea Providence', 'GREEN SANVI': 'Green Sanvi (LPG/C)', 'MARINA L': 'Marina L', 'DARYA PRIYA': 'Dariya Priya', 'MK LAMIS': 'MK Lamis', 'AFRICAN LOON ( MV )': 'African Loon', 'SHENG TAI ( DV )': 'Sheng Tai', 'CAPTAINANNIS L': 'Captainannis L', 'LPG/C KRUIBEKE': 'Kruibeke (LPG/C)', 'NO. 5 OCEAN PIONEER': 'No.5 Ocean Pioneer', 'YC AZALEA': 'YC Azalea', 'NOBLAR': 'Nobler', 'SHREE KRISHNA IX': 'Shree Krishna IX', 'CRYSTAL O': 'Crystal O', 'LOLO GATE': 'Lolo Gate', 'LANNA NAREE': 'Lanna Naree (reload)'}
NM['BLUE CECIL'] = 'Blue Cecil (salt, next call)'; NM['PVT AROMA'] = 'PVT Aroma'; NM['STAR UNITY'] = 'Star Unity'
NM.update({'HORIZON CHASER': 'Horizon Chaser', 'YANGTZE IMPRESSION': 'Yangtze Impression', 'TEAM BRAVO': 'Team Bravo', 'INSPIRE': 'Inspire', 'VOLGA': 'Volga', 'DIWAKAR': 'Diwakar', 'BOW VICTORY': 'Bow Victory', 'ISHAAN': 'Ishaan', 'AVANTIKA': 'Avantika', 'NEW FAITH': 'New Faith', 'YARA J': 'Yara J (next call)', 'YASA URANUS': 'Yasa Uranus', 'TB PISCES': 'TB Pisces', 'ELIM INSPIRE': 'Elim Inspire', 'TUG SAGAR 5 + BARGE VICTORIA 250': 'Tug Sagar 5 + barge Victoria 250', 'TUG CHANDRA NEPTUNE + BG ALAACRITY 99': 'Tug Chandra Neptune + barge Alaacrity 99', 'SHREE KRISHNA 9': 'Shree Krishna 9', 'TRUE MARINER': 'True Mariner', 'MARINA L': 'Marina L', 'SPICA ETERNITY': 'Spica Eternity', 'BOS COSTA': 'Bos Costa', 'NYMPH THETIS': 'Nymph Thetis', 'ORIENTAL TULIP': 'Oriental Tulip', 'ASIA UNITY': 'Asia Unity', 'CHASE OCEAN': 'Chase Ocean', 'CHEMROUTE PEGASUS': 'Chemroute Pegasus', 'STOLT BRELAND': 'Stolt Breland', 'STOLT ENDURANCE': 'Stolt Endurance', 'BOCHEM MARENGO': 'Bochem Marengo', 'MONDAL COSMOS (GL)': 'Mondial Cosmos', 'ULSAN (GL)': 'Ulsan', 'UM EHIME (GL)': 'UM Ehime', 'ERNA OLDENDROFF': 'Erna Oldendorff', 'AMYNTOR': 'Amyntor', 'AL JIMI': 'Al Jimi', 'BAO NICE': 'Bao Nice', 'PAIWAN WISDOM': 'Paiwan Wisdom', 'CORAL BAY': 'Coral Bay', 'LANNA NAREE': 'Lanna Naree (reload)', 'MK LAMIS': 'MK Lamis', 'LOLO GATE': 'Lolo Gate', 'AFRICAN PHEASANT': 'African Pheasant'})
LOC = {'CJ-15 A': 'CJ-15A', 'CJ-15 B': 'CJ-15A', 'T.T-1': 'TT-1', 'T.T-2': 'TT-2', 'T.T-3': 'TT-3', 'MRG 3': 'MS', 'MRG 2': 'MS'}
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
    if nm == 'AFRICAN PHEASANT':   # shifted CJ-5 -> CJ-15A at 05:35-06:50 on 17 Dec: the CJ-5 line has the day's work, the CJ-15A line none — one row, where she lies now
        if loc == 'CJ-15A': continue
        loc = 'CJ-15A'; p[20] = 'work stopped 04:00, left CJ-5 05:35, re-made fast at CJ-15A 06:50 on 17 Dec (shifted — port convenience)'
    if nm == 'LANNA NAREE':        # CJ-7 (16 Dec 19:00) -> CJ-5 on 17 Dec: the CJ-7 line has the night's work; the CJ-5 and MS lines still print the old figures
        if loc in ('CJ-5', 'MS'): continue
        loc = 'CJ-5'; p[20] = 'from OTB 17:48, made fast at CJ-7 19:00, recommenced 21:35 on 16 Dec; work stopped 05:45 on 17 Dec, shifted to CJ-5 and re-made fast'
    if not re.match(r'^(MV|MT)\s*-', p[1]): continue   # the sailing table at the foot of the sheet has berth + bare name
    n = NM.get(nm, ' '.join(w.capitalize() for w in nm.split()))
    k = (loc, n)
    if k not in agg: agg[k] = dict(loc=loc, n=n, ie=p[2], c=[], l24=0, upto=0, bal=0, g=[0, 0, 0], hk=0, rem=[]); order.append(k)
    a = agg[k]; a['c'].append(p[3].title()); a['l24'] += num(p[6]); a['upto'] += num(p[9]); a['bal'] += num(p[12])
    for i in range(3): a['g'][i] += int(num(p[13 + i]))
    a['hk'] += int(num(p[16]))
    if p[20]: a['rem'].append(re.sub(r'\s+', ' ', p[20]))
X = {'TB Pisces': dict(partial=1, comm='12-16 10:50'), 'Lanna Naree (reload)': dict(partial=1, comm='12-16 21:35'), 'Yangtze Impression': dict(partial=1), 'Horizon Chaser': dict(partial=1), 'Team Bravo': dict(partial=1)}
CN = {'Glimlit': 'Rice + lentils in bags', 'CD Glory': 'Hardwood logs', 'Blue Cecil': 'Timber logs', 'Fortunelit': 'Sugar + rice bags', 'Sea Postman': 'Ball clay', 'New Joyful': 'Petcoke', 'Josco Taicang': 'Project / steel cargo', 'Manta Sena': 'Rice bags', 'DSM London': 'Rice bags + wheat flour + sugar bags', 'Katerina K': 'Kaolin + bentonite J-bags + soya bean meal', 'Blue Shark': 'Rice bags + wheat flour + sugar bags', 'AG Varvara': 'Pine logs', 'Xin Hai Tong 71': 'Packaged steel & project cargo', 'Tug Marigold + barge Alaacrity 666': 'Coated steel pipes', 'Rex': 'Ball clay', 'Marsal': 'Rice bags & fabric rolls', 'Princess Manissa': 'Rock phosphate'}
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
a = B.s.index("const DPR={d:'16.12.2026'"); e = B.s.index("\n ]};\n", a) + len("\n ]};")
old = B.s[a:e].split('\n'); ri = next(i for i, l in enumerate(old) if l.startswith(' rows:[')); keep = old[2:ri]
B.s = B.s[:a] + ("const DPR={d:'17.12.2026',asOf:'12-17 07:00',src:'DPA Traffic Dept Daily Performance Report, position 0700 hrs 17 Dec (xlsx from Mihir, 17 Dec 10:12)',\n"
 " tot:{dry:133954,dryL:91296,dryU:42658,ms:23007,kict:28376,tuna:0,oj:53185,vad:171922,all:410444,gangs:'PR 37 · TR 5 · 52 + 2W gangs demanded / 52 + 2W supplied',rakes:'2 released (previous 2, indent 2, balance 2)',wb:917,sail:'16 Dec: Chase Ocean OJ-1 08:30 · Nani K TT-2 12:30'},\n"
 + "\n".join(keep) + ("\n" if keep else "") + " rows:[\n  " + ",\n  ".join(js(r) for r in ROWS) + "\n ]};") + B.s[e:]
outs = []
for f, d, at in [('dpr1712', '17.12', '12-17 07:00')]:
    out = subprocess.run(['python3', '-I', '/home/claude/berth-board/tools/barge_from_dpr.py', '/home/claude/in22/%s.txt' % f, d, at], capture_output=True, text=True).stdout.rstrip('\n')
    assert out.startswith("  {d:'%s'" % d) and out.endswith("]},"), out[-300:]
    outs.append(out.replace("n:'Aboudi',", "n:'Aboudi D',").replace("ag:'Jm Baxi'", "ag:'JM Baxi'").replace("n:'Darya Priya'", "n:'Dariya Priya'").replace("n:'Mk Lamis'", "n:'MK Lamis'").replace("n:'Jen Lr'", "n:'Jen LR'"))
out = "\n".join(outs)
B.rep("const MSWORK={days:[\n", "const MSWORK={days:[\n" + out + "\n")
