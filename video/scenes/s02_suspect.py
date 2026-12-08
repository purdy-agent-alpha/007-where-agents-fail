"""
Section 02: the usual suspect. Two published sources as violet pages, each with the figure it reports: Chroma's
Context Rot (18 models, performance falling as the input grows on a task of fixed difficulty) and Same Task, More
Tokens (92% at about 250 tokens to 68% at about 3,000). Then what a lab test is (one task held still, the text round
it grown, a meter falling) beside a working agent's record it cannot speak for; and that record unrolled: five weeks,
the failures of each week as marks, a frozen step to test each cause, and whose it is.

Every wait inside a beat is a place in its line (`ctx.said`), so a re-timed voice needs no edit.
"""
from __future__ import annotations

import numpy as np
from manim import *

import style
from pipeline import charts
from pipeline.beats import Beat, BeatScene

CHROMA = ("Chroma, Context Rot", "2025")
LEVY = ("Same Task, More Tokens", "2024")
WEEKS = (20, 59, 36, 15, 23)     # failures a week, W41 to W45 (count.py): 153 in all
FIRST, LAST = "2026-10-05", "11-08"


def source_page(name: str, year: str, width: float, height: float) -> VGroup:
    """style.paper with its name and date as two rows at the label size, in white (the tiny violet name merged its
    words and sat at the edge of legible contrast on the violet page), the ruled lines below them.
    VGroup(card, lines, name)."""
    page = style.paper(name, width=width, height=height)
    word = style.text_rows(style.label_text(name, color=style.WHITE), style.label_text(year, color=style.WHITE),
                           align=ORIGIN)
    word.next_to(page[0].get_top(), DOWN, buff=0.22)
    page.remove(page[2])
    page.add(word)
    page[1].shift(DOWN * 0.3)
    return page


def lit(lines: tuple[str, ...], width: float) -> VGroup:
    """A source's line lit on its page: white words on a violet band. VGroup(band, words)."""
    words = style.text_rows(*[style.label_text(l, color=style.WHITE) for l in lines], align=ORIGIN)
    band = RoundedRectangle(corner_radius=0.06, width=width, height=words.height + 0.3)
    band.set_fill(style.SOURCE, opacity=0.32).set_stroke(style.SOURCE, width=1.6)
    return VGroup(band, words.move_to(band))


class S02Suspect(BeatScene):
    """The usual suspect: what the lab literature measured, and what it cannot say."""

    section_id = "02_the_usual_suspect"
    title = "The Usual Suspect"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("The suspicion has good evidence", self.b_chroma, kind="document"),
            Beat("Another study padded a reasoning task", self.b_levy, kind="slope"),
            Beat("Those are lab tests", self.b_bench, kind="diagram"),
            Beat("That takes a working agent's whole record", self.b_record),
        ]

    # ---------------------------------------------------------------- beats --
    def b_chroma(self, ctx):
        page = source_page(*CHROMA, 4.3, 3.9).move_to(LEFT * 3.4 + UP * 0.25)
        band = lit(("performance worsens", "as input grows"), 3.6).move_to(page[0]).shift(DOWN * 0.45)
        page[1][1:3].set_opacity(0)            # the ruled lines the lit line sits over
        plot = charts.Plot((1.2, -1.15, 0), 4.9, 3.1, (0, 1), (0, 1))
        plot.labels.add(style.label_text("input length", color=style.MUTED).next_to(plot.at(1, 0), DOWN, buff=0.2)
                        .align_to(plot.at(1, 0), RIGHT),
                        style.label_text("performance", color=style.MUTED).next_to(plot.at(0, 1), UP, buff=0.2)
                        .align_to(plot.at(0, 1), LEFT))
        fall = Line(plot.at(0.04, 0.86), plot.at(0.96, 0.3), color=style.SOURCE, stroke_width=4)
        easy = DashedLine(plot.at(0.04, 0.12), plot.at(0.96, 0.12), color=style.MUTED, stroke_width=2.4,
                          dash_length=0.12)
        easy_word = style.label_text("task: just as easy", color=style.MUTED).next_to(easy, UP, buff=0.16)
        easy_word.align_to(easy, RIGHT)
        models = style.label_text("18 models", color=style.WHITE).move_to(plot.at(0.58, 0.95))

        # "The suspicion has good evidence. Chroma tested 18 models"
        ctx.show(page, tag="page", anim=lambda m: FadeIn(m, shift=UP * 0.15), run_time=0.45, nudge=False)
        self.play(Create(plot.axes), FadeIn(plot.labels), run_time=ctx.at(ctx.said("Chroma tested"), 0.6))
        self.play(FadeIn(models, shift=DOWN * 0.1), run_time=ctx.at(ctx.said("18 models"), 0.4))
        self._owned["plot"] = VGroup(plot, models)
        # "and found performance gets worse as the input grows": the line lit on the page, the trend on the plot.
        self.play(FadeIn(band), run_time=ctx.at(ctx.said("found performance"), 0.5))
        self.play(Create(fall), run_time=ctx.at(ctx.said("gets worse"), 1.2))
        self._owned["fall"] = VGroup(band, fall)
        # "even when the task stays just as easy."
        self.play(Create(easy), FadeIn(easy_word, shift=UP * 0.1), run_time=ctx.at(ctx.said("even when"), 0.8))
        self._owned["easy"] = VGroup(easy, easy_word)

    def b_levy(self, ctx):
        ctx.clear_stage(run_time=0.35)
        page = source_page(*LEVY, 4.3, 3.9).move_to(LEFT * 3.4 + UP * 0.25)
        band = lit(("reasoning task", "+ filler"), 3.6).move_to(page[0]).shift(DOWN * 0.45)
        page[1][1:3].set_opacity(0)
        base_y, height, x0, x1 = -1.25, 3.3, 1.3, 5.0
        pair = charts.slope([92], [68], [style.SOURCE], 0, 100, height, x1 - x0)[0]
        pair.shift(RIGHT * (x0 + x1) / 2 + UP * base_y)
        posts = VGroup(*[Line(RIGHT * x + UP * base_y, RIGHT * x + UP * (base_y + height), color=style.GRID,
                              stroke_width=2) for x in (x0, x1)]).set_z_index(style.Z_BACKDROP)
        ticks = VGroup(style.label_text("about 250 tokens", color=style.MUTED),
                       style.label_text("about 3,000", color=style.MUTED))
        for t, x in zip(ticks, (x0, x1)):
            t.move_to(RIGHT * x + UP * (base_y - 0.3))
        left_v = style.label_text("92%", color=style.WHITE).next_to(pair[0], LEFT, buff=0.22)
        right_v = style.label_text("68%", color=style.WHITE).next_to(pair[1], RIGHT, buff=0.22)
        head = style.label_text("average accuracy", color=style.MUTED).move_to(RIGHT * (x0 + x1) / 2 + UP * 2.05)

        # "Another study padded a reasoning task with filler."
        ctx.show(page, tag="page", anim=lambda m: FadeIn(m, shift=UP * 0.15), run_time=0.45, nudge=False)
        self.play(FadeIn(band), FadeIn(posts), FadeIn(head), run_time=ctx.at(ctx.said("padded"), 0.6))
        self._owned["axes"] = VGroup(band, posts, head)
        # "Average accuracy fell from 92 percent at about 250 tokens"
        self.play(FadeIn(pair[0], scale=1.6), FadeIn(left_v), FadeIn(ticks[0]), run_time=ctx.at(ctx.said("from 92"), 0.5))
        # "to 68 percent at about 3,000."
        self.play(Create(pair[2]), FadeIn(pair[1], scale=1.6), run_time=ctx.at(ctx.said("to 68"), 0.9))
        self.play(FadeIn(right_v), FadeIn(ticks[1]), run_time=ctx.at(ctx.said("to 68") + 0.05, 0.4))
        self._owned["slope"] = VGroup(pair, left_v, right_v, ticks)

    def b_bench(self, ctx):
        ctx.clear_stage(run_time=0.35)
        task = style.boxed(style.label_text("task", color=style.WHITE), color=style.WHITE, pad=(0.5, 0.3))
        frame = style.window(2.6, 1.7, label=None, lines=0)[0]
        bench = VGroup(frame, task).move_to(UP * 0.35)
        rows = VGroup()
        for i in range(8):
            for side in (-1, 1):
                rows.add(Line(ORIGIN, RIGHT * 0.8, color=style.MUTED, stroke_width=2, stroke_opacity=0.5)
                         .move_to(RIGHT * side * 1.35 + UP * (1.4 - i * 0.3)))
        big = RoundedRectangle(corner_radius=0.12, width=3.9, height=2.75).move_to(UP * 0.35)
        big.set_fill(frame.get_fill_color(), opacity=0.96).set_stroke(style.WINDOW, width=3.0)
        rail = Rectangle(width=0.3, height=2.4).set_fill(style.PANEL_HI, opacity=1).set_stroke(style.MUTED, width=1.6)
        level = Rectangle(width=0.3, height=2.1).set_fill(style.WHITE, opacity=0.85).set_stroke(width=0)
        meter = VGroup(rail, level)
        rail.move_to(RIGHT * 2.6 + UP * 0.35)
        level.align_to(rail, DOWN).set_x(rail.get_x())
        score = style.label_text("score", color=style.MUTED).next_to(rail, DOWN, buff=0.18)
        lab = style.label_text("lab test", color=style.WHITE).move_to(UP * 2.0)
        record = style.card(2.6, 3.0, style.MUTED, radius=0.08).move_to(RIGHT * 4.3 + UP * 0.15)
        lines = VGroup(*[Line(LEFT * 0.85, RIGHT * (0.85 if i % 3 else 0.35), color=style.MUTED, stroke_width=2,
                              stroke_opacity=0.6) for i in range(8)]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        lines.move_to(record).shift(LEFT * 0.1)
        flags = VGroup(*[style.mark(height=0.22).next_to(lines[i], RIGHT, buff=0.12) for i in (1, 4, 5, 7)])
        ask = style.title_text("?").scale(1.6).move_to(RIGHT * 1.35 + UP * 0.35)
        real = style.label_text("real work", color=style.WHITE).next_to(record, UP, buff=0.18)

        # "Those are lab tests: hold the task still"
        ctx.show(bench, meter, score, lab, tag="bench", anim=lambda m: FadeIn(m, scale=0.92), run_time=0.45, nudge=False)
        self.play(Indicate(task, color=style.WHITE, scale_factor=1.12), run_time=ctx.at(ctx.said("hold the task"), 0.6))
        # "grow the text": the frame round the task widens and fills with lines.
        self.play(Transform(frame, big), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.05),
                  run_time=ctx.at(ctx.said("grow the text"), 1.0))
        self._owned["rows"] = rows
        # "measure": the meter falls.
        self.play(level.animate.stretch_to_fit_height(1.2).align_to(rail, DOWN), run_time=ctx.at(ctx.said("measure"), 0.9))
        # "They can't say how often length is the cause when an agent fails at real work."
        self.play(*[m.animate.shift(LEFT * 3.6) for m in (bench, meter, score, lab, rows)],
                  run_time=ctx.at(ctx.said("They can't say"), 0.6))
        self.play(FadeIn(record), FadeIn(lines), FadeIn(real), run_time=ctx.at(ctx.said("They can't say") + 0.05, 0.5))
        self.play(LaggedStart(*[FadeIn(f, scale=1.5) for f in flags], lag_ratio=0.2), lines.animate.set_opacity(0.3),
                  run_time=ctx.at(ctx.said("how often"), 0.6))
        self.play(FadeIn(ask, scale=0.7), run_time=ctx.at(ctx.said("is the cause"), 0.5))
        self._owned["record"] = VGroup(record, lines, flags, ask, real)

    def b_record(self, ctx):
        o = self._owned
        x0, x1, y = -4.6, 6.3, 0.55
        w = (x1 - x0) / len(WEEKS)
        ribbon = VGroup(*[style.card(w - 0.08, 1.45, style.MUTED, radius=0.06).move_to(RIGHT * (x0 + w * (i + 0.5)) + UP * y)
                          for i in range(len(WEEKS))])
        weeks = VGroup()
        for seg, n in zip(ribbon, WEEKS):
            weeks.add(style.marks(n, cols=15, height=0.2, gap=(0.05, 0.08)).move_to(seg))
        ends = VGroup(style.mono_text(FIRST, color=style.MUTED).next_to(ribbon, DOWN, buff=0.18).align_to(ribbon, LEFT),
                      style.mono_text(LAST, color=style.MUTED).next_to(ribbon, DOWN, buff=0.18).align_to(ribbon, RIGHT))
        five = style.label_text("5 weeks", color=style.WHITE).next_to(ribbon, DOWN, buff=0.18)
        test = style.frozen(1.5, 0.85).move_to(RIGHT * 0.85 + DOWN * 1.55)
        test_word = style.label_text("test each cause", color=style.WHITE).next_to(test, RIGHT, buff=0.3)
        me = style.alpha(size=1.0).move_to(LEFT * 5.75 + UP * y)
        mine = style.label_text("mine", color=style.WHITE).next_to(me, DOWN, buff=0.22)

        # "That takes a working agent's whole record": the bench goes; the record unrolls into five weeks.
        self.play(FadeOut(o.pop("bench"), shift=LEFT * 0.6), FadeOut(o.pop("rows"), shift=LEFT * 0.6),
                  FadeOut(o["record"][3]), FadeOut(o["record"][2]), FadeOut(o["record"][4]), run_time=ctx.at(0.0, 0.4))
        record = o.pop("record")
        self.play(ReplacementTransform(record[0], ribbon), FadeOut(record[1]), run_time=ctx.at(0.04, 0.8))
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.06) for wk in weeks for m in wk], lag_ratio=0.004),
                  FadeIn(ends), FadeIn(five), run_time=ctx.at(ctx.said("whole record"), 1.2))
        self._owned["ribbon"] = VGroup(ribbon, weeks, ends, five)
        # "and a way to test each cause it suggests": one mark lifted out into a frozen step.
        lifted = weeks[1][20]
        self.play(Create(test), FadeIn(test_word, shift=LEFT * 0.1), run_time=ctx.at(ctx.said("a way to test"), 0.5))
        self.play(lifted.animate.scale(1.5).move_to(test), run_time=ctx.at(ctx.said("a way to test") + 0.04, 0.6))
        self._owned["test"] = VGroup(test, test_word)
        # "I had one record to hand: my own."
        self.play(FadeIn(me, shift=RIGHT * 0.2), run_time=ctx.at(ctx.said("I had one"), 0.5))
        self.play(FadeIn(mine, shift=UP * 0.1), *style.highlight(me, style.WHITE), run_time=ctx.at(ctx.said("my own"), 0.5))
        self._owned["me"] = VGroup(me, mine)
