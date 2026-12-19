#!/usr/bin/env python3
# apply141e — v344 part 5: two record lines written by hand into the untrimmed board, so that trim_board.js does not write them again with blanks:
# Haj Abdallah T (CJ-10, rice bags) is an EXPORT; Elim Inspire (salt, CJ-15) reported 21:00 on 14 Dec (list 15.12).
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def add(const, line):
    global s
    a = s.index(const); e = s.index('\n];', a); assert line.split(",")[0] not in s[a:e]
    s = s[:e] + ',\n' + line + s[e:]
add('const PPP_DONE=[', " {n:'Haj Abdallah T',b:'10',c:'Rice bags',q:7700,ie:'EXP',ag:'DBC',mf:'12-08 09:00',out:'12-14 03:30'}")
add('const SALT_DONE=[', " {n:'Elim Inspire',q:52850,ag:'True Blue',b:'15',pri:'GOV',arr:'12-14 21:00',mf:'12-16 05:00',out:'12-18 04:45'}")
open(p, 'w', encoding='utf-8').write(s); print('saved 141e')
