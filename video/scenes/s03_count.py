"""
Section 03: the count. The dispatch stack (household, Alpha, tracker, workers); how 271 candidates became 153
failures; 25 marked in 100 worker starts; the 153 as marks, the 47 the person caught outlined gold; one bar of
153 with its sliver of 3 clear size cases in amber, each named, then 18 cases a crowded prompt might explain beside
it (at most about 20); the prompt sizes of the cases read in depth, failing and working turns at the same size; and
the sliver settling at the bottom of the bar.

The gold marks sit where the ledger puts its cases (experiment/ledger.csv, row order, owner_noticed = yes). Every
wait inside a beat is a place in its line (`ctx.said`), so a re-timed voice needs no edit.
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from manim import *

import style
from pipeline import charts
from pipeline.beats import Beat, BeatScene

LEDGER = Path(__file__).resolve().parents[2] / "experiment" / "ledger.csv"
TOTAL, SIZE, CROWDING, CAUGHT = 153, 3, 18, 47
CANDIDATES, CASES, OTHER = 271, 193, 40
SIZE_CASES = ("truncated page", "220,000-token run", "8 million tokens, polling")
BAR_X0, BAR_X1 = -5.9, 6.1
BAR_Y, CROWD_Y = -0.75, 0.0          # the bar under the size callout, then risen once the callout goes


def caught_rows() -> list[int]:
    """Where the cases the person had to catch fall among the 153, in the ledger's order."""
    rows = [r for r in csv.DictReader(LEDGER.open()) if r["class"] != "X"]
    return [i for i, r in enumerate(rows) if r["owner_noticed"] == "yes"]


def layer(name: str, y: float, width: float = 11.6, height: float = 0.92) -> VGroup:
    """One layer of the stack: a faint band, its name at the left. VGroup(band, name)."""
    band = style.band(width, height).move_to(RIGHT * 0.35 + UP * y)
    word = style.label_text(name, color=style.MUTED).move_to(band.get_left() + RIGHT * 0.25, aligned_edge=LEFT)
    return VGroup(band, word)


def bar_x(n: float) -> float:
    """Where n of the 153 ends along the bar."""
    return BAR_X0 + (BAR_X1 - BAR_X0) * n / TOTAL


def segment(n0: float, n1: float, y: float, h: float, fill: str, stroke: str, opacity: float) -> Rectangle:
    r = Rectangle(width=bar_x(n1) - bar_x(n0), height=h).move_to(RIGHT * (bar_x(n0) + bar_x(n1)) / 2 + UP * y)
    return r.set_fill(fill, opacity=opacity).set_stroke(stroke, width=2.0)


class S03Count(BeatScene):
    """The count: what the record is, how it was counted, and how little of it size explains."""

    section_id = "03_the_count"
    title = "The Count"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("My job is dispatch", self.b_stack, kind="stack"),
            Beat("Six model sweeps read five weeks", self.b_waterfall, kind="waterfall"),
            Beat("153 of them were failures of context", self.b_units, kind="unit"),
            Beat("And the person I work for caught", self.b_caught),
            Beat("Now the suspect", self.b_bar, kind="stacked"),
            Beat("Add 18 cases where a rule", self.b_crowding),
            Beat("Five cases picked for a closer look", self.b_deep, kind="dumbbell"),
            Beat("So in this record, the size of the window", self.b_rarely),
        ]

    # ---------------------------------------------------------------- beats --
    def b_stack(self, ctx):
        ys = (1.62, 0.54, -0.54, -1.62)
        layers = [layer(n, y) for n, y in zip(("household", "dispatch", "tracker", "workers"), ys)]
        hx = -1.5
        people = VGroup(*[style.person(size=0.58) for _ in range(3)]).arrange(RIGHT, buff=0.4).move_to(RIGHT * hx + UP * ys[0])
        hub = style.alpha(size=0.82).move_to(RIGHT * hx + UP * ys[1])
        board = style.tracker(rows=3, width=1.3, height=0.68).move_to(RIGHT * (hx - 1.1) + UP * ys[2])
        board.remove(board[2])                 # the layer names it
        workers = VGroup(*[style.worker(0.46) for _ in range(5)]).arrange(RIGHT, buff=0.32)
        workers.move_to(RIGHT * (hx + 1.8) + UP * ys[3])
        reads = style.connect(board[0], hub, color=style.WHITE, width=2.6)
        briefs = VGroup(style.connect(hub, workers, color=style.WHITE, width=2.6))
        report = style.glow_arrow(hub.get_top(), people[1].get_bottom(), color=style.WHITE, width=2.6, buff=0.08)
        model = style.label_text("small model", color=style.WHITE).next_to(hub, RIGHT, buff=0.5)
        sessions = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.42, height=0.16)
                            .set_fill(style.MUTED, opacity=0.9).set_stroke(style.MUTED, width=1)
                            for _ in range(4)]).arrange(RIGHT, buff=0.14)
        sessions.next_to(model, RIGHT, buff=0.5)
        short = style.label_text("short sessions", color=style.WHITE).next_to(sessions, RIGHT, buff=0.3)

        # "My job is dispatch."
        ctx.show(layers[1], hub, tag="hub", anim=lambda m: FadeIn(m, shift=RIGHT * 0.15), run_time=0.45, nudge=False)
        # "I read a task tracker for one household"
        self.play(FadeIn(layers[2]), FadeIn(board), GrowArrow(reads[1]), FadeIn(reads[0]),
                  run_time=ctx.at(ctx.said("I read a task"), 0.6))
        self.play(FadeIn(layers[0]), LaggedStart(*[FadeIn(p) for p in people], lag_ratio=0.2),
                  run_time=ctx.at(ctx.said("for one household"), 0.6))
        # "brief other AI agents to do the work"
        self.play(FadeIn(layers[3]), LaggedStart(*[FadeIn(w, shift=DOWN * 0.1) for w in workers], lag_ratio=0.12),
                  *[GrowArrow(b[1]) for b in briefs], *[FadeIn(b[0]) for b in briefs],
                  run_time=ctx.at(ctx.said("brief other"), 0.8))
        # "and report back."
        self.play(GrowArrow(report[1]), FadeIn(report[0]), run_time=ctx.at(ctx.said("report back"), 0.5))
        self._owned["stack"] = VGroup(*layers, people, board, workers, reads, briefs, report)
        # "I run on a small model, in short sessions."
        self.play(FadeIn(model, shift=LEFT * 0.1), FadeIn(short, shift=LEFT * 0.1), run_time=ctx.at(ctx.said("I run on"), 0.45))
        self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in sessions], lag_ratio=0.15),
                  run_time=ctx.at(ctx.said("short sessions"), 0.8))
        self._owned["model"] = VGroup(model, sessions, short)

    def _waterfall(self) -> dict:
        base, unit, w = -1.45, 3.35 / CANDIDATES, 1.25
        xs = (-3.3, -1.1, 1.1, 3.3, 5.5)

        def bar(lo: float, hi: float, x: float, kind: str) -> Rectangle:
            color = {"whole": style.WHITE, "start": style.MUTED, "drop": style.DIM}[kind]
            r = style.tile(w, (hi - lo) * unit, color, opacity=0.45 if kind != "drop" else 0.25)
            return r.move_to(RIGHT * x + UP * (base + (lo + hi) / 2 * unit))

        f = {"bars": VGroup(bar(0, CANDIDATES, xs[0], "start"), bar(CASES, CANDIDATES, xs[1], "drop"),
                            bar(0, CASES, xs[2], "whole"), bar(TOTAL, CASES, xs[3], "drop"),
                            bar(0, TOTAL, xs[4], "whole"))}
        values = (str(CANDIDATES), f"−{CANDIDATES - CASES}", str(CASES), f"−{OTHER}", str(TOTAL))
        f["values"] = [style.label_text(v, color=style.WHITE).next_to(b, UP, buff=0.16) if v else None
                       for v, b in zip(values, f["bars"])]
        names = (("candidates",), ("merged",), ("cases",), ("not context", "or delegation"), ("failures",))
        f["names"] = VGroup(*[style.text_rows(*[style.label_text(n, color=style.MUTED) for n in rows], align=ORIGIN)
                              .next_to(RIGHT * x + UP * base, DOWN, buff=0.2) for rows, x in zip(names, xs)])
        f["floor"] = Line(RIGHT * (xs[0] - 0.9) + UP * base, RIGHT * (xs[-1] + 0.9) + UP * base, color=style.MUTED,
                          stroke_width=2).set_z_index(style.Z_BACKDROP)
        f["record"] = style.card(2.0, 3.0, style.MUTED, radius=0.08).move_to(LEFT * 5.55 + UP * 0.25)
        f["weeks"] = style.label_text("5 weeks", color=style.MUTED).next_to(f["record"], DOWN, buff=0.2)
        f["sweeps"] = VGroup(*[Line(LEFT * 0.7, RIGHT * 0.7, color=style.WHITE, stroke_width=3) for _ in range(6)])
        f["sweeps"].arrange(DOWN, buff=0.36).move_to(f["record"])
        f["sweep_word"] = style.label_text("6 sweeps", color=style.WHITE).next_to(f["record"], UP, buff=0.2)
        f["feed"] = style.glow_arrow(f["record"].get_right(), f["bars"][0].get_left(), color=style.MUTED,
                                     width=2.4, buff=0.15)
        return f

    def b_waterfall(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = self._waterfall()
        # "Six model sweeps read five weeks of that record and turned up 271 candidate failures."
        ctx.show(f["record"], f["weeks"], f["floor"], tag="record", run_time=0.4, nudge=False)
        self.play(LaggedStart(*[Create(l) for l in f["sweeps"]], lag_ratio=0.15), FadeIn(f["sweep_word"]),
                  run_time=ctx.at(ctx.said("Six model sweeps") + 0.02, 1.0))
        self._owned["sweeps"] = VGroup(f["sweeps"], f["sweep_word"])
        self.play(GrowArrow(f["feed"][1]), FadeIn(f["feed"][0]), run_time=ctx.at(ctx.said("turned up"), 0.4))
        self.play(GrowFromEdge(f["bars"][0], DOWN), FadeIn(f["values"][0]), FadeIn(f["names"][0]),
                  run_time=ctx.at(ctx.said("271"), 0.8))
        # "A larger model merged them into 193 cases."
        self.play(FadeIn(f["bars"][1]), FadeIn(f["values"][1]), FadeIn(f["names"][1]), run_time=ctx.at(ctx.said("merged"), 0.6))
        self.play(GrowFromEdge(f["bars"][2], DOWN), FadeIn(f["values"][2]), FadeIn(f["names"][2]),
                  run_time=ctx.at(ctx.said("into 193"), 0.8))
        self._owned["waterfall"] = VGroup(f["feed"], f["bars"][:3], *f["values"][:3], f["names"][:3])
        self._wf = f

    def _units(self) -> dict:
        cell = 0.34
        squares = VGroup(*[Square(side_length=cell).set_fill(style.PANEL_HI, opacity=0.95).set_stroke(style.WHITE, 1.8)
                           for _ in range(100)]).arrange_in_grid(cols=10, buff=0.09)
        squares.move_to(LEFT * 2.2 + UP * 0.2)
        hit = [i for i in range(100) if i % 4 == 1]           # 25 in 100, one in every four
        marks = VGroup(*[style.mark(height=0.26, width=0.09).move_to(squares[i]) for i in hit])
        keys = VGroup(VGroup(Square(side_length=cell).set_fill(style.PANEL_HI, 0.95).set_stroke(style.WHITE, 1.8),
                             style.label_text("100 worker starts", color=style.WHITE)),
                      VGroup(VGroup(Square(side_length=cell).set_fill(style.PANEL_HI, 0.95).set_stroke(style.WHITE, 1.8),
                                    style.mark(height=0.26, width=0.09)),
                             style.label_text("about 25 failures", color=style.WHITE)),
                      style.mono_text("153 in 610 starts", color=style.MUTED))
        keys[1][0][1].move_to(keys[1][0][0])
        for k in keys[:2]:
            k.arrange(RIGHT, buff=0.3)
        keys.arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(squares, RIGHT, buff=0.8)
        return {"squares": squares, "marks": marks, "keys": keys}

    def b_units(self, ctx):
        f, u = self._wf, self._units()
        # "153 of them were failures of context or delegation."
        self.play(FadeIn(f["bars"][3]), FadeIn(f["values"][3]), FadeIn(f["names"][3]), run_time=ctx.at(0.0, 0.5))
        self.play(GrowFromEdge(f["bars"][4], DOWN), FadeIn(f["values"][4]), FadeIn(f["names"][4]),
                  run_time=ctx.at(0.08, 0.7))
        self._owned["rest"] = VGroup(f["bars"][3:], *f["values"][3:], f["names"][3:])
        # "That's about 25 for every 100 workers I started."
        self.play(*[FadeOut(self._owned.pop(t)) for t in ("waterfall", "rest", "sweeps", "record")],
                  run_time=ctx.at(ctx.said("That's about"), 0.4))
        self.play(LaggedStart(*[FadeIn(s) for s in u["squares"]], lag_ratio=0.006), FadeIn(u["keys"][0]),
                  run_time=ctx.at(ctx.said("That's about") + 0.04, 0.8))
        self.play(LaggedStart(*[FadeIn(m, scale=1.6) for m in u["marks"]], lag_ratio=0.03), FadeIn(u["keys"][1]),
                  FadeIn(u["keys"][2], shift=UP * 0.1), run_time=ctx.at(ctx.said("25 for every"), 1.0))
        self.play(Indicate(u["keys"][0][1], color=style.WHITE, scale_factor=1.08),
                  run_time=ctx.at(ctx.said("workers I started"), 0.5))
        self._owned["units"] = VGroup(u["squares"], u["marks"], u["keys"])

    def _grid(self) -> VGroup:
        gold = set(caught_rows())
        grid = style.marks(TOTAL, cols=17, height=0.3, gap=(0.08, 0.12),
                           kinds={i: "caught" for i in gold})
        return grid.move_to(LEFT * 1.6 + UP * 0.2)

    def b_caught(self, ctx):
        grid = self._grid()
        plain = style.marks(TOTAL, cols=17, height=0.3, gap=(0.08, 0.12)).move_to(grid)
        count = style.label_text(f"{TOTAL} failures", color=style.WHITE).next_to(grid, RIGHT, buff=0.7).shift(UP * 0.45)
        gold = style.label_text(f"at least {CAUGHT} caught", color=style.CAUGHT)
        gold.next_to(count, DOWN, buff=0.4).align_to(count, LEFT)
        units = self._owned.pop("units")
        ctx.waive("stage_imbalance", "the caption lane's claim footer is counted as stage mass and outweighs 153 thin "
                  "marks; without it the grid sits 8 to 11% off centre (out/check geometry, t 27.3-30.7 s)")
        # "And the person I work for caught at least 47 of them himself": the starts give way to the 153.
        self.play(FadeOut(units), FadeIn(plain, lag_ratio=0.004), run_time=ctx.at(0.0, 0.5))
        self.play(FadeIn(count), run_time=ctx.at(0.0, 0.3))
        self.play(*[Transform(p, g) for p, g in zip(plain, grid) if g is not None and p is not None],
                  FadeIn(gold, shift=LEFT * 0.1), run_time=ctx.at(ctx.said("caught at least 47"), 0.6))
        self._owned["grid"] = VGroup(plain, count, gold)

    def _bar(self) -> dict:
        y, h = BAR_Y, 0.62
        f = {"grey": segment(SIZE + CROWDING, TOTAL, y, h, style.MUTED, style.MUTED, 0.45),
             "size": segment(0, SIZE, y, h, style.SIZE, style.SIZE, 1.0),
             "crowd": segment(SIZE, SIZE + CROWDING, y, h, style.PANEL_HI, style.SIZE, 1.0)}
        f["rest"] = segment(0, TOTAL, y, h, style.MUTED, style.MUTED, 0.45)
        f["total"] = style.label_text(f"{TOTAL} failures", color=style.WHITE).next_to(f["rest"], UP, buff=0.2)
        f["total"].align_to(f["rest"], RIGHT)
        # The three size cases, drawn large in a callout above the sliver.
        rows = VGroup()
        for name in SIZE_CASES:
            rows.add(VGroup(style.mark("size", height=0.36, width=0.1), style.label_text(name, color=style.WHITE))
                     .arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        box = style.card(rows.width + 0.7, rows.height + 0.5, style.SIZE).move_to(rows)
        callout = VGroup(box, rows).move_to(LEFT * 3.3 + UP * 1.2)
        f["callout"] = callout
        top = f["size"].get_top()
        f["zoom"] = VGroup(*[DashedLine(top + RIGHT * dx, box.get_corner(c), color=style.SIZE, stroke_width=2,
                                        dash_length=0.1) for dx, c in ((-0.04, DL), (0.04, DR))])
        f["zoom"].set_z_index(style.Z_EDGE)
        f["suspect"] = style.label_text("size", color=style.SIZE).next_to(f["size"], DOWN, buff=0.22).align_to(f["size"], LEFT)
        return f

    def b_bar(self, ctx):
        f = self._bar()
        grid = self._owned.pop("grid")
        # "Now the suspect.": the 153 marks fold into one bar.
        self.play(ReplacementTransform(grid[0], f["rest"]), FadeOut(grid[1:]), FadeIn(f["total"]),
                  run_time=ctx.at(0.0, 0.8))
        # "3 cases clearly came from size": the sliver of 3 in amber, drawn large above.
        self.play(GrowFromEdge(f["size"], LEFT), f["rest"].animate.become(segment(SIZE, TOTAL, BAR_Y, 0.62, style.MUTED,
                                                                                    style.MUTED, 0.45)),
                  FadeIn(f["suspect"]), run_time=ctx.at(ctx.said("3 cases"), 0.6))
        self.play(FadeIn(f["callout"][0]), Create(f["zoom"]), run_time=ctx.at(ctx.said("came from size"), 0.6))
        self._owned["bar"] = VGroup(f["rest"], f["size"], f["total"], f["suspect"])
        # "that truncated page, one worker that ran to 220,000 tokens and never reported, and one that polled its way
        # through 8 million."
        rows = f["callout"][1]
        for row, phrase in zip(rows, ("that truncated page", "one worker", "and one that polled")):
            self.play(FadeIn(row, shift=RIGHT * 0.12), run_time=ctx.at(ctx.said(phrase), 0.5))
            if phrase == "one worker":
                # "...and never reported."
                self.play(Indicate(row[1], color=style.WHITE, scale_factor=1.08),
                          run_time=ctx.at(ctx.said("never reported"), 0.6))
        self.play(Indicate(rows[2][1], color=style.WHITE, scale_factor=1.08), run_time=ctx.at(ctx.said("8 million"), 0.6))
        self._owned["callout"] = VGroup(f["callout"], f["zoom"])
        self._bar_f = f

    def b_crowding(self, ctx):
        f = self._bar_f
        o = self._owned
        lift = UP * (CROWD_Y - BAR_Y)
        f["grey"].shift(lift)
        f["crowd"].shift(lift)
        y, h = CROWD_Y, 0.62
        brace = BraceBetweenPoints(RIGHT * bar_x(0) + UP * (y - h / 2 - 0.1), RIGHT * bar_x(SIZE + CROWDING)
                                   + UP * (y - h / 2 - 0.1), direction=DOWN, color=style.WHITE)
        at_most = style.label_text("at most about 20", color=style.WHITE).next_to(brace, DOWN, buff=0.14)
        at_most.align_to(brace, LEFT)
        rule = style.label_text("18: rule in the prompt, broken", color=style.WHITE)
        rule.next_to(f["crowd"], UP, buff=0.22).align_to(f["crowd"], LEFT).shift(RIGHT * 0.25)
        untested = style.label_text("crowding: untested", color=style.MUTED).next_to(rule, UP, buff=0.2)
        untested.align_to(rule, LEFT)
        # The callout steps back; the bar rises into the room it leaves.
        o["bar"].remove(f["suspect"])
        self.play(FadeOut(o.pop("callout")), FadeOut(f["suspect"]), o["bar"].animate.shift(lift),
                  run_time=ctx.at(0.0, 0.5))
        # "Add 18 cases where a rule was in my prompt and I broke it anyway."
        self.play(GrowFromEdge(f["crowd"], LEFT), f["rest"].animate.become(f["grey"]), FadeIn(rule, shift=UP * 0.1),
                  run_time=ctx.at(ctx.said("Add 18"), 0.7))
        self.play(Indicate(rule, color=style.WHITE, scale_factor=1.06), run_time=ctx.at(ctx.said("broke it anyway"), 0.6))
        # "If crowding caused every one of them": the bound goes up with the if, long enough to read.
        self.play(GrowFromCenter(brace), FadeIn(at_most), run_time=ctx.at(ctx.said("If crowding"), 0.6))
        # "which nobody has tested"
        self.play(FadeIn(untested, shift=UP * 0.1), run_time=ctx.at(ctx.said("which nobody"), 0.5))
        # "that's still only about 20."
        self.play(Indicate(at_most, color=style.WHITE, scale_factor=1.08), run_time=ctx.at(ctx.said("still only"), 0.6))
        o["bar"].add(f["crowd"])
        o["notes"] = VGroup(rule, untested, brace, at_most)

    def b_deep(self, ctx):
        o = self._owned
        f = self._bar_f
        # The bar moves up out of the way, thin, for the closing beat.
        self.play(FadeOut(o.pop("notes")), FadeOut(f["total"]), run_time=ctx.at(0.0, 0.35))
        o["bar"].remove(f["total"])
        self.play(o["bar"].animate.stretch_to_fit_height(0.28).move_to(UP * 2.02 + RIGHT * (BAR_X0 + BAR_X1) / 2),
                  run_time=ctx.at(0.02, 0.6))
        o["bar"].set_opacity(0.45)
        cards = VGroup(*[style.card(0.72, 0.9, style.WHITE, radius=0.06) for _ in range(5)]).arrange(RIGHT, buff=0.3)
        cards.move_to(LEFT * 1.5 + UP * 0.9)
        for c in cards:
            c.add(VGroup(*[Line(LEFT * 0.2, RIGHT * 0.2, color=style.MUTED, stroke_width=2) for _ in range(3)])
                  .arrange(DOWN, buff=0.14).move_to(c))
        read = style.label_text("read in depth", color=style.WHITE).next_to(cards, RIGHT, buff=0.45)
        verdict = style.label_text("size: ruled out or only contributing", color=style.MUTED)
        verdict.next_to(read, DOWN, buff=0.2).align_to(read, LEFT)
        plot = charts.Plot((-3.3, -1.6, 0), 8.6, 0.01, (20000, 30000), (0, 1),
                           x_ticks=[(20000, "20,000"), (25000, "25,000"), (30000, "30,000")])
        plot.axes[1].set_opacity(0)
        tokens = style.label_text("prompt tokens", color=style.MUTED).next_to(plot.at(20000, 0), LEFT, buff=0.3)
        tokens.shift(UP * 0.12 + LEFT * 0.15)
        rows = (-0.25, -0.95)
        names = VGroup(style.label_text("case 1", color=style.WHITE), style.label_text("case 2", color=style.WHITE))
        for n, y in zip(names, rows):
            n.move_to(LEFT * 4.6 + UP * y)

        def end(x: float, y: float, color: str):
            return style.end_mark(color).move_to(plot.at(x, 0) + UP * (y + 1.6))

        a = end(24000, rows[0], style.MUTED)
        a_word = style.label_text("failed 24,000", color=style.WHITE).next_to(a, LEFT, buff=0.25)
        b_fail, b_work = end(27300, rows[1], style.MUTED), end(27700, rows[1], style.WHITE)
        b_bar = Line(b_fail.get_center(), b_work.get_center(), color=style.WHITE, stroke_width=4).set_z_index(style.Z_EDGE)
        b_fail_word = style.label_text("failed 27,300", color=style.WHITE).next_to(b_fail, LEFT, buff=0.25)
        b_work_word = style.label_text("worked 27,700", color=style.WHITE).next_to(b_work, RIGHT, buff=0.25)
        no_gap = style.label_text("no gap", color=style.WHITE).next_to(b_work_word, UP, buff=0.2).align_to(b_work_word, LEFT)

        # "Five cases picked for a closer look were read in depth."
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in cards], lag_ratio=0.12), FadeIn(read),
                  run_time=ctx.at(ctx.said("Five cases"), 0.9))
        # "In each, size was ruled out or only contributing."
        self.play(FadeIn(verdict, shift=UP * 0.1), run_time=ctx.at(ctx.said("In each"), 0.5))
        self._owned["cards"] = VGroup(cards, read, verdict)
        # "One failed at 24,000 tokens."
        self.play(Create(plot.axes[0]), FadeIn(plot.labels), FadeIn(tokens), FadeIn(names),
                  run_time=ctx.at(ctx.said("One failed"), 0.6))
        self.play(FadeIn(a, scale=1.6), FadeIn(a_word), run_time=ctx.at(ctx.said("24,000"), 0.5))
        self._owned["plot"] = VGroup(plot, tokens, names, a, a_word)
        # "In another, the failing turns had a median of 27,300 tokens"
        self.play(FadeIn(b_fail, scale=1.6), FadeIn(b_fail_word), run_time=ctx.at(ctx.said("27,300"), 0.5))
        # "and the turns that worked, 27,700."
        self.play(FadeIn(b_work, scale=1.6), Create(b_bar), FadeIn(b_work_word),
                  run_time=ctx.at(ctx.said("27,700"), 0.5))
        self.play(FadeIn(no_gap, shift=DOWN * 0.1), run_time=ctx.at(ctx.said("27,700") + 0.06, 0.5))
        self._owned["pair"] = VGroup(b_fail, b_work, b_bar, b_fail_word, b_work_word, no_gap)

    def b_rarely(self, ctx):
        o = self._owned
        f = self._bar_f
        h, x, y0 = 4.1, 0.0, -1.85
        unit = h / TOTAL
        upright = {"size": (0, SIZE), "crowd": (SIZE, SIZE + CROWDING), "rest": (SIZE + CROWDING, TOTAL)}
        targets = {}
        for key, (a, b) in upright.items():
            seg = f[key].copy().set_opacity(1)
            seg.stretch_to_fit_width(2.0).stretch_to_fit_height((b - a) * unit)
            seg.move_to(RIGHT * x + UP * (y0 + (a + b) / 2 * unit))
            targets[key] = seg
        targets["rest"].set_fill(style.MUTED, opacity=0.45)
        targets["size"].set_fill(style.SIZE, opacity=1)
        targets["crowd"].set_fill(style.PANEL_HI, opacity=1)
        rarely = style.label_text("rarely the cause", color=style.WHITE)
        rarely.next_to(targets["crowd"], RIGHT, buff=0.45).align_to(targets["size"], DOWN)
        total = style.label_text(f"{TOTAL}", color=style.WHITE).next_to(targets["rest"], LEFT, buff=0.3)
        # "So in this record, the size of the window was rarely the cause." The bar stands up, the amber at its foot.
        self.play(*[FadeOut(o.pop(t)) for t in ("cards", "plot", "pair")], run_time=ctx.at(0.0, 0.3))
        self.play(*[f[k].animate.become(targets[k]) for k in targets], FadeIn(total), FadeIn(rarely, shift=LEFT * 0.1),
                  run_time=ctx.at(0.05, 0.9))
        self.play(Indicate(rarely, color=style.WHITE, scale_factor=1.1), run_time=ctx.at(ctx.said("rarely"), 0.6))
        o["rarely"] = VGroup(rarely, total)
