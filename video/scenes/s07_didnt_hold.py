"""
Section 07: what didn't hold. The scorecard of fixes from the plan, its five tested rows done and three new ones
waiting, each filled in turn beside a figure of what was changed: the word-for-word rule (31% to 29%), three times
the rules in the window (+2 points on one route, 0 on the other), the pinned list a compaction study recommends
(under 1 point). Then the claim ledger: the exception said to hold on two steps, 9 calls in 10, struck, beside what
the run files hold. Then the weekly rate per 100 starts, 33, 26, 32, 20, 17, greying under the three reasons it is
not evidence.

Every number is the script's (experiment/count.py prints them: the verbatim arm, the loaded arms, the pinned arm, the
stop, the weekly counts). The five tested rows' values are section 6's lines.
"""
from __future__ import annotations

from manim import *

import style
from pipeline import charts, stage
from pipeline.beats import Beat, BeatScene

DONE = {"the newest fact": "31%", "fact + conclusion": "62%", "think first": "+8 points",
        "a bigger model": "69%", "refuse in code": "start gone"}
QUOTE, RULES, PINNED = style.FIXES[5:]
FILLED = {QUOTE: "31% → 29%", RULES: "+2 / +0.2 points", PINNED: "< 1 point"}
WIDTH = 6.2           # the scorecard's width, name to slot
PANEL_X = 3.85        # the centre of the panel beside it, once it has moved left
WEEKS = (33, 26, 32, 20, 17)   # failures per 100 worker starts, weeks 1 to 5 (count.py: 33.3 26.2 31.9 20.0 16.8)
NOTES = {2: ("search", "began"), 4: ("almost", "unwatched"), 5: ("57 dead", "starts")}


def spine() -> VGroup:
    """The scorecard: the five tested rows done and grey, the three new ones waiting. Each row VGroup(name, slot,
    band)."""
    rows = style.scorecard(style.FIXES, values=DONE, lit="", width=WIDTH)
    rows.arrange(DOWN, buff=0.24, aligned_edge=LEFT)
    for row in rows:
        row.add(style.band(WIDTH + 0.5, 0.44).move_to([row.get_center()[0], row[0].get_center()[1], 0]))
    # A tenth larger than the type scale's label: eight rows at 22 pt left half the stage empty.
    return rows.scale(1.1)


def bar(value: float, color: str, unit: float = 0.055, width: float = 0.75) -> Rectangle:
    """A bar of `value` percent standing on y = 0."""
    return style.tile(width, value * unit, color, opacity=0.3).move_to(ORIGIN, aligned_edge=DOWN)


def block(width: float = 1.7) -> VGroup:
    """One load of the rules: a grey card of ruled lines."""
    body = style.card(width, 0.46, style.MUTED, radius=0.06)
    lines = VGroup(*[Line(LEFT * width * 0.34, RIGHT * width * (0.34 if i else 0.1), color=style.MUTED,
                          stroke_width=2, stroke_opacity=0.7) for i in range(2)]).arrange(DOWN, buff=0.12)
    return VGroup(body, lines.move_to(body))


def pinned_list() -> VGroup:
    """The pinned list of standing decisions: a card of three lines with a pin at its top. VGroup(card, lines, pin,
    word)."""
    body = style.card(2.2, 1.3, style.WHITE, radius=0.08)
    lines = VGroup(*[Line(LEFT * 0.75, RIGHT * (0.75 if i % 2 == 0 else 0.35), color=style.WHITE, stroke_width=2.4,
                          stroke_opacity=0.8) for i in range(3)]).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
    lines.move_to(body).shift(DOWN * 0.05)
    pin = VGroup(Line(UP * 0.0, DOWN * 0.22, color=style.WHITE, stroke_width=3),
                 Circle(radius=0.11, color=style.WHITE).set_fill(style.WHITE, opacity=1).shift(UP * 0.05))
    pin.move_to(body.get_top())
    word = style.label_text("pinned decisions", color=style.WHITE, size="tiny").next_to(body, UP, buff=0.3)
    return VGroup(body, lines, pin, word)


def squares(n_lit: int, total: int = 5, color: str = style.WRONG) -> VGroup:
    """`total` calls, the first `n_lit` filled in `color` (each answered "start a worker"), the rest empty."""
    out = VGroup()
    for i in range(total):
        sq = Square(side_length=0.26)
        if i < n_lit:
            sq.set_fill(color, opacity=0.9).set_stroke(color, width=1.6)
        else:
            sq.set_fill(style.PANEL_HI, opacity=0.9).set_stroke(style.MUTED, width=1.6)
        out.add(sq)
    return out.arrange(RIGHT, buff=0.1)


class S07DidntHold(BeatScene):
    """07: three fixes that made no clear difference, a claim struck, and a trend that is not evidence."""

    section_id = "07_what_didn_t_hold"
    title = "What Didn't Hold"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("Three fixes I expected to help made no clear difference", self.b_spine, kind="scorecard"),
            Beat("A rule telling me to quote people word for word", self.b_quote),
            Beat("more characters of my rules every turn, three times the usual", self.b_rules),
            Beat("A pinned list of standing decisions", self.b_pinned),
            Beat("One claim of my own didn't survive either", self.b_ledger, kind="ledger"),
            Beat("And my failure rate fell from", self.b_line, kind="line"),
            Beat("It isn't evidence of it", self.b_grey),
        ]

    # ------------------------------------------------------------ scorecard --
    def b_spine(self, ctx):
        rows = spine()
        stage.fit(rows, stage.STAGE)
        done, new = rows[:5], rows[5:]
        ctx.waive("text_too_brief", "this line's claim chip (the script's tag) is up only as long as the 2.5 s "
                                    "line is spoken, and the next line's chip keeps its kind, measured; the scene "
                                    "does not set it")
        # "Three fixes I expected to help": the tested rows stand, grey; three new rows arrive, each waiting.
        ctx.play(LaggedStart(*[FadeIn(r) for r in done], lag_ratio=0.12), run_time=0.7)
        self._own("done", done)
        ctx.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in new], lag_ratio=0.3), run_time=ctx.at(0.18, 1.0))
        self._own("new", new)
        # "made no clear difference": the three empty slots flash.
        ctx.play(*[Indicate(r[1], color=style.WHITE, scale_factor=1.1) for r in new],
                 run_time=ctx.at(ctx.said("no clear difference"), 0.7))

    def light(self, ctx, i: int):
        """Row i of the new three turns white, its band brighter; the one before it dims back."""
        new = self._owned["new"]
        anims = [new[i][0].animate.set_color(style.WHITE), new[i][-1].animate.set_stroke(style.MUTED, width=2)]
        if i:
            anims += [new[i - 1][0].animate.set_color(style.MUTED),
                      new[i - 1][-1].animate.set_stroke(style.GRID, width=1.4)]
            anims.append(self._owned[f"value{i - 1}"].animate.set_color(style.MUTED))
        return anims

    def fill(self, ctx, i: int, frac: float):
        """Swap row i's dashed slot for its value, set on the row's line."""
        row = self._owned["new"][i]
        name = style.FIXES[5 + i]
        value = style.label_text(FILLED[name], color=style.WHITE)
        value.move_to(row[1], aligned_edge=RIGHT)
        style.sit(value, style.baseline(row[0]))
        slot = row[1]
        row.remove(slot)
        self.add(slot)
        ctx.play(FadeOut(slot), FadeIn(value, shift=LEFT * 0.15), run_time=ctx.at(frac, 0.5))
        self._owned[f"value{i}"] = value

    # ---------------------------------------------------------------- quote --
    def b_quote(self, ctx):
        done, new = self._owned["done"], self._owned["new"]
        shift = RIGHT * (stage.STAGE.left + 0.2 - VGroup(done, new).get_left()[0])
        ctx.play(*[r.animate.shift(shift) for r in (*done, *new)], run_time=0.5)
        ctx.play(*self.light(ctx, 0), run_time=0.3)
        # "A rule telling me to quote people word for word in my briefs": the rule, as it reads.
        rule = style.boxed(style.mono_text("quote people word for word"), style.MUTED, pad=(0.44, 0.3))
        rule.move_to([PANEL_X, 1.55, 0])
        ctx.show(rule, tag="rule", anim=lambda m: FadeIn(m, shift=DOWN * 0.15), run_time=ctx.at(0.04, 0.5),
                 nudge=False)
        # "31 percent before": a bar; "29 after": a second beside it, barely lower.
        base_y = -1.75
        before, after = bar(31, style.MUTED), bar(29, style.WHITE)
        before.move_to([PANEL_X - 0.75, base_y, 0], aligned_edge=DOWN)
        after.move_to([PANEL_X + 0.75, base_y, 0], aligned_edge=DOWN)
        floor = Line([PANEL_X - 1.6, base_y, 0], [PANEL_X + 1.6, base_y, 0], color=style.MUTED, stroke_width=2)
        floor.set_z_index(style.Z_BACKDROP)
        heads = VGroup(style.label_text("31%"), style.label_text("29%"))
        heads[0].next_to(before, UP, buff=0.16)
        heads[1].next_to(after, UP, buff=0.16)
        feet = VGroup(style.label_text("before", color=style.MUTED, size="tiny").next_to(before, DOWN, buff=0.18),
                      style.label_text("after", color=style.MUTED, size="tiny").next_to(after, DOWN, buff=0.18))
        style.sit(feet[1], style.baseline(feet[0]))
        ctx.show(floor, before, heads[0], feet[0], tag="before", anim=lambda m: FadeIn(m, shift=UP * 0.2),
                 run_time=ctx.at(ctx.said("31 percent"), 0.5), nudge=False)
        ctx.show(after, heads[1], feet[1], tag="after", anim=lambda m: FadeIn(m, shift=UP * 0.2),
                 run_time=ctx.at(ctx.said("29 after"), 0.5), nudge=False)
        self.fill(ctx, 0, ctx.said("29 after") + 0.08)
        verdict = style.caption_text("within noise", color=style.WHITE).move_to([PANEL_X, 0.8, 0])
        ctx.show(verdict, tag="verdict", run_time=ctx.at(ctx.said("29 after") + 0.14, 0.4), nudge=False)

    # ---------------------------------------------------------------- rules --
    def b_rules(self, ctx):
        ctx.retire("rule", "before", "after", "verdict", run_time=0.3)
        ctx.play(*self.light(ctx, 1), run_time=0.4)
        # "Loading 30,000 more characters of my rules every turn": the window, one load of rules in it.
        wx, wy = PANEL_X - 1.7, -0.35
        loads = VGroup(*[block(1.55) for _ in range(3)]).arrange(UP, buff=0.14)
        loads.move_to([wx, wy, 0], aligned_edge=DOWN)
        frame_small = style.window(width=2.0, height=loads[0].height + 0.36, label=None, lines=1)[0]
        frame_small.move_to(loads[0])
        frame_big = style.window(width=2.0, height=loads.height + 0.36, label=None, lines=1)[0]
        frame_big.move_to(loads)
        word = style.label_text("my rules, each turn", color=style.WINDOW)
        word.next_to(frame_small, DOWN, buff=0.2)
        ctx.show(frame_small, loads[0], word, tag="window", run_time=0.4, nudge=False)
        more = style.mono_text("+30,000 characters", size="tiny").next_to(frame_big, UP, buff=0.2)
        # "three times the usual": two more loads, the window grows to hold them.
        t = ctx.at(ctx.said("three times the usual"), 0.8)
        self.play(Transform(frame_small, frame_big), FadeIn(loads[1], shift=UP * 0.2), FadeIn(loads[2], shift=UP * 0.3),
                  FadeIn(more), run_time=t)
        self._own("loads", VGroup(loads[1:], more))
        # "2 points on one route, almost none on the other, both within noise."
        rows = VGroup()
        for value, name in (("+2 points", "one route"), ("+0.2 points", "the other")):
            row = VGroup(style.label_text(value), style.label_text(name, color=style.MUTED)).arrange(RIGHT, buff=0.3)
            style.sit(row[1], style.baseline(row[0]))
            rows.add(row)
        rows.arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        rows.move_to([PANEL_X - 0.55 + rows.width / 2, 0.75, 0])  # clear of the window frame on its left
        ctx.show(rows[0], tag="route1", anim=lambda m: FadeIn(m, shift=LEFT * 0.15),
                 run_time=ctx.at(ctx.said("2 points on one route"), 0.4), nudge=False)
        ctx.show(rows[1], tag="route2", anim=lambda m: FadeIn(m, shift=LEFT * 0.15),
                 run_time=ctx.at(ctx.said("almost none on the other"), 0.4), nudge=False)
        self.fill(ctx, 1, ctx.said("almost none on the other") + 0.06)
        noise = style.label_text("both within noise", color=style.MUTED).next_to(rows, DOWN, buff=0.3).align_to(rows, LEFT)
        ctx.show(noise, tag="noise", run_time=ctx.at(ctx.said("both within noise"), 0.4), nudge=False)
        # "As a test of the context-window theory on my own steps, it found nothing clear."
        theory = style.label_text("the window theory, tested:", color=style.WHITE)
        answer = style.caption_text("nothing clear")
        VGroup(theory, answer).arrange(DOWN, buff=0.22).move_to([PANEL_X, -1.85, 0])
        ctx.show(theory, tag="theory", run_time=ctx.at(ctx.said("As a test"), 0.4), nudge=False)
        self.play(*style.highlight(frame_small, style.WINDOW), run_time=ctx.at(ctx.said("context-window"), 0.5))
        ctx.show(answer, tag="nothing", anim=lambda m: FadeIn(m, scale=1.2), run_time=ctx.at(ctx.said("it found nothing"), 0.4),
                 nudge=False)

    # --------------------------------------------------------------- pinned --
    def b_pinned(self, ctx):
        ctx.retire("window", "loads", "route1", "route2", "noise", "theory", "nothing", run_time=0.3)
        ctx.play(*self.light(ctx, 2), run_time=0.4)
        # "A pinned list of standing decisions"
        pins = pinned_list().move_to([PANEL_X - 1.35, 0.85, 0])
        ctx.show(pins, tag="pins", anim=lambda m: FadeIn(m, shift=DOWN * 0.2), run_time=0.5, nudge=False)
        # "restored after each reset": the list goes, and comes back.
        reset = style.label_text("after each reset", color=style.MUTED, size="tiny").next_to(pins, DOWN, buff=0.25)
        t = ctx.at(ctx.said("restored after each reset"), 0.35)
        self.play(pins[0].animate.set_opacity(0.55), pins[1].animate.set_opacity(0.5), run_time=t)
        self.play(pins[0].animate.set_opacity(1), pins[1].animate.set_opacity(0.8), FadeIn(reset), run_time=0.45)
        self._own("reset", reset)
        # "which a compaction study found keeps constraints a summary loses"
        page = style.paper("compaction study", width=2.4, height=1.55)
        page[2].set_color(style.WHITE)
        date = style.label_text("2026", color=style.MUTED, size="tiny")
        page.move_to([PANEL_X + 1.45, 1.0, 0])
        date.next_to(page, DOWN, buff=0.18)
        ctx.show(page, date, tag="page", anim=lambda m: FadeIn(m, shift=LEFT * 0.2),
                 run_time=ctx.at(ctx.said("a compaction study"), 0.5), nudge=False)
        quote = style.label_text("keeps constraints a summary loses", color=style.WHITE)
        quote.move_to([PANEL_X, -0.95, 0])
        lit = page[1][1]
        self.play(lit.animate.set_stroke(style.WHITE, width=3.4, opacity=1), FadeIn(quote, shift=UP * 0.1),
                  run_time=ctx.at(ctx.said("keeps constraints"), 0.5))
        self._own("quote", quote)
        # "less than 1 point for my model."
        self.fill(ctx, 2, ctx.said("less than 1 point"))
        self.play(Indicate(self._owned["value2"], color=style.WHITE, scale_factor=1.15),
                  run_time=ctx.at(ctx.said("for my model"), 0.5))

    # --------------------------------------------------------------- ledger --
    def _ledger(self) -> dict:
        """The claim ledger: my claim, and what the run files say of it. Columns at fixed x."""
        x_claim, x_files = -5.9, 0.6
        heads = VGroup(style.label_text("my study said", color=style.MUTED),
                       style.label_text("the run files", color=style.MUTED))
        heads[0].move_to([x_claim, 1.75, 0], aligned_edge=LEFT)
        heads[1].move_to([x_files, 1.75, 0], aligned_edge=LEFT)
        style.sit(heads[1], style.baseline(heads[0]))
        claim = style.label_text("9 calls in 10, two steps").move_to([x_claim, 0.45, 0], aligned_edge=LEFT)
        band = style.band(12.8, 1.9).move_to([0, 0.45, 0])
        lines = VGroup()
        for n, words in ((5, "5 of 5 on one step"), (0, "0 of 5 on the other")):
            marks = squares(n)
            text = style.label_text(words)
            lines.add(VGroup(marks, text).arrange(RIGHT, buff=0.3))
        lines.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([x_files, 0.45, 0], aligned_edge=LEFT)
        for ln in lines:
            ln[0].set_y(ln[1].get_center()[1])
        strike = style.strike(claim)
        return dict(heads=heads, claim=claim, band=band, lines=lines, strike=strike)

    def b_ledger(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = self._ledger()
        # "One claim of my own didn't survive either": the claim, the run files' column still empty.
        ctx.show(f["band"], f["heads"], tag="ledger", run_time=0.4, nudge=False)
        ctx.play(FadeIn(f["claim"], shift=RIGHT * 0.15), run_time=0.6)
        self._own("claim", f["claim"])
        # "My study said that exception happened on two steps, 9 calls in 10."
        ctx.play(Indicate(f["claim"], color=style.WHITE, scale_factor=1.08), run_time=ctx.at(ctx.said("9 calls in 10"), 0.6))
        # "Checking the run files for this video": one step, five starts in five.
        one, other = f["lines"]
        self.play(LaggedStart(*[FadeIn(s, scale=0.6) for s in one[0]], lag_ratio=0.2), FadeIn(one[1]),
                  run_time=ctx.at(ctx.said("Checking the run files"), 0.8))
        self.play(LaggedStart(*[FadeIn(s, scale=0.6) for s in other[0]], lag_ratio=0.2), FadeIn(other[1]),
                  run_time=ctx.at(ctx.said("for this video"), 0.8))
        self._own("files", f["lines"])
        # "it was one step": the claim struck.
        self.play(Create(f["strike"]), f["claim"].animate.set_color(style.MUTED),
                  run_time=ctx.at(ctx.said("it was one step"), 0.5))
        self._own("strike", f["strike"])
        # "On the other, the conclusion did stop the start."
        self.play(Indicate(other, color=style.WHITE, scale_factor=1.06), run_time=ctx.at(ctx.said("On the other"), 0.7))

    # ----------------------------------------------------------------- line --
    def _plot(self) -> charts.Plot:
        return charts.Plot((-5.5, -1.3, 0), 9.4, 3.1, (0.5, 5.5), (0, 40),
                           x_ticks=[(w, str(w)) for w in range(1, 6)],
                           y_ticks=[(0, "0"), (20, "20"), (40, "40")])

    def b_line(self, ctx):
        ctx.clear_stage(run_time=0.35)
        plot = self._plot()
        title = style.label_text("failures per 100 worker starts", color=style.MUTED)
        title.next_to(plot.at(0.5, 40), UP, buff=0.3).align_to(plot.at(0.5, 40) + RIGHT * 0.3, LEFT)
        week = style.label_text("week", color=style.MUTED).next_to(plot.at(5.5, 0), RIGHT, buff=0.25)
        pts = [plot.at(w, v) for w, v in enumerate(WEEKS, 1)]
        dots = VGroup(*[Dot(p, radius=0.09, color=style.WHITE) for p in pts])
        # Above each point, but under the week-2 dip (its column carries a note above) and right of the last.
        values = VGroup(*[style.label_text(str(v)).next_to(p, DOWN if w == 2 else UP, buff=0.2)
                          for w, (v, p) in enumerate(zip(WEEKS[:4], pts), 1)])
        values.add(style.label_text(str(WEEKS[4])).next_to(pts[4], RIGHT, buff=0.2))
        # One segment a week, each a connector, so the frame gate judges the line it draws and not its box.
        segs = VGroup()
        for a, b in zip(pts, pts[1:]):
            seg = Line(a, b, color=style.WHITE, stroke_width=3.2).set_z_index(style.Z_EDGE)
            seg.qa_role = "edge"
            segs.add(seg)
        # "And my failure rate fell from 33 per 100 starts in the first week"
        ctx.show(plot, title, week, dots[0], values[0], tag="plot", run_time=0.45, nudge=False)
        self._own("first", VGroup(dots[0], values[0]))
        # "... to 17 in the last": the line runs down week by week as the words go from 33 to 17.
        a, b = ctx.said("33 per 100"), ctx.said("17 in the last")
        for i, seg in enumerate(segs):
            frac = a + (b - a) * i / len(segs)
            step = (b - a) * ctx.window / len(segs)
            self.play(Create(seg), FadeIn(dots[i + 1], scale=1.4), FadeIn(values[i + 1]),
                      run_time=ctx.at(frac, max(step - 0.05, 0.3)), rate_func=linear)
        self._own("path", VGroup(segs, dots[1:], values[1:]))
        # "I'd like that to be progress."
        side = VGroup(style.caption_text("33 → 17"), style.glow_arrow(UP * 0.5, DOWN * 0.5, color=style.WHITE),
                      style.label_text("progress?")).arrange(DOWN, buff=0.2)
        side.move_to([5.35, 0.75, 0])
        ctx.show(side, tag="side", anim=lambda m: FadeIn(m, shift=DOWN * 0.15),
                 run_time=ctx.at(ctx.said("I'd like that"), 0.5), nudge=False)
        self._plot_ref, self._segs, self._dots, self._values = plot, segs, dots, values

    # ----------------------------------------------------------------- grey --
    def b_grey(self, ctx):
        plot, side = self._plot_ref, self._owned["side"]
        # "It isn't evidence of it."
        hope = side[2]
        strike = style.strike(hope)
        verdict = style.label_text("not evidence").next_to(hope, DOWN, buff=0.3)
        self.play(Create(strike), hope.animate.set_color(style.MUTED), run_time=0.4)
        ctx.show(verdict, tag="verdict", anim=lambda m: FadeIn(m, shift=UP * 0.1), run_time=0.4, nudge=False)
        self._own("strike", strike)
        # Three notes, each over its week's column; the line greys as they come.
        top = plot.at(0.5, 40)[1]
        cues = {2: "The search for failures", 4: "one week went almost unwatched", 5: "the last week's starts"}
        for week, words in NOTES.items():
            x = plot.at(week, 0)[0]
            col = Rectangle(width=1.6, height=top - plot.at(0, 0)[1]).set_fill(style.GRID, opacity=0.3)
            col.set_stroke(width=0).move_to([x, (top + plot.at(0, 0)[1]) / 2, 0]).set_z_index(style.Z_BACKDROP)
            note = style.text_rows(*[style.label_text(w, color=style.WHITE) for w in words], buff=0.2, align=ORIGIN)
            note.move_to([x, top - 0.1 - note.height / 2, 0])
            t = ctx.at(ctx.said(cues[week]), 0.5)
            anims = [FadeIn(col), FadeIn(note, shift=DOWN * 0.1)]
            if week == 2:
                # One by one: the first dot and value sit inside the plot's own group, and a wrapper round them
                # would lift them out of it and lose them when it went (07 b07 lost week 1's point that way).
                anims += [*[s.animate.set_stroke(style.DIM) for s in self._segs],
                          *[d.animate.set_color(style.MUTED) for d in self._dots],
                          *[v.animate.set_color(style.MUTED) for v in self._values]]
            self.play(*anims, run_time=t)
            self._own(f"note{week}", VGroup(col, note))
        # The last words: the whole trend sits under its three notes.
        self.play(Indicate(verdict, color=style.WHITE, scale_factor=1.1),
                  run_time=ctx.at(ctx.said("died within seconds"), 0.6))
