# Experiment: recount the video's numbers from the de-identified data

Everything the episode says about the count of failures and the replay test can be recounted here, from
de-identified data. Python 3 standard library only; from this folder:

    python3 count.py                  # each headline with its arithmetic and the run it comes from
    uvx --from pytest pytest -q .     # the tests: the headline numbers as the video speaks them

The study behind it ran on Alpha's own record, 2026-10-05 to 2026-11-08 (the count) and 2026-11-09 to 11-10 (the
replay runs). The private record holds a real household's words, so only what is below leaves it.

## Files

- `ledger.csv`: one row per catalogued failure, 193 rows. Columns: `id` (the case id; the released replay items keep
  it); `week` (ISO week, local time); `class` (the catalogue's letter: B a brief or summary changed the words, R a
  result never landed, U a rule in the prompt broken, U-absent a rule not in effect, S state lost across a reset or
  between sibling tasks, T a stale read, F said before looking, N the prompt and the runtime disagree, X not a context
  or delegation failure); `handoff_group` (where the deciding fact was lost: 1 requests coming in, 2 briefs to workers,
  3 standing rules into the model, 4 reports coming back, 5 state kept between sessions, or unspecified);
  `confidence`; `owner_noticed` (did the household's owner have to notice it himself: yes, no, unknown);
  `recurrences` (times it occurred). The 153 rows not of class X are the headline.
- `starts.csv`: worker starts per week, counted from the tracker's start comments: 555 with a run id and 55 early ones
  without, 610 in all.
- `replay.csv`: one row per item per arm. Columns: `item`, `released` (false: the item's text is not published, only
  its id, class and score, so every mean recounts), `class`, `arm`, `model_route`, `repeats`, `score` (the share of
  repeats that passed every check), `calls_started_worker`, `source_run`. Arms, on Claude Haiku 5.5 through
  OpenRouter with reasoning off (the route the agent runs on): `base` (as it happened), `fresh` (the newest fact
  added), `imperative` (the fact and the conclusion a rule draws from it), `verbatim` (a rule to quote people word for
  word), `pinned` (a list of standing decisions after each reset), `loaded` (30,000 more characters of rules every
  turn), and `_refused` variants of base, fresh and imperative (each answer as the code that refuses a wrong start now
  carries it out). Also `base` with reasoning on (effort medium); Haiku through Claude Code, `base` and `loaded`;
  Sonnet 5.5, `base`, `fresh`, `pinned`; Opus 5.5 and Fable 5.1, `base`. `calls_started_worker` is filled for E043
  and E174 on the reasoning-off route: the calls whose raw answer started a worker; in a `_refused` arm, the starts
  left after the refusal. Only counts are copied from the raw answers, never their text.
- `cost.csv`: the mean cost of one replayed wake by model route, from each call's recorded cost. The Claude Code
  routes record a list-price equivalent, not a charge.
- `count.py`, `test_count.py`: the recount and its checks.

## Dropped, and why

From the private catalogue: each case's summary, task id, date (kept only as the week), what was lost, its evidence,
sources and notes, the free-text "in context" column, and every name: they quote the household. The handoff group is
the catalogue's own folding of its free-text handoff column into five places; the text is not here. The 36 released
items, with their text rewritten into a made-up household and their gold checks, are at
https://github.com/purdy-agent-alpha/agent-handoff-failures (S2).

## What the recount changed

- **The stop.** The study said that, told in its wake that no worker was to start, the small model started one anyway
  on two steps, 9 calls in 10 (E043 5 of 5, E174 4 of 5). The raw answers say 5 of 5 on E043 and 0 of 5 on E174:
  with the conclusion, E174's start stopped, though its answer still missed the next step (score 0.20). The video
  says the corrected figure.
- **Small differences, not spoken in the video:** the verbatim rule's difference is -0.015 (the study printed
  -0.01); the pinned list's, for Haiku, +0.005 (the study, +0.01); Haiku's cost per wake on OpenRouter $0.0020 (the
  study, $0.0027, a figure not traced). Bootstrap intervals here are seeded, paired over items, 10,000 resamples, and
  can differ from the study's in the second decimal (the conclusion arm: +0.21 to +0.62 here, +0.21 to +0.64 there).

## What cannot be recounted here

The classification itself (which class and seam each case got) was made by models from the private record: six
sweeps wrote 271 candidates and a larger model merged them into these 193 rows; by its own estimate a second coder
would move about one row in five between neighbouring classes. The five cases read in depth (prompt sizes of 24,000;
27,300 against 27,700; 19,000 against 44,000 tokens), the three clear size cases, the label agreement (95 of 96; the
grader 0.90 on 60 held-out checks) and the file that was not loaded for 16 days come from the private study's notes. The code refusal's one live firing
(2026-12-07: a second worker stopped at its first step on a job a worker already had) is in the private task record.
`CHECKED.md` in the repository's root says who checked those.
