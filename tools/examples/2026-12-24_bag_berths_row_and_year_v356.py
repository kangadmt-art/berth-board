#!/usr/bin/env python3
# apply153a — v356 (Mihir 24 Dec 16:08: "berthing mein upar aisa aa jaye ki total kitni berth mein bags vessel laga hua hai"):
# (1) a row in the totals tile, on every tab — BERTHS WITH A BAG VESSEL NOW, each with her berth and the place she holds, and the count at the end of the programme in hand;
# (2) the board's clock carries the year: months 01–06 are 2027 (every date on the board so far is Sep–Dec 2026), so January hours can be entered —
#     Sarocha Naree and Singan get their real finishing hours, El Matador her list ETC, the two tankers due 1 Jan their ETA.
import sys, re
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='PROGRAMME 25.12'); q = B.q

# ---------------- (2) the year ----------------
B.rep("function h(s){const [d,t]=s.split(' ');const [M,D]=d.split('-').map(Number);const [H,m]=t.split(':').map(Number);return (Date.UTC(2026,M-1,D,H,m)-BASE)/36e5;}",
      "function h(s){const [d,t]=s.split(' ');const [M,D]=d.split('-').map(Number);const [H,m]=t.split(':').map(Number);return (Date.UTC(M<=6?2027:2026,M-1,D,H,m)-BASE)/36e5;} // v356 (24 Dec): 'MM-DD HH:MM' carries no year — months 01 to 06 are 2027, 07 to 12 are 2026 (the data starts in Sep 2026). Good until the end of June 2027.")
def find(prefix, must):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    return hits[0]
def vrow(prefix, must, subs, note, body=()):
    a, b = find(prefix, must); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    for o, n in body:
        if tail.count(o) != 1: B.die('VROW %s note: %d x %r' % (prefix, tail.count(o), o))
        tail = tail.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + (q(note + ' ') if note else '') + tail[6:] + B.s[b:]
vrow("{b:'5',n:'Sarocha Naree',", "cat:'SAAGAR'", [("t:'12-31 23:00',est:1,", "t:'01-04 14:25',est:1,")], '',
     [(q("40,360 CBM at 4,000 a day runs to about 4 Jan 2027 — the hour here stops at 31 Dec because the board's clock carries no year yet."), q("40,360 CBM at 4,000 a day → about 14:25 on 4 Jan 2027, est."))])
vrow("{b:'15A',n:'Singan',", "cat:'SAAGAR'", [("t:'12-31 23:00',est:1,", "t:'01-03 00:10',est:1,")], '',
     [(q("32,659 CBM at 4,000 a day runs to about 3 Jan 2027 — the hour here stops at 31 Dec because the board's clock carries no year yet."), q("32,659 CBM at 4,000 a day → about 00:10 on 3 Jan 2027, est."))])
vrow("{b:'16',n:'El Matador',", "f:'12-21 00:18'", [("t:'12-26 17:00',est:1,", "t:'12-26 17:00',lt:'01-05 13:10',est:1,")], "LIST 24.12 (revised): ETC 5 Jan 2027 13:10 — entered now that the board's clock carries the year.")
o = "eta:'12-31 23:59'"; assert B.s.count(o) == 2; B.s = B.s.replace(o, "eta:'01-01 12:00'")
o = q(" · her ETA is 1 Jan 2027 — shown here at the end of 31 Dec, because the board's clock carries no year"); assert B.s.count(o) == 2, B.s.count(o); B.s = B.s.replace(o, "")

# ---------------- (1) berths with a bag vessel ----------------
B.rep(".tot2 .v{font-size:40px}", ".tot2 .v{font-size:40px}\n.bagrow{margin-top:12px;padding-top:10px;border-top:1px solid var(--line)}.bagrow .v{font-size:40px}.bagrow .cgrow b{font-weight:700}")
B.rep("  const total=`<div class=\"stat wide total\"",
      "  // bag vessels alongside, counted by berth (Mihir, 24 Dec 16:08) — every dry cargo berth, CJ-9 and CJ-10 too; \"by the end of the programme in hand\" counts only what the programme prints (an estimated sailing is not counted out)\n"
      "  const bgAll=V.filter(v=>isBag(v.c)&&!['11','12'].includes(v.b)), bgNow=bgAll.filter(v=>v.F<=NOW&&NOW<v.T).sort((a,z)=>parseFloat(a.b)-parseFloat(z.b)||a.b.localeCompare(z.b));\n"
      "  const bgIn=bgAll.filter(v=>v.F>NOW&&v.F<=PROG_END).sort((a,z)=>parseFloat(a.b)-parseFloat(z.b)), bgOut=bgNow.filter(v=>v.T<=PROG_END&&!v.est);\n"
      "  const bgPl=v=>({GEN:'General',SR7:'Sr. No. 7',SPACE:'Space','8K':'6.5K / 8K',BIT:'Bitumen place',HP:'HP',PPP:'CJ-9 / 10 operator',GOV:'Govt',COASTAL:'Coastal',SAAGAR:'SAAGAR',STL:'Steel / project','24H':'24 hours'}[v.slot||v.cat]||(v.slot||v.cat));\n"
      "  const bgChip=v=>`<span data-bagat=\"1\" style=\"--sc:#d9a441\"><b>CJ-${v.b}</b> ${v.n.replace(/ \\(.*$/,'')} · ${bgPl(v)}</span>`;\n"
      "  const bagRow=`<div class=\"bagrow\"><div class=\"top\"><div class=\"v\">${bgNow.length}<small> of ${POOL.length+2}</small></div><div class=\"l\" style=\"margin:0\"><b>Berths with a bag vessel now</b> · rice, sugar and other bagged cargo · all dry cargo berths, CJ-1 to CJ-16</div></div>"
      "<div class=\"cgrow\"><i>Berth · vessel · the place she holds:</i>${bgNow.map(bgChip).join('')||'<span>none</span>'}</div>"
      "${(bgIn.length||bgOut.length)?`<div class=\"cgrow\"><i>By ${fmt(PROG_END)}, as the programme stands: <b style=\"color:var(--brass)\">${bgNow.length-bgOut.length+bgIn.length} berths</b>${bgIn.length?' · coming in:':''}</i>${bgIn.map(bgChip).join('')}${bgOut.length?'<i>going out:</i>'+bgOut.map(bgChip).join(''):''}</div>`:''}</div>`;\n"
      "  const total=`<div class=\"stat wide total\"")
B.rep("    </div><div class=\"last\" style=\"margin-top:6px\">Dry cargo berths CJ-1–16 run under the berthing policy", "    </div>${bagRow}<div class=\"last\" style=\"margin-top:6px\">Dry cargo berths CJ-1–16 run under the berthing policy")
o = "  document.querySelectorAll('#stats [data-cg]').forEach("; assert B.s.count(o) == 1
B.s = B.s.replace(o, "  document.querySelectorAll('#stats [data-bagat]').forEach(c=>c.onclick=e=>{e.stopPropagation();openList('Bag vessels at berth now · all dry cargo berths',bgNow);}); // tap a bag vessel → the list of them (Mihir, 24 Dec 16:08)\n" + o)
B.save(); print('saved 153a')
