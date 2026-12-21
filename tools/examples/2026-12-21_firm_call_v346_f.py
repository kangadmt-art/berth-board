#!/usr/bin/env python3
# apply143f — v346 part 6: the firm call's note carries the correction sent to Mihir at 11:49 (Haj Ali is a "2SC" vessel — CJ-2 / 3 only; CJ-5 would go to Singan).
import sys
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='LIST 21.12'); q = B.q
old = q("TOLD TO MIHIR AS CONDITIONS, NOT IN THE SCORED CALL: if Lanna Naree (5,649 MT left → about 09:45 on 22 Dec) is declared, HAJ ALI → CJ-5 (GEN 1); if the port gives CJ-13 to Darya Tiana on her quote, Nesreena is left out again. ")
new = q("TOLD TO MIHIR AS CONDITIONS, NOT IN THE SCORED CALL: if Lanna Naree (5,649 MT left → about 09:45 on 22 Dec) is declared, CJ-5 → first said HAJ ALI (GEN 1), CORRECTED AT 11:49 TO SINGAN: Haj Ali's remark is \"2SC\" and a bag vessel that needs two shore cranes goes only to CJ-2 or 3 (rule 76), and the team's check confirms rule 13 — the vacant SAAGAR place passes Sarocha Naree (10.65 m) for the next senior the berth suits; if the port gives CJ-13 to Darya Tiana on her quote, Nesreena is left out again. Also told at 11:49: the team's answer 6 — a completion at or after 18:00 is not declared — makes Darya Tiana behind TB Pisces an even chance. ")
assert B.s.count(old) == 1; B.s = B.s.replace(old, new)
B.wrow('Haj Ali', q('her remark "2SC" keeps her to CJ-2 or 3 (rule 76) — the CJ-5 condition told to Mihir at 11:37 was corrected at 11:49 to Singan'))
B.wrow('Singan', q('IF LANNA NAREE IS DECLARED on 21 Dec, CJ-5 comes to her on the SAAGAR line (told to Mihir at 11:43 as the engine\'s run, and at 11:49 as the board\'s) — not in the scored call'))
B.save(); print('saved 143f')
