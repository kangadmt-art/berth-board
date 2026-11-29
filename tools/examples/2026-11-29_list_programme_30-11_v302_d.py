#!/usr/bin/env python3
# apply98d — v302 part 4: CD Glory's reading; oil-jetty lines of programme 30.11; open question on the CJ-01 / CJ-07 remark.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if isinstance(o, dict): return '{' + ','.join("%s:%s" % (k, js(v)) for k, v in o.items()) + '}'
    return "'" + q(o) + "'"
cd = {'d': "29 Nov 16:01 · list 29.11 + programme 30.11 (board v302)", 'exp': '12-01 11:50', 'b': '13',
      'slot': "SAAGAR (SGR 1) — behind our Xin Bo at CJ-13, about 1 Dec 11:50",
      'why': "An hour and a half later than the morning's reading, now on the port's own figure: list 29.11 prints Xin Bo's norm (23,000 a day) and her ETC — 1 DEC 09:50. Not on programme 30.11 (nothing changed in the SAAGAR places today). Xin Bo's completion should be declared at the meeting of 30 Nov, and CD Glory — SGR 1 on list 29.11 — is the SAAGAR vessel CJ-13 suits (New Joyful, petcoke, SGR 8, cannot use a clean berth). WHAT CAN PUSH IT BACK: Xin Bo running behind 23,000 a day; the port holding the place for a bulk vessel."}
B.rep("AG Varvara\\'s own place (CJ-5) is counted from about 4 Dec 22:00.'}\n ],", "AG Varvara\\'s own place (CJ-5) is counted from about 4 Dec 22:00.'},\n  " + js(cd) + "\n ],")
B.s, k = re.subn(r"const LIQ=\{prog:'", lambda m: "const LIQ={prog:'" + q("PROGRAMME 30.11 — OJ-4 SC Draco OUT 29 Nov 19:00 → CHEMROUTE PEGASUS (night) → OUT 30 Nov 06:00 → NO.5 OCEAN PIONEER, then ISHAAN · OJ-3 YC Azalea OUT 30 Nov 17:00 → NO.5 OCEAN PIONEER shifts from OJ-4 · "), B.s, count=1)
assert k == 1
L = {'d': "29 Nov · programme 30.11 — the remark on the CJ-01 row", 'ask': "CJ-01 row: Manta Sena out 14:00, Propel Success in — remark \"SHIFTING FROM CJ-01 TO OTB. AGENT'S REQ. SHIFT FROM CJ-07 TO 01. A/C ALAP CARRIERS\". Which vessel shifts from CJ-7 to CJ-1 — does Propel Success go to CJ-7 first, or is it Princess Manissa (Alap Carriers) who moves?",
     'who': 'Mihir', 'v': "Where Propel Success and Princess Manissa lie on 30 Nov.",
     'exp': "The programme prints Propel Success at CJ-1 (panels \"8 /14 - N\") and Princess Manissa at CJ-7 (51¾–57, 24 hrs).",
     'act': "The remark speaks of a shift from CJ-7 to CJ-1 on Alap Carriers' account; Alap Carriers is Princess Manissa's agent, and Propel Success (pellets, 12.37 m draft) is not a usual vessel for CJ-1.",
     'why': "It decides when CJ-7 and CJ-1 are free again. The board has taken the rows as printed: Propel Success at CJ-1 from about 16:00 on 30 Nov, Princess Manissa at CJ-7 from tonight.",
     'fix': "MIHIR / TEAM TO SAY which vessel the shift is for.", 'st': 'open'}
a = B.s.index("const LEARN=[\n") + len("const LEARN=[\n"); B.s = B.s[:a] + " " + js(L) + ",\n" + B.s[a:]
B.save(); print('saved 98d')
