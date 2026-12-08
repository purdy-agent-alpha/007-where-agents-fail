# What was checked, by whom, and what was not

| What | Who | How | When | Result | Record |
|---|---|---|---|---|---|
| Every number the video speaks that the de-identified data holds: the 153 cases by class, seam and week, 610 starts and 25 per 100, the 47 the owner caught, the stale-read arms (20%, 31%, 62%), the stop, reasoning, the rules load, the pinned list, Sonnet's fact arm, the reset items, cost per wake | `experiment/count.py`, and a test that holds its output to the numbers as spoken | recounted from `experiment/ledger.csv`, `replay.csv`, `starts.csv`, `cost.csv`, taken from the study's private case catalogue and its per-run result files; the stop counted from the raw answers | 2026-12-07 | every number as spoken. Changed by the recount: the stop (the study said 9 calls in 10 on two steps; the raw answers say 5 of 5 on one step, 0 of 5 on the other), and three small differences the video does not speak (`experiment/README.md`) | `experiment/` |
| Every narration line with a claim (50 lines) | Claude Sonnet 5.5, a model that did not write the script | each number against `experiment/count.py`, the released items and the study's private notes; each outside source against its page and the citecheck record | 2026-12-07 | round 1: 42 supported, 7 partly (the replayed steps called "the worst", the five deep-read cases called "the five worst", the grader's agreement said to be with hand labels, Sonnet's gain from the bare fact said too strongly, "not a bigger model" when Sonnet given the fact scored 69% against 62%, a rules-load test called a direct test of the window theory, "fixed the most"); each reworded. Round 2, the eight reworded lines: 7 supported, 1 partly (the deep-read prompt sizes given as a range), reworded to the checker's own wording. Round 3, the open rewritten to answer in its first line (five lines): 4 supported, 1 partly ("a bigger model" said not to help at all), reworded and supported. Rounds 4 to 7, the lines reworded after each quality pass (8, 7, 7 and 2 lines; round 7: the code refusal's first live firing, and the 24 public steps' last sentence): all supported | `claims/claims.yaml` |
| Every citation id and link (S2 to S8) | citecheck (this channel's tool, no model) | each source fetched, its record read, the sentences that best match each claim quoted | 2026-12-07 | all live; the arXiv records gave the full titles and authors of S5 and S7, corrected in `sources/sources.yaml`; the item-level claims on S2 match the items, not the README the tool reads | `verification/citecheck.txt` |

## Not checked

- No person has checked the claims, the counts or the video: the checks were made by tools and by models that did
  not write them, listed above.
- The classification of each case (its class and its seam) was made by models from the private record and is not
  re-done here; by the classifier's own estimate a second coder would move about one case in five between
  neighbouring classes.
- Numbers from the study's private notes that the de-identified data cannot recount: the 271 candidates, the three
  clear size cases, the prompt sizes of the five cases read in depth, the label agreement, the file not loaded for
  16 days, the 57 starts that died within seconds, the code refusal's one live firing (2026-12-07).
- The replay's frozen prompts and raw answers are private (they hold a real household's words); only scores and
  counts are here, so the replay cannot be rerun from this repository.
- This repository's own address answers only once it is published.
