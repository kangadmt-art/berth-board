#!/usr/bin/env python3
# apply94c — v298: the record — CD Glory's reading, the open questions for the team, the team's answers as a closed entry, Tai Keystone's note.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='TEAM, 29 Nov'); q = B.q
def js(o):
    if isinstance(o, dict): return '{' + ','.join("%s:%s" % (k, js(v)) for k, v in o.items()) + '}'
    return "'" + q(o) + "'"
# ---- 1. Tai Keystone: the berth she declined (no berth number in a waiting note — the note is parsed for berths)
B.wrow('Tai Keystone', "at the meeting of 28 Nov her agent DECLINED the berth offered under Govt priority, so the port gave that berth to an HP vessel — she may decline again; shown under \"mana kar sakti hai\"")
# ---- 2. CD Glory — our vessel: the reading under the declaration rule
cd = {'d': "29 Nov · team's answers on how completion is declared (board v298) · papers as of 28 Nov 14:24",
      'exp': '12-05 01:31', 'b': '16',
      'slot': "SAAGAR (SGR 1) — the SAAGAR place at CJ-16 when New Joyful is done, about 5 Dec 01:30 · or AG Varvara's place at CJ-5 from about 5 Dec 09:00",
      'why': "No berth for her at the meetings of 29 or 30 Nov. Both SAAGAR places are held — the break-bulk place by AG Varvara (CJ-5), the bulk place by our Xin Bo (CJ-16, from 29 Nov). "
             "(1) AG VARVARA: at her DPR pace she is done about 4 Dec 14:00, but her list ETC is 5 Dec 08:52. The team has confirmed (29 Nov) what the last two meetings showed: an agent declares completion only when he is sure — in practice when the list ETC too falls inside the meeting's window. So her place is counted from 5 Dec, not 4 Dec. "
             "(2) THE BULK PLACE: when Xin Bo sails (about 1 Dec 09:30, an estimate) New Joyful — petcoke, a SAAGAR bulk vessel, SGR 9, ready — takes it ahead of CD Glory, because bulk and break bulk are separate places (Mihir, 14 Nov). She is done about 4 Dec 23:30; with no other SAAGAR bulk vessel waiting the place then comes to CD Glory, at CJ-16, about 5 Dec 01:30. "
             "(3) GENERAL is not her way in: she is GEN 13 and the General places go to the bag vessels senior to her (Deniz ID, then Fortunelit). "
             "WHAT CAN BRING IT FORWARD: AG Varvara's agent declaring her on the DPR pace (then CJ-5 about 4 Dec 16:00); New Joyful not ready or not ranked when Xin Bo sails (then CJ-16 about 1 Dec noon). "
             "WHAT CAN PUSH IT BACK: another SAAGAR bulk vessel ranked before 4 Dec."}
B.rep("This is the point to settle at the meeting of 28 Nov — OPEN QUESTION to Mihir.'}\n ],\n 'Paiwan Ace':[",
      "This is the point to settle at the meeting of 28 Nov — OPEN QUESTION to Mihir.'},\n  " + js(cd) + "\n ],\n 'Paiwan Ace':[")
# ---- 3. open questions (for the team) + the answers of 29 Nov as a closed entry
L = [
 {'d': "29 Nov · HP bid and the 30K line — clay against salt, pellets, aggregates",
  'ask': "Sea Postman (clay, HP 1) got no berth on 28 Nov. Was her HP bid lower than 50K? And in the 30K / 25K / 10K line, does a clay vessel stand behind the vessels that give 30K?",
  'who': 'Mihir', 'v': "How the HP bid and the 30K / 25K / 10K line are ranked between cargoes.",
  'exp': "Team, 29 Nov: salt and clay vessels also bid for HP. The rule in hand: the highest bid wins; equal bids go by seniority.",
  'act': "Meeting of 28 Nov: both HP places went at 50K to pellets (Zheng Run, HP 3) and aggregates (Pacific Apex, HP 4). The vacant Govt place went at 30K to Meghna Prestige (salt, HP 2). Sea Postman, senior to all three, got nothing.",
  'why': "It decides who is called for every HP place and every 30K place. For now the board puts pellets, aggregates, coal and ore first for HP, and clay last in the 30K line.",
  'fix': "TEAM TO SAY: (1) what did Sea Postman and Meghna Prestige bid for HP on 28 Nov? (2) can a clay vessel give 30K / 25K, or only 10K — and does the port take the higher quote first?",
  'st': 'open'},
 {'d': "29 Nov · a vessel that runs past her list ETC — Manta Sena at CJ-1",
  'ask': "Manta Sena (CJ-1, rice bags, 6.5K line): list ETC 30 Nov 04:03, but at her speed she needs till about 2 Dec. Will the port let her finish, or move her out once the list ETC is over?",
  'who': 'Mihir', 'v': "When a berth is counted free if the vessel on it runs past her list ETC.",
  'exp': "Mihir, 11 Nov: the port enforces the permissible time — Karpathos Dawn was shifted out on 9 Nov with cargo left. Team, 29 Nov: the agent does not declare completion unless she will finish by 18:00 the next day.",
  'act': "For a slow vessel the two do not agree. Manta Sena did 4,461 MT in the last 24 hours and has 19,270 MT left; her list ETC is 30 Nov 04:03.",
  'why': "It decides when CJ-1 comes free for the 6.5K line — 30 Nov, 1 Dec or 2 Dec. The board takes the middle for now: she is ordered out at the meeting held after her list ETC is over, CJ-1 free about 1 Dec 06:00.",
  'fix': "TEAM TO SAY: a vessel past her list ETC — does she stay till she completes, or does the port order her out at the next meeting? Is it different for a priority vessel (HP, 6.5K) and a General vessel?",
  'st': 'open'},
 {'d': "29 Nov · steel slabs — berths not confirmed",
  'ask': "Steel slabs: which berths, geared and gearless? (The team's note of 29 Nov says this is not confirmed yet.)",
  'who': 'Mihir', 'v': "Berths for steel slabs.",
  'exp': "The cargo table of 29 Nov gives berths for every other dry cargo handled in the last month.",
  'act': "Steel slabs were left blank; the team's answers of 29 Nov: \"abhi confirmation nahi hai\".",
  'why': "Until it is given the board treats steel slabs like other steel: CJ-1 to 8 and the clean berths.",
  'fix': "TEAM TO SAY when confirmed.", 'st': 'open'},
 {'d': "29 Nov 03:37 · the team's answers — completion, HP, 24 hours, cargo, gear, final sequence",
  'ask': "The seven questions of 29 Nov 00:42 and the blank cargoes.",
  'who': 'Mihir', 'v': "How the meeting gives berths — the team's answers.",
  'exp': "The board freed a berth at the EARLIER of the DPR pace and the list ETC; kept salt and clay out of the HP bid; let a 30K vessel take a vacant 24-hours berth; read gear as LOA over 200 m.",
  'act': "Team: the agent declares completion from the cargo left and the present rate, and not unless she finishes by 18:00 the next day · salt and clay bid for HP too · Tai Keystone's agent declined the Govt berth on 28 Nov · the port shifts a vessel to make a suitable berth · a vacant SAAGAR bulk place can go to a log vessel when no bulk berth can be made · the left-over berth goes to the senior-most ready vessel on the list · bentonite bulk CJ-4 only · barite and manganese ore as iron ore · bitumen tanker CJ-3 only · 225 m and above gearless, 200 m and below geared · a vacant 24-hours berth moves to the next priority · no 30K vessel in a vacant HP berth.",
  'why': "The first point is the one that cost the calls of 26, 27 and 28 Nov: berths counted free that the agent had not declared.",
  'fix': "ADOPTED in v298: the declaration rule (a berth is counted from the meeting at which the vessel's agent can declare her — the later of DPR pace and list ETC, not the earlier); HP line opened to salt and clay, the 50K cargoes first; no 30K fallback on the 24-hours place or a vacant HP place; gear by 225 m / 200 m; the three cargo rules. New table on the Priority tab: \"Agli meeting · kaun berth chhodegi\". Rule book section 0D.",
  'st': 'adopted'},
]
B.rep("const LEARN=[\n\n];", "const LEARN=[\n" + ",\n".join(" " + js(x) for x in L) + "\n];")
B.save(); print('saved 94c')
