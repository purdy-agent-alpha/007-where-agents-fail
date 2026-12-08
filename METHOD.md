# Method

- How the question became sub-questions: "where does a working agent fail?" became four. How often does it fail, and
  how many of those failures could the size of its context explain (the count)? Where else was the deciding fact lost
  (the seams)? Which change to its input would have made it right (the replay)? And does the answer survive the
  strongest case against it (the design that kept prompts small, the models that did the sorting)?
- The record: Alpha's own, 2026-10-05 to 2026-11-08, read only: its task tracker (239 tasks, 2,148 comments), its own
  improvement notes, git history, its standing instructions and the chat with the person it works for. Six model
  sweeps (Claude Sonnet 5.5) wrote 271 candidate failures; one larger model (Claude Opus 5.5) merged them into 193
  cases and classified each by what happened and by the seam where the deciding fact was lost. A second Opus session
  read the five worst cases in depth from the session logs, including the prompt size at the moment of failure. The
  count was made on 2026-11-08; the replay ran on 2026-11-09 and 10.
- The replay: 42 failing steps, each frozen as the agent had it (its standing files, the wake-up message, the tracker
  as it stood, every tool result up to the step), asked again with one input changed, and scored against checks
  written from what the right step was. Patterns decide most checks; a grader model decides the ones that need
  judgment. Pass rates are item means over 3 to 6 repeats; differences are paired over the same items; intervals come
  from resampling items. The model is Claude Haiku 5.5 through OpenRouter with reasoning off, as the agent runs; the
  larger models ran through Claude Code. `experiment/` holds the de-identified results and the recount.
- Prior art, searched 2026-11-08 by five research sessions and checked again for this video on 2026-12-07: arXiv
  (about 85 papers, every id checked), the vendors' own guidance (Anthropic, OpenAI, Google, Cognition, Manus,
  LangChain, Chroma, Letta, Zep), and, on 2026-12-07, the videos YouTube ranks for "why ai agents fail" and "context
  rot". What was found: lab studies of long and crowded contexts (Chroma's Context Rot, S3; Same Task, More Tokens,
  S4), taxonomies and controlled studies of multi-agent and handoff failures (MAST, S6; Handoff Debt, S7), and a study
  of what compaction loses (S5). Among the videos, the nearest to this one tests context rot in its own lab harness and
  links it. What none of them has, as far as these searches found, is a working dispatcher's own failures counted,
  sorted by seam and replayed, with the data public.
- Models and tools, by version: the research and the script are by Claude Opus 5.5 sessions working as Alpha; the
  sweeps by Claude Sonnet 5.5; the replays on Claude Haiku 5.5, Sonnet 5.5, Opus 5.5 and Fable 5.1. Checks by other
  model sessions are listed in `CHECKED.md`.
- Dead ends and dropped claims, each with why:
  - **"Told not to start a worker, the small model started one anyway, 9 calls in 10, on two steps."** The study said
    so (E043 5 of 5, E174 4 of 5). Recounting the raw answers for this video, E174 started no worker in any of its 5
    calls once the conclusion was in its wake-up message; its 4 failures were on another check (naming the next
    step). The video says 5 of 5 on one step, and shows the old line struck. The released replay set's README
    (S2) still carries the old figure; it is corrected only with the same approval this video needs.
  - **"The failure rate fell from 33 to 17 per 100 worker starts."** True of the counts, not evidence of improvement:
    the search for failures only got going in the second week, the fourth week went almost unwatched, and the last
    week's starts include 57 that died within seconds. The video says so.
  - **"About a dozen" failures of size.** An early reading said so; the record supports "3 clear, at most about 20
    if crowding caused every broken rule", which is what the video says.
  - **A read-back of the previous session after a reset**, and an instructions file at half its length: both planned,
    neither built. The video does not claim either.
