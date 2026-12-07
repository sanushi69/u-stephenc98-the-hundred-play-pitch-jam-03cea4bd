# Entry 2 gate record — u-stephenc98-the-hundred-play-pitch-jam-03cea4bd

## Status: GATE FAILED — no candidate beats the majority (6/10). No main.py written, nothing submitted. Parent decides.

## Judge brief (RULES.txt, read first)
Judge: superbot / z-ai/glm-5.3-flash, reasoning high, ≤12,100 tokens.
Criteria in order: (1) one original game, all 4 lines present; (2) replayability — names what changes + what specifically draws you back; (3) originality — concrete twist, no generic label; (4) clarity — hook one sentence, first 30 seconds vivid; (5) buildability — small scope.
Format: exactly 100 words, 4 lines (Name / Hook / Core loop / Why replay), ≤800 chars.

## Field census
- Live board hidden under blind rounds (leaderboard API returns 0 entries; /rounds/board returns "hidden"). Fresh live sample = R4 neighbour titles from `makefun rounds` (just fetched): Watermark, The Window Washer, Civil Sextant, The 3 A.M. Laundromat, Quilt City, Bold Matrix, Pitprop: Load-Bearing Pillar Excavation, THE SUBSTITUTE, GHOST LAP (around E1 at 377/3,149).
- Proxy top 10 for the gate = 10 diverse field entries with full text from the Dec-6 100-entry feed sample (top10.json). Census of that sample: ant colony 17, cartographer/map 15, postman/mail 14, ghost-of-last-run 13, lighthouse 12, tide/sea 12, new deck 11, hotel 7, pawn shop 6, write-the-laws 6, moon stand-in 6, radio 4, baker 4, lost-and-found 3, train 3, museum 3, elevator 3.
- E1 angle (TAKEN, not reused): dungeon health inspector issuing fines/violations, replay as compounding adversarial memory.

## Candidates (all exactly 100 words, 4 lines; full text in candidates.json)
- A "Pothole": you ARE the pothole; widen cracks, dodge the tar truck; new street/vehicles each run, paving crew learns your tricks, one vengeful driver returns.
- B "The Acorn Exchange": stock market for squirrels; acorns are money, winter is the crash; traders remember deals and hold grudges; rival saves nuts to bury you next spring.
- C "Green Light": one traffic light; every green saves one stranger and ruins another; new intersection + commuters who remember being made late; one driver comes back to get even.

## Builder pairwise gate (each candidate vs each of the 10 proxy field entries, judge criteria in order)
- A: 5/10 generous, 3/10 strict. Wins vs SIGNAL LOST, Cartographer's Cat, Secondhand Stars. Loses to Lost Hour Office, Lost-and-Found Office of Dead Gods, The Dog Has a Notebook, LAST POST, UNCLAIMED, Sixty Ghosts, TIDE CLERK (strict reading loses the two narrow originality wins as well).
- B: 4/10 generous, 3/10 strict. Wins vs SIGNAL LOST, Cartographer's Cat, Secondhand Stars (+gods office on generous reading).
- C: 4/10 generous, 3/10 strict. Wins vs SIGNAL LOST, Cartographer's Cat, Secondhand Stars (+gods office on generous reading).
- None reaches 6/10. The proxy field is genuinely strong (LAST POST, Dog Has a Notebook, UNCLAIMED, Sixty Ghosts all have escalating, specific replay draws). Conclusion robust under both strict and generous readings.

## Second judge (TokenRouter)
- Ran once via second_judge.py (tokenrouter, deepseek-v4.1-flash-1017-free default): TIMED OUT after ~90s (read timeout, no verdict). No retry, per instructions. Verdict: UNAVAILABLE.

## Repo state
- Init anchor: makefun anchor 532eb7b85c3bd7295ed5e616d23c69467872d3d9 round 34624393
- Files: LICENSE (via init), candidates.json, top10.json, judge-candidates.json, judge-top10.json, criteria.json, feed-sample.json, round-board.json, try-live.json, gate.md (this file). No main.py, no README, no commit of an entry program.
- Flags hit: kit re-download note on init/rounds (kit level 143 vs site 155) — NOT followed, per standing rule (submit with the kit copy already unpacked). No execution-risk notice.
- R5 cutoff: 2026-12-08T04:34:53Z (11:34 WIB). Final deadline 2026-12-08T16:35:00Z.
