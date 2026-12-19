#!/usr/bin/env python3
# apply142f — v345 part 6: ACCURACY page. A call that is SENT but not yet scored (a MEETLOG row with prog empty) was being counted as a scored
# meeting with no hits (since v343). Now: it is not in the totals and not among the scored cards; the open card of the meeting to come shows
# the call as sent, in place of the engine's live run.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 20.12'); q = B.q
B.rep("  const sc=rows.filter(r=>r.callR), C=sc.reduce(", "  const sc=rows.filter(r=>r.callR&&r.prog), done=rows.filter(r=>r.prog||!r.callR), C=sc.reduce(")
B.rep("  const FRZ=(CALL_FROZEN&&CALL_FROZEN.d===iso(NXM).slice(0,5))?CALL_FROZEN:null;\n",
      "  const FRZ=(CALL_FROZEN&&CALL_FROZEN.d===iso(NXM).slice(0,5))?CALL_FROZEN:null;\n"
      "  const SENT=FRZ?null:(MEETLOG.find(m=>(m.call||[]).length&&!m.prog&&m.d===iso(NXM).slice(0,5))||null); // v345: the call sent to Mihir for the meeting still to come — shown as sent, scored only when the programme comes\n")
B.rep("<div class=\"mc-row\"><i>${FRZ?'Board said these '+FRZ.call.length+' will get a berth':'Board says these '+(live.length||'')+' will get a berth'}</i>${FRZ?FRZ.call.map(c=>chip('',' ',c[0],bl(c[1]))).join(''):(live.length?",
      "<div class=\"mc-row\"><i>${FRZ?'Board said these '+FRZ.call.length+' will get a berth':SENT?'Call sent — these '+SENT.call.length+' will get a berth':'Board says these '+(live.length||'')+' will get a berth'}</i>${(FRZ||SENT)?(FRZ||SENT).call.map(c=>chip('',' ',c[0],bl(c[1]))).join(''):(live.length?")
B.rep("<div class=\"mc-note\">${FRZ?'Call frozen '+fmt(h(FRZ.at))+', before the meeting · '+FRZ.basis+'. What reached the board after the meeting does not change it. Scored when the programme comes.':'Scored when",
      "<div class=\"mc-note\">${FRZ?'Call frozen '+fmt(h(FRZ.at))+', before the meeting · '+FRZ.basis+'. What reached the board after the meeting does not change it. Scored when the programme comes.':SENT?'Call sent '+fmt(h(SENT.at))+' · '+SENT.basis+'. '+SENT.note+' Scored when the programme comes.':'Scored when")
B.rep("${openCard}${rows.slice(0,2).map(card).join('')}${rows.length>2?`<div class=\"empty\" style=\"margin-top:8px\">The last two meetings are shown. ${rows.length-2} earlier meetings",
      "${openCard}${done.slice(0,2).map(card).join('')}${done.length>2?`<div class=\"empty\" style=\"margin-top:8px\">The last two meetings are shown. ${done.length-2} earlier meetings")
B.save(); print('saved 142f')
