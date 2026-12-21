LJ = json.load(open('/home/claude/work/in35/list2112b.json'))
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
ow = [ent(r, 'wait') for r in rows('WAITING LIST', None, 'OJ') if "B'TODAY" not in r[21].upper() or 'QUOKKA' in r[3].upper()]
oe = [ent(r, 'eta') for r in rows('ETA', None, 'OJ') if "B'TODAY" not in r[21].upper()]
print('OJ wait', len(ow), 'eta', len(oe), [x['n'] for x in ow][:6])
