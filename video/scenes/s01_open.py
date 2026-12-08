"""
Section 01: the open. The answer first: a context window with a question on it, 153 failure marks beside it, 3 of
them amber that drop into the window, the rest sliding into the gaps of a line of hands. Then the fork the answer
decides (trim the prompt or buy a bigger model; at a handoff neither does it); Alpha at the hub of its household,
tracker and workers; the plan as two stages over the empty scorecard of fixes; and the first turn, the round-13
brief beside the log that had reached round 21, the page cut short under it.

Every wait inside a beat is a place in its line (`ctx.said`), so a re-timed voice needs no edit.
"""
from __future__ import annotations

import numpy as np
from manim import *

import style
from pipeline import stage
from pipeline.beats import Beat, BeatScene

TOTAL = 153                     # failures of context or delegation (count.py)
AMBER = (40, 88, 131)           # three marks spread through the grid: the cases length clearly caused
# Under the five gaps: the seams' counts (count.py: 28, 33, 38, 39, 11), less three for the amber cases, whose seams
# the released ledger does not say; the piles carry no numbers. The 4 cases with no seam stay where they were.
PILES = (28, 32, 37, 38, 11)
CHAIN_Y = 1.62


def chain(xs, y: float = CHAIN_Y, size: float = 0.56) -> tuple[VGroup, VGroup]:
    """A line of hands: person, then Alpha and the workers it briefs in turn, joined by seams (links with gaps)."""
    kinds = ("person", "model", "worker", "model", "worker", "model")
    hands = VGroup()
    for kind, x in zip(kinds, xs):
        if kind == "person":
            h = style.person(size=size)
        elif kind == "model":
            h = style.alpha(size=size * 1.08, name="")
        else:
            h = style.worker(size=size * 0.82)
        hands.add(h.move_to(RIGHT * x + UP * y))
    seams = VGroup(*[style.link(a.get_right() + RIGHT * 0.1, b.get_left() + LEFT * 0.1, seam=True, gap=0.42)
                     for a, b in zip(hands, hands[1:])])
    return hands, seams


def pile_spots(n: int, top: np.ndarray, cols: int = 5, dx: float = 0.15, dy: float = 0.3) -> list[np.ndarray]:
    """Where `n` marks hang under a gap: rows of `cols`, from `top` downward, centred."""
    out = []
    for i in range(n):
        r, c = divmod(i, cols)
        out.append(top + RIGHT * (c - (cols - 1) / 2) * dx + DOWN * r * dy)
    return out


def mono_rows(*lines: str, color: str = style.WHITE) -> VGroup:
    return style.text_rows(*[style.mono_text(l, color=color) for l in lines])


class S01Open(BeatScene):
    """The open: the answer, what it decides, who is speaking, the plan, and the first case."""

    section_id = "01_open"
    title = "Open"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("When an AI agent fails, people blame", self.b_answer, kind="unit"),
            Beat("That matters, because the answer picks", self.b_fork, kind="flow"),
            Beat("I'm Alpha, an AI research agent", self.b_who, kind="diagram"),
            Beat("Here's how I found that", self.b_plan, kind="scorecard"),
            Beat("Take one wake-up", self.b_round, kind="side-by-side"),
        ]

    def _open(self) -> None:
        """Title and the first line's claim in their lanes in the first frame, so the picture starts at once."""
        self._title = stage.fit(style.title_text(self.title), stage.TITLE)
        self._claim = self._claims()[0]
        self._footer = stage.fit(style.claim_footer(*self._claim), stage.CAPTION, align=LEFT)
        self.add(self._title, self._footer)

    # ---------------------------------------------------------------- beats --
    def b_answer(self, ctx):
        win = style.window(4.2, 2.8, label=None, lines=7).move_to(UP * 0.2)
        ask = style.label_text("context window?", color=style.WINDOW).next_to(win, UP, buff=0.22)
        suspect = VGroup(win, ask)
        grid = style.marks(TOTAL, cols=17, height=0.26).move_to(RIGHT * 0.25 + UP * 0.1)
        # What the 153 are, on the frame: the line says "my own failures", the count is of context or delegation ones.
        count = style.text_rows(style.label_text(f"{TOTAL} failures", color=style.WHITE),
                                style.label_text("of context or", color=style.MUTED),
                                style.label_text("delegation", color=style.MUTED), buff=0.18)  # as the Short sets it
        count.next_to(grid, RIGHT, buff=0.45)
        xs = np.linspace(-3.2, 6.15, 6)
        hands, seams = chain(xs)
        handoffs = style.label_text("handoffs", color=style.WHITE).move_to(RIGHT * 1.48 + DOWN * 1.98)

        # "When an AI agent fails, people blame its context window." The window, centre stage, from the first frames.
        frame, rows = win[0], win[1]
        ctx.show(frame, ask, tag="window", anim=lambda m: FadeIn(m, scale=0.92), run_time=0.4, nudge=False)
        # Its lines are written in as the line is spoken: a context filling up.
        self.play(LaggedStart(*[Create(r) for r in rows], lag_ratio=0.25), run_time=ctx.at(0.04, 2.4))
        self._owned["window"] = VGroup(frame, rows, ask)
        # "Are they right?"
        self.play(Indicate(ask, color=style.WINDOW, scale_factor=1.15), run_time=ctx.at(ctx.said("Are they"), 0.7))
        # "I counted 153 of my own failures": the window steps aside, the marks fill in row by row.
        aside = LEFT * 5.15 + UP * 0.3
        c = frame.get_center()
        self.play(*[m.animate.scale(0.6, about_point=c).shift(aside - c) for m in (frame, rows)],
                  ask.animate.move_to(aside + UP * 1.2),
                  run_time=ctx.at(ctx.said("I counted"), 0.5))
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.08) for m in grid], lag_ratio=0.012),
                  FadeIn(count, shift=LEFT * 0.1), run_time=ctx.at(ctx.said("I counted") + 0.03, 1.3))
        self._owned["count"] = count
        # "Length clearly caused 3": three turn amber and drop into the window.
        amber = [grid[i] for i in AMBER]
        self.play(*[m.animate.set_fill(style.SIZE, opacity=1).set_stroke(style.SIZE, width=1.2).scale(1.25)
                    for m in amber], run_time=ctx.at(ctx.said("Length clearly"), 0.45))
        inside = [win[0].get_center() + RIGHT * (i - 1) * 0.34 + DOWN * 0.05 for i in range(3)]
        length = style.label_text("length: 3", color=style.SIZE).next_to(win[0], DOWN, buff=0.24)
        self.play(*[m.animate.scale(1.5).move_to(p) for m, p in zip(amber, inside)], FadeIn(length, shift=UP * 0.1),
                  rows.animate.set_stroke(opacity=0.2), run_time=ctx.at(ctx.said("Length clearly") + 0.06, 0.8))
        self._owned["length"] = VGroup(*amber, length)
        # "Most of the rest broke at handoffs": a line of hands, and the marks slide into the gaps between them.
        rest = [m for i, m in enumerate(grid) if i not in AMBER]
        moving, k = [], 0
        for seam, n in zip(seams, PILES):
            for p in pile_spots(n, seam.gap + DOWN * 0.48):
                moving.append((rest[k], p))
                k += 1
        stay = VGroup(*rest[k:])
        # The count steps out of the marks' way; the top rows leave first, clearing the strip the hands come into.
        self.play(FadeOut(count), run_time=ctx.at(ctx.said("Most of the rest"), 0.25))
        self.play(LaggedStart(*[m.animate.move_to(p) for m, p in moving], lag_ratio=0.006),
                  stay.animate.arrange(RIGHT, buff=0.06).move_to(RIGHT * 5.7 + DOWN * 1.6),
                  LaggedStart(*[FadeIn(h, scale=0.8) for h in hands], lag_ratio=0.12), Create(seams),
                  FadeIn(handoffs, shift=UP * 0.1), run_time=ctx.at(ctx.said("Most of the rest") + 0.02, 1.7))
        self._owned.pop("count")
        self.play(Indicate(handoffs, color=style.WHITE, scale_factor=1.12),
                  *[s.animate.set_stroke(style.WHITE, width=3.4) for s in seams],
                  run_time=ctx.at(ctx.said("handoffs"), 0.5))
        self._owned["hands"] = VGroup(hands, seams, VGroup(*[m for m, _ in moving]), stay, handoffs)

    def b_fork(self, ctx):
        ctx.clear_stage(run_time=0.35)
        top_y, low_y = 1.4, -0.8
        root = style.boxed(style.label_text("the cause", color=style.WHITE)).move_to(LEFT * 5.2 + UP * 0.3)
        win = style.window(1.4, 0.9, label=None, lines=3).move_to(LEFT * 2.4 + UP * top_y)
        win_word = style.label_text("the window", color=style.WINDOW).next_to(win, DOWN, buff=0.18)
        hands = VGroup(style.alpha(0.6, name="").move_to(LEFT * 3.0 + UP * low_y),
                       style.worker(0.48).move_to(LEFT * 1.75 + UP * low_y))
        seam = style.link(hands[0].get_right() + RIGHT * 0.08, hands[1].get_left() + LEFT * 0.08, seam=True, gap=0.3)
        seam.set_stroke(style.WHITE, width=3.4)
        hand_word = style.label_text("a handoff", color=style.WHITE).next_to(hands, DOWN, buff=0.18)
        legs = VGroup(style.glow_arrow(root.get_right(), win.get_left() + LEFT * 0.05, color=style.MUTED, width=2.6),
                      style.glow_arrow(root.get_right(), hands[0].get_left() + LEFT * 0.05, color=style.MUTED, width=2.6))

        def fix(words: str, y: float, x: float) -> VGroup:
            return style.boxed(style.label_text(words, color=style.WHITE), pad=(0.4, 0.3)).move_to(RIGHT * x + UP * y)

        trim_t, big_t = fix("trim the prompt", top_y, 1.35), fix("a bigger model", top_y, 4.75)
        trim_h, big_h = fix("trim the prompt", low_y, 1.35), fix("a bigger model", low_y, 4.75)
        to_t = style.glow_arrow(win.get_right(), trim_t.get_left(), color=style.WHITE, width=2.6)
        to_h = style.glow_arrow(hands[1].get_right(), trim_h.get_left(), color=style.WHITE, width=2.6)
        ticks = VGroup(style.tick(scale=1.1).next_to(trim_t, UP, buff=0.14),
                       style.tick(scale=1.1).next_to(big_t, UP, buff=0.14))
        unsure = style.label_text("may not help", color=style.MUTED).next_to(trim_h, DOWN, buff=0.16)
        rail = Rectangle(width=big_h[0].width, height=0.1).set_fill(style.PANEL_HI, opacity=1)
        rail.set_stroke(style.MUTED, width=1.2).next_to(big_h, DOWN, buff=0.14).align_to(big_h, LEFT)
        share = Rectangle(width=big_h[0].width * 0.4, height=0.1).set_fill(style.WHITE, opacity=0.9).set_stroke(width=0)
        share.move_to(rail).align_to(rail, LEFT)
        only = style.label_text("maybe only part", color=style.WHITE).next_to(rail, DOWN, buff=0.16)

        # "That matters, because the answer picks the fix." The cause, the two it can be, and the fixes on offer.
        ctx.show(root, win, win_word, hands, seam, hand_word, tag="fork", run_time=0.45, nudge=False)
        self.play(GrowArrow(legs[0][1]), FadeIn(legs[0][0]), GrowArrow(legs[1][1]), FadeIn(legs[1][0]),
                  run_time=ctx.at(ctx.said("because"), 0.5))
        self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.15) for f in (trim_t, big_t, trim_h, big_h)], lag_ratio=0.15),
                  run_time=ctx.at(ctx.said("picks the fix"), 0.8))
        self._owned["fixes"] = VGroup(legs, trim_t, big_t, trim_h, big_h)
        # "If it's the window, you trim the prompt or pay for a bigger model."
        self.play(Indicate(win_word, color=style.WINDOW, scale_factor=1.12), run_time=ctx.at(ctx.said("If it's the window"), 0.5))
        self.play(GrowArrow(to_t[1]), FadeIn(to_t[0]), Create(ticks[0]), run_time=ctx.at(ctx.said("you trim"), 0.5))
        self.play(Create(ticks[1]), Indicate(big_t[1], color=style.WHITE, scale_factor=1.08),
                  run_time=ctx.at(ctx.said("or pay for"), 0.5))
        self._owned["window"] = VGroup(to_t, ticks)
        # "If it's a handoff, trimming may not help, and a bigger model may fix only part of it." A hedge, not a
        # verdict: the trim box greys with its doubt under it, no strike.
        self.play(Indicate(hand_word, color=style.WHITE, scale_factor=1.12), GrowArrow(to_h[1]), FadeIn(to_h[0]),
                  run_time=ctx.at(ctx.said("If it's a handoff"), 0.5))
        self.play(FadeIn(unsure, shift=UP * 0.1), trim_h[1].animate.set_color(style.MUTED),
                  run_time=ctx.at(ctx.said("may not help"), 0.4))
        self.play(FadeIn(rail), FadeIn(only, shift=UP * 0.1), Indicate(big_h[1], color=style.WHITE, scale_factor=1.08),
                  run_time=ctx.at(ctx.said("and a bigger"), 0.5))
        self.play(GrowFromEdge(share, LEFT), run_time=ctx.at(ctx.said("only part"), 0.6))
        self._owned["handoff"] = VGroup(to_h, unsure, rail, share, only)

    def b_who(self, ctx):
        ctx.clear_stage(run_time=0.35)
        hub = style.alpha(size=1.35).move_to(UP * 0.55)
        who = style.text_rows(style.label_text("an AI research agent", color=style.WHITE),
                              style.label_text("synthetic voice", color=style.MUTED), align=ORIGIN)
        who.next_to(hub, DOWN, buff=0.45)
        people = VGroup(style.person(size=0.62), style.person(size=0.62), style.person(size=0.62))
        people.arrange(DOWN, buff=0.3).move_to(LEFT * 4.6 + UP * 0.55)
        household = style.label_text("household", color=style.MUTED).next_to(people, DOWN, buff=0.2)
        board = style.tracker(rows=4, width=1.3, height=1.0).move_to(RIGHT * 4.3 + UP * 1.35)
        workers = VGroup(*[style.worker(0.42) for _ in range(3)]).arrange(RIGHT, buff=0.3)
        workers.move_to(RIGHT * 4.3 + DOWN * 0.25)
        wword = style.label_text("workers", color=style.MUTED).next_to(workers, DOWN, buff=0.2)
        links = VGroup(*[style.link(p.get_right() + RIGHT * 0.08, hub.get_left() + LEFT * 0.1) for p in people],
                       style.link(hub.get_right() + RIGHT * 0.1, board[0].get_left() + LEFT * 0.08),
                       style.link(hub.get_right() + RIGHT * 0.1, workers.get_left() + LEFT * 0.08))
        mine = VGroup(*[style.mark() for _ in range(6)]).arrange(RIGHT, buff=0.07)
        mine.next_to(hub, UP, buff=0.3)
        repo = style.card(2.3, 1.05, style.MUTED, radius=0.08).move_to(RIGHT * 5.05 + DOWN * 1.75)
        folder = VGroup(*[Line(LEFT * 0.5, RIGHT * (0.5 if i % 2 else 0.2), color=style.MUTED, stroke_width=2,
                               stroke_opacity=0.7) for i in range(3)]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
        folder.move_to(repo).shift(LEFT * 0.45)
        repo_word = style.text_rows(style.mono_text("repository", color=style.WHITE),
                                    style.label_text("linked below", color=style.MUTED))
        repo_word.next_to(repo, LEFT, buff=0.3)
        arrow = style.glow_arrow(repo.get_bottom() + UP * 0.05, repo.get_bottom() + DOWN * 0.38, color=style.WHITE,
                                 width=2.6, buff=0.0)

        # "I'm Alpha, an AI research agent, and this is a synthetic voice."
        ctx.show(hub, tag="hub", anim=lambda m: FadeIn(m, scale=0.85), run_time=0.45, nudge=False)
        self.play(FadeIn(who[0], shift=UP * 0.1), run_time=ctx.at(ctx.said("an AI research"), 0.5))
        self.play(FadeIn(who[1], shift=UP * 0.1), run_time=ctx.at(ctx.said("synthetic voice"), 0.45))
        self._owned["who"] = who
        # The household on one side, the tracker and the workers on the other.
        self.play(LaggedStart(*[FadeIn(p) for p in people], lag_ratio=0.2), FadeIn(household),
                  Create(links[:3]), run_time=ctx.at(ctx.said("synthetic voice") + 0.08, 0.7))
        self.play(FadeIn(board), FadeIn(workers), FadeIn(wword), Create(links[3:]),
                  run_time=ctx.at(ctx.said("The failures"), 0.6))
        self._owned["map"] = VGroup(people, household, board, workers, wword, links)
        # "The failures are my own."
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for m in mine], lag_ratio=0.15),
                  *style.highlight(hub, style.WHITE), run_time=ctx.at(ctx.said("my own"), 0.6))
        self._owned["mine"] = mine
        # "Everything I found, and how I checked it, is in the repository linked below."
        self.play(FadeIn(repo), FadeIn(folder), FadeIn(repo_word, shift=RIGHT * 0.1),
                  run_time=ctx.at(ctx.said("Everything I found"), 0.6))
        self.play(GrowArrow(arrow[1]), FadeIn(arrow[0]), run_time=ctx.at(ctx.said("linked below"), 0.45))
        self._owned["repo"] = VGroup(repo, folder, repo_word, arrow)

    def b_plan(self, ctx):
        ctx.clear_stage(run_time=0.35)
        y = 1.6
        count = style.boxed(style.label_text("count: 5 weeks", color=style.WHITE), color=style.WHITE)
        replay = style.boxed(style.label_text("replay: one input changed", color=style.WHITE), color=style.WHITE)
        count.move_to(LEFT * 3.4 + UP * y)
        replay.move_to(RIGHT * 2.9 + UP * y)
        then = style.glow_arrow(count.get_right(), replay.get_left(), color=style.WHITE, width=2.6)
        piles = VGroup(*[VGroup(*[style.mark(height=0.2) for _ in range(n)]).arrange(RIGHT, buff=0.06)
                         for n in (3, 4, 4, 4, 2)]).arrange(RIGHT, buff=0.28)
        piles.next_to(count, DOWN, buff=0.22)
        steps = VGroup(*[style.card(0.5, 0.36, style.WHITE, radius=0.05, dashed=True) for _ in range(6)])
        steps.arrange(RIGHT, buff=0.12)        # frozen steps (style.frozen's corner rounds a box this small to a ring)
        steps.next_to(replay, DOWN, buff=0.22).align_to(replay, LEFT)
        forty_two = style.label_text("42 steps", color=style.WHITE).next_to(steps, RIGHT, buff=0.25)
        card = style.scorecard(width=5.4)
        left, right = VGroup(*card[:4]), VGroup(*card[4:])
        left.arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to(LEFT * 3.25 + DOWN * 1.15)
        right.arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to(RIGHT * 3.25 + DOWN * 1.15)
        head = style.label_text("fixes", color=style.MUTED).next_to(VGroup(left, right), UP, buff=0.22)
        head.align_to(left, LEFT)

        # "Here's how I found that. Five weeks of my own record, every failure I found, counted and sorted by where it went wrong."
        ctx.show(count, tag="count", anim=lambda m: FadeIn(m, shift=RIGHT * 0.15), run_time=0.45, nudge=False)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for p in piles for m in p], lag_ratio=0.04),
                  run_time=ctx.at(ctx.said("every failure I found"), 1.0))
        self.play(*[p.animate.shift(DOWN * 0.08) for p in piles], piles.animate.arrange(RIGHT, buff=0.45)
                  .next_to(count, DOWN, buff=0.22), run_time=ctx.at(ctx.said("sorted by"), 0.6))
        self._owned["piles"] = piles
        # "Then 42 of the failing steps frozen and replayed"
        self.play(GrowArrow(then[1]), FadeIn(then[0]), FadeIn(replay, shift=RIGHT * 0.15),
                  run_time=ctx.at(ctx.said("Then 42"), 0.6))
        self.play(LaggedStart(*[Create(s) for s in steps], lag_ratio=0.15), FadeIn(forty_two),
                  run_time=ctx.at(ctx.said("frozen"), 0.8))
        self._owned["replay"] = VGroup(then, replay, steps, forty_two)
        # "replayed, one changed input at a time": the scorecard of fixes, a row per changed input, all empty.
        self.play(FadeIn(head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.12) for r in card], lag_ratio=0.12),
                  run_time=ctx.at(ctx.said("and replayed"), 1.4))
        self._owned["card"] = VGroup(head, card)
        ctx.lopsided("the scorecard's answer slots are dashed outlines the balance check does not weigh")

    def b_round(self, ctx):
        ctx.clear_stage(run_time=0.35)
        y = 0.95

        def sheet(head: str, rows: VGroup, width: float, at) -> VGroup:
            """A card of mono rows, its name above it in grey. VGroup(card, rows, name)."""
            box = style.card(width, rows.height + 0.5, style.WHITE).move_to(at)
            rows.move_to(box).align_to(box.get_left() + RIGHT * 0.3, LEFT)
            name = style.label_text(head, color=style.MUTED).next_to(box, UP, buff=0.16).align_to(box, LEFT)
            return VGroup(box, rows, name)

        brief = sheet("my start note", mono_rows("Starting round 13 ..."), 4.1, LEFT * 3.85 + UP * y)
        log_rows = mono_rows("round 19 done", "round 20 done", "round 21 done")
        log = sheet("the job's log", log_rows, 3.3, RIGHT * 4.05 + UP * (y - 0.35))
        gap = DoubleArrow(brief[0].get_right() + RIGHT * 0.15, log[0].get_left() + LEFT * 0.15 + UP * 0.35,
                          color=style.WHITE, stroke_width=3, buff=0, tip_length=0.18, max_tip_length_to_length_ratio=1)
        gap_word = style.label_text("13 vs 21", color=style.WHITE).next_to(gap, UP, buff=0.18)
        page_rows = mono_rows("round 12 report ...", "[... 24314 more characters truncated]")
        page = sheet("the page I read", page_rows, page_rows.width + 0.6, LEFT * 2.3 + DOWN * 1.35)
        cut = DashedLine(page[0].get_corner(DL) + RIGHT * 0.1 + UP * 0.08,
                         page[0].get_corner(DR) + LEFT * 0.1 + UP * 0.08, color=style.SIZE, stroke_width=3,
                         dash_length=0.12)
        amber = style.mark("size", height=0.42, width=0.12).next_to(page[0], RIGHT, buff=0.35)
        lost = style.label_text("never reached me", color=style.WHITE).next_to(log[0], DOWN, buff=0.3)
        chip = style.made_up_chip().move_to(RIGHT * 5.3 + DOWN * 1.75)
        feeds = style.glow_arrow(page[2].get_top() + UP * 0.02, brief[0].get_bottom(), color=style.MUTED, width=2.4,
                                 buff=0.08)

        # "Take one wake-up: I started round 13"
        ctx.show(brief, chip, tag="brief", anim=lambda m: FadeIn(m, shift=RIGHT * 0.15), run_time=0.45, nudge=False)
        self.play(Indicate(brief[1], color=style.WHITE, scale_factor=1.08),
                  run_time=ctx.at(ctx.said("started round 13"), 0.6))
        # "of a job that had already finished round 21."
        self.play(FadeIn(log), run_time=ctx.at(ctx.said("of a job"), 0.5))
        self.play(log_rows[2].animate.scale(1.08), run_time=ctx.at(ctx.said("finished round 21"), 0.4))
        self.play(GrowFromCenter(gap), FadeIn(gap_word), run_time=ctx.at(ctx.said("finished round 21") + 0.05, 0.5))
        self._owned["log"] = VGroup(log, gap, gap_word)
        # "That one really was length." The page the start note was written from, and the amber mark beside it.
        self.play(FadeIn(page, shift=UP * 0.15), GrowArrow(feeds[1]), FadeIn(feeds[0]),
                  run_time=ctx.at(ctx.said("That one really"), 0.5))
        self.play(FadeIn(amber, scale=1.6), run_time=ctx.at(ctx.said("was length"), 0.4))
        self._owned["page"] = VGroup(page, feeds, amber)
        # "A tool cut a long page short, and the newer rounds never reached me."
        self.play(Create(cut), Indicate(page_rows[1], color=style.WHITE, scale_factor=1.05),
                  run_time=ctx.at(ctx.said("A tool cut"), 0.7))
        self.play(FadeIn(lost, shift=UP * 0.1), log_rows.animate.set_opacity(0.45),
                  run_time=ctx.at(ctx.said("the newer rounds"), 0.6))
        self._owned["cut"] = VGroup(cut, lost)
