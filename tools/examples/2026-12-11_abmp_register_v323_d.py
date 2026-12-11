#!/usr/bin/env python3
# apply119d — v323 part 4: ABMP e-filing letter into the circular register (no PDF) + UPDATED stamp.
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html'); q = B.q
def js(o):
    if o is None: return 'null'
    if isinstance(o, (int, float)): return repr(o)
    if isinstance(o, str): return "'" + q(o) + "'"
    return '{' + ','.join(k + ':' + js(v) for k, v in o.items()) + '}'
N = {'d': '11 Dec', 'src': 'Mihir (chat)', 'ref': 'ABMP/05/2025-Misc (Adjudicatory Board for Major Ports, Mumbai)', 'rd': '09.12.2026', 'iso': '2026-12-09', 'kind': 'Reference', 't': 'Adjudicatory Board for Major Ports — e-Filing Portal in operation; port users asked to register',
     's': 'The Adjudicatory Board for Major Ports (Ministry of Ports, Shipping and Waterways; Major Port Authorities Act 2021) launched its e-Filing Portal and User Manual at Kochi on 29 October 2026, and has an e-Court for virtual and hybrid hearings. Applications, replies, rejoinders, review and miscellaneous applications are filed online; orders, notices, hearing dates and case status are seen on the portal. All PPP concessionaires, port users, associations and advocates are asked to register "immediately". The letter went to 464 addressees — among them the Kandla Port Stevedores Association, Kandla Port Steamship Agents\' Association, Kandla Custom House Agents Association, Kandla Liquid Tank Terminal Association, Kutch Small Scale Salt Manufacturers Association and the Gandhidham Chamber — with a copy to the Traffic Manager and Chief Law Officer of every major port to encourage registration. '
          'TO REGISTER (User Manual, 76 pages): abmp.gov.in → Login / Register → Register Now → choose the user type (Port User / User Association / PPP Concessionaire / Advocate …) → name, the major port you operate at, address, PAN → upload PAN, certificate of incorporation and an authorisation letter for the nodal officer (PDF, 500 KB each) → OTP on the nodal officer\'s mobile and e-mail → provisional number, then the final number once the Board verifies. Applicant, respondent and advocate must all be registered before a case can be filed against or by them. After e-filing, 4 printed copies still go to the Board\'s office in Mumbai. The manual is on the Board\'s own site (abmp.gov.in/uploads/e-filing-form-sample/User-Manual.pdf); neither file is put on this public site (the letter carries a long list of names).',
     'eff': 'No date is fixed and nothing changes in daily port work. For a firm that may one day take a dispute with the port or a concessionaire to the Board — or be named as respondent — registration now costs nothing and saves time later: keep PAN, incorporation certificate and a nodal-officer authorisation ready.', 'st': 'in force'}
a = B.s.index("\n {d:'10 Dec',src:'Mihir (chat)',ref:'Traffic/Safety/5779 (office order)',"); B.s = B.s[:a] + "\n " + js(N) + "," + B.s[a:]
B.rep("const UPDATED='10 Dec 2026 · 20:56 IST';", "const UPDATED='11 Dec 2026 · 17:11 IST';")
B.save(); print('saved 119d')
