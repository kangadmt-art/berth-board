#!/usr/bin/env python3
# apply155a — v358 (Mihir 25 Dec 00:04: "late detail aaye aur seedha movement aaye to 2 part mein process karo — pehle khud prediction, phir result; hamesha pata chale accuracy kya hai"):
# the meeting log keeps, beside the call that was sent, THE ENGINE'S OWN CALL (`eng`) — code that cannot see the result — and the accuracy page scores both;
# a berthing that came by signal, outside the programme, is marked so in `got` (third element).
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 25.12'); q = B.q

# ---------------- data: the two newest rows ----------------
def mrow(key, subs):
    k = "\n " + key; assert B.s.count(k) == 1, key
    a = B.s.index(k) + 1; e = B.s.index("\n", a); ln = B.s[a:e]
    for o, n in subs:
        assert ln.count(o) == 1, (key, o[:50], ln.count(o)); ln = ln.replace(o, n)
    B.s = B.s[:a] + ln + B.s[e:]
mrow("{d:'12-25',at:'12-24 15:44',", [("call:[['Royal Chiba','9'],['Saturn J','2']],got:[],", "call:[['Royal Chiba','9'],['Saturn J','2']],eng:[['Saturn J','2']],engAt:'12-25 00:00',got:[],")])
mrow("{d:'12-24',at:'12-24 11:49',", [("call:[['Haj Ali','2'],['CSSC Cape Town','7'],['Sarocha Naree','1']],got:[", "call:[['Haj Ali','2'],['CSSC Cape Town','7'],['Sarocha Naree','1']],eng:[['Haj Ali','2'],['Manami Coral','6'],['Sarocha Naree','1'],['Kypros Bravery','7'],['Eva Shanghai','15A'],['Singan','4']],engAt:'12-24 11:49',got:["),
                                      ("['Singan','15A'],['True Mariner','2']],", "['Singan','15A'],['True Mariner','2',1]],")])
B.rep("const MEETLOG=[\n", "const MEETLOG=[ // v358 (25 Dec): eng = THE ENGINE'S OWN CALL at the hour of the call (engAt) — what `meeting_call.js` printed, before any hand judgment; it is code and cannot see the result, so it is the blind call when a result reaches the board together with, or before, the papers it should have been called from. got: [vessel, berth, 1 if she was berthed by a signal sheet outside the programme].\n")

# ---------------- accuracy page ----------------
B.rep("    const call=m.call?m.call.map(c=>({n:c[0],b:c[1],g:got.get(c[0])||null})):null;\n    return {...m,callR:call,hit:call?call.filter(c=>c.g).length:0,extra:m.got.filter(g=>!named.has(g[0]))};});",
      "    const call=m.call?m.call.map(c=>({n:c[0],b:c[1],g:got.get(c[0])||null})):null, engR=m.eng?m.eng.map(c=>({n:c[0],b:c[1],g:got.get(c[0])||null})):null;\n    return {...m,callR:call,engR,hit:call?call.filter(c=>c.g).length:0,extra:m.got.filter(g=>!named.has(g[0]))};});")
B.rep("  const BR=sc.reduce((a,r)=>a+r.callR.filter(c=>c.g&&c.g[1]===c.b).length,0), pc=(a,b)=>b?Math.round(100*a/b)+'%':'—';",
      "  const BR=sc.reduce((a,r)=>a+r.callR.filter(c=>c.g&&c.g[1]===c.b).length,0), pc=(a,b)=>b?Math.round(100*a/b)+'%':'—';\n"
      "  const se=rows.filter(r=>r.engR&&r.prog), EC=se.reduce((a,r)=>a+r.engR.length,0), EH=se.reduce((a,r)=>a+r.engR.filter(c=>c.g).length,0), EB=se.reduce((a,r)=>a+r.engR.filter(c=>c.g&&c.g[1]===c.b).length,0), SC2=se.reduce((a,r)=>a+r.callR.length,0), SH2=se.reduce((a,r)=>a+r.hit,0); // the engine alone, on the meetings that carry `eng` (from 24 Dec)\n"
      "  const engRow=r=>r.engR?`<div class=\"mc-row\"><i>The engine alone said${r.engAt?' ('+fmt(h(r.engAt))+')':''}</i>${r.engR.length?r.engR.map(c=>r.prog?(c.g?chip('y','✓',c.n,bl(c.g[1])+(c.g[1]!==c.b?' · engine said '+bl(c.b):'')):chip('n','✗',c.n,bl(c.b))):chip('',' ',c.n,bl(c.b))).join(''):'<span class=\"mc-chip x\">nobody</span>'}</div>`:'';")
B.rep("    <div class=\"mc-note\">${FRZ?'Call frozen '+fmt(h(FRZ.at))+', before the meeting · '+FRZ.basis+'.", "    ${SENT?engRow(rows.find(r=>r.d===SENT.d&&!r.prog)||{}):''}<div class=\"mc-note\">${FRZ?'Call frozen '+fmt(h(FRZ.at))+', before the meeting · '+FRZ.basis+'.")
B.rep("    <div class=\"mc-row\"><i>${r.callR?'Port also berthed — not named by the board':'Port berthed'}</i>", "    ${engRow(r)}<div class=\"mc-row\"><i>${r.callR?'Port also berthed — not named by the board':'Port berthed'}</i>")
B.rep("    <div><b>${sc.length}</b><span>meetings scored · ${fday(h(sc[sc.length-1].d+' 12:00')).replace(/^\\S+ /,'')} to ${fday(h(sc[0].d+' 12:00')).replace(/^\\S+ /,'')}</span></div></div>",
      "    <div><b>${sc.length}</b><span>meetings scored · ${fday(h(sc[sc.length-1].d+' 12:00')).replace(/^\\S+ /,'')} to ${fday(h(sc[0].d+' 12:00')).replace(/^\\S+ /,'')}</span></div>\n"
      "    ${se.length?`<div><b>${EH} <small>of ${EC}</small></b><span><b style=\"display:inline;font:inherit;color:var(--fg)\">${pc(EH,EC)}</b> · the ENGINE ALONE: vessels it named that got a berth (${EB} at its berth) · ${se.length} meeting${se.length>1?'s':''} since 24 Dec — the call sent, on the same: ${SH2} of ${SC2}</span></div>`:''}</div>")
B.save(); print('saved 155a')
