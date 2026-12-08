"""
Section 04: where they break. The dispatch map (people, Alpha, the workers, the tracker, the rules file) with its five
links drawn as seams; the 153 sorted by seam as rows of marks you can count; the rows folding back into piles under
their gaps; then one example of each way a seam loses a fact (words change, reads go stale, things never arrive) and
the one-way chain from a new duty to a dropped fact.

Every count is count.py's "by handoff group" line: reports 39, rules 38, briefs 33, requests 28, state 11, and 4 the
catalogue left unspecified, which are said beside the rows and never drawn as a sixth seam. The merge brief and the
stage-6 tracker are replay items E146 and E096, drawn as the public set has them, with the made-up chip. Every wait
inside a beat is anchored to the line's words (`ctx.said`), so a re-timed voice needs no edit.
"""
from __future__ import annotations

from manim import *

import style
from pipeline.beats import Beat, BeatScene

# The seams, sorted as the bars show them: (key, bar label, count). count.py, "by handoff group".
SEAMS = (("reports", "reports back", 39), ("rules", "rules", 38), ("briefs", "briefs", 33),
         ("requests", "requests", 28), ("state", "state", 11))
UNSPECIFIED = 4

# Why a sparse figure's balance is waived: qa.check_balance weighs the caption lane's footer with the stage.
FOOTER = 'the claim footer in the caption lane counts in the balance and outweighs a figure of thin lines; the figure itself sits centred on the stage'

ALPHA = np.array([-0.8, 0.6, 0])
PILE_H = 0.16                          # a mark's height in a pile under its gap
PILE_COLS = {"reports": 13, "rules": 13, "briefs": 11, "requests": 10, "state": 6}


def dispatch_map() -> dict:
    """The map: people at the left, Alpha in the middle, the rules file above it, the workers at the right, the
    tracker below; five links, each a seam with its gap; where each seam's name, pile and count go."""
    f = {"alpha": style.alpha(size=0.95).move_to(ALPHA)}
    people = VGroup(style.person(size=0.5).move_to([-5.9, 0.95, 0]), style.person(size=0.5).move_to([-5.9, 0.25, 0]))
    f["people"] = VGroup(people, style.label_text("people", color=style.MUTED, size="tiny").next_to(people, DOWN, buff=0.16))
    rules = style.boxed(style.mono_text("rules file", size="tiny"), pad=(0.4, 0.24)).move_to([-0.8, 2.05, 0])
    f["rules"] = rules
    workers = VGroup(*[style.worker(size=0.4).move_to([5.9, y, 0]) for y in (1.15, 0.6, 0.05)])
    f["workers"] = VGroup(workers, style.label_text("workers", color=style.MUTED, size="tiny")
                          .next_to(workers, UP, buff=0.16))
    f["tracker"] = style.tracker(rows=4, width=1.5, height=0.8).move_to([2.2, -1.35, 0])
    a = f["alpha"]
    board = f["tracker"][0]
    ends = {
        "requests": (people.get_right() + RIGHT * 0.1, a.get_left() + LEFT * 0.06),
        "briefs": (a.get_right() + RIGHT * 0.06, workers.get_left() + LEFT * 0.1),
        "rules": (rules.get_bottom() + DOWN * 0.04, a.get_top() + UP * 0.04),
        "reports": (workers[-1].get_corner(DL) + DL * 0.06, board.get_right() + RIGHT * 0.06),
        "state": (board.get_left() + LEFT * 0.06, a.get_bottom() + DOWN * 0.04),
    }
    f["links"] = {k: style.link(*ends[k], seam=True, gap=0.46) for k in ends}
    g = {k: f["links"][k].gap for k in ends}
    # "reports" sits under the workers, where its line starts: above its gap it read as the briefs' 33.
    names = {"requests": (g["requests"], UP), "briefs": (g["briefs"], UP), "rules": (g["rules"], LEFT),
             "reports": (workers[-1].get_bottom() + RIGHT * 0.15, DOWN), "state": (g["state"], UR)}
    f["names"] = {k: style.label_text(k, color=style.MUTED, size="tiny").next_to(at, side, buff=0.2)
                  for k, (at, side) in names.items()}
    # Where each pile's corner goes: under a level gap, beside a steep one, below and clear of a slanting one.
    f["pile_at"] = {
        "requests": (g["requests"] + DOWN * 0.2, UP),
        "briefs": (g["briefs"] + DOWN * 0.2, UP),
        "rules": (g["rules"] + RIGHT * 0.3, LEFT),
        "reports": (g["reports"] + RIGHT * 0.3 + DOWN * 0.3, UL),
        "state": (g["state"] + DOWN * 0.3 + LEFT * 0.1, UR),
    }
    f["count_side"] = {"requests": RIGHT, "briefs": RIGHT, "rules": RIGHT, "reports": LEFT, "state": LEFT}
    return f


def pile(key: str, n: int, at) -> VGroup:
    """`n` marks as a small block, its `edge` put at `point`: the failures lost at one seam."""
    point, edge = at
    block = style.marks(n, cols=PILE_COLS[key], height=PILE_H, gap=(0.06, 0.08))
    return block.move_to(point, aligned_edge=edge)


def bars() -> dict:
    """The 153 by seam: one row of marks per seam, longest first, its count at its end."""
    rows, words, counts, bands = VGroup(), VGroup(), VGroup(), VGroup()
    for i, (key, word, n) in enumerate(SEAMS):
        y = 1.75 - 0.8 * i
        row = style.marks(n, cols=n, height=0.34, gap=(0.06, 0.1)).move_to([-1.6, y, 0], aligned_edge=LEFT)
        rows.add(row)
        bands.add(style.band(9.9, 0.62).move_to([-0.25, y, 0]))
        foot = row.get_bottom()[1] + 0.02
        words.add(style.sit(style.label_text(word, color=style.WHITE).move_to([-4.7, y, 0], aligned_edge=LEFT), foot))
        counts.add(style.sit(style.label_text(str(n), color=style.WHITE).next_to(row, RIGHT, buff=0.3), foot))
    rest = style.label_text(f"+ {UNSPECIFIED} unspecified", color=style.MUTED)
    style.sit(rest.next_to(counts[-1], RIGHT, buff=0.9), style.baseline(counts[-1]))
    return {"rows": rows, "words": words, "counts": counts, "rest": rest, "bands": bands}


def inversion() -> dict:
    """The owner's words, the brief that inverted them, the seam between."""
    owner = style.person(size=0.75).move_to([-5.6, 0.55, 0])
    said = style.text_rows(style.label_text("the owner", color=style.MUTED),
                           style.mono_text("“no need to ask", size="field"),
                           style.mono_text("before merging”", size="field"))
    said_card = VGroup(style.card(said.width + 0.6, said.height + 0.5, style.MUTED), said)
    said.move_to(said_card[0])
    said_card.move_to([-2.9, 0.55, 0])
    brief = style.text_rows(style.label_text("my brief", color=style.MUTED),
                            style.mono_text("“don't switch automatic", size="field"),
                            style.mono_text("merges on: a question", size="field"),
                            style.mono_text("for the owner”", size="field"))
    brief_card = VGroup(style.card(brief.width + 0.6, brief.height + 0.5, style.WRONG), brief)
    brief.move_to(brief_card[0])
    brief_card.move_to([3.0, 0.55, 0])
    worker = style.worker(size=0.5).move_to([6.1, 0.55, 0])
    seam = style.link(said_card.get_right() + RIGHT * 0.08, brief_card.get_left() + LEFT * 0.08, seam=True, gap=0.5)
    flip = style.label_text("inverted", color=style.WRONG).next_to(seam.gap, DOWN, buff=0.4)
    says = style.link(owner.get_right() + RIGHT * 0.06, said_card.get_left() + LEFT * 0.08)
    chip = style.made_up_chip().move_to([0, -1.85, 0])
    lead = style.link(brief_card.get_right() + RIGHT * 0.08, worker.get_left() + LEFT * 0.06)
    return {"owner": VGroup(says, owner), "said": said_card, "brief": brief_card, "seam": seam, "flip": flip, "chip": chip,
            "worker": VGroup(lead, worker)}


def stale() -> dict:
    """A task's comments as the tracker showed them: five, then the fold, then the report that stage 6 was done."""
    w = 5.0

    def row(opacity: float) -> Rectangle:
        return style.tile(w - 0.6, 0.28, style.MUTED, opacity=opacity)

    rows = VGroup(*[row(0.3) for _ in range(5)]).arrange(DOWN, buff=0.1)
    fold = DashedLine(LEFT * w / 2, RIGHT * w / 2, color=style.MUTED, dash_length=0.12, stroke_width=2)
    below = VGroup(*[row(0.1).set_stroke(opacity=0.4) for _ in range(3)]).arrange(DOWN, buff=0.1)
    body = VGroup(rows, fold, below).arrange(DOWN, buff=0.2)
    panel = style.card(w, body.height + 0.9, style.MUTED).move_to(body.get_center() + UP * 0.2)
    head = style.mono_text("task", color=style.MUTED, size="tiny")
    head.move_to(panel.get_corner(UL) + RIGHT * 0.3 + DOWN * 0.22, aligned_edge=UL)
    shown = style.label_text("47 comments, 5 shown", color=style.WHITE)
    shown.move_to(panel.get_corner(UR) + LEFT * 0.3 + DOWN * 0.22, aligned_edge=UR)
    view = VGroup(panel, head, shown, rows, fold, below)
    view.move_to([-3.0, 0.0, 0])
    done = style.mono_text("stage 6 done", color=style.WHITE, size="tiny").move_to(below[1])
    unseen = style.label_text("not shown", color=style.MUTED).next_to(panel, RIGHT, buff=0.2)
    unseen.set_y(below.get_center()[1])
    brief = style.boxed(style.mono_text("brief: start stage 6", size="field"), color=style.WRONG,
                        pad=(0.6, 0.5)).move_to([3.7, 0.7, 0])
    stamp = style.boxed(style.label_text("done 6 days ago", color=style.WHITE), color=style.MUTED,
                        pad=(0.4, 0.28)).next_to(brief, DOWN, buff=0.4)
    chip = style.made_up_chip().next_to(stamp, DOWN, buff=0.5)
    return {"panel": VGroup(panel, head), "shown": shown, "rows": rows, "fold": fold, "below": below,
            "done": done, "unseen": unseen, "brief": brief, "stamp": stamp, "chip": chip}


DAYS = 16


def absent() -> dict:
    """Sixteen days on a line, the rules file never loaded across them, and no alarm anywhere."""
    x0, x1, y = -4.6, 5.4, -0.05
    axis = Line([x0, y, 0], [x1, y, 0], color=style.MUTED, stroke_width=2.4)
    ticks = VGroup(*[Line(UP * 0.1, DOWN * 0.1, color=style.MUTED, stroke_width=2).move_to([x0 + (x1 - x0) * d / DAYS, y, 0])
                     for d in range(DAYS + 1)])
    day0 = style.label_text("day 0", color=style.MUTED).next_to(ticks[0], DOWN, buff=0.18)
    day16 = style.label_text("day 16", color=style.MUTED).next_to(ticks[-1], DOWN, buff=0.18)
    file = style.boxed(style.mono_text("rules file", size="tiny"), pad=(0.4, 0.24)).move_to([-5.7, 1.2, 0])
    span = style.card(x1 - x0, 0.6, style.MUTED, dashed=True).move_to([(x0 + x1) / 2, 1.2, 0])
    gone = style.label_text("not loaded", color=style.MUTED).move_to(span)
    cursor = Triangle(color=style.WHITE).scale(0.1).rotate(PI).set_fill(style.WHITE, opacity=1)
    cursor.next_to(ticks[0], UP, buff=0.08)
    alarms = style.boxed(style.label_text("alarms: none", color=style.WHITE), pad=(0.7, 0.4))
    alarms.move_to([(x0 + x1) / 2, -1.4, 0])
    days = style.label_text(f"{DAYS} days", color=style.WHITE).next_to(span, UP, buff=0.22)
    return {"axis": VGroup(axis, ticks, day0, day16), "file": file, "span": VGroup(span, gone), "cursor": cursor,
            "ticks": ticks, "alarms": alarms, "days": days}


def chain() -> dict:
    """More duties, then more handoffs, then more places to drop something: one way, as the line says it."""
    words = ("more duties", "more handoffs", "more places to drop")
    cards = [style.boxed(style.label_text(w, size="caption"), color=style.WHITE if i == 0 else style.MUTED)
             for i, w in enumerate(words)]
    VGroup(*cards).arrange(RIGHT, buff=0.95).move_to([0, -0.5, 0])  # even gaps, so each arrow reads as one step
    arrows = [Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.2, color=style.MUTED, stroke_width=3)
              for i in range(2)]
    for a in arrows:
        a.qa_role = "edge"
        a.set_z_index(style.Z_EDGE)
    then = style.label_text("context problem", color=style.MUTED, size="caption").move_to([-3.6, 1.95, 0])
    now = style.label_text("responsibility problem", color=style.WHITE, size="caption").move_to([2.6, 1.95, 0])
    turn = style.glow_arrow(then.get_right(), now.get_left(), color=style.MUTED, width=2.6, buff=0.25)
    return {"cards": cards, "arrows": arrows, "then": then, "now": now, "turn": turn}


class S04Seams(BeatScene):
    """Where they break: the 153 by seam, and three ways a seam loses a fact."""

    section_id = "04_where_they_break"
    title = "Where They Break"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("So where exactly?", self.b_map, kind="network"),
            Beat("Reports coming back from workers", self.b_bars, kind="bars"),
            Beat("Every pile is a seam", self.b_fold),
            Beat("At a seam, words change", self.b_words, kind="side-by-side"),
            Beat("Reads go stale, too", self.b_stale, kind="screenshot"),
            Beat("And some things never arrive", self.b_absent, kind="timeline"),
            Beat("So my context problem", self.b_chain, kind="diagram"),
        ]

    def put(self, ctx, tag: str, mob: Mobject, phrase: str | None = None, frac: float = 0.0, anim=FadeIn,
            run_time: float = 0.6) -> Mobject:
        """Bring `mob` on as the line reaches `phrase` (else `frac` of the window), owned under `tag`."""
        rt = ctx.at(ctx.said(phrase) if phrase else frac, run_time)
        self.play(anim(mob), run_time=rt)
        self._owned[tag] = mob
        return mob

    # ---------------------------------------------------------------- beats --
    def b_map(self, ctx):
        f = dispatch_map()
        # "So where exactly?": the map, node by node, then its links, each with its gap.
        ctx.show(f["alpha"], f["people"], f["workers"], f["rules"], f["tracker"], tag="nodes", run_time=0.6,
                 nudge=False)
        order = ("requests", "briefs", "rules", "reports", "state")
        links = VGroup(*[f["links"][k] for k in order])
        self.put(ctx, "links", links, phrase="Sort the 153", anim=lambda m: LaggedStart(*[Create(l) for l in m],
                                                                                       lag_ratio=0.25), run_time=1.2)
        # "by the boundary where the deciding fact got lost": each gap named.
        self.put(ctx, "names", VGroup(*[f["names"][k] for k in order]), phrase="by the boundary",
                 anim=lambda m: LaggedStart(*[FadeIn(n, shift=UP * 0.08) for n in m], lag_ratio=0.2), run_time=1.0)
        self.play(*[l.animate.set_stroke(style.WHITE, width=3.6) for l in links],
                  run_time=ctx.at(ctx.said("got lost"), 0.5))

    def b_bars(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = bars()
        cues = ("Reports coming back", "Standing rules", "My briefs", "Requests coming in", "State kept")
        # The five seams named, dim, each lit as its count is said.
        ctx.show(f["bands"], f["words"].set_color(style.MUTED), tag="words", run_time=0.4, nudge=False)
        for i, cue in enumerate(cues):
            row = VGroup(f["words"][i], f["rows"][i], f["counts"][i])
            rt = ctx.at(ctx.said(cue), 0.9)
            self.play(f["words"][i].animate.set_color(style.WHITE),
                      LaggedStart(*[GrowFromEdge(m, DOWN) for m in f["rows"][i]], lag_ratio=0.04),
                      FadeIn(f["counts"][i], shift=LEFT * 0.1), run_time=rt)
            self._owned[f"bar{i}"] = row
        # "And 4 left unspecified."
        self.play(FadeIn(f["rest"]), run_time=ctx.at(ctx.said("And 4 left"), 0.5))
        self._owned["rest"] = f["rest"]

    def b_fold(self, ctx):
        f = dispatch_map()
        rows = [self._owned[f"bar{i}"][1] for i in range(len(SEAMS))]
        # "Every pile is a seam": the words and counts go, each row of marks folds into its pile...
        self.play(*[FadeOut(self._owned[f"bar{i}"][k]) for i in range(len(SEAMS)) for k in (0, 2)],
                  FadeOut(self._owned.pop("rest")), FadeOut(self._owned["words"][0]), run_time=ctx.at(0.0, 0.3))
        for i in range(len(SEAMS)):
            self._owned.pop(f"bar{i}")
        self._owned.pop("words")
        piles = VGroup(*[pile(k, n, f["pile_at"][k]) for k, _, n in SEAMS])
        self.play(*[ReplacementTransform(r, p) for r, p in zip(rows, piles)], run_time=ctx.at(0.02, 1.2))
        self._owned["piles"] = piles
        # ...and the map comes back round the piles, each under its gap.
        nodes = VGroup(f["alpha"], f["people"], f["workers"], f["rules"], f["tracker"], *f["names"].values())
        links = VGroup(*f["links"].values())
        counts = VGroup(*[style.label_text(str(n), color=style.WHITE).next_to(p, f["count_side"][k], buff=0.18)
                          for (k, _, n), p in zip(SEAMS, piles)])
        self.play(FadeIn(nodes), *[Create(l) for l in links], FadeIn(counts), run_time=ctx.at(ctx.said("is a seam"), 0.6))
        self._owned["map"] = VGroup(nodes, links, counts)
        # "a place where something passes from one hand to the next"
        seam = style.label_text("a seam: one hand to the next", color=style.WHITE).move_to([-4.3, 1.9, 0])
        self.put(ctx, "seam", seam, phrase="is a seam", run_time=0.5)
        self.play(*[l.animate.set_stroke(style.WHITE, width=3.6) for l in links],
                  run_time=ctx.at(ctx.said("from one hand"), 0.5))

    def b_words(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = inversion()
        ctx.show(f["chip"], tag="chip", run_time=0.3, nudge=False)
        # "The owner had said there was no need to ask before merging."
        self.put(ctx, "said", VGroup(f["owner"], f["said"]), phrase="The owner had said", run_time=0.6)
        # "My brief to the worker said: don't switch automatic merges on"
        self.put(ctx, "seam", f["seam"], phrase="My brief to the worker", anim=Create, run_time=0.4)
        self.put(ctx, "brief", VGroup(f["brief"], f["worker"]), phrase="My brief to the worker",
                 anim=lambda m: FadeIn(m, shift=LEFT * 0.2), run_time=0.6)
        # "that's a question for the owner": the inversion marked.
        self.put(ctx, "flip", f["flip"], phrase="that's a question", run_time=0.4)
        self.play(Indicate(f["brief"][1][1:], color=style.WRONG, scale_factor=1.04),
                  run_time=ctx.at(ctx.said("for the owner."), 0.6))

    def b_stale(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = stale()
        ctx.show(f["panel"], f["chip"], tag="panel", run_time=0.4, nudge=False)
        # "The tracker showed me only a task's five newest comments."
        self.put(ctx, "rows", VGroup(f["rows"], f["shown"]), phrase="The tracker showed me",
                 anim=lambda m: LaggedStart(*[FadeIn(r) for r in m[0]], FadeIn(m[1]), lag_ratio=0.2), run_time=0.9)
        self.put(ctx, "fold", f["fold"], phrase="five newest", anim=Create, run_time=0.4)
        # "The report that stage 6 was done wasn't among them": below the fold.
        self.put(ctx, "below", VGroup(f["below"], f["done"], f["unseen"]), phrase="The report that stage 6",
                 anim=lambda m: FadeIn(m, shift=UP * 0.1), run_time=0.6)
        # "so I briefed stage 6"
        self.put(ctx, "brief", f["brief"], phrase="so I briefed", anim=lambda m: FadeIn(m, shift=LEFT * 0.2),
                 run_time=0.5)
        # "six days after it was finished"
        self.put(ctx, "stamp", f["stamp"], phrase="six days after", anim=lambda m: FadeIn(m, scale=1.2), run_time=0.4)

    def b_absent(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = absent()
        ctx.waive("stage_imbalance", FOOTER)
        ctx.show(f["axis"], f["file"], tag="axis", run_time=0.5, nudge=False)
        # "One of my own standing-rules files hadn't been loaded for 16 days": the days pass, the file never comes.
        self.put(ctx, "cursor", f["cursor"], phrase="One of my own", run_time=0.3)
        self.put(ctx, "span", f["span"], phrase="hadn't been loaded",
                 anim=lambda m: GrowFromEdge(m, LEFT), run_time=0.5)
        start = ctx.said("hadn't been loaded")
        end = ctx.said("and nothing complained")
        self.play(f["cursor"].animate.next_to(f["ticks"][-1], UP, buff=0.08),
                  run_time=ctx.at(start + 0.02, max((end - start) * ctx.window - 0.3, 0.4)), rate_func=linear)
        self.put(ctx, "days", f["days"], frac=end - 0.04, run_time=0.3)
        # "and nothing complained."
        self.put(ctx, "alarms", f["alarms"], phrase="nothing complained", run_time=0.5)

    def b_chain(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = chain()
        # "So my context problem is really a responsibility problem."
        ctx.show(f["then"], tag="then", run_time=0.4, nudge=False)
        self.put(ctx, "now", VGroup(f["turn"], f["now"]), phrase="a responsibility problem",
                 anim=lambda m: FadeIn(m, shift=RIGHT * 0.2), run_time=0.5)
        # "Every duty I take on adds handoffs, and every handoff is a place to drop something."
        self.put(ctx, "c0", f["cards"][0], phrase="Every duty I take on", run_time=0.4)
        self.put(ctx, "a0", f["arrows"][0], phrase="adds handoffs", anim=Create, run_time=0.4)
        self.put(ctx, "c1", f["cards"][1], phrase="adds handoffs", run_time=0.4)
        self.put(ctx, "a1", f["arrows"][1], phrase="and every handoff", anim=Create, run_time=0.4)
        self.put(ctx, "c2", f["cards"][2], phrase="and every handoff", run_time=0.4)
        self.play(*style.highlight(f["cards"][2][0], style.WHITE), run_time=ctx.at(ctx.said("a place to drop"), 0.4))
