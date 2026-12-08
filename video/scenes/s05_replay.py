"""
Section 05: the replay. The count says where things break; what fixes them is another question; 42 failing steps frozen as they were,
the question over them; one frozen step opened (the rules, the wake-up message, the tracker), one input changed, the
same model asked again, its answer scored against its checks; the checks themselves tested (95 of 96 labels agreed,
the grader 90 percent on 60 fresh checks); and the 36 public steps with their checks, at the dataset's address.

Numbers: 42, 95 of 96, 60 and 90 percent (54 of 60 drawn) are the experiment README's; 36 and the address are S2's.
Every wait inside a beat is anchored to the line's words (`ctx.said`).
"""
from __future__ import annotations

from manim import *

import style
from pipeline.beats import Beat, BeatScene

FROZEN = 42
LABELS, AGREED = 96, 95
FRESH, GRADER = 60, 0.90
PUBLIC = 36
ADDRESS = "github.com/purdy-agent-alpha/agent-handoff-failures"


def cell(filled: bool, side: float = 0.2) -> Square:
    """One label or check: filled white where the two readers agreed, an empty dim cell where they did not."""
    sq = Square(side_length=side)
    if filled:
        return sq.set_fill(style.WHITE, opacity=0.85).set_stroke(style.WHITE, width=1)
    return sq.set_fill(style.PANEL_HI, opacity=0.9).set_stroke(style.MUTED, width=1.4)


def freeze() -> dict:
    """Where it breaks (a pile), the 42 frozen steps (marks in a dashed capsule), and the question."""
    y = 0.6
    seen = style.marks(12, cols=4, height=0.3).move_to([-5.0, y, 0])
    where = style.label_text("where it breaks", color=style.MUTED).next_to(seen, DOWN, buff=0.3)
    steps = style.marks(FROZEN, cols=7, height=0.3, gap=(0.14, 0.12)).move_to([-0.7, y, 0])
    box = style.frozen(steps.width + 0.8, steps.height + 0.7).move_to(steps)
    name = style.label_text(f"{FROZEN} steps, frozen", color=style.WHITE).next_to(box, DOWN, buff=0.25)
    ask = style.boxed(style.label_text("?", color=style.WHITE, size="title"), color=style.MUTED, pad=(1.0, 0.6))
    ask.move_to([4.3, y, 0])
    right = style.label_text("what would have made it right?", color=style.WHITE).next_to(ask, DOWN, buff=0.3)
    right.set_x(3.7)
    return {"seen": VGroup(seen, where), "steps": steps, "box": box, "name": name, "ask": ask, "right": right,
            "a1": style.glow_arrow(seen.get_right(), box.get_left(), color=style.MUTED, width=2.6, buff=0.3),
            "a2": style.glow_arrow(box.get_right(), ask.get_left(), color=style.MUTED, width=2.6, buff=0.3)}


def opened() -> dict:
    """One frozen step opened: its three inputs, one of them changed; the same model; its answer; the checks."""
    box = style.frozen(3.4, 3.7).move_to([-4.75, -0.05, 0])
    rules = style.boxed(style.mono_text("rules", size="tiny"), pad=(1.2, 0.3))
    wake = style.boxed(style.mono_text("wake-up message", size="tiny"), pad=(0.4, 0.3))
    board = style.tracker(rows=3, width=1.7, height=0.75, name="tracker as it stood")
    inputs = VGroup(rules, wake, board).arrange(DOWN, buff=0.32).move_to(box)
    tag = style.label_text("one input changed", color=style.WHITE).next_to(box, UP, buff=0.2)
    model = style.alpha(size=1.0).move_to([-1.35, -0.05, 0])
    same = style.label_text("same model", color=style.MUTED).next_to(model, DOWN, buff=0.22)
    answer = style.boxed(style.mono_text("answer", size="field"), pad=(0.6, 0.4)).move_to([1.05, -0.05, 0])
    checks = VGroup()
    for word, ok in (("check 1", True), ("check 2", True), ("check 3", False)):
        mark = style.tick(style.WHITE) if ok else Cross(scale_factor=0.14, stroke_color=style.WRONG, stroke_width=5)
        checks.add(VGroup(style.label_text(word, color=style.WHITE), mark).arrange(RIGHT, buff=0.35))
    checks.arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([3.85, 0.25, 0])
    head = style.label_text("checks from the right step", color=style.MUTED).next_to(checks, UP, buff=0.3)
    verdict = style.boxed(style.label_text("fail", color=style.WRONG), color=style.WRONG, pad=(0.5, 0.26))
    verdict.next_to(checks, DOWN, buff=0.35)
    return {"box": box, "inputs": inputs, "wake": wake, "tag": tag, "model": VGroup(model, same),
            "answer": answer, "checks": checks, "head": head, "verdict": verdict,
            "in": style.glow_arrow(box.get_right(), model.get_left(), color=style.MUTED, width=2.6, buff=0.12),
            "out": style.connect(model, answer, color=style.MUTED, width=2.6),
            "score": style.glow_arrow(answer.get_right(), checks.get_left() + LEFT * 0.05, color=style.MUTED,
                                      width=2.6, buff=0.2)}


def agreement() -> dict:
    """Two grids: 96 labels, 95 agreed; 60 fresh checks, the grader agreeing on 90 percent (54)."""
    left = VGroup(*[cell(False) for _ in range(LABELS)]).arrange_in_grid(cols=12, buff=0.07).move_to([-3.3, -0.15, 0])
    left_on = VGroup(*[cell(True).move_to(c) for c in left[:AGREED]])
    agree = round(FRESH * GRADER)
    right = VGroup(*[cell(False) for _ in range(FRESH)]).arrange_in_grid(cols=10, buff=0.07).move_to([3.3, -0.15, 0])
    right_on = VGroup(*[cell(True).move_to(c) for c in right[:agree]])
    heads = (style.label_text("two labellers, one blind", color=style.MUTED),
             style.label_text("the grader against a labeller", color=style.MUTED))
    right.align_to(left, UP)
    right_on.align_to(left, UP)
    heads[0].next_to(left, UP, buff=0.35)
    heads[1].next_to(right, UP, buff=0.35)
    left_n = style.label_text(f"{AGREED} of {LABELS} agree", color=style.WHITE, size="caption").next_to(left, DOWN, buff=0.3)
    right_n = style.label_text(f"{round(GRADER * 100)}% of {FRESH} fresh checks", color=style.WHITE, size="caption")
    right_n.next_to(right, DOWN, buff=0.3)
    # The grader credits about one false check in six (the study's WRITEUP): rates lean high, paired differences hold.
    lean = style.label_text("leans generous: rates a few points high", color=style.MUTED).next_to(right_n, DOWN, buff=0.25)
    hold = style.label_text("the comparisons hold", color=style.WHITE).next_to(lean, DOWN, buff=0.18)
    return {"left": VGroup(heads[0], left), "left_on": left_on, "left_n": left_n,
            "right": VGroup(heads[1], right), "right_on": right_on, "right_n": right_n, "lean": lean, "hold": hold}


def public() -> dict:
    """The released set: its address, 36 frozen steps with their checks, the made-up household; and your agent."""
    address = style.mono_text(ADDRESS, color=style.WHITE)
    steps = VGroup(*[style.frozen(0.42, 0.34) for _ in range(PUBLIC)]).arrange_in_grid(cols=12, buff=(0.14, 0.16))
    row =VGroup(style.mono_text("items.json", color=style.WHITE),
                 style.label_text(f"{PUBLIC} steps, with their checks", color=style.WHITE)).arrange(RIGHT, buff=0.4)
    body = VGroup(address, row, steps).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
    panel = style.card(body.width + 0.8, body.height + 0.7, style.MUTED).move_to(body)
    repo = VGroup(panel, body)
    repo.move_to([-1.1, 0.1, 0])
    ticks =VGroup(*[style.tick(style.MUTED, scale=0.45, width=3).move_to(s) for s in steps])
    chip = style.made_up_chip().next_to(panel, DOWN, buff=0.25).align_to(panel, LEFT)
    yours = style.node("model", "yours", size=1.0).move_to([5.4, 0.1, 0])
    word = style.label_text("your agent", color=style.WHITE).next_to(yours, DOWN, buff=0.22)
    lead = style.glow_arrow(panel.get_right(), yours.get_left(), color=style.WHITE, width=2.6, buff=0.15)
    return {"panel": VGroup(panel, address), "row": row, "steps": steps, "ticks": ticks, "chip": chip,
            "yours": VGroup(lead, yours, word)}


class S05Replay(BeatScene):
    """The replay: 42 failing steps frozen and asked again, one input changed, scored against tested checks."""

    section_id = "05_the_replay"
    title = "The Replay"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("A count tells you where things break", self.b_freeze, kind="flow"),
            Beat("Each step keeps my rules", self.b_open),
            Beat("The checks were tested too", self.b_checks, kind="run"),
            Beat("36 of those steps", self.b_public, kind="repository"),
        ]

    def put(self, ctx, tag: str, mob: Mobject, phrase: str | None = None, frac: float = 0.0, anim=FadeIn,
            run_time: float = 0.6) -> Mobject:
        """Bring `mob` on as the line reaches `phrase` (else `frac` of the window), owned under `tag`."""
        rt = ctx.at(ctx.said(phrase) if phrase else frac, run_time)
        self.play(anim(mob), run_time=rt)
        self._owned[tag] = mob
        return mob

    # ---------------------------------------------------------------- beats --
    def b_freeze(self, ctx):
        f = freeze()
        ctx.lopsided("a flow built left to right with the line: the middle comes on 'So I froze'")
        # "A count tells you where things break; what fixes them is a different question."
        ctx.show(f["seen"], tag="seen", run_time=0.5, nudge=False)
        self.put(ctx, "ask", VGroup(f["a2"], f["ask"]), phrase="what fixes them",
                 anim=lambda m: FadeIn(m, shift=LEFT * 0.15), run_time=0.5)
        # "So I froze 42 of my failing steps exactly as I had them"
        self.put(ctx, "steps", VGroup(f["a1"], f["steps"]), phrase="So I froze",
                 anim=lambda m: LaggedStart(FadeIn(m[0]), *[GrowFromCenter(s) for s in m[1]], lag_ratio=0.03),
                 run_time=1.2)
        self.put(ctx, "box", VGroup(f["box"], f["name"]), phrase="exactly as I had them", anim=Create, run_time=0.6)
        # "and asked: what would have made me right?" The question comes just before "and asked", long enough to read.
        self.play(FadeIn(f["right"], shift=UP * 0.1), *style.highlight(f["ask"][0], style.WHITE),
                  run_time=ctx.at(ctx.said("and asked") - 0.03, 0.5))
        self._owned["right"] = f["right"]

    def b_open(self, ctx):
        f = opened()
        ctx.lopsided("a flow built left to right with the line: the step's inputs, then the model, then the checks")
        o = self._owned
        # The 42 close into one capsule, which opens: its inputs as they stood.
        steps, box = o.pop("steps"), o.pop("box")
        self.play(FadeOut(o.pop("seen")), FadeOut(o.pop("ask")), FadeOut(o.pop("right")),
                  ReplacementTransform(box[0], f["box"]), FadeOut(box[1]), FadeOut(steps),
                  run_time=ctx.at(ctx.said("my rules") - 0.03, 0.6))
        o["box"] = f["box"]
        # "Each step keeps my rules, the wake-up message and the tracker as it stood."
        for i, cue in enumerate(("my rules", "the wake-up message", "the tracker as it stood")):
            self.put(ctx, f"in{i}", f["inputs"][i], phrase=cue, anim=lambda m: FadeIn(m, shift=DOWN * 0.1),
                     run_time=0.4)
        # "I asked the same model again, changing one input"
        self.put(ctx, "model", VGroup(f["in"], f["model"]), phrase="I asked the same model", run_time=0.5)
        self.play(*style.restroke(f["wake"][0], style.WHITE, width=3.6), FadeIn(f["tag"]),
                  run_time=ctx.at(ctx.said("changing one input"), 0.6))
        o["changed"] = f["tag"]
        # "and scored each answer against checks written from what the right step was."
        self.put(ctx, "answer", VGroup(f["out"], f["answer"]), phrase="and scored each answer", run_time=0.5)
        self.put(ctx, "checks", VGroup(f["score"], f["head"], f["checks"]), phrase="against checks",
                 anim=lambda m: LaggedStart(*[FadeIn(x) for x in (m[0], m[1], *m[2])], lag_ratio=0.25), run_time=1.0)
        self.put(ctx, "verdict", f["verdict"], phrase="what the right step was", anim=lambda m: FadeIn(m, scale=1.15),
                 run_time=0.4)

    def b_checks(self, ctx):
        ctx.clear_stage(run_time=0.35)
        f = agreement()
        # "A second labeller, blind to the first, agreed on 95 of 96 labels"
        self.put(ctx, "grids", VGroup(f["left"], f["right"]), frac=0.02, run_time=0.5)
        self.put(ctx, "left_on", f["left_on"], phrase="agreed on 95",
                 anim=lambda m: LaggedStart(*[FadeIn(c) for c in m], lag_ratio=0.01), run_time=1.0)
        self.put(ctx, "left_n", f["left_n"], phrase="of 96 labels", run_time=0.4)
        # "and on 60 fresh checks the grader agreed with a second labeller 90 percent of the time."
        self.put(ctx, "right_on", f["right_on"], phrase="the grader agreed",
                 anim=lambda m: LaggedStart(*[FadeIn(c) for c in m], lag_ratio=0.015), run_time=1.0)
        self.put(ctx, "right_n", f["right_n"], phrase="90 percent", run_time=0.4)
        # "It leans a little generous, so every rate reads a few points high, but the comparisons hold."
        self.put(ctx, "lean", f["lean"], phrase="It leans", run_time=0.4)
        self.put(ctx, "hold", f["hold"], phrase="few points high", run_time=0.4)

    def b_public(self, ctx):
        ctx.clear_stage(run_time=0.2)  # quick, so the address is up long enough to read on the line's new take
        f = public()
        # "36 of those steps, rewritten into a made-up household, are public, with their checks"
        ctx.show(f["panel"], tag="panel", run_time=0.3, nudge=False)
        self.put(ctx, "steps", f["steps"], frac=0.04,
                 anim=lambda m: LaggedStart(*[FadeIn(s) for s in m], lag_ratio=0.02), run_time=0.9)
        self.put(ctx, "chip", f["chip"], phrase="rewritten into", run_time=0.4)
        self.put(ctx, "row", f["row"], phrase="are public", run_time=0.4)
        self.put(ctx, "ticks", f["ticks"], phrase="with their checks",
                 anim=lambda m: LaggedStart(*[FadeIn(t) for t in m], lag_ratio=0.02), run_time=0.8)
        # "so you can score your own agent on them."
        self.put(ctx, "yours", f["yours"], phrase="so you can score", anim=lambda m: FadeIn(m, shift=LEFT * 0.2),
                 run_time=0.6)
