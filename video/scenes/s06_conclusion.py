"""
Section 06: fact or conclusion, the heart of the video. The 17 stale-read steps as a slope: 20 percent as they
happened, 31 with the newest fact (its interval's lower end just reaching the first point), 62 with the fact and the
conclusion a rule draws from it, the blue fact card joined to the green conclusion card. Then the dumbbell of what did
not do that (thinking first, +8 points over all 42, its interval across zero) and of the bigger model (Sonnet given
the fact, 69 percent, beside the small model given the conclusion, 62, at a twentieth of the cost of a wake); the fix
as a pipe; and the one exception, five starts in five calls, which only a refusal in code stopped.

Every number is count.py's: the arms' means and their paired intervals on the difference (fresh +0.00 to +0.24,
imperative +0.21 to +0.62, reasoning -0.05 to +0.21), Sonnet's fresh arm 0.686, the cost per wake ($0.0020 Haiku on
its OpenRouter route, $0.0416 Sonnet), and E043's 5 of 5 starts and 0 of 5 after the refusal. An interval is drawn
on the arm's own point: the base plus the difference's ends. Round 21 and E043 are public replay items, drawn with the
made-up chip. Every wait inside a beat is anchored to the line's words (`ctx.said`).
"""
from __future__ import annotations

from manim import *

import style
from pipeline import charts
from pipeline.beats import Beat, BeatScene

# The stale-read arms (17 steps, 5 repeats): mean pass rate and the paired interval on the difference from base.
BASE, FRESH, CONCL = 20, 31, 62
FRESH_CI, CONCL_CI = (0.00, 0.24), (0.21, 0.62)
# All 42 steps, reasoning off and on; Sonnet given the fresh fact on the 17.
THINK_OFF, THINK_ON, THINK_CI = 23, 31, (-0.05, 0.21)
SONNET = 69
COST_SMALL, COST_SONNET = "$0.0020", "$0.0416"

# Why a sparse figure's balance is waived: qa.check_balance weighs the caption lane's footer with the stage.
FOOTER = 'the claim footer in the caption lane counts in the balance and outweighs a figure of thin lines; the figure itself sits centred on the stage'
SHIFT = RIGHT * 2.1         # the slope sits centred until the cards come in beside it

FACT = "The newest report is round 21"
CONCLUSION = "So the next round is 22"
STOP = ("a worker already has the job;", "do not start another")


def interval(x, lo: float, hi: float, color: str, cap: float = 0.14) -> VGroup:
    """A vertical interval from `lo` to `hi` (stage points' y) at x, capped at both ends."""
    line = Line([x, lo, 0], [x, hi, 0], color=color, stroke_width=3)
    caps = VGroup(*[Line([x - cap, y, 0], [x + cap, y, 0], color=color, stroke_width=3) for y in (lo, hi)])
    return VGroup(line, caps)


def slope() -> dict:
    """The three arms on one axis: base, the newest fact, the fact and its conclusion; the cards beside."""
    plot = charts.Plot((-5.4, -1.7, 0), 6.6, 3.6, (-0.55, 2.45), (0, 100),
                       y_ticks=((0, "0%"), (50, "50%"), (100, "100%")), y_title="pass rate")
    head = style.label_text("17 stale-read steps", color=style.WHITE).move_to([-1.9, 2.1, 0])
    cols = ("as it happened", "+ newest fact", "+ conclusion")
    colors = (style.WHITE, style.FACT, style.CONCLUSION)
    names = VGroup(*[style.label_text(c, color=k if i else style.MUTED).next_to(plot.at(i, 0), DOWN, buff=0.2)
                     for i, (c, k) in enumerate(zip(cols, colors))])
    dots = [Dot(plot.at(i, v), radius=0.12, color=k) for i, (v, k) in enumerate(zip((BASE, FRESH, CONCL), colors))]
    values = [style.label_text(f"{v}%", color=k, size="caption").next_to(d, RIGHT, buff=0.2).shift(DOWN * 0.26)
              for v, k, d in zip((BASE, FRESH, CONCL), colors, dots)]
    joins = [Line(dots[i].get_center(), dots[i + 1].get_center(), color=colors[i + 1], stroke_width=3.4)
             .set_z_index(style.Z_EDGE) for i in range(2)]
    x1, x2 = plot.at(1, 0)[0], plot.at(2, 0)[0]
    fresh_ci = interval(x1 - 0.3, plot.at(0, BASE + 100 * FRESH_CI[0])[1], plot.at(0, BASE + 100 * FRESH_CI[1])[1],
                        style.FACT)
    floor = DashedLine([values[0].get_right()[0] + 0.15, dots[0].get_center()[1], 0], [x1 - 0.3, dots[0].get_center()[1], 0],
                       color=style.MUTED,
                       dash_length=0.1, stroke_width=2)
    touch = style.label_text("+0.00 to +0.24", color=style.FACT, size="tiny").next_to(fresh_ci, LEFT, buff=0.2)
    touch.align_to(fresh_ci, UP)
    concl_ci = interval(x2 - 0.3, plot.at(0, BASE + 100 * CONCL_CI[0])[1], plot.at(0, BASE + 100 * CONCL_CI[1])[1],
                        style.CONCLUSION)
    concl_n = style.label_text("+0.21 to +0.62", color=style.CONCLUSION, size="tiny").next_to(concl_ci, LEFT, buff=0.2)
    concl_n.align_to(concl_ci, UP)
    times = style.label_text("3× the start", color=style.WHITE).move_to([x2 + 0.1, plot.at(0, 92)[1], 0])
    fact = style.fact_card(FACT).move_to([4.2, 1.05, 0])
    concl = style.conclusion_card(CONCLUSION).move_to([4.2, -0.55, 0])
    # Drawn edge to edge: connect() aims a card's boundary point off its corner when the two are stacked.
    arrow = style.glow_arrow(fact.get_bottom(), concl.get_top(), color=style.CONCLUSION, width=3.0, buff=0.08)
    chip = style.made_up_chip().move_to([4.2, -1.85, 0])
    return {"plot": plot, "head": head, "names": names, "dots": dots, "values": values, "joins": joins,
            "fresh_ci": VGroup(floor, fresh_ci, touch), "concl_ci": VGroup(concl_ci, concl_n), "times": times,
            "fact": fact, "concl": concl, "arrow": arrow, "chip": chip}


X0, X1 = -2.4, 3.0          # the dumbbells' 0 and 100 percent


def px(v: float) -> float:
    return X0 + (X1 - X0) * v / 100


def dumbbell() -> dict:
    """Thinking first, off and on, over all 42; Sonnet given the fact beside the small model given the conclusion."""
    y1, y2 = 1.05, -0.65
    scale = VGroup(*[style.label_text(t, color=style.MUTED, size="tiny").move_to([px(v), 2.05, 0])
                     for v, t in ((0, "0%"), (50, "50%"), (100, "100%"))])
    guides = VGroup(*[Line([px(0), y, 0], [px(100), y, 0], color=style.GRID, stroke_width=2).set_z_index(style.Z_BACKDROP)
                      for y in (y1, y2)])
    # Row one: thinking first.
    think = style.text_rows(style.label_text("think first", color=style.WHITE),
                            style.label_text("all 42 steps", color=style.MUTED))
    think.move_to([-6.3, y1, 0], aligned_edge=LEFT)
    off, on = style.end_mark(style.MUTED).move_to([px(THINK_OFF), y1, 0]), style.end_mark(style.WHITE).move_to([px(THINK_ON), y1, 0])
    bar1 = Line(off.get_center(), on.get_center(), color=style.WHITE, stroke_width=4).set_z_index(style.Z_EDGE)
    off_n = style.label_text(f"off {THINK_OFF}%", color=style.MUTED).next_to(off, DOWN, buff=0.2).align_to(off, RIGHT)
    on_n = style.label_text(f"on {THINK_ON}%", color=style.WHITE).next_to(on, UP, buff=0.2).align_to(on, LEFT)
    lo, hi = THINK_OFF + 100 * THINK_CI[0], THINK_OFF + 100 * THINK_CI[1]
    y_ci = y1 - 0.85
    noise = VGroup(Line([px(lo), y_ci, 0], [px(hi), y_ci, 0], color=style.WHITE, stroke_width=3),
                   *[Line([px(v), y_ci - 0.1, 0], [px(v), y_ci + 0.1, 0], color=style.WHITE, stroke_width=3)
                     for v in (lo, hi)])
    # Where "no change" falls on the interval: the off point, inside it.
    zero = VGroup(Line([px(THINK_OFF), y_ci - 0.16, 0], [px(THINK_OFF), y_ci + 0.16, 0], color=style.MUTED,
                       stroke_width=3),
                  style.label_text("interval", color=style.MUTED, size="tiny").next_to([px(lo), y_ci, 0], LEFT,
                                                                                     buff=0.2))
    plus = style.label_text("+8 points, within noise", color=style.WHITE).move_to([4.85, y1, 0])
    # Row two: the bigger model given the fact against the small model given the conclusion.
    big = style.text_rows(style.label_text("bigger model?", color=style.WHITE),
                          style.label_text("17 stale reads", color=style.MUTED))
    big.move_to([-6.3, y2, 0], aligned_edge=LEFT)
    small = style.end_mark(style.CONCLUSION).move_to([px(CONCL), y2, 0])
    sonnet = style.end_mark(style.FACT).move_to([px(SONNET), y2, 0])
    bar2 = Line(small.get_center(), sonnet.get_center(), color=style.MUTED, stroke_width=4).set_z_index(style.Z_EDGE)
    sonnet_n = style.label_text(f"Sonnet, the fact: {SONNET}%", color=style.FACT)
    sonnet_n.next_to(sonnet, UP, buff=0.22).set_x(px(SONNET))
    small_n = style.label_text(f"small model, the conclusion: {CONCL}%", color=style.CONCLUSION)
    small_n.next_to(small, DOWN, buff=0.22).set_x(px(CONCL) - 0.2)
    cost_big = style.boxed(style.label_text(f"{COST_SONNET} a wake", color=style.WHITE), pad=(0.3, 0.2))
    cost_big.move_to([5.35, sonnet_n.get_center()[1], 0])
    cost_small = style.boxed(style.label_text(f"{COST_SMALL} a wake", color=style.WHITE), pad=(0.3, 0.2))
    cost_small.move_to([5.35, small_n.get_center()[1], 0])
    ten = style.label_text("more than 10×", color=style.WHITE).next_to(cost_small, DOWN, buff=0.3)
    return {"scale": VGroup(scale, guides), "think": think, "row1": VGroup(off, off_n), "on": VGroup(bar1, on, on_n),
            "noise": VGroup(noise, zero), "plus": plus, "big": big, "small": VGroup(small, small_n),
            "sonnet": VGroup(bar2, sonnet, sonnet_n), "costs": VGroup(cost_big, cost_small), "ten": ten}


def pipe() -> dict:
    """The fix as a pipe: the fact into code, a rule's conclusion out, the small model reading the conclusion; above
    it, the two fixes it was not."""
    y = -0.45
    fact = style.fact_card(FACT).move_to([-4.3, y, 0])
    concl = style.conclusion_card(CONCLUSION).move_to([0.95, y, 0])
    arrow = style.fact_to_conclusion(fact, concl)
    bar = style.code_bar(length=0.9).move_to(arrow.get_center(), aligned_edge=ORIGIN)
    bar[1].next_to(bar[0], UP, buff=0.14)
    model = style.alpha(size=1.0).move_to([5.0, y, 0])
    small = style.label_text("small model", color=style.MUTED).next_to(model, DOWN, buff=0.22)
    reads = style.connect(concl, model, color=style.CONCLUSION, width=3.0)
    win = style.window(1.5, 0.85, label=None, lines=3).move_to([-2.4, 1.6, 0])
    win_n = style.label_text("a bigger window", color=style.MUTED).next_to(win, LEFT, buff=0.25)
    hexa = style.node("model", "", size=1.0).move_to([2.6, 1.6, 0])
    hexa_n = style.label_text("a bigger model", color=style.MUTED).next_to(hexa, RIGHT, buff=0.25)
    chip = style.made_up_chip().next_to(fact, DOWN, buff=0.45)
    return {"fact": fact, "concl": concl, "arrow": arrow, "bar": bar, "model": VGroup(model, small), "reads": reads,
            "window": VGroup(win, win_n), "bigger": VGroup(hexa, hexa_n), "chip": chip}


def stop() -> dict:
    """The conclusion line, the small model, its five answers and the worker each would start; the code that
    refuses them."""
    told = style.text_rows(*[style.label_text(t, color=style.WHITE) for t in STOP], align=LEFT)
    card = VGroup(style.card(told.width + 0.6, told.height + 0.5, style.CONCLUSION), told)
    told.move_to(card[0])
    card.move_to([-4.45, 0.2, 0])
    model = style.alpha(size=0.9).move_to([-1.2, 0.2, 0])
    answers = VGroup(*[style.boxed(style.mono_text("start a worker", size="tiny"), color=style.WRONG, pad=(0.4, 0.2))
                       for _ in range(5)]).arrange(DOWN, buff=0.14).move_to([1.15, 0.2, 0])
    worker = style.worker(size=0.55, name="worker").move_to([5.4, 0.2, 0])
    starts = VGroup(*[style.glow_arrow(a.get_right(), worker[0].get_left(), color=style.WRONG, width=2.2, buff=0.12)
                      for a in answers])
    count = style.label_text("5 of 5", color=style.WRONG).next_to(answers, UP, buff=0.25)
    calls = style.label_text("calls", color=style.MUTED, size="tiny").next_to(count, RIGHT, buff=0.2)
    style.sit(calls, style.baseline(count))
    chip = style.made_up_chip().next_to(card, DOWN, buff=0.4)
    bar = style.code_bar(length=answers.height + 0.2).move_to([3.4, 0.2, 0])
    bar[1].next_to(bar[0], UP, buff=0.14)
    held = VGroup(*[style.glow_arrow(a.get_right(), [bar[0].get_left()[0], a.get_center()[1], 0], color=style.MUTED,
                                     width=2.2, buff=0.12) for a in answers])
    none = style.label_text("0 of 5 start", color=style.WHITE).next_to(worker, DOWN, buff=0.35)
    real = style.boxed(style.label_text("fired once in real use", color=style.MUTED), pad=(0.4, 0.22))
    real.move_to([-2.6, -1.85, 0])
    three = style.label_text("episode 3: prose against code", color=style.WHITE)
    three.move_to([3.4, -1.85, 0])
    return {"card": card, "model": model,
            "in": style.glow_arrow(card.get_right(), model.get_left(), color=style.CONCLUSION, width=3.0, buff=0.1),
            "out": VGroup(*[style.glow_arrow(model.get_right(), a.get_left(), color=style.MUTED, width=2.2, buff=0.12)
                            for a in answers]),
            "answers": answers, "worker": worker, "starts": starts, "count": VGroup(count, calls), "chip": chip,
            "bar": bar, "held": held, "none": none, "real": real, "three": three}


class S06Conclusion(BeatScene):
    """Fact or conclusion: handing the small model what a rule concludes, not only the fact, tripled its pass rate."""

    section_id = "06_fact_or_conclusion"
    title = "Fact or Conclusion"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("The biggest family was the stale read", self.b_base, kind="slope"),
            Beat("First fix: put the newest fact", self.b_fresh),
            Beat("Second fix: the same fact", self.b_concl),
            Beat("Letting the model think first", self.b_rivals, kind="dumbbell"),
            Beat("So the cheap fix here wasn't", self.b_pipe, kind="flow"),
            Beat("With one exception.", self.b_stop, kind="side-by-side"),
            Beat("Refused in code", self.b_refused),
        ]

    def put(self, ctx, tag: str, mob: Mobject, phrase: str | None = None, frac: float = 0.0, anim=FadeIn,
            run_time: float = 0.6) -> Mobject:
        """Bring `mob` on as the line reaches `phrase` (else `frac` of the window), owned under `tag`."""
        rt = ctx.at(ctx.said(phrase) if phrase else frac, run_time)
        self.play(anim(mob), run_time=rt)
        self._owned[tag] = mob
        return mob

    # ---------------------------------------------------------------- beats --
    def b_base(self, ctx):
        f = self.f = slope()
        self.slope_parts = VGroup(f["plot"], f["head"], *f["names"], *f["dots"], *f["values"], *f["joins"],
                                  f["fresh_ci"], f["concl_ci"], f["times"]).shift(SHIFT)
        ctx.waive("stage_imbalance", FOOTER)
        # "The biggest family was the stale read: 17 replayed steps where I acted on an old fact."
        ctx.show(f["plot"], tag="plot", run_time=0.6, nudge=False)
        self.put(ctx, "head", f["head"], phrase="17 replayed steps", run_time=0.4)
        # "Left as they happened, I got them right 20 percent of the time."
        self.put(ctx, "base", VGroup(f["names"][0], f["dots"][0]), phrase="Left as they happened",
                 anim=lambda m: FadeIn(m, scale=1.3), run_time=0.5)
        self.put(ctx, "base_n", f["values"][0], phrase="20 percent", run_time=0.4)

    def b_fresh(self, ctx):
        f = self.f
        shown = {id(m) for t in ("plot", "head", "base", "base_n") for m in self._owned[t].get_family()}
        on = [m for m in self.slope_parts if id(m) in shown]
        for m in self.slope_parts:
            if id(m) not in shown:
                m.shift(-SHIFT)
        self.play(*[m.animate.shift(-SHIFT) for m in on], run_time=ctx.at(0.0, 0.6))
        # "First fix: put the newest fact in front of me."
        self.put(ctx, "fact", VGroup(f["fact"], f["chip"]), phrase="put the newest fact",
                 anim=lambda m: FadeIn(m, shift=LEFT * 0.2), run_time=0.5)
        self.play(Indicate(f["fact"][1], color=style.WHITE, scale_factor=1.05),
                  run_time=ctx.at(ctx.said('"The newest report'), 0.6))
        # "That moved it to 31 percent"
        self.put(ctx, "fresh", VGroup(f["names"][1], f["joins"][0], f["dots"][1], f["values"][1]),
                 phrase="That moved it", anim=lambda m: LaggedStart(FadeIn(m[0]), Create(m[1]), FadeIn(m[2], scale=1.3),
                                                                    FadeIn(m[3]), lag_ratio=0.3), run_time=0.9)
        # "an interval that just touches zero": its lower end at the first point.
        self.put(ctx, "fresh_ci", f["fresh_ci"], phrase="an interval",
                 anim=lambda m: LaggedStart(GrowFromEdge(m[1], DOWN), Create(m[0]), FadeIn(m[2]), lag_ratio=0.4),
                 run_time=0.9)

    def b_concl(self, ctx):
        f = self.f
        # "Second fix: the same fact, plus what a rule concludes from it. "So the next round is 22.""
        self.play(Indicate(f["fact"][0], color=style.FACT, scale_factor=1.04),
                  run_time=ctx.at(ctx.said("the same fact"), 0.5))
        self.put(ctx, "concl", VGroup(f["arrow"], f["concl"]), phrase="plus what a rule",
                 anim=lambda m: LaggedStart(GrowArrow(m[0][1]), FadeIn(m[0][0]), FadeIn(m[1], shift=UP * 0.15),
                                            lag_ratio=0.3), run_time=0.8)
        self.play(Indicate(f["concl"][1], color=style.WHITE, scale_factor=1.05),
                  run_time=ctx.at(ctx.said('"So the next round'), 0.6))
        # "62 percent."
        self.put(ctx, "concl_pt", VGroup(f["names"][2], f["joins"][1], f["dots"][2], f["values"][2]),
                 phrase="62 percent", anim=lambda m: LaggedStart(FadeIn(m[0]), Create(m[1]), FadeIn(m[2], scale=1.3),
                                                                 FadeIn(m[3]), lag_ratio=0.25), run_time=0.8)
        self.put(ctx, "concl_ci", f["concl_ci"], phrase="62 percent",
                 anim=lambda m: FadeIn(m), run_time=0.4)
        # "Three times the start."
        self.put(ctx, "times", f["times"], phrase="Three times", run_time=0.4)

    def b_rivals(self, ctx):
        ctx.clear_stage(run_time=0.35)
        ctx.waive("stage_imbalance", FOOTER)
        f = dumbbell()
        # "Letting the model think first didn't do that: 8 points over all 42 steps, within noise."
        ctx.show(f["scale"], f["think"], f["row1"], tag="row1", run_time=0.5, nudge=False)
        self.put(ctx, "on", f["on"], phrase="didn't do that", anim=lambda m: LaggedStart(Create(m[0]), FadeIn(m[1]),
                                                                                    FadeIn(m[2]), lag_ratio=0.3),
                 run_time=0.7)
        self.put(ctx, "plus", f["plus"], phrase="8 points", run_time=0.4)
        self.put(ctx, "noise", f["noise"], phrase="within noise", anim=Create, run_time=0.5)
        # "A larger model, Sonnet, given the bare fact, reached 69 percent on those 17"
        self.put(ctx, "big", VGroup(f["big"], f["small"]), phrase="A larger model", run_time=0.5)
        self.put(ctx, "sonnet", f["sonnet"], phrase="reached 69", anim=lambda m: LaggedStart(Create(m[0]), FadeIn(m[1]),
                                                                                         FadeIn(m[2]), lag_ratio=0.3),
                 run_time=0.7)
        # "but at more than ten times the cost of each wake."
        self.put(ctx, "costs", f["costs"], phrase="but at more than",
                 anim=lambda m: LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in m], lag_ratio=0.4), run_time=0.7)
        self.put(ctx, "ten", f["ten"], phrase="the cost of each wake", run_time=0.4)

    def b_pipe(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = pipe()
        # "So the cheap fix here wasn't a bigger window or a bigger model."
        self.put(ctx, "window", f["window"], phrase="a bigger window", run_time=0.4)
        self.put(ctx, "bigger", f["bigger"], phrase="or a bigger model", run_time=0.4)
        # "It was handing the small model the conclusion"
        self.put(ctx, "fact", VGroup(f["fact"], f["chip"]), phrase="It was handing", run_time=0.4)
        self.put(ctx, "model", f["model"], phrase="the small model", run_time=0.4)
        self.put(ctx, "concl", VGroup(f["reads"], f["concl"]), phrase="the conclusion,",
                 anim=lambda m: AnimationGroup(
                     LaggedStart(FadeIn(m[1], shift=RIGHT * 0.15), GrowArrow(m[0][1]), FadeIn(m[0][0]), lag_ratio=0.3),
                     # the two rejected fixes dim as the conclusion lands, not before: each is read first
                     f["window"].animate.set_opacity(0.5), f["bigger"].animate.set_opacity(0.5)), run_time=0.7)
        # "which code can work out before I read anything."
        self.put(ctx, "code", VGroup(f["arrow"], f["bar"]), phrase="can work out",
                 anim=lambda m: LaggedStart(GrowArrow(m[0][1]), FadeIn(m[0][0]), GrowFromCenter(m[1]),
                                            lag_ratio=0.3), run_time=0.7)
        self.play(*style.highlight(f["model"][0], style.CONCLUSION), run_time=ctx.at(ctx.said("before I read"), 0.5))

    def b_stop(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = self.f = stop()
        # "Told the same way that a worker already had the job, and not to start another"
        self.put(ctx, "card", VGroup(f["card"], f["chip"]), phrase="Told the same way", run_time=0.5)
        self.put(ctx, "worker", f["worker"], phrase="a worker already had", run_time=0.4)
        self.put(ctx, "model", VGroup(f["in"], f["model"]), phrase="and not to start", run_time=0.5)
        # "the small model started one anyway, in 5 calls of 5."
        self.put(ctx, "answers", VGroup(f["out"], f["answers"]), phrase="started one anyway",
                 anim=lambda m: LaggedStart(*[FadeIn(VGroup(o, a), shift=RIGHT * 0.1) for o, a in zip(m[0], m[1])],
                                            lag_ratio=0.2), run_time=1.0)
        self.put(ctx, "starts", VGroup(f["starts"], f["count"]), phrase="in 5 calls",
                 anim=lambda m: LaggedStart(*[GrowArrow(s[1]) for s in m[0]], FadeIn(m[1]), lag_ratio=0.15),
                 run_time=0.8)

    def b_refused(self, ctx):
        f = self.f
        # "Refused in code, that start disappeared from the replay."
        self.play(GrowFromCenter(f["bar"][0]), FadeIn(f["bar"][1]), run_time=ctx.at(0.02, 0.5))
        self._owned["bar"] = f["bar"]
        self.play(*[ReplacementTransform(s, h) for s, h in zip(f["starts"], f["held"])],
                  run_time=ctx.at(ctx.said("that start disappeared"), 0.7))
        self._owned["starts"] = VGroup(f["held"], f["count"])
        self.put(ctx, "none", f["none"], phrase="disappeared", run_time=0.4)
        self.play(*[a.animate.set_opacity(0.4) for a in f["answers"]], run_time=ctx.at(ctx.said("from the replay"), 0.4))
        # "In real use, the refusal has fired once so far: ... it stopped a second worker on a job one already had."
        self.put(ctx, "real", f["real"], phrase="In real use", run_time=0.4)
        # Its outline pulses, not its fill: an Indicate tinted the card and left the grey words at 4.0:1.
        self.play(f["real"][0].animate(rate_func=there_and_back).set_stroke(style.WHITE, width=4),
                  run_time=ctx.at(ctx.said("fired once"), 0.6))
        self.play(Indicate(f["held"], color=style.CODE, scale_factor=1.1), run_time=ctx.at(ctx.said("it stopped"), 0.6))
        self.play(Indicate(f["bar"][0], color=style.CODE, scale_factor=1.1), run_time=ctx.at(ctx.said("a job one"), 0.5))
        # "Episode three tests the same split, prose against code, on coding agents."
        self.put(ctx, "three", f["three"], phrase="Episode three", run_time=0.4)
        self.play(Indicate(f["bar"][0], color=style.CODE, scale_factor=1.15), run_time=ctx.at(ctx.said("prose against code"), 0.6))
        self.play(*style.highlight(f["model"], style.WHITE), run_time=ctx.at(ctx.said("on coding agents"), 0.5))
