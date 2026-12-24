#!/usr/bin/env python3
# apply154b — v357 part 2: the advance call for 25 Dec as revised after the evening signal sheets; meeting log; timber; oil jetties (OJ-3 withdrawn 28–30 Dec, Lady Yasso to OJ-5);
# two papers on the circular register — DPA trade notice 3246 of 24.12.2026 and Kandla Customs public notice 12/2026-27 of 23.12.2026. (A third paper of the drop, marked CONFIDENTIAL by its issuer,
# is not put on the public board, the register or this repository.)
import sys, re, json
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 25.12'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, bool): return 'true' if o else 'false'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    if isinstance(o, (list, tuple)): return '[' + ','.join(js(x) for x in o) + ']'
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
L = 'LIST 24.12 (revised)'; D = 'DPR 24.12'; P = 'PROGRAMME 25.12'; SD = 'HM SIGNAL 24 Dec day sheet (disp 06:40, amended 08:35)'; SE = 'HM SIGNAL 24 Dec evening sheet (disp 15:25)'; SA = 'HM SIGNAL 24 Dec evening amendment (disp 18:40, 20:15)'

# ---------------- meeting log ----------------
def mrow(key, subs):
    k = "\n " + key; assert B.s.count(k) == 1, key
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    for o, n in subs:
        assert ln.count(o) == 1, (key, o[:50], ln.count(o)); ln = ln.replace(o, n)
    B.s = B.s[:a] + ln + B.s[e:]
mrow("{d:'12-25',at:'12-24 15:44',", [
  ("To be made firm when the papers of 25 Dec come", "REVISED at 23:57 on 24 Dec after the evening signal sheets (told to Mihir). To be made firm when the papers of 25 Dec come"),
  ("note:'ADVANCE CALL SENT 15:44 on 24 Dec", "note:'" + q("REVISED 23:57 on 24 Dec, after the evening signal sheets: MARINA L SAILED at 16:00 on 24 Dec — on a signal, not on a programme — and TRUE MARINER (GEN 2) shifts from Mooring 3 to CJ-2 at 09:15 on 25 Dec. That is the engine's pick; the board had said she would finish at the mooring — wrong. The call keeps its two berths, with the reason changed: (1) SATURN J → CJ-2 now BEHIND TRUE MARINER, who has little cargo left and can be out by the night of 25 Dec or the morning of 26 Dec — about 40 %, to be settled by DPR 25.12; (2) ROYAL CHIBA → CJ-9 behind Predator — about 50 %, unchanged. THE ENGINE now gives Saturn J CJ-2 at 04:00 on 26 Dec as well. AS FIRST SENT: ") + "ADVANCE CALL SENT 15:44 on 24 Dec")])
mrow("{d:'12-24',at:'12-24 11:49',", [
  ("['Haje Nafela','6'],['Singan','15A']],", "['Haje Nafela','6'],['Singan','15A'],['True Mariner','2']],"),
  ("note:'SCORED AGAINST PROGRAMME 25.12", "note:'" + q("ADDED 23:57 on 24 Dec: AFTER THE PROGRAMME, BY SIGNAL — Marina L sailed at 16:00 on 24 Dec (evening sheet, disp 15:25) and TRUE MARINER (GEN 2) is shifted from Mooring 3 into her space at CJ-2 at 09:15 on 25 Dec (amendment, disp 20:15). So the berth the board had named for Haj Ali did open on 24 Dec — four hours after the meeting — and went to the next General vessel. True Mariner is counted with this meeting's berthings; neither the board nor the engine had her in the morning. ") + "SCORED AGAINST PROGRAMME 25.12")])
B.wrow('Saturn J', q('ADVANCE CALL for 25 Dec as revised at 23:57 on 24 Dec: CJ-2 BEHIND TRUE MARINER, who shifts in from Mooring 3 at 09:15 on 25 Dec with little cargo left — about 40 %; Marina L sailed at 16:00 on 24 Dec'))

# ---------------- open question: Marina L ----------------
k = "\n {d:'23 Dec · Marina L not declared'"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
for o, n in [("ask:'", "ask:'" + q("NOW: she sailed at 16:00 on 24 Dec on the evening signal sheet (issued 15:25, after the meeting) without ever being printed outward on a programme, and True Mariner was shifted into her berth by signal as well. So: can an agent take a sailing straight from the Harbour Master once the vessel completes, without declaring at the meeting — and is the vacated berth then given by seniority outside the meeting? AS FIRST ASKED: ")),
             ("act:'", "act:'" + q("24 Dec 16:00: SAILED on a signal sheet; CJ-2 to True Mariner (GEN 2) by signal, 09:15 on 25 Dec. "))]:
    assert ln.count(o) == 1, o; ln = ln.replace(o, n)
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- timber ----------------
def tl(prefix, subs, note):
    k = "\n {n:'" + prefix + "',"
    if B.s.count(k) != 1: B.die('TL %s: %d' % (prefix, B.s.count(k)))
    a = B.s.index(k) + 1; b = B.s.index("\n", a); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('TL %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' · ') + tail[6:] + B.s[b:]
tl('Zhe Hai 1', [], SA + ": SHIFT 20:30 on 24 Dec · 7¾–N → OTB · pilot Bali — two and a half hours before the programme hour (23:00)")
tl('Sarocha Naree', [], SA + ": IN on completion · OTB → CJ-5 · 30¾–39½ · pilot Verma — behind Lanna Naree, who goes out at 11:00 on 25 Dec (programme 10:00) → alongside about 13:15 on 25 Dec, est")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
ln = re.sub(r"upto:'[^']*',", "upto:'10 Dec 1800, after the berthing meeting of 9 Dec — berth facts from DPR 24.12 and DPR 23.12, the signal sheets to the evening sheet of 24 Dec (amended 20:15), list 24.12 (revised) and programme 25.12',", ln); assert 'amended 20:15' in ln
B.s = B.s[:a] + ln + B.s[e:]

# ---------------- oil jetties: the block of apply152d, with tonight's changes ----------------
src = open('/home/claude/work/apply152d.py', encoding='utf-8').read()
blk = src[src.index("# ---------------- oil jetties ----------------"):src.index("# ---------------- Tuna ----------------")]
def sub(o, n):
    global blk
    assert blk.count(o) == 1, (o[:70], blk.count(o)); blk = blk.replace(o, n)
sub("'out': '12-25 07:10', 'outBy': P + ': OUT 25 Dec 07:10 · draft 6.1 m',", "'out': '12-25 07:10', 'outBy': P + ': OUT 25 Dec 07:10 · draft 6.1 m · ' + SA + ': OUT 07:10 · pilot Verma · \"RT\"',")
sub("' + L + ': \"B\\'TODAY\" at OJ-3 · export', est=True, ie='EXP')},", "' + L + ': \"B\\'TODAY\" at OJ-3 · export · DPA TRADE NOTICE 3246 of 24.12.2026: OJ-3 IS WITHDRAWN FROM 28 TO 30 DEC for Phase-II pipeline revamping, after the working vessel sails', est=True, ie='EXP')},")
i = blk.index(" {'b': 'OJ-4',"); j = blk.index(" {'b': 'OJ-6',")
blk = blk[:i] + (
 " {'b': 'OJ-4', 'prev': prev('Marvels', 'MS / HSD', 30000, 'Atlantic Shg', '12-24 14:48', D + ': 18,839 MT still on board at 07:00 on 24 Dec · ' + SD + ': OUT 14:48 · pilot Deepak — to OTB on her agent\\'s account (the signal hour)'),\n"
 "  'now': now('Bow Neon', 'Chemicals', 11373.19, 165.18, '12-24 16:45', 'GAC Shg', SD + ': IN on completion · OTB → OJ-4 · pilot Karan — behind Marvels (out 14:48), alongside about 16:45 on 24 Dec, est · ' + L + ': \"B\\'TODAY\" at OJ-4', est=True)},\n"
 " {'b': 'OJ-5', 'prev': prev('Elora 1', 'CPO', 24999, 'Atlantic Shg', '12-24 17:00', D + ': 1,296 MT left at 07:00 on 24 Dec, after her shift from OJ-7. Her sailing is on none of the sheets sent to the board; Lady Yasso is signalled in at 19:30, so she left before that — the hour here is the board\\'s guess'),\n"
 "  'now': now('Lady Yasso', 'CSFO / CDSBO', 8020, 127.2, '12-24 21:30', 'Interocean', SE + ' and its amendment: IN 19:30 on 24 Dec · OTB → OJ-5 · pilot Yadav · \"FLOOD\" (written \"LADY YASOO\") → alongside about 21:30, est · ' + L + ': \"OJ 5 (FOR EXPORT)\" · export · reported 08:42 on 17 Dec · rank 3E', est=True, ie='EXP')},\n") + blk[j:]
sub("names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {'BOW LYXN', 'BOW NEON', 'BANGKOK CHEMI'}", "names = {b['now']['n'].replace(' (LPG/C)', '').upper() for b in BER if b['now']} | {'BOW LYXN', 'BOW NEON', 'BANGKOK CHEMI', 'LADY YASSO'}")
i = blk.index("B.s = B.s[:a] + (\"const LIQ={prog:'\""); j = blk.index("  + \",\\n  \".join(js(x) for x in BER)")
blk = blk[:i] + ("B.s = B.s[:a] + (\"const LIQ={prog:'\" + q(\"TRADE NOTICE 3246 of 24 Dec: OJ-3 WITHDRAWN 28 to 30 DEC (Phase-II pipeline revamping), after the working vessel sails · EVENING SHEET 24 Dec: LADY YASSO in at OJ-5 at 19:30 · PROGRAMME 25.12: OJ-2 Bow Lynx OUT 07:10 on 25 Dec → BANGKOK CHEMI · OJ-7 Seaconger OUT 17:15 on 25 Dec → \\\"BANGKOK TRADER\\\" (so printed) · OJ-3 Stolt Breland and OJ-4 Bow Neon came in on 24 Dec · waiting and expected lines from list 24.12 as revised\")\n"
  "  + \"',src:'HM signal 24 Dec evening sheet (disp 1525, amended 1840 and 2015) · DPA trade notice 3246 of 24.12.2026 · programme 25.12 · DPA berthing list 24.12.26 (revised) · DPR 24.12 (0700)',asOf:'12-24 23:53',\\n berths:[\\n  \"\n") + blk[j:]
exec(blk)
for o, n in (("'Sk Catalonia'", "'SK Catalonia'"), ("'Jbu Opal'", "'JBU Opal'")):
    assert B.s.count(o) >= 1, o; B.s = B.s.replace(o, n)
assert "eta:'12-31 23:59'" in B.s; B.s = B.s.replace("eta:'12-31 23:59'", "eta:'01-01 12:00'").replace(q(" · her ETA is 1 Jan 2027 — shown here at the end of 31 Dec, because the board's clock carries no year"), "")

# ---------------- circular register ----------------
N1 = {'d': '24 Dec', 'src': 'Mihir (chat)', 'ref': 'Traffic/Shipping/3640/Berthing/2025/3246', 'rd': '24.12.2026', 'iso': '2026-12-24', 'kind': 'Liquid / oil jetties',
 't': 'Trade notice — Oil Jetty No. 03 withdrawn for Phase-II pipeline revamping work (28 – 30.12.2026)',
 's': 'Oil Jetty No. 03 will be withdrawn for Phase-II pipeline revamping work from 28.12.2026 to 30.12.2026, after the sailing of the working vessel. All vessel agents are asked to inform those concerned. Signed by the Deputy Traffic Manager; addressed to all vessel agents, the Kandla Port Steamship Agents Association and the Kandla Port Liquid Tank Terminals Association.',
 'eff': 'Liquid only — no bearing on the cargo jetties. OJ-3 takes no tanker for three days, so the chemical and edible-oil tankers waiting for OJ-2, 3 and 4 wait longer. Stolt Breland is the working vessel at OJ-3 on 24 Dec. The oil-jetty page carries the closure. The Phase-I notice is not on the register.',
 'st': 'in force', 'file': 'circ/2026-12-24_oj3-withdrawn-pipeline-revamping-3246.pdf', 'pg': 1}
N2 = {'d': '24 Dec', 'src': 'Mihir (chat)', 'ref': 'Kandla Customs Public Notice No. 12/2026-27 (file CUS/MCD/MISC/68/2026-MCD)', 'rd': '23.12.2026', 'iso': '2026-12-23', 'kind': 'Customs public notice (not a DPA paper)',
 't': 'Kandla Customs — manual permission for movement of empty containers discontinued (the JNCH practice adopted)',
 's': "Custom House Kandla, with the approval of the Commissioner. In continuation of its Public Notice 7/2026 of 12.10.2026 (which adopted the Jawaharlal Nehru Custom House procedures at Kandla, on the Board's letter of 17.07.2026), and in line with CBIC Circular 32/2026-Customs of 11.07.2026 and JNCH Public Notice 90/2026 of 24.07.2026: NO PERMISSION is henceforth required from the Container Cell / Docks Preventive by shipping lines, shipping agents / steamer agents, NVOCCs and others for the movement of EMPTY containers. Other procedures for such containers, and the container bond, follow JNCH Public Notice 90/2026. Difficulties may be brought to the Assistant Commissioner.",
 'eff': 'No bearing on berth allotment; nothing changes on the board. For agents of container lines at Kandla (KICT, CJ-11 and 12): one manual step less for empties. Public Notice 7/2026 and JNCH Public Notice 90/2026, on which it leans, are not on the register.',
 'st': 'in force', 'file': 'circ/2026-12-23_kandla-customs-pn-12-empty-containers.pdf', 'pg': 2}
k = "const NOTICES=[\n"; assert B.s.count(k) == 1
a = B.s.index(k) + len(k); e1 = B.s.index("\n", a); e2 = B.s.index("\n", e1 + 1)   # after the two comment lines
assert B.s[a:e2].lstrip().startswith('//'), B.s[a:a+80]
B.s = B.s[:e2 + 1] + " " + js(N1) + ",\n " + js(N2) + ",\n" + B.s[e2 + 1:]
print('NOTICES', len(re.findall(r"\n \{d:'[^']*',src:'[^']*',ref:'", B.s)))
B.save(); print('saved 154b')
