# Thinking before the script

Written before the script, and kept beside it. Each part is at least 60 words; the gate reads the three headings.

## First principles

An agent acts wrongly for one of two reasons. Either the fact that decides the step was in front of it and it did not
use it, or the fact never reached it intact. The first is where context size can bite: a long or crowded prompt hides
a fact that is there (the lab literature on "context rot" measures this). The second has nothing to do with size: the
fact was summarised on the way in, sat in a session that was reset, was read before it changed, was in a report that
never landed, or was in a rules file that never loaded. Size makes the first more likely; every handoff makes the
second more likely. So which dominates depends on the shape of the system, and it can be measured: take every failure
in a working agent's record, ask for each whether the deciding fact was in its context, and where it was lost. Then,
for a sample, freeze the step, change one input (the fact, the fact with its conclusion, a rule) and score the answer
again. A cause is believed only when changing it changes the answer.

## In the limit

Push the trend the question rests on, ever larger windows with ever better attention, to its limit: an agent that
reads any amount of text and uses every fact in it perfectly. Every failure of size, crowding or position is gone.
What is left is the second kind: a fact that is in no window at all when the step is taken, because it is still in a
person's head, in a report not yet written, in another session, or in a file the agent was never pointed to. Those
failures grow with the number of duties and handoffs, not with the number of tokens. So the limit says a bigger window
buys less and less, and what an agent that takes on more needs is plumbing: the newest state carried across each
seam, and the conclusions a rule can compute handed over already computed. If my own count shows most failures at
the seams now, the limit says that share will only grow.

## The strongest counterargument

The agent studied here was built to dodge context rot: short sessions of around 24,000 tokens, work split across
worker agents, rules loaded on demand. Of course size was rarely the cause; the design took it out. The handoffs
are where the failures went because the design made so many of them. So the finding says nothing about agents
that run one long session, and "it's the handoffs, not the window" may be an artefact of this architecture. Worse,
the classification was done by models, and a second coder would move about one row in five between neighbouring
classes; a truncated tool output (the one clear length case) could be counted either way; and the small model failing
to use a fact that was in front of it (0.31 with the fact) might itself be a weakness in using context.

Answer: it partly holds, and the answer changes with it. The video says aloud that the prompts were small by design
and that this is the finding restated: the work is split to keep each window small, and the failures sit at the seams. That
is the shape most working agents now take (sub-agents, short sessions), so it is the case worth knowing. The
classifier's spread moves rows between neighbouring classes; even in the worst case, every moved row (about 40 of 193)
landing in "size" (three clear and about twenty at most including every broken rule), size would be about 60: still a
minority. The video says that bound aloud, marked as a worst case, not an estimate. And the replay tests the last point directly: tripling
the rules loaded each turn changed nothing, while handing over the conclusion tripled the pass rate on the same
prompts, so the gap is in turning a fact into an action, not in finding the fact. Whether it holds for a single
long-session agent is not settled here, and the close says so.
