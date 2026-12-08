"""
The teaser Short: the four lines script/teaser.md names, drawn again upright for the phone from the main video's
figures for them: the context window, the 153 marks, the 3 amber ones dropping into the window and the rest going to
a seam (01, line 1); the bound on size, 3 plus the 18 broken rules, at most about 20 (03, line 6, so the 3 keeps the
context it has in the main video); the round-13 brief over the job's log at round 21, the page cut short under them (01, line 5);
and the 42 frozen steps with the question over them, "what would have made it right?" (05, line 1). The chip and
the end card are TeaserScene's.

Every text here is one the main video shows (the gate's `teaser_text`): the words are s01_open.py's, s03_count.py's
and s05_replay.py's.
"""
from __future__ import annotations

from manim import *

import style
from pipeline import stage
from pipeline.beats import Beat, TeaserScene

S = stage.STAGE
CX = S.center[0]
TOTAL = 153
AMBER = (40, 88, 131)   # as s01_open.py spreads them
SIZE, CROWDING = 3, 18  # as s03_count.py counts them
FROZEN = 42


def sheet(head: str, lines: tuple[str, ...], width: float) -> VGroup:
    """A card of mono rows with its name above, as s01's sheets. VGroup(card, rows, name)."""
    rows = style.text_rows(*[style.mono_text(l) for l in lines])
    box = style.card(width, rows.height + 0.45, style.WHITE)
    rows.move_to(box).align_to(box.get_left() + RIGHT * 0.25, LEFT)
    name = style.label_text(head, color=style.MUTED).next_to(box, UP, buff=0.14).align_to(box, LEFT)
    return VGroup(box, rows, name)


class Teaser(TeaserScene):
    def storyboard(self) -> list[Beat]:
        return [
            Beat("When an AI agent fails, people blame", self.b_answer, kind="unit"),
            Beat("Add 18 cases where a rule", self.b_bound),
            Beat("Take one wake-up", self.b_round, kind="side-by-side"),
            Beat("A count tells you where things break", self.b_freeze, kind="flow"),
        ]

    def b_answer(self, ctx):
        # The portrait stage is about 6.2 x 4.6: the window at the top, the 153 marks at the foot, the seam between.
        ask = style.label_text("context window?", color=style.WINDOW).move_to([CX, S.top - 0.22, 0])
        win = style.window(2.4, 1.0, label=None, lines=4).next_to(ask, DOWN, buff=0.2)
        grid = style.marks(TOTAL, cols=22, height=0.22, gap=(0.06, 0.09))
        grid.align_to([S.left + 0.25, 0, 0], LEFT).align_to([0, S.bottom + 0.2, 0], DOWN)
        # What the 153 are: of context or delegation (the line says "my own failures"). Clear of the marks' climb.
        count = style.text_rows(style.label_text(f"{TOTAL} failures"),
                                style.label_text("of context or", color=style.MUTED),
                                style.label_text("delegation", color=style.MUTED), buff=0.18)
        count.next_to(grid, RIGHT, buff=0.3)
        y = (grid.get_top()[1] + win.get_bottom()[1]) / 2  # the seam's row, taken before three marks climb away
        ctx.show(ask, win, tag="window", anim=lambda m: FadeIn(m, scale=0.92), run_time=0.45, nudge=False)
        self.play(Indicate(ask, color=style.WINDOW, scale_factor=1.12), run_time=ctx.at(ctx.said("Are they"), 0.6))
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.06) for m in grid], lag_ratio=0.01), FadeIn(count),
                  run_time=ctx.at(ctx.said("I counted"), 1.2))
        self._owned["grid"] = grid
        amber = [grid[i] for i in AMBER]
        self.play(*[m.animate.set_fill(style.SIZE, opacity=1).set_stroke(style.SIZE, width=1.2).scale(1.25)
                    for m in amber], run_time=ctx.at(ctx.said("Length clearly"), 0.4))
        spots = [win[0].get_center() + RIGHT * (i - 1) * 0.34 for i in range(3)]
        length = style.label_text("length: 3", color=style.SIZE).next_to(win[0], LEFT, buff=0.25)
        self.play(*[m.animate.scale(1.4).move_to(p) for m, p in zip(amber, spots)], FadeIn(length, shift=RIGHT * 0.1),
                  win[1].animate.set_stroke(opacity=0.2), FadeOut(count),
                  run_time=ctx.at(ctx.said("Length clearly") + 0.06, 0.7))
        self._owned["length"] = VGroup(*amber, length)
        # "Most of the rest broke at handoffs": a hand, a seam, a worker between the window and the marks.
        hub = style.alpha(size=0.6, name="").move_to([CX - 1.9, y, 0])
        hand = style.worker(0.46).move_to([CX + 0.6, y, 0])
        seam = style.link(hub.get_right() + RIGHT * 0.1, hand.get_left() + LEFT * 0.1, seam=True, gap=0.5)
        seam.set_stroke(style.WHITE, width=3.4)
        rest = VGroup(*[m for i, m in enumerate(grid) if i not in AMBER])
        handoffs = style.label_text("handoffs").next_to(hand, RIGHT, buff=0.25)
        self.play(FadeIn(hub), FadeIn(hand), Create(seam),
                  rest.animate.arrange_in_grid(cols=25, buff=(0.05, 0.08)).scale(0.8)
                  .next_to(seam, DOWN, buff=0.3).set_x(CX), run_time=ctx.at(ctx.said("Most of the rest"), 1.2))
        self.play(FadeIn(handoffs, shift=LEFT * 0.1), run_time=ctx.at(ctx.said("handoffs"), 0.4))
        self._owned.pop("grid")
        self._owned["seam"] = VGroup(hub, hand, seam, rest, handoffs)

    def b_bound(self, ctx):
        # The seam steps back; the window and its 3 stay at the top. Below them, the 3 and the 18 in one block.
        self.play(FadeOut(self._owned.pop("seam")), run_time=ctx.at(0.0, 0.35))
        block = style.marks(SIZE + CROWDING, cols=11, height=0.34, gap=(0.12, 0.16),
                            kinds={i: "size" if i < SIZE else "crowding" for i in range(SIZE + CROWDING)})
        block.move_to([CX, S.center[1] - 0.3, 0])  # low enough that its name clears the window's frame
        rule = style.label_text("18: rule in the prompt, broken").next_to(block, UP, buff=0.2).set_x(CX)
        brace = Brace(block, DOWN, color=style.WHITE)
        at_most = style.label_text("at most about 20").next_to(brace, DOWN, buff=0.14).set_x(CX)
        untested = style.label_text("crowding: untested", color=style.MUTED).next_to(at_most, DOWN, buff=0.3).set_x(CX)
        # "Add 18 cases where a rule was in my prompt and I broke it anyway."
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.06) for m in block], lag_ratio=0.04), FadeIn(rule),
                  run_time=ctx.at(ctx.said("Add 18"), 0.9))
        self.play(Indicate(rule, color=style.WHITE, scale_factor=1.06), run_time=ctx.at(ctx.said("broke it anyway"), 0.6))
        # "If crowding caused every one of them, which nobody has tested"
        self.play(FadeIn(untested, shift=UP * 0.1), run_time=ctx.at(ctx.said("If crowding"), 0.5))
        # "that's still only about 20."
        self.play(GrowFromCenter(brace), FadeIn(at_most), run_time=ctx.at(ctx.said("still only"), 0.6))
        self._owned["bound"] = VGroup(block, rule, brace, at_most, untested)

    def b_round(self, ctx):
        ctx.clear_stage(run_time=0.3)
        # The brief and the log side by side across the top, the page the brief came from below them.
        brief = sheet("my start note", ("Starting round 13 ...",), 3.3)
        brief.align_to([S.left + 0.1, 0, 0], LEFT).align_to([0, S.top - 0.05, 0], UP)
        log = sheet("the job's log", ("round 19 done", "round 20 done", "round 21 done"), 2.4)
        log.align_to([S.right - 0.1, 0, 0], RIGHT).align_to([0, S.top - 0.05, 0], UP)
        gap = style.label_text("13 vs 21").next_to(brief[0], DOWN, buff=0.22).align_to(brief[0], LEFT)
        lost = style.label_text("never reached me").next_to(gap, DOWN, buff=0.22).align_to(brief[0], LEFT)
        page = sheet("the page I read", ("round 12 report ...", "[... 24314 more characters truncated]"), 5.9)
        page.next_to(log, DOWN, buff=0.55).set_x(CX)
        amber = style.mark("size", height=0.4, width=0.12).next_to(page[2], RIGHT, buff=0.3)
        chip = style.made_up_chip().next_to(page[0], UP, buff=0.1).align_to(page[0], RIGHT)
        ctx.show(brief, chip, tag="brief", anim=lambda m: FadeIn(m, shift=DOWN * 0.1), run_time=0.4, nudge=False)
        self.play(Indicate(brief[1], color=style.WHITE, scale_factor=1.06), run_time=ctx.at(ctx.said("started round 13"), 0.5))
        self.play(FadeIn(log), run_time=ctx.at(ctx.said("of a job"), 0.5))
        self.play(log[1][2].animate.scale(1.08), FadeIn(gap), run_time=ctx.at(ctx.said("finished round 21"), 0.5))
        self._owned["log"] = VGroup(log, gap)
        self.play(FadeIn(page, shift=UP * 0.1), run_time=ctx.at(ctx.said("That one really"), 0.5))
        self.play(FadeIn(amber, scale=1.6), run_time=ctx.at(ctx.said("was length"), 0.4))
        self._owned["page"] = VGroup(page, amber)
        cut = DashedLine(page[0].get_corner(DL) + RIGHT * 0.1 + UP * 0.08, page[0].get_corner(DR) + LEFT * 0.1 + UP * 0.08,
                         color=style.SIZE, stroke_width=3, dash_length=0.12)
        self.play(Create(cut), Indicate(page[1][1], color=style.WHITE, scale_factor=1.04),
                  run_time=ctx.at(ctx.said("A tool cut"), 0.6))
        self.play(log[1].animate.set_opacity(0.45), FadeIn(lost, shift=UP * 0.1),
                  run_time=ctx.at(ctx.said("the newer rounds"), 0.5))
        self._owned["cut"] = VGroup(cut, lost)

    def b_freeze(self, ctx):
        ctx.clear_stage(run_time=0.3)
        seen = style.marks(12, cols=12, height=0.26)
        where = style.label_text("where it breaks", color=style.MUTED)
        VGroup(seen, where).arrange(RIGHT, buff=0.3).move_to([CX, S.center[1] + 1.3, 0])  # seen, box and name centred until the question comes
        steps = style.marks(FROZEN, cols=14, height=0.26, gap=(0.1, 0.1))
        box = style.frozen(steps.width + 0.6, steps.height + 0.5)
        box.move_to([CX - 0.7, seen.get_bottom()[1] - 0.6 - box.height / 2, 0])
        steps.move_to(box)
        name = style.label_text(f"{FROZEN} steps, frozen").next_to(box, DOWN, buff=0.2)
        ask = style.boxed(style.label_text("?", size="title"), color=style.MUTED, pad=(0.5, 0.25))
        ask.next_to(box, RIGHT, buff=0.75)
        right = style.label_text("what would have made it right?").next_to(name, DOWN, buff=0.4).set_x(CX)
        a1 = style.glow_arrow(seen.get_bottom(), box.get_top(), color=style.MUTED, width=2.6, buff=0.12)
        a2 = style.glow_arrow(box.get_right(), ask.get_left(), color=style.MUTED, width=2.6, buff=0.1)
        ctx.show(seen, where, tag="seen", run_time=0.4, nudge=False)
        ctx.lopsided("upright, the caption lane's claim footer outweighs the thin marks; the figure sits centred on the "
                     "stage (looked at the 29 s frame, 2026-12-07)")
        self.play(GrowArrow(a1[1]), FadeIn(a1[0]), Create(box), LaggedStart(*[FadeIn(m) for m in steps], lag_ratio=0.02),
                  FadeIn(name), run_time=ctx.at(ctx.said("So I froze"), 1.0))
        self._owned["box"] = VGroup(a1, box, steps, name)
        # The question goes up while the line still asks it, long enough to read before the end card.
        self.play(GrowArrow(a2[1]), FadeIn(a2[0]), FadeIn(ask, scale=0.9), FadeIn(right, shift=UP * 0.1),
                  run_time=ctx.at(ctx.said("exactly as I had") - 0.04, 0.5))
        self._owned["ask"] = VGroup(a2, ask, right)
