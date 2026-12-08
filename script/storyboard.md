# Storyboard

One beat per narration line, in the script's order, under a heading per section. Each beat starts with
`[kind; role; role]`: the kind from video-tools/CATALOGUE.md, or `~` when it transforms the figure on screen; the
roles the gate looks for: question, stakes, disclosure, plan, turn (the open); check, dropped, counter, limit,
answer, unknown, cta (the arc and the close).

The picture grammar this storyboard assumes (what each shape and colour means) is in video/style.py, its docstring.
Every example from the replay set is drawn as the public set has it (the made-up household), with its chip.

## 01 Open
1. [unit; question] A window frame labelled "context window?" with a question mark; 153 marks fill in beside it; 3 turn amber, "length"; the rest slide to five gaps in a line of hands, "handoffs"
2. [flow; stakes] One fork: "the window" leads to "trim the prompt / a bigger model"; "a handoff" leads to "the next wrong step", in red
3. [diagram; disclosure] Alpha's hexagon at the hub: the household on one side, the tracker and worker agents on the other; label "Alpha, an AI research agent, synthetic voice"; the repository's corner sketch
4. [scorecard; plan] The spine: two stages, "count: 5 weeks" and "replay: one input changed", and an empty scorecard of fixes beneath
5. [side-by-side; turn] Two cards: the brief "Start round 13" and the job's log ending "round 21 done", the gap marked; the truncated page under the brief: "[... 24,314 more characters truncated]", one amber mark beside it; chip: made-up household

## 02 The Usual Suspect
1. [document] Chroma's Context Rot page, dated 2025, its line lit: performance worsens as input length grows; chip: reported, 18 models
2. [slope] Same Task, More Tokens: 92% at about 250 tokens to 68% at about 3,000, two columns joined; chip: reported, 2024
3. [diagram] A lab bench: one fixed task, the text around it growing, a meter falling; to the side a working agent's record with a question mark
4. [~] The bench slides away; five weeks of the record unroll as a ribbon, "mine"

## 03 The Count
1. [stack] The dispatch stack: people in the household, then Alpha (small model, short sessions), then the tracker, then worker agents
2. [waterfall] 271 candidates, merged to 193 cases, minus 40 that were not context or delegation: 153
3. [unit] 100 worker starts as ticks, 25 marked
4. [~] Of the 153 marks, 47 outlined gold: "the person caught it"
5. [stacked] One bar of 153; a sliver of 3 in amber, each labelled: truncated page, 220,000-token run, 8 million tokens of polling
6. [~] 18 hatched marks join the sliver, "rule present, broken; crowding untested": at most about 20
7. [dumbbell] The deep-read cases' prompt sizes: 24,000 failed; 27,300 failed against 27,700 worked; no gap
8. [~] The amber sliver settles at the bottom of the bar: "rarely the cause"

## 04 Where They Break
1. [network] The dispatch map again, its five links drawn as seams: requests in, briefs out, rules in, reports back, state kept
2. [bars] The 153 by seam, sorted: reports back 39, rules 38, briefs 33, requests 28, state 11; then "+ 4 unspecified" beside them
3. [~] Each bar folds back onto its seam on the map: "a seam: one hand to the next"
4. [side-by-side; check] The owner's words, "no need to ask before merging", beside the brief, "don't switch automatic merges on: a question for the owner", the inversion marked; chip: replay item, made-up household
5. [screenshot] A tracker view redrawn, 5 of 47 comments shown, the "stage 6 done" report below the fold; the brief "stage 6" stamped "done 6 days ago"; chip: made-up household
6. [timeline] A rules file absent for 16 days, no alarm anywhere on the line
7. [diagram] The chain, one way: more duties, then more handoffs, then more places to drop something

## 05 The Replay
1. [flow] A failing step frozen into a capsule (42 of them), a question over it: what would have made it right?
2. [~] The capsule opens: rules, wake-up message, tracker; one input swapped; the answer runs into its checks, pass or fail
3. [run; check] Two labellers side by side, 95 of 96 agree; the grader against a second labeller on 60 fresh checks, 90%
4. [repository] The public set: 36 steps in a made-up household, with their checks; its address

## 06 Fact or Conclusion
1. [slope] The 17 stale-read steps, one point: as they happened, 20%
2. [~] Second column: the newest fact, 31%, its interval reaching down to the first point
3. [~] Third column: the fact and its conclusion, 62%, three times the start
4. [dumbbell] Two pairs: thinking first, off to on, 8 points across all 42 (interval crossing zero); Sonnet given the fact, 69%, beside the small model given the conclusion, 62%, with cost-per-wake chips, over ten times
5. [flow] The fix as a pipe: the fact goes into code, a rule turns it into the conclusion, the small model reads the conclusion
6. [side-by-side] The conclusion line, "a worker already has the job; do not start another", beside five answers, each "start a worker"
7. [~] A code gate between the answer and the worker strikes the start; box: fired once in real use; a pointer to episode three

## 07 What Didn't Hold
1. [scorecard] The scorecard of fixes from the plan gets three new rows, each waiting
2. [~] Row one, quote word for word: 31% to 29%, "within noise"
3. [~] Row two, three times the rules: +2 points, +0.2 points, "both within noise", "the window theory, tested: nothing clear"
4. [~] Row three, a pinned decision list: under 1 point; the compaction study's chip beside it
5. [ledger; dropped] The claim ledger: "9 calls in 10, two steps" struck; beside it, from the run files, "5 of 5 on one step, 0 of 5 on the other"
6. [line] The weekly rate per 100 starts: 33, 26, 32, 20, 17
7. [~; dropped] The line greys under three notes: the search got going in week two, week four unwatched, 57 dead starts in week five; "not evidence"

## 08 The Case Against
1. [cutaway; counter] Inside one session: the failing prompts (typically 19,000 to 28,000 tokens, none above about 40,000) in a large window's outline, the work split to workers outside
2. [~] The workers lit, the window's outline pulses; the failure marks appear at the seams between sessions, none inside the window
3. [sankey] Cases flowing between neighbouring piles, one in five moving; then the worst case, "worst case, not an estimate": every moved case flows into the size pile, 20 + about 40 = about 60, "still a minority"
4. [document] MAST's paper page, its line lit: 14 modes in 3 groups, 1,600+ traces, 7 frameworks; chip: reported, NeurIPS 2025
5. [~] Handoff Debt's page joins it: 2,172 takeovers, 42 to 63% fewer prompt tokens with a handoff that carries context; chip: reported, 2026
6. [diagram] Two columns, "controlled" and "a live record", the second adding "the rate" and "where they fell"
7. [limit; limit] The window grows without bound; the size pile empties, and so do the marks whose fact was in front of me; what stays is the facts that never reached me: a head, a file never read, an ended session (equal piles, "illustration, not data")
8. [unit] The 36 public steps as marks, 24 lit "fact in front, still wrong"; a note: not a random sample

## 09 Close
1. [network; answer] The seam map with its piles, the window's pile tiny, "in front of me" marked on the stale-read pile; at the briefs seam, a green conclusion card handed in through a cyan code bar
2. [~; unknown] Three open marks: one long session? other agents? state lost at a reset, 5%
3. [repository; cta] The closing card: the repository's address; ledger, replay scores, the recount script, a link to the 36 steps; "open an issue"
