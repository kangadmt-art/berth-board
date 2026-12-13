#!/usr/bin/env python3
# apply126 — v330 (Mihir 13 Dec 23:13, no text): HM signal sheet 13 Dec, late night (disp 22:55) + Gazette notification G.S.R. 815(E) of 16.09.2026,
# Merchant Shipping (Regulation of Entry of Ships into Coastal Waters) Rules, 2026 → circular register with the PDF. On the untrimmed v329.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
S = 'HM SIGNAL 13 Dec late-night sheet (disp 22:55)'
def vedit(prefix, subs, note):
    a, b = B.line_of(" " + prefix); ln = B.s[a:b]
    for o, n in subs:
        if ln.count(o) != 1: B.die('VEDIT %s: %d x %r' % (prefix, ln.count(o), o))
        ln = ln.replace(o, n)
    i = ln.index("note:'") + 6; B.s = B.s[:a] + ln[:i] + q(note + ' ') + ln[i:] + B.s[b:]
vedit("{b:'10',n:'Haj Abdallah T',", [("t:'12-14 03:00',", "t:'12-14 02:30',est:1,")], S + ": RT OUT on completion · Capt Goel · 79¾–84 → OTB, after he brings Chemroute Pegasus in at 01:00 (the 16:40 sheet had 03:00) → about 02:30 on 14 Dec, est.")
vedit("{b:'9',n:'Coral Bay',", [("t:'12-14 03:30',", "t:'12-14 04:00',est:1,")], S + ": SHIFT on completion · Capt Sud · 69–74 → 79¼–84¼, after Marina Arung (OUT 02:30) — the 16:40 sheet had 03:30 → leaves CJ-9 about 04:00 on 14 Dec, est.")
vedit("{b:'10',n:'Coral Bay',", [("f:'12-14 04:30',", "f:'12-14 05:00',")], S + ": shift now \"on completion\" behind Marina Arung's sailing (02:30) → alongside CJ-10 about 05:00 on 14 Dec, est.")
vedit("{b:'9',n:'Amyntor',", [("f:'12-14 05:30',t:'12-15 08:00',", "f:'12-14 06:00',t:'12-15 08:30',")], S + ": IN on completion · Capt Goel · OTB → 69–76½, behind Haj Abdullah's sailing; the panels clear only when Coral Bay has shifted (about 04:00) → alongside about 06:00 on 14 Dec, est.")
MVN = [S + ' — moves of the night of 13–14 Dec, re-timed', [
 ['01:00', 'IN', 'Chemroute Pegasus', 'OTB → OJ-2', 'Goel', '12-14 01:00', 'hour as written — Marina Arung leaves OJ-2 at 02:30 on the same sheet'],
 ['o/c', 'OUT', 'Haj Abdallah T', 'CJ-10 · 79¾–84 → OTB', 'Goel', '12-14 02:30', 'RT — est'],
 ['o/c', 'IN', 'Amyntor', 'OTB → CJ-9 · 69–76½', 'Goel', '12-14 06:00', 'manganese ore — est'],
 ['02:30', 'OUT', 'Marina Arung', 'OJ-2 → OTB', 'Sud', '12-14 02:30', 'was 06:30'],
 ['o/c', 'SHIFT', 'Coral Bay', 'CJ-9 · 69–74 → CJ-10 · 79¼–84¼', 'Sud', '12-14 04:00', 'agent a/c — est'],
 ['o/c', 'SHIFT', 'Zyra', 'CJ-11 · 87–96 → OTB', 'Sud', '12-14 05:00', 'container — est']]]
B.rep("const MV=[\n", "const MV=[\n " + js(MVN) + ",\n")
for o, n in [("['03:00','OUT','Haj Abdallah T','CJ-10 · 79¾–84 → OTB','Goel','12-14 03:00','']", "['03:00','OUT','Haj Abdallah T','CJ-10 · 79¾–84 → OTB','Goel',null,'re-timed on the 22:55 sheet']"),
             ("['o/c','IN','Amyntor','OTB → CJ-9 · 69–76½','Goel','12-14 05:30','manganese ore — est']", "['o/c','IN','Amyntor','OTB → CJ-9 · 69–76½','Goel',null,'re-timed on the 22:55 sheet']"),
             ("['03:30','SHIFT','Coral Bay','CJ-9 · 69–74 → CJ-10 · 79¼–84¼','Sud','12-14 03:30','agent a/c']", "['03:30','SHIFT','Coral Bay','CJ-9 · 69–74 → CJ-10 · 79¼–84¼','Sud',null,'re-timed on the 22:55 sheet']"),
             ("['04:30','SHIFT','Zyra','CJ-11 · 87–96 → OTB','Sud','12-14 04:30','container · agent\\'s request']", "['04:30','SHIFT','Zyra','CJ-11 · 87–96 → OTB','Sud',null,'re-timed on the 22:55 sheet']"),
             ("['06:30','OUT','Marina Arung','OJ-2 → OTB','Goel','12-14 06:30','']", "['06:30','OUT','Marina Arung','OJ-2 → OTB','Goel',null,'advanced to 02:30 on the 22:55 sheet']"),
             ("['o/c','IN','Chemroute Pegasus','OTB → OJ-2','Sud','12-14 08:00','est']", "['o/c','IN','Chemroute Pegasus','OTB → OJ-2','Sud',null,'re-timed to 01:00 on the 22:55 sheet']")]:
    B.rep(o, n)
N = {'d': '13 Dec', 'src': 'Mihir (chat)', 'ref': 'G.S.R. 815(E) · Gazette of India Extraordinary No. 745 · Ministry of Ports, Shipping and Waterways', 'rd': '16.09.2026', 'iso': '2026-09-16', 'kind': 'Central Government rules (not a DPA paper)',
     't': 'Merchant Shipping (Regulation of Entry of Ships into Coastal Waters) Rules, 2026 — insurance, class, salvage and pollution contracts for every foreign ship; duties of the shipping agent',
     's': 'Made under the Merchant Shipping Act, 2025; in force from publication (16 Sep 2026); replaces the 2012 rules on entry of ships into ports, anchorages and offshore facilities. EVERY FOREIGN-FLAG SHIP entering, lying at or leaving an Indian port — or only passing through Indian coastal waters — must hold (a) VALID INSURANCE (P&I / third-party cover) from a club of the International Group of P&I Clubs, or from an insurer authorised by the Central Government as "designated" (5 years) or "accepted" (1 year) and listed on the DG\'s website, or from an Indian insurer specified by the Government; (b) a VALID CERTIFICATE OF CLASS from an IACS member society or a recognised organisation, if she is over 10 years old (LNG / LPG tankers over 15) — age counted from the delivery date on the safety construction certificate; (c) a VALID SALVAGE CONTRACT AND MARINE POLLUTION RESPONSE CONTRACT with a salvor. '
          'WHAT THE AGENT MUST DO: at least 48 HOURS BEFORE THE SHIP ENTERS PORT LIMITS, give the port authority the documents that prove (a)–(c), together with the operator\'s signed DECLARATION in the First Schedule form (ship, owner / operator, agent; that the agent\'s appointment holds from entry into coastal waters to departure; that insurance, class, salvage and pollution contracts are valid; that everything submitted is true) — on paper or electronically. The agent, applying for the ship\'s entry, "shall ensure compliance with all requirements" of the rules. '
          'WHAT THE PORT CHECKS before entry or port clearance: the insurance is valid on the day of entry and for at least 3 MONTHS after it, or for the whole expected stay if longer (if less than three months remain on an annual cover: a written undertaking to renew, then proof of renewal); class; the two contracts. It checks the insurer\'s own website or a written confirmation from the insurer or its correspondent, and keeps copies. Insurance cancelled or lapsed during the stay: new certificate at once, or the port may detain the ship or refuse clearance. The age norms the DG sets for Indian ships apply to foreign ships in coastal waters too (see DGMA Order 31 of 2026 in this register). '
          'IF THINGS GO WRONG: a declaration found false or misleading, or an agent who fails to ensure compliance — the port may REFUSE ANY FURTHER DECLARATION FROM THAT AGENT until the DG is satisfied; penalty up to Rs 50,000 and Rs 5,000 a day where the Act gives none; the Government can deny entry, detain or move the ship. In a casualty the insurer must respond at once whatever the coverage dispute; if the ship is uninsured or the insurer cannot be reached in 24 hours the DG acts and the cost is a statutory debt on the owner, recoverable from the sale of the ship or cargo. Insurers outside the International Group apply to the DG (fee Rs 10 lakh; Government-owned, paid-up capital USD 100 / 50 million, free reserves USD 300 / 150 million, BBB+ rating, India desk, etc. — Second Schedule).',
     'eff': 'For an agent of timber and salt vessels: BEFORE ACCEPTING OR NOMINATING A FOREIGN VESSEL ask the owner for (1) the P&I certificate — is the club in the International Group, or on the DG\'s authorised list? is it valid three months beyond arrival? (2) the class certificate — IACS member? (3) the salvage and pollution-response contracts. Old log carriers and small bulkers on non-Group cover or non-IACS class are the ones that will fail. File the declaration and documents 48 hours before arrival, and keep a copy — the declaration is signed for the operator but the refusal falls on the agent.',
     'st': 'in force', 'file': 'circ/2026-09-16_ms-entry-of-ships-into-coastal-waters-rules-2026-gsr-815e.pdf', 'pg': 28}
a = B.s.index("\n {d:'11 Dec',src:'Mihir (chat)',ref:'ABMP/05/2025-Misc"); B.s = B.s[:a] + "\n " + js(N) + "," + B.s[a:]
B.rep("const NOW=h('12-13 22:41');", "const NOW=h('12-13 23:13');")
B.rep('<i>Signals to</i><b>13 Dec night sheet (disp 1640, amended 1930)</b>', '<i>Signals to</i><b>13 Dec late-night sheet (disp 2255)</b>')
B.rep("const BOARD_SRC='programme 14.12 (meeting of 13 Dec) · DPR 13.12 (0700) · ", "const BOARD_SRC='HM signal 13 Dec late-night sheet (disp 2255) · programme 14.12 (meeting of 13 Dec) · DPR 13.12 (0700) · ")
B.rep("const UPDATED='13 Dec 2026 · 23:05 IST';", "const UPDATED='13 Dec 2026 · 23:16 IST';")
B.save(); print('saved 126')
