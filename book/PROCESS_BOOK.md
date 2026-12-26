# Process book

What is done with each paper, step by step. The aim: papers go into the data book, the rule book is applied, and the display board shows the result.

## 1. What Mihir does

- Send the papers in the chat as they come: berthing list, DPR, programme, signal sheets, timber desk sheet, circulars. No text is needed.
- Say in one line when a rule changes or the port does something different.
- Ask any question. The answer is taken from the data book.

## 2. Daily berthing list (Excel, position 0700)

- At-berth sheet: who is alongside, panels, made fast, commenced, norm, list ETC.
- Waiting sheet: every waiting vessel with her ranks, readiness and remarks. "B'TODAY" and an X in the rank columns mean she is being berthed.
- Expected sheet: ETA of vessels not yet arrived.
- **Roll the projection horizon in every update:** `const HZ=h('MM-DD HH:MM')` is a fixed date (about NOW + 3½ days; `OPT_HZ` about NOW + 11 days). Left stale it silently cuts the projection (3 Dec: one berth).
- **Expected sheet — carry the flags too (1 Dec):** a vessel on the expected sheet with a "Y" in a priority column AND a readiness hour printed stands in that line (last, behind the numbered vessels). `tools/examples/2026-12-01_prog_01-12_revised_list_v307_a.py` does it; it also rebuilds the `ETA` map and the reporting hours (`REP`) from the list, and adds new names.
- **The list as revised after the meeting** shows who joined a line after the meeting (30 Nov: Sea Postman and Tomkar joined the 24-hours line; New Joyful and Zheng Hui the 30K line). Read it against the morning list — the differences are tomorrow's bidders.
- New vessel: add her record, and look up her gear once.
- A vessel that has left the list has sailed; her exact hour comes from the DPR.
- **With every list, bring `LIST_ASK` up to date BEFORE the engine is run for the call** *(26 Dec)* — the berths a remark names ("CJ-16.", "CJ-13 TO 16", "CJ 07 TO 09"); the engine does not read the remark itself. Also enter the norms the at-berth sheet prints on the quay rows.
- **With every list, set `LIST_ASOF`** *(v360, 25 Dec)* — the hour the list was saved, beside `NOW` on the board. The engine uses it for one thing: a DPR over 36 hours old is set aside only when a list at least 12 hours newer is on the board. On a day with no list and no DPR (a holiday) the last DPR's rates stay in use.

## 3. Daily performance report — DPR (position 0700)

- When a later list re-states a vessel's quantity, the DPR balance is out of date: no finishing time is taken from it until the next DPR. When a programme shifts a working vessel, the hours of the shift are added to her finish. *(board, 26 Nov — Safi Alfa; Asian Summit, Blue Shark)*
- **Every morning before 10:00 — the prediction the team asked for (29 Nov):** with the list and the DPR in, the Priority tab's table "Agli meeting · kaun berth chhodegi" says, berth by berth, whether the vessel's completion will be declared at the 11:00 meeting and when the berth comes free; under it, who bids for HP, who is ready at 30K / 25K, and who may decline. It is worked out by the declaration rule (rule book 0D). Where the DPR day is not a day's rate (a shift day, a short day), put the rate to use in the DPR row as `rate`. Keep `DECLINED` (vessels whose agent refused a berth) and `LIST_ASK` current with every list and programme.
- The DPR's "Stevd." column gives the stevedore of every working vessel. After each DPR the board's stevedore list is rebuilt from all the DPRs on file and shown beside the agent *(Mihir, 25 Nov)*.

- For each vessel: work in the last 24 hours, total so far, balance, gangs and hooks.
- Remarks give the actual hours: made fast, commenced, completed, left the berth.
- Midstream and mooring rows go to the barge record.
- A vessel that worked only part of the day is marked so; her figure is not a day's rate.

## 4. Movement programme (after the 11:00 meeting)

- **Ask for the list as revised after the meeting** *(team, 1 Dec)*: it shows what the meeting changed and is the fifth paper the team wants the board to read.
- **The meeting has no exact hour — it is held some time after 11:00** *(Mihir, 29 Nov 11:21)*. A paper sent on the meeting day counts as "before the meeting" unless it is the programme, a list revised after the meeting, an afternoon or evening signal sheet, or Mihir says the meeting is over. Only then is the call frozen (`CALL_FROZEN` + `MEET_HELD=true`); the clock alone does not freeze it.

- Who berths and who sails in the window 18:00 to 18:00.
- The board's call for that meeting is scored against it: named right, berth right.
- The call is never rebuilt after the meeting hour.

### Two parts, always — the call first, then the result *(Mihir, 25 Dec 00:04)*

Papers do not always come in order. A result — a programme, a list revised after the meeting, an evening signal sheet that berths a vessel — can reach the board together with the papers it should have been called from, or before them, or alone. **The board then works in two parts, and never the other way round.**

1. **Part 1 — the call.** Before the result is applied, the board makes its call from the papers that existed before the meeting or the movement.
   - **The engine's own call is always taken**: only the earlier papers are put on the board, `node tools/meeting_call.js <board> x` is run, and what it prints is written into the meeting log as `eng` with its hour (`engAt`). It is code and cannot see the result, so it is a true blind call.
   - **The board's own judgment** on top of it (`call`) is added only if the result has really not been read — a spreadsheet not yet opened. If the result is a photo already in front of the board (a signal sheet), the engine's call stands as the call and the log says: *blind call — engine only; the result was already in view*.
   - The call is sent to Mihir with its hour, as every call is.
2. **Part 2 — the result.** Only then is the result applied and both calls are scored: the one sent and the engine alone.

**No meeting and no berthing by signal is left without a call.** A vessel berthed by a signal sheet outside the programme is written into `got` of the meeting before it, marked `1` in the third place, and counts in the score like any other. When several days come together, each day is taken in turn: that day's list and DPR are put on the board, the engine's call is taken, and only then is that day's programme applied and scored. The rule of 6 Dec further down ("do not replay each day") now holds only for the detail pages — oil jetties, Tuna, signal sheets.

The accuracy page shows the two side by side — **the call sent** and **the engine alone** — so that it is always known which of the two is doing better, and by how much.

**A day with no list and no DPR** *(25 Dec)*: the call is still made — from the last programme and the signal sheets, with the engine's own call beside it. Say plainly that the rates are a day older; for 25K / 30K quote vessels take the quoted rate, not the last day seen.

**The hour written in a message is the hour on the clock** *(26 Dec)*: read the clock (`date`) before writing "sent at …" — three calls in two days carried an hour a few minutes ahead of the real one.

## 5. Harbour master's signal sheets (photos)

- Each row: pilot, hour, IN / OUT / SHIFT, vessel, from, to.
- For an IN from OTB the hour is the pilot boarding; she is alongside about two hours later.
- A sheet can have two pages. An amended sheet replaces the earlier one.

## 6. Timber desk sheet

- CBM, origin, ETA and expected berthing date of every log vessel.
- Laytime and demurrage are counted on the desk's CBM.
- **A log vessel that completes (DPR "COMPLETED") goes into the completed record the same day** — out of `TIMBER.rows`, into `TIMBER.done`. If it is missed, `tools/check.js` now stops the publish (1 Dec: ML Egret had shown as waiting).

## 7. After every paper

- The record of each vessel in the data book is updated: nothing is deleted; a sailed vessel stays in the record.
- The rule book is applied to give the next berth and date for every ready vessel.
- If the result for a Mihir & Company vessel moves, it is said plainly with the reason.
- Checks are run before anything is published.
- The display board is published, and the data book is rebuilt from it with one command: `node tools/build_db.js <board> ` then `python3 tools/build_books.py`.

## 8. Asking the data book

- Examples: average waiting of salt vessels; every call at CJ-13 this month; how many days a vessel took against her norm; what was predicted and what happened.
- The answer is worked out from the data book files, not from memory.

## 9. Where things are kept

- **Data book:** `db/databook.json` in the repository, and the Data book page.
- **Rule book and process book:** `book/` in the repository, and the same page.
- **Every paper received:** `data/YYYY-MM-DD/` in the repository.
- **Display board:** the DPA Berth Board page.

## Header of the board (from 21 Nov)

- Under the title: "Board owned by @mk", the last-updated time, and one small box per paper — List, Programme, DPR, Signals — with the date the board is updated to.
- "Sources & tide" holds one sentence naming the day's papers, and the tide. The full log of every paper received is kept in `handover/SOURCES_LOG.md`, newest first; add a line there with every update.


## Timber vessels — load port (standing, Mihir 27 Nov 2026)

For every timber vessel, when she first appears: find her load port from public AIS port calls (Maritime Optima public page, last 3 calls) and put it on her `TIMBER.rows` entry as `lp` with the note `lpn`. Take the last log port, not a bunker stop. Not sure → add "?"; nothing reliable → leave `lp` empty (the tab shows "port not found") and try again at the next update. The agent's paper or Mihir's word overrides what the web shows.

What Mihir wants on the Timber tab is the **country** the cargo comes from (28 Nov); the port is secondary — fill `from` first, `lp` when known.

Timber tab (Mihir, 28 Nov 17:09): the country only — no port name.

### When several days of papers come together (6 Dec)

Do not replay each day. Put the newest list and the newest DPR on the board, take the sailing hours of the days in between from the DPRs (their remarks and the sailing table), and mark every move that has no signal sheet as an estimate. ~~Score only the meetings for which a call was sent before the meeting; the others get a row in the meeting log with no call.~~ *(changed 25 Dec: every meeting gets a call first — the engine's own, made before that day's programme is applied — and is scored; see "Two parts, always" above.)* Rebuild the oil-jetty and Tuna blocks from the newest list in one go instead of turning each jetty.

Apply a new day's papers on the UNTRIMMED backup of the last version (`bak_vNNN_untrimmed.html`), not on the trimmed board: the trim drops berth rows that the next DPR still corrects. Trim again at the end.
