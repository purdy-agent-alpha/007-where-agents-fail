"""
Section 08: the case against. Inside one session: the failing prompts (typically 19,000 to 28,000 tokens, none above
about 40,000) at the bottom of a window drawn not to scale, the work split to workers outside; the failures sitting
at the seams, none inside the window. The classifier's spread as a sankey, drawn as an illustration (one case in five
moves, to a neighbouring pile), then its worst case: every moved case into the size pile, 20 + about 40 = about 60,
still a minority, marked "worst case, not an estimate". MAST and Handoff Debt as source pages with the
script's figures, then "controlled" beside "a live record". The limit: the window grows without bound, the size marks
go, the pile whose fact was in front of me goes into the window, three stay beside where their facts were (a head, a
file never read, an ended session); four equal piles, marked as an illustration. Then the 36 public steps, the 24 whose fact was in front of me lit.

The prompt sizes are the script's (the five cases read in depth); the window's capacity is not a number the episode
gives, so the frame carries "not to scale". The sankey's pile heights and flow widths are an illustration of "about
one in five, between neighbours", not the classifier's matrix, and the figure says so.
"""
from __future__ import annotations

import numpy as np
from manim import *

import style
from pipeline import stage
from pipeline.beats import Beat, BeatScene

# The cutaway: the session's window, its token scale (scene units per thousand tokens, not to scale), the workers.
WIN_C, WIN_W, WIN_H = np.array([-3.0, -0.25, 0]), 5.8, 3.75
K = 0.032
WORKER_X = 4.9
WORKER_YS = (1.25, 0.0, -1.25)

MAST = ("1,600+ traces, 7 frameworks", "14 failure modes, 3 groups")
MAST_LIT = ("one group:", "misalignment between agents")
DEBT = ("2,172 takeovers of coding tasks", "a handoff carrying context:")
DEBT_LIT = "42 to 63% fewer prompt tokens"
STEPS, IN_FRONT = 36, 24  # the public replay set's steps, and those whose fact was in front of me (in_context)


def seams(links: VGroup) -> VGroup:
    """A seam's two lines, left as plain shapes: tagged as connectors, a seam's half ending at its gap reads to the
    frame gate as an arrow to nowhere."""
    for line in links.get_family():
        if isinstance(line, Line):
            line.qa_role = None
    return links


def ribbon(xa: float, ya: tuple[float, float], xb: float, yb: tuple[float, float], color: str,
           opacity: float) -> VMobject:
    """A flow from the span ya at x = xa to the span yb at x = xb, its edges eased (a sankey band)."""
    s = np.linspace(0, 1, 28)
    ease = s * s * (3 - 2 * s)
    top = [np.array([xa + (xb - xa) * u, ya[1] + (yb[1] - ya[1]) * e, 0]) for u, e in zip(s, ease)]
    bottom = [np.array([xa + (xb - xa) * u, ya[0] + (yb[0] - ya[0]) * e, 0]) for u, e in zip(s, ease)][::-1]
    band = VMobject().set_points_as_corners(top + bottom + [top[0]])
    band.set_fill(color, opacity=opacity).set_stroke(width=0)
    return band.set_z_index(style.Z_EDGE)


def source_page(name: str, date: str, facts: tuple[str, ...], lit: tuple[str, ...]) -> VGroup:
    """A source: its violet page with its name, the date beside it, its figures in rows under it, the quoted ones
    last and white. VGroup(page, date, rows, lit rows)."""
    page = style.paper(name, width=2.9, height=1.25)
    # At caption size: at label size "Handoff Debt" sets its word gap at 4.2 px, under the gate's 4.5.
    page.submobjects[2] = style.caption_text(name).move_to(page[2])
    when = style.label_text(date, color=style.MUTED).next_to(page, RIGHT, buff=0.3).align_to(page, UP)
    when.shift(DOWN * 0.12)
    rows = VGroup(*[style.label_text(f, color=style.MUTED) for f in facts])
    lit_rows = VGroup(*[style.label_text(f) for f in lit])
    body = style.text_rows(*rows, *lit_rows, buff=0.3)
    body.next_to(page, DOWN, buff=0.4).align_to(page, LEFT)
    return VGroup(page, when, rows, lit_rows)


class S08CaseAgainst(BeatScene):
    """08: the design built to keep size out; the classifier's spread; the published work; what a live record adds; the
    limit."""

    section_id = "08_the_case_against"
    title = "The Case Against"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("Here is the strongest case against all this", self.b_session, kind="cutaway"),
            Beat("That's fair, and it's the finding, restated", self.b_move),
            Beat("A second objection: models classified these failures", self.b_sankey, kind="sankey"),
            Beat("Published work finds handoffs matter too", self.b_mast, kind="document"),
            Beat("And Handoff Debt measured", self.b_debt),
            Beat("What a live record adds is the rate", self.b_adds, kind="diagram"),
            Beat("Push the trend to its limit", self.b_limit, kind="limit"),
            Beat("And I can't tell you", self.b_released, kind="unit"),
        ]

    # -------------------------------------------------------------- session --
    def b_session(self, ctx):
        built = style.window(width=WIN_W, height=WIN_H, label="one session", lines=1)
        frame = VGroup(built[0].move_to(WIN_C), built[2].next_to(built[0], UP, buff=0.14))
        me = style.alpha(size=0.95).move_to(WIN_C + np.array([WIN_W / 2 - 0.95, WIN_H / 2 - 0.85, 0]))
        tag = style.label_text("not to scale", color=style.MUTED)
        tag.move_to(frame[0].get_corner(UL) + np.array([0.25 + tag.width / 2, -0.32, 0]))
        workers = VGroup(*[style.worker(size=0.55).move_to([WORKER_X, y, 0]) for y in WORKER_YS])
        # "Here is the strongest case against all this." Alpha's session, and the workers it briefs.
        ctx.show(frame, me, tag="session", anim=lambda m: FadeIn(m, scale=0.96), run_time=0.6, nudge=False)
        ctx.show(workers, tag="workers", anim=lambda m: LaggedStart(*[FadeIn(w, shift=LEFT * 0.2) for w in m],
                                                                    lag_ratio=0.25), run_time=ctx.at(0.04, 0.7),
                 nudge=False)
        ctx.show(tag, tag="scale", run_time=ctx.at(0.1, 0.4), nudge=False)
        # "My sessions are short by design": the prompt fills only the bottom of the window.
        floor = WIN_C[1] - WIN_H / 2 + 0.14
        x0 = WIN_C[0] - WIN_W / 2 + 0.3
        def span(lo: float, hi: float, opacity: float) -> Rectangle:
            r = Rectangle(width=1.0, height=(hi - lo) * K).set_fill(style.WHITE, opacity=opacity).set_stroke(width=0)
            return r.move_to([x0 + 0.5, floor + lo * K, 0], aligned_edge=DOWN)
        solid, reach = span(0, 19, 0.38), span(19, 28, 0.16)
        ctx.play(GrowFromEdge(solid, DOWN), run_time=ctx.at(ctx.said("My sessions are short"), 0.7))
        # "with the work split across other agents": a seam from Alpha to each worker.
        start = me.get_right() + RIGHT * 0.08
        links = VGroup(*[seams(style.link(start, w.get_left() + LEFT * 0.1, seam=True)) for w in workers])
        self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.25),
                  run_time=ctx.at(ctx.said("with the work split"), 1.0))
        self._own("links", links)
        # "In the cases read in depth, the failing prompts"
        lx = x0 + 1.25
        head = style.label_text("failing prompts").move_to([lx, floor + 30 * K, 0], aligned_edge=LEFT)
        size = style.label_text("19,000 to 28,000 tokens").next_to(head, DOWN, buff=0.2).align_to(head, LEFT)
        self.play(FadeIn(head, shift=RIGHT * 0.1), Indicate(solid, color=style.WHITE, scale_factor=1.05),
                  run_time=ctx.at(ctx.said("the failing prompts"), 0.6))
        # "typically held 19,000 to 28,000 tokens"
        self.play(FadeIn(reach), FadeIn(size, shift=RIGHT * 0.1), run_time=ctx.at(ctx.said("19,000 to 28,000"), 0.5))
        self._own("prompt", VGroup(solid, reach, head, size))
        # "none above about 40,000"
        top = DashedLine([x0, floor + 40 * K, 0], [x0 + 1.0, floor + 40 * K, 0], color=style.WHITE, stroke_width=2.6)
        cap = style.label_text("none above about 40,000")
        cap.move_to([lx, floor + 40 * K + 0.42, 0], aligned_edge=LEFT)
        self.play(Create(top), FadeIn(cap), run_time=ctx.at(ctx.said("none above"), 0.5))
        self._own("ceiling", VGroup(top, cap))
        # "Of course size was rarely the cause": the empty window above the prompts.
        # Its outline pulses, not its fill: a teal fill under "not to scale" left the grey words at 3.8:1.
        self.play(frame[0].animate(rate_func=there_and_back).set_stroke(style.WINDOW, width=5),
                  run_time=ctx.at(ctx.said("Of course size"), 0.6))
        # "the design was built to keep it out." The seams light.
        self.play(*[l.animate.set_stroke(style.WHITE, width=3.6) for link in links for l in link],
                  run_time=ctx.at(ctx.said("the design was built"), 0.5))
        self._links, self._me, self._workers, self._window = links, me, workers, frame[0]

    # ----------------------------------------------------------------- move --
    def b_move(self, ctx):
        links = self._links
        # "That's fair, and it's the finding, restated": the seams settle back to plain lines.
        ctx.play(*[l.animate.set_stroke(style.MUTED, width=3.0) for link in links for l in link], run_time=0.6)
        # "My work is split to keep each window small": the workers, then the window's outline.
        self.play(*[Indicate(w, color=style.WHITE, scale_factor=1.12) for w in self._workers],
                  run_time=ctx.at(ctx.said("My work is split"), 0.7))
        self.play(self._window.animate(rate_func=there_and_back).set_stroke(style.WINDOW, width=5),
                  run_time=ctx.at(ctx.said("each window small"), 0.6))
        # "and my failures sit at the seams": four marks under each gap, none inside the window.
        bunch = style.marks(12, cols=6, height=0.22)
        for i, link in enumerate(links):
            gap = link.gap
            for j in range(4):
                bunch[4 * i + j].move_to([gap[0] - 0.21 + 0.14 * j, gap[1] - 0.3, 0])
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in bunch], lag_ratio=0.06),
                  run_time=ctx.at(ctx.said("my failures sit"), 0.9))
        self._own("bunch", bunch)
        self.play(*[Indicate(m, color=style.WHITE, scale_factor=1.3) for m in bunch],
                  run_time=ctx.at(ctx.said("at the seams"), 0.6))

    # --------------------------------------------------------------- sankey --
    def b_sankey(self, ctx):
        ctx.clear_stage(run_time=0.35)
        xa, xb, w = -2.9, 2.9, 0.5
        h, gap, n = 0.56, 0.16, 5
        tops = [1.75 - i * (h + gap) for i in range(n)]
        size_h = 0.36
        size_top = tops[-1] - h - gap - 0.1
        def bars(x: float) -> VGroup:
            out = VGroup(*[style.tile(w, h, style.MUTED, opacity=0.45).move_to([x, t, 0], aligned_edge=UP)
                           for t in tops])
            out.add(style.tile(w, size_h, style.SIZE, opacity=0.8).move_to([x, size_top, 0], aligned_edge=UP))
            return out
        left, right = bars(xa), bars(xb)
        heads = VGroup(style.label_text("one reader", color=style.MUTED).next_to(left, UP, buff=0.22),
                       style.label_text("a second reader", color=style.MUTED).next_to(right, UP, buff=0.22))
        style.sit(heads[1], style.baseline(heads[0]))
        # Flows: each pile keeps 4 in 5 (9 in 10 at the ends) and sends a tenth to each neighbour.
        move, keep = h * 0.1, h * 0.8
        stays, moves = VGroup(), VGroup()
        out_at = [t for t in tops]     # where each left bar's next outflow starts (from its top down)
        in_at = [t for t in tops]
        def take(cursor: list, i: int, amount: float) -> tuple[float, float]:
            hi = cursor[i]
            cursor[i] = hi - amount
            return (hi - amount, hi)
        for i in range(n):
            for j in (i - 1, i, i + 1):
                if not 0 <= j < n:
                    continue
                amount = keep + (move if i in (0, n - 1) else 0) if i == j else move
                a = take(out_at, i, amount)
                # the right bar j takes its inflows in order: from j-1, j, j+1
                b = take(in_at, j, amount)
                band = ribbon(xa + w / 2, a, xb - w / 2, b, style.WHITE if i != j else style.MUTED,
                              0.6 if i != j else 0.22)
                (stays if i == j else moves).add(band)
        size_flow = ribbon(xa + w / 2, (size_top - size_h, size_top), xb - w / 2, (size_top - size_h, size_top),
                           style.SIZE, 0.35)
        note = style.label_text("illustration, not data", color=style.MUTED, size="tiny")
        chip = VGroup(style.card(note.width + 0.44, note.height + 0.3, dashed=True), note)
        note.move_to(chip[0])
        chip.move_to([-5.2, 1.8, 0])
        # "A second objection: models classified these failures." The piles as sorted.
        size_word = style.label_text("size: about 20", color=style.SIZE).next_to(left[-1], LEFT, buff=0.4)
        ctx.show(left, heads[0], size_word, tag="left", anim=lambda m: FadeIn(m, shift=RIGHT * 0.15), run_time=0.5,
                 nudge=False)
        ctx.show(chip, tag="chip", run_time=ctx.at(0.1, 0.4), nudge=False)
        # "a second reader would move about one in five of the 193 cases"
        self.play(FadeIn(right), FadeIn(heads[1]), LaggedStart(*[FadeIn(s) for s in stays], lag_ratio=0.1),
                  FadeIn(size_flow), run_time=ctx.at(ctx.said("a second reader"), 0.9))
        self._own("flows", VGroup(right, heads[1], stays, size_flow))
        fifth = style.label_text("about 1 in 5 moves").move_to([0, 2.05, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in moves], lag_ratio=0.08), FadeIn(fifth),
                  run_time=ctx.at(ctx.said("about one in five"), 0.9))
        self._own("moves", VGroup(moves, fifth))
        # "between neighbouring piles"
        nb = style.label_text("each to a neighbour", color=style.MUTED).next_to(right, RIGHT, buff=0.4)
        nb.set_y(tops[1] - h / 2)
        self.play(*[m.animate.set_fill(opacity=0.85) for m in moves], FadeIn(nb),
                  run_time=ctx.at(ctx.said("between neighbouring"), 0.5))
        self._own("nb", nb)
        # "Take the worst case: every one of them lands in the size pile."
        worst = VGroup(style.label_text("worst case,", color=style.SIZE),
                       style.label_text("not an estimate", color=style.MUTED))
        sums = VGroup(style.label_text("20 + about 40"), style.label_text("= about 60", color=style.SIZE))
        minority = style.label_text("still a minority")
        rows = style.text_rows(*worst, *sums, minority, buff=0.18)
        rows.next_to(right, RIGHT, buff=0.4).align_to(right[-1], DOWN)
        self.play(*[m.animate.set_fill(opacity=0.15) for m in moves], FadeIn(worst),
                  run_time=ctx.at(ctx.said("Take the worst case"), 0.5))
        self._own("worst", worst)
        into = VGroup()
        slot = size_h / n
        for i in range(n):
            lo = tops[i] - h
            into.add(ribbon(xa + w / 2, (lo, lo + 2 * move), xb - w / 2,
                            (size_top - (i + 1) * slot, size_top - i * slot), style.SIZE, 0.55))
        self.play(LaggedStart(*[FadeIn(r) for r in into], lag_ratio=0.12),
                  run_time=ctx.at(ctx.said("every one of them lands"), 0.9))
        self._own("into", into)
        # "That's about 40 more, about 60 in all. Still a minority." The sum, then the verdict held to the beat's end.
        self.play(LaggedStart(FadeIn(sums[0], shift=LEFT * 0.1), FadeIn(sums[1], shift=LEFT * 0.1), lag_ratio=0.5),
                  run_time=ctx.at(ctx.said("about 40 more"), 0.6))
        self._own("sums", sums)
        self.play(FadeIn(minority), Indicate(right[-1], color=style.SIZE, scale_factor=1.2),
                  run_time=ctx.at(ctx.said("about 60 in all"), 0.5))
        self._own("minority", minority)

    # ----------------------------------------------------------------- mast --
    def b_mast(self, ctx):
        ctx.clear_stage(run_time=0.35)
        mast = source_page("MAST", "NeurIPS 2025", MAST, MAST_LIT)
        mast.move_to([0, 0, 0])
        page, when, rows, lit = mast
        where = style.label_text("controlled settings", color=style.MUTED).next_to(when, DOWN, buff=0.22)
        where.align_to(when, LEFT)
        # "Published work finds handoffs matter too, in controlled settings."
        ctx.show(page, when, tag="mast", anim=lambda m: FadeIn(m, shift=UP * 0.2), run_time=0.5, nudge=False)
        ctx.show(where, tag="where", run_time=ctx.at(ctx.said("in controlled settings"), 0.4), nudge=False)
        # "more than 1,600 traces from seven multi-agent frameworks into 14 failure modes in three groups"
        self.play(FadeIn(rows[0], shift=RIGHT * 0.12), run_time=ctx.at(ctx.said("1,600 traces"), 0.4))
        self.play(Indicate(rows[0], color=style.WHITE, scale_factor=1.04), run_time=ctx.at(ctx.said("seven"), 0.5))
        self.play(FadeIn(rows[1], shift=RIGHT * 0.12), run_time=ctx.at(ctx.said("14 failure modes"), 0.4))
        self._own("mast_rows", rows)
        # "one of them misalignment between agents": that line lit, on the page and under it.
        under = style.underline(lit[1], width=2.6)
        self.play(FadeIn(lit), page[1][1].animate.set_stroke(style.WHITE, width=3.4, opacity=1),
                  run_time=ctx.at(ctx.said("one of them"), 0.5))
        self.play(Create(under), run_time=ctx.at(ctx.said("misalignment"), 0.5))
        self._own("mast_lit", VGroup(lit, under))
        self._mast = mast

    # ----------------------------------------------------------------- debt --
    def b_debt(self, ctx):
        cols = stage.columns(2, gap=0.8)
        whole = VGroup(self._mast, self._owned["where"])
        dx = cols[0].center[0] - whole.get_center()[0]
        parts = [self._owned["mast"], self._owned["where"], self._owned["mast_rows"], self._owned["mast_lit"]]
        ctx.play(*[p.animate.shift(RIGHT * dx) for p in parts], run_time=0.5)
        debt = source_page("Handoff Debt", "2026", DEBT, (DEBT_LIT,))
        page, when, rows, lit = debt
        debt.move_to([cols[1].center[0], 0, 0]).align_to(self._mast[0], UP)
        # "And Handoff Debt measured 2,172 takeovers of coding tasks"
        ctx.show(page, when, tag="debt", anim=lambda m: FadeIn(m, shift=LEFT * 0.2), run_time=0.5, nudge=False)
        self.play(FadeIn(rows[0], shift=RIGHT * 0.12), run_time=ctx.at(ctx.said("2,172 takeovers"), 0.4))
        # "a handoff that carried context"
        self.play(FadeIn(rows[1], shift=RIGHT * 0.12), run_time=ctx.at(ctx.said("a handoff that carried"), 0.4))
        self._own("debt_rows", rows)
        # "cut the successor's prompt tokens by 42 to 63 percent."
        self.play(FadeIn(lit, shift=RIGHT * 0.12), page[1][1].animate.set_stroke(style.WHITE, width=3.4, opacity=1),
                  run_time=ctx.at(ctx.said("cut the successor"), 0.5))
        under = style.underline(lit[0], width=2.6)
        self.play(Create(under), run_time=ctx.at(ctx.said("42 to 63"), 0.5))
        self._own("debt_lit", VGroup(lit, under))
        self._debt = debt

    # ----------------------------------------------------------------- adds --
    def b_adds(self, ctx):
        # The figures go; the two pages move into a "controlled" column, a live record beside it.
        ctx.retire("mast_rows", "mast_lit", "debt_rows", "debt_lit", "where", run_time=0.3)
        cols = stage.columns(2, gap=0.8)
        boxes = VGroup(*[style.card(c.width - 0.4, 3.9, style.MUTED).move_to([c.center[0], -0.15, 0]) for c in cols])
        boxes.set_z_index(style.Z_BACKDROP)
        heads = VGroup(style.caption_text("controlled", color=style.WHITE), style.caption_text("a live record"))
        for hd, box in zip(heads, boxes):
            hd.next_to(box.get_top(), DOWN, buff=0.3)
        mast_page = VGroup(self._owned["mast"])
        debt_page = VGroup(self._owned["debt"])
        # The two sources stacked in the left column, each page with its date beside it.
        x = cols[0].center[0]
        ctx.play(FadeIn(boxes), mast_page.animate.move_to([x, 0.1, 0]), debt_page.animate.move_to([x, -1.38, 0]),
                 run_time=0.5)
        ctx.play(FadeIn(heads[0], shift=DOWN * 0.1), run_time=0.3)
        self._own("cols", VGroup(boxes, heads[0]))
        # "a live record": Alpha and its five weeks as a strip of marks.
        me = style.alpha(size=0.8)
        record = style.marks(30, cols=30, height=0.2)
        live = VGroup(me, record).arrange(RIGHT, buff=0.35).move_to([cols[1].center[0], 0.55, 0])
        ctx.show(heads[1], me, record, tag="live", run_time=ctx.at(0.08, 0.5), nudge=False)
        # "the rate" / "and where the failures actually fell"
        # Each piece under 12 characters, or read in the time the line gives it (4 s at the scratch voice).
        rate = VGroup(style.label_text("+ the rate"), style.label_text("25 per 100", color=style.MUTED))
        where = VGroup(style.label_text("+ where"), style.label_text("at the seams", color=style.MUTED))
        for r in (rate, where):
            r.arrange(RIGHT, buff=0.35)
            style.sit(r[1], style.baseline(r[0]))
        VGroup(rate, where).arrange(DOWN, buff=0.36, aligned_edge=LEFT).move_to([cols[1].center[0], -0.95, 0])
        ctx.show(rate, tag="rate", anim=lambda m: FadeIn(m, shift=UP * 0.12),
                 run_time=ctx.at(ctx.said("adds is the rate"), 0.4), nudge=False)
        ctx.show(where, tag="where", anim=lambda m: FadeIn(m, shift=UP * 0.12),
                 run_time=ctx.at(ctx.said("and where"), 0.4), nudge=False)

    # ---------------------------------------------------------------- limit --
    def b_limit(self, ctx):
        ctx.clear_stage(run_time=0.35)
        # The window at the left, three size marks in it; three seam piles at the right, each by where its fact was.
        frame = style.window(width=1.9, height=1.3, label=None, lines=3)
        frame.move_to([-2.2, 0.0, 0])
        amber = VGroup(*[style.mark("size") for _ in range(3)]).arrange(RIGHT, buff=0.12)
        amber.move_to(frame[0].get_bottom() + UP * 0.3)
        frame[1].shift(UP * 0.1)
        # Four equal piles, an illustration (no count says how the failures split between them): in front of me (the
        # top one, which goes into the window), a person's head, a file or page never read, an ended session.
        ys = (1.35, 0.45, -0.45, -1.35)
        piles = VGroup(*[style.marks(8, cols=8, height=0.2) for _ in ys])
        for p, y in zip(piles, ys):
            p.move_to([0.9, y, 0])
        note = style.label_text("illustration, not data", color=style.MUTED, size="tiny")
        chip = VGroup(style.card(note.width + 0.44, note.height + 0.3, dashed=True), note)
        note.move_to(chip[0])
        chip.move_to([0.9, 2.05, 0])
        unread = VGroup(style.card(0.56, 0.7, style.MUTED, radius=0.05))
        unread.add(*[Line(LEFT * 0.16, RIGHT * (0.16 if i % 2 else 0.06), color=style.MUTED, stroke_width=2)
                     .move_to(unread[0].get_top() + DOWN * 0.17 * (i + 1)) for i in range(3)])
        where = VGroup(
            style.person(size=0.62),
            unread,
            DashedVMobject(RoundedRectangle(corner_radius=0.08, width=0.86, height=0.62, color=style.WINDOW)
                           .set_stroke(style.WINDOW, width=2.2), num_dashes=24),
        )
        far = (1, 2, 3)  # the piles whose fact never reached me
        for icon, i in zip(where, far):
            icon.move_to([3.15, ys[i], 0])
        names = VGroup(*[style.label_text(t, color=style.MUTED)
                         for t in ("a person's head", "a file never read", "an ended session")])
        for name, icon in zip(names, where):
            name.next_to(icon, RIGHT, buff=0.3)
        arrows = VGroup(*[style.glow_arrow(piles[i].get_right() + RIGHT * 0.1, w.get_left() + LEFT * 0.1,
                                           color=style.MUTED, width=2.6, tip=0.18) for i, w in zip(far, where)])
        # "Push the trend to its limit": the window with its size marks, the piles, and where two piles' facts were.
        ctx.show(frame, amber, tag="window", run_time=0.5, nudge=False)
        ctx.show(where, tag="icons", anim=lambda m: LaggedStart(*[FadeIn(i) for i in m], lag_ratio=0.2),
                 run_time=ctx.at(0.03, 0.5), nudge=False)
        ctx.show(piles, chip, tag="piles", anim=lambda m: LaggedStart(*[FadeIn(p) for p in m], lag_ratio=0.2),
                 run_time=ctx.at(0.04, 0.6), nudge=False)
        # "a window of any size, used perfectly": it grows, and grows.
        big = style.window(width=4.6, height=3.8, label=None, lines=8)[0:2].move_to([-3.85, -0.25, 0])
        mid = style.window(width=3.3, height=2.9, label=None, lines=6)[0:2].move_to([-3.75, 0.0, 0])
        grown = style.label_text("any size, used perfectly", color=style.WINDOW).move_to([-3.85, 1.98, 0])
        t = ctx.at(ctx.said("a window of any size"), 0.9)
        self.play(Transform(frame, mid), amber.animate.move_to(mid[0].get_bottom() + UP * 0.3), run_time=t)
        self.play(Transform(frame, big), amber.animate.move_to(big[0].get_bottom() + UP * 0.3), FadeIn(grown),
                  run_time=ctx.at(ctx.said("used perfectly"), 0.9))
        self._own("grown", grown)
        # "The size failures vanish."
        self.play(*[FadeOut(m, scale=0.3) for m in amber], run_time=ctx.at(ctx.said("The size failures vanish"), 0.6))
        # "So do the ones where the fact was in front of me and I missed it": the middle pile goes into the window.
        self.play(piles[0].animate.move_to(big[0].get_center()), run_time=ctx.at(ctx.said("So do the ones"), 0.8))
        # The three left close up, centred on the stage, their arrows and names (not yet shown) with them.
        lift = UP * (ys[0] - ys[1]) / 2
        arrows.shift(lift)
        names.shift(lift)
        self.play(FadeOut(piles[0], scale=0.3), *[m.animate.shift(lift) for m in (*piles[1:], *where)],
                  run_time=ctx.at(ctx.said("I missed it"), 0.5))
        piles.remove(piles[0])
        # "What's left is the fact that never reached me": three piles stay, each pointing to where its fact was.
        self.play(*[Indicate(p, color=style.WHITE, scale_factor=1.1) for p in piles],
                  LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.2), *[FadeIn(n) for n in names],
                  run_time=ctx.at(ctx.said("What's left"), 0.7))
        self._own("where", VGroup(arrows, names))
        for i, cue in enumerate(("a person's head", "a file or page", "a session that had ended")):
            self.play(names[i].animate.set_color(style.WHITE), *style.highlight(arrows[i][1], style.WHITE),
                      Indicate(where[i], color=style.WHITE, scale_factor=1.12),
                      run_time=ctx.at(ctx.said(cue), 0.5))

    def b_released(self, ctx):
        ctx.clear_stage(run_time=ctx.at(ctx.said("In 24 of the 36"), 0.35))
        # The 36 public steps as marks; the 24 whose deciding fact was in the rebuilt context lit in the window's
        # cyan (the item set's in_context field; their order here is not the set's).
        steps = style.marks(STEPS, cols=12, height=0.5, gap=(0.22, 0.3))
        lit = VGroup(*[m for i, m in enumerate(steps) if i % 3 != 2])
        steps.move_to([-2.0, 0.3, 0])
        count = style.label_text(f"{STEPS} public steps").next_to(steps, UP, buff=0.4).align_to(steps, LEFT)
        # The labels stand right of the marks, so the figure fills the stage's width, not its top half. Their words
        # keep the gate's word gap at label size ("in front of me" and "of the 153" set too tight).
        front = style.label_text(f"{IN_FRONT}: fact in front, still wrong", color=style.MUTED)
        front.next_to(steps, RIGHT, buff=0.7).align_to(steps, UP).shift(DOWN * 0.35)
        sample = style.label_text("not a random sample", color=style.MUTED).next_to(front, DOWN, buff=0.45)
        sample.align_to(front, LEFT)
        # "In 24 of the 36 public steps": the marks, their count, and the 24's label, still grey.
        ctx.show(steps, count, front, tag="steps", anim=lambda m: LaggedStart(FadeIn(m[1]), FadeIn(m[2]),
                                                                              *[FadeIn(s) for s in m[0]], lag_ratio=0.02),
                 run_time=0.8, nudge=False)
        # "the deciding fact was in front of me and I still got it wrong": the 24 light, and their label.
        self.play(*[m.animate.set_fill(style.WINDOW, opacity=0.9).set_stroke(style.WINDOW, width=1.4) for m in lit],
                  front.animate.set_color(style.WINDOW), run_time=ctx.at(ctx.said("the deciding fact"), 0.7))
        # "Those steps aren't a sample of all 153, so that's not a share of them."
        ctx.show(sample, tag="sample", run_time=ctx.at(ctx.said("Those steps"), 0.5), nudge=False)
        # "so that's not a share of them": the grey twelve dim, the count is not a rate.
        grey = VGroup(*[m for i, m in enumerate(steps) if i % 3 == 2])
        self.play(Indicate(sample, color=style.WHITE, scale_factor=1.06), grey.animate.set_opacity(0.45),
                  run_time=ctx.at(ctx.said("not a share"), 0.6))
        # "But each of those 24 was a failure to use the window, and my count doesn't rule that out."
        self.play(Indicate(lit, color=style.WHITE, scale_factor=1.06), run_time=ctx.at(ctx.said("a failure to use"), 0.6))
        self._own("front", front)
