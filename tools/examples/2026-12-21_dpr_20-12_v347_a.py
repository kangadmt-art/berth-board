#!/usr/bin/env python3
# apply144a — v347 (Mihir 21 Dec 12:04, no text): DPR 20.12 (position 0700 on 20 Dec), a day late. The DPR table stays on 21.12; the 20.12 figures go into the
# hours of the quay record, the signal sheets of 19–20 Dec, the midstream work and the data book; African Pheasant goes to the completed timber record.
import sys, re, json, subprocess
sys.path.insert(0, '/home/claude/berth-board/tools')
from boardpatch import Board
B = Board('/home/claude/work/dpa-berth-board.html', list_tag='DPR 20.12'); q = B.q
D = 'DPR 20.12 (it came on 21 Dec)'
def find(prefix, must):
    k = "\n " + prefix; hits = []; idx = -1
    while True:
        idx = B.s.find(k, idx + 1)
        if idx < 0: break
        a = idx + 1; b = B.s.index("\n", a)
        if must in B.s[a:b]: hits.append((a, b))
    if len(hits) != 1: B.die('VROW %s / %s: %d rows' % (prefix, must, len(hits)))
    return hits[0]
def vrow(prefix, must, subs, note):
    a, b = find(prefix, must); ln = B.s[a:b]; i = ln.index("note:'"); head, tail = ln[:i], ln[i:]
    for o, n in subs:
        if head.count(o) != 1: B.die('VROW %s: %d x %r' % (prefix, head.count(o), o))
        head = head.replace(o, n)
    B.s = B.s[:a] + head + "note:'" + q(note + ' ') + tail[6:] + B.s[b:]
vrow("{b:'2',n:'Royal O',", "f:'12-15 10:57'", [("t:'12-19 16:00',", "t:'12-19 16:05',")], D + ": COMPLETED 14:00, LEFT THE BERTH 16:05 on 19 Dec — 21,428 MT.")
vrow("{b:'7',n:'Yangtze Impression',", "f:'12-17 08:26'", [("t:'12-19 17:45',", "t:'12-19 17:50',")], D + ": COMPLETED 16:25, LEFT THE BERTH 17:50 on 19 Dec — 60,018 MT; 8,000 MT on her last day.")
vrow("{b:'13',n:'Al Jimi',", "f:'12-13 21:36'", [], D + ": COMPLETED 09:30, LEFT THE BERTH 16:00 on 19 Dec — 18,106 MT of pipes (1,960 pieces) and 148 MT of project cargo. She was done half an hour before her declared hour (10:00) and lay 6½ hours more.")
vrow("{b:'13',n:'Topaz Tobol',", "f:'12-19 17:15'", [], D + ": MADE FAST 17:15 on 19 Dec — \"NOT COMM DUE TO INTERNAL DISPUTE…\": nothing loaded by 07:00 on 20 Dec. That is the eighteen hours before she commenced (11:50 on 20 Dec).")
vrow("{b:'14',n:'Erna Oldendorff',", "f:'12-13 19:30'", [], D + ": 4,603 CBM (25,864 pieces) in the 24 h to 07:00 on 20 Dec; 34,118 off and ONLY 306 CBM (17,842 pieces) LEFT — and she completed at 03:15 on 21 Dec, twenty hours later. Declared at the meeting of 20 Dec, not at that of 19 Dec.")
vrow("{b:'16',n:'Team Bravo',", "f:'12-17 10:12'", [], D + ": 6,278 CBM (7,220 pieces) in the 24 h to 07:00 on 20 Dec; 17,308 off, 3,414 left — she finished it by 17:30 that day, at her rate.")
vrow("{b:'15A',n:'African Pheasant',", "f:'12-17 07:36'", [("t:'12-19 22:00',", "t:'12-19 21:55',")], D + ": COMPLETED 19:00, LEFT THE BERTH 21:55 on 19 Dec — DPA out-turn 156,238 pieces / 45,300 CBM · 3,487 CBM (11,958 pieces) on her last day. The board's estimate from DPR 19.12 was 18:55; the signal hour was 22:00.")
vrow("{b:'15A',n:'Seagautam (next call)',", "cat:'COASTAL'", [("f:'12-20 00:30',", "f:'12-20 01:20',")], D + ": MADE FAST 01:20, commenced 02:00, COMPLETED 06:30 on 20 Dec — 1,521 MT of limestone for Okha, a coastal voyage · agent and stevedore Gautam Freight. 4½ hours of loading; she left at 10:45.")
vrow("{b:'2',n:'Marina L',", "f:'12-19 17:24'", [], D + ": left mooring 2 at 16:30, MADE FAST 17:24, re-commenced 20:00 on 19 Dec · 734 MT by 07:00 on 20 Dec; 8,294 loaded, 17,706 left.")

# ---------------- signal sheets: the hours of DPR 20.12 ----------------
def mv(old, new):
    o = '[' + ','.join("'" + q(x) + "'" for x in old) + ']'; n = '[' + ','.join("'" + q(x) + "'" for x in new) + ']'
    if B.s.count(o) != 1: B.die('MV row: %d x %s' % (B.s.count(o), o[:90]))
    B.s = B.s.replace(o, n)
mv(['22:00','OUT','African Pheasant','CJ-15A · 161½–173 → OTB','Sud','12-19 22:00','pine logs · the DPR of 20 Dec did not come — completion hour not on record'], ['22:00','OUT','African Pheasant','CJ-15A · 161½–173 → OTB','Sud','12-19 21:55','pine logs · DPR 20.12: completed 19:00, left 21:55'])
mv(['o/c','IN','Seagautam','OTB → CJ-15A · 163–168½','Sud','12-20 00:30','limestone 1,522 MT · "ETA" · "SPEED 6.5 KTS" · Coastal on programme 20.12 — est'], ['o/c','IN','Seagautam','OTB → CJ-15A · 163–168½','Sud','12-20 01:20','limestone 1,521 MT · "ETA" · "SPEED 6.5 KTS" · Coastal on programme 20.12 · DPR 20.12: made fast 01:20, completed 06:30'])
mv(['01:00','OUT','Hong Da Xin 768','CJ-11 · 87–96 → OTB','Sud','12-20 01:00','container · programme 20.12: night sailing; Konara follows, ETA 12:00 on 20 Dec'], ['01:00','OUT','Hong Da Xin 768','CJ-11 · 87–96 → OTB','Sud','12-19 23:30','container · programme 20.12: night sailing · DPR 20.12 writes completed 18:24, left 23:30 on 19 Dec — the DPR hour is taken'])
mv(['14:45','IN','Topaz Tobol','OTB → CJ-13 · 113–121','Verma','12-19 17:15','project cargo · 16:00 struck out · behind Al Jimi, out 16:00 — est'], ['14:45','IN','Topaz Tobol','OTB → CJ-13 · 113–121','Verma','12-19 17:15','project cargo · 16:00 struck out · DPR 20.12: made fast 17:15, not commenced — "internal dispute"'])
mv(['17:45','OUT','Yangtze Impression','CJ-7 · 51½–58¼ → OTB','Verma','12-19 17:45','petcoke · as programmed'], ['17:45','OUT','Yangtze Impression','CJ-7 · 51½–58¼ → OTB','Verma','12-19 17:50','petcoke · DPR 20.12: completed 16:25, left 17:50'])
mv(['o/c','IN','V Pacific','OTB → CJ-7 · 52–58¼','Verma','12-19 19:45','rice in bags · "SR.NO 07" — est'], ['o/c','IN','V Pacific','OTB → CJ-7 · 52–58¼','Verma','12-19 19:42','rice in bags · "SR.NO 07" · DPR 20.12: made fast 19:42'])
mv(['16:00','OUT','Al Jimi','CJ-13 · 112½–125½ → OTB','Omesh','12-19 16:00','steel pipes · programmed 10:00 — postponed by her agent'], ['16:00','OUT','Al Jimi','CJ-13 · 112½–125½ → OTB','Omesh','12-19 16:00','steel pipes · programmed 10:00 — postponed by her agent · DPR 20.12: completed 09:30, left 16:00'])
mv(['16:00','OUT','Royal O','CJ-2 · 8½–15½ → OTB','Pathak','12-19 16:00','rice in bags · programmed 16:30'], ['16:00','OUT','Royal O','CJ-2 · 8½–15½ → OTB','Pathak','12-19 16:05','rice in bags · programmed 16:30 · DPR 20.12: completed 14:00, left 16:05'])
mv(['16:00','SHIFT','Marina L','MRG → CJ-2 · 8¼–15¾','Mittal','12-19 18:00','rice bags · "AGNT A/C" — est'], ['16:00','SHIFT','Marina L','MRG → CJ-2 · 8¼–15¾','Mittal','12-19 17:24','rice bags · "AGNT A/C" · DPR 20.12: left the mooring 16:30, made fast 17:24'])
mv(['18:30','OUT','ES Peace (LPG/C)','OJ-7 → OTB','Mittal','12-19 18:30',''], ['18:30','OUT','ES Peace (LPG/C)','OJ-7 → OTB','Mittal','12-19 18:30','propane · DPR 20.12: completed 12:54, left 18:30'])
mv(['o/c','IN','Rigel','OTB → OJ-7','Mittal','12-19 21:00','"FLOOD" · CDSBO 44,000 MT — est'], ['o/c','IN','Rigel','OTB → OJ-7','Mittal','12-19 21:40','"FLOOD" · CDSBO 44,000 MT · DPR 20.12: made fast 21:40'])
mv(['o/c','OUT','TCI Anand','CJ-12 · 101–109½ → OTB','Bali','12-19 09:00','container · DPR: completed 06:35 — est'], ['o/c','OUT','TCI Anand','CJ-12 · 101–109½ → OTB','Bali','12-19 08:30','container · DPR 20.12 sailing table: 08:30'])
mv(['05:45','IN','Dawn Madurai','OTB → OJ-6','Pankaj','12-19 08:15','"FLOOD" · with Nikhil — est'], ['05:45','IN','Dawn Madurai','OTB → OJ-6','Pankaj','12-19 08:24','"FLOOD" · with Nikhil · DPR 20.12: made fast 08:24'])
mv(['10:30','SHIFT','Emily','CJ-11 · 88–93¼ → OTB','G Raj','12-19 10:30','container · "SPEED 7.5 KTS"'], ['10:30','SHIFT','Emily','CJ-11 · 88–93¼ → OTB','G Raj','12-19 10:25','container · "SPEED 7.5 KTS" · DPR 20.12: completed 09:02, left 10:25'])
mv(['o/c','IN','Hong Da Xin 768','OTB → CJ-11 · 87–96','G Raj','12-19 13:00','container · "PORT SIDE" — est'], ['o/c','IN','Hong Da Xin 768','OTB → CJ-11 · 87–96','G Raj','12-19 12:40','container · "PORT SIDE" · DPR 20.12: made fast 12:40'])
mv(['06:45','IN','TB Qingyuan','OTB → CJ-12 · 100–109½','G Raj','12-19 09:15','container · "FLOOD" — est'], ['06:45','IN','TB Qingyuan','OTB → CJ-12 · 100–109½','G Raj','12-19 09:20','container · "FLOOD" · DPR 20.12: made fast 09:20'])
mv(['11:00','IN','Tong Young','OTB → OJ-4','Pankaj','12-19 13:00','behind Woojin Kelly — est'], ['11:00','IN','Tong Young','OTB → OJ-4','Pankaj','12-19 12:35','behind Woojin Kelly · DPR 20.12: made fast 12:35'])
mv(['12:00','OUT','Western Carnation','OJ-3 → OTB','Omesh','12-19 12:00','13:45 before the amendment'], ['12:00','OUT','Western Carnation','OJ-3 → OTB','Omesh','12-19 12:15','13:45 before the amendment · DPR 20.12: completed 09:06, left 12:15'])
mv(['10:00','IN','Niseko Galaxy','OTB → OJ-3','Sachin','12-19 12:30','12:00 before the amendment · behind Western Carnation — est'], ['10:00','IN','Niseko Galaxy','OTB → OJ-3','Sachin','12-19 13:45','12:00 before the amendment · behind Western Carnation · DPR 20.12: made fast 13:45'])
mv(['10:00','OUT','Woojin Kelly','OJ-4 → OTB','Pankaj','12-19 10:00','12:15 before the amendment'], ['10:00','OUT','Woojin Kelly','OJ-4 → OTB','Pankaj','12-19 09:50','12:15 before the amendment · DPR 20.12: completed 08:15, left 09:50'])
mv(['06:00','OUT','Kruibeke (LPG/C)','OJ-1 → OTB','Karan','12-20 06:00','propane & butane'], ['06:00','OUT','Kruibeke (LPG/C)','OJ-1 → OTB','Karan','12-20 06:05','propane & butane · DPR 20.12: completed 01:42, left 06:05'])
mv(['07:30','OUT','TB Qingyuan','CJ-12 · 100–109½ → OTB','Deepak','12-20 07:30','container'], ['07:30','OUT','TB Qingyuan','CJ-12 · 100–109½ → OTB','Deepak','12-20 07:30','container · DPR 20.12: completed 04:59, left 07:30'])
mv(['07:30','OUT','Tong Young','OJ-4 → OTB','Sachin','12-20 07:30','chemicals · "RT" · DPR 21.12 sailing table: 07:30'], ['07:30','OUT','Tong Young','OJ-4 → OTB','Sachin','12-20 07:30','chemicals · "RT" · DPR 20.12: completed 05:40, left 07:30'])

# ---------------- timber: African Pheasant to the completed record ----------------
k = "\n {n:'African Pheasant',"; assert B.s.count(k) == 1
a = B.s.index(k) + 1; b = B.s.index("\n", a); B.s = B.s[:a] + B.s[b + 1:]
DONE = ("{n:'African Pheasant',cbm:45300,pcs:156238,from:'New Zealand',lp:'',c:'Pine logs',ag:'Synergy',berth:'15A',pri:'6.5K',nor:'11-23 04:24',mf:'12-11 05:00',comm:'12-11 07:40',done:'12-19 19:00',out:'12-19 21:55',note:'"
        + q(D + ": COMPLETED 19:00, LEFT THE BERTH 21:55 on 19 Dec — DPA out-turn 156,238 pcs / 45,300 CBM · HM SIGNAL 19 Dec night sheet: OUT 22:00 · 8 days 14 hours from first made fast to completion, with two shifts for the port's convenience (CJ-15A → CJ-5 on 12 Dec, CJ-5 → CJ-15A on 17 Dec) · berthed on the 6,500 line, norm printed 4,600 (Sr. No. 7) from 19 Dec · a day and a half inside her list ETC (21 Dec 03:20) · best day 7,022 CBM (DPR 19.12), last day 3,487 CBM · Sea Gautam (limestone, Coastal) followed at CJ-15A") + "'},")
B.rep(" done:[\n", " done:[\n " + DONE + "\n")
a = B.s.index("const TIMBER={src:"); e = B.s.index("\n", a); ln = B.s[a:e]
o = "berth facts from DPR 21.12 (the DPR of 20 Dec did not come),"; assert ln.count(o) == 1
B.s = B.s[:a] + ln.replace(o, "berth facts from DPR 21.12 and DPR 20.12,") + B.s[e:]

# ---------------- midstream work: the day of 20.12, in its place ----------------
out = subprocess.run(['python3', '-I', '/home/claude/berth-board/tools/barge_from_dpr.py', '/home/claude/work/in34/dpr2012.txt', '20.12', '12-20 07:00'], capture_output=True, text=True).stdout.rstrip('\n')
assert out.startswith("  {d:'20.12'") and out.endswith("]},"), out[-200:]
out = out.replace("ag:'Jm Baxi'", "ag:'JM Baxi'").replace("ag:'Gac S'", "ag:'GAC S'")
k = "\n  {d:'19.12',asOf:'12-19 07:00',"; assert B.s.count(k) == 1 and "{d:'20.12',asOf" not in B.s
B.s = B.s.replace(k, "\n" + out + k)

# ---------------- words ----------------
B.rep("position 0700 hrs 21 Dec (xlsx from Mihir, 21 Dec 11:33) — the DPR of 20 Dec did not come'", "position 0700 hrs 21 Dec (xlsx from Mihir, 21 Dec 11:33) — the DPR of 20 Dec came at 12:04 on 21 Dec and is in the data book'")
B.rep("DPR 21.12 (position 07:00; the DPR of 20.12 did not come) ·", "DPR 21.12 (position 07:00) · DPR 20.12 (it came on 21 Dec) ·")
B.rep("const BOARD_SRC='berthing list 21.12 (as at 0700) · DPR 21.12 (0700) ·", "const BOARD_SRC='berthing list 21.12 (as at 0700) · DPR 21.12 (0700) · DPR 20.12 (0700 on 20 Dec; it came at 12:04 on 21 Dec) ·")
B.save(); print('saved 144a')
