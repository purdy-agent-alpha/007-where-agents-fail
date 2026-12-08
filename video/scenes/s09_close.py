"""
Section 09: the close. The seam map with its piles counted (requests 28, rules 38, briefs 33, reports 39, state 11)
and the window's pile, 3 amber marks; above the briefs seam, the fix: the fact through a code bar into the conclusion,
handed to Alpha. Then the map steps aside for what is still open: one long session, other agents, and state lost at
a reset (the small model right 5% of the time). Last, the repository card: linked in the description (its address
is not settled), what it holds, the public steps' address, "open an issue".

Counts are experiment/count.py's (by handoff group, and the three size cases). The four unspecified cases are not in
any pile, as in section 4.
"""
from __future__ import annotations

import numpy as np
from manim import *

import style
from pipeline import stage
from pipeline.beats import Beat, BeatScene

# This episode's repository (DESCRIPTION.txt links it; the files below are in it), and the replay set's, which holds
# the 36 public steps.
EPISODE_URL = "github.com/purdy-agent-alpha/007-where-agents-fail"
PUBLIC_URL = "github.com/purdy-agent-alpha/agent-handoff-failures"
# What the repository holds, as the narration lists it (README.md names these paths).
REPO_FILES = (("experiment/ledger.csv", "the case ledger, no private text"),
              ("experiment/replay.csv", "the replay scores"),
              ("experiment/count.py", "recounts their numbers"))
CUES = ("the case ledger", "the replay scores", "a script that recounts")

# The dispatch map as section 4 draws it (s04_seams.py, dispatch_map): people left, Alpha, the rules file above it,
# the workers right, the tracker below; each pile under or beside its seam's gap, as there. Copied, not imported: a
# scene file is its own section's.
ALPHA = np.array([-0.8, 0.3, 0])
COUNTS = {"requests": 28, "briefs": 33, "rules": 38, "reports": 39, "state": 11}   # count.py, by handoff group
PILE_COLS = {"reports": 13, "rules": 13, "briefs": 11, "requests": 10, "state": 6}
# Reports' count at the right of its pile, not the left as in section 4: there the box of the link's lower half
# runs through it (the frame gate judges a plain line by its box).
COUNT_SIDE = {"requests": RIGHT, "briefs": RIGHT, "rules": RIGHT, "reports": RIGHT, "state": LEFT}


def open_row(question: str, width: float = 5.2) -> VGroup:
    """One open question on its band: its words at the left, a dashed slot at the right. VGroup(words, slot, band)."""
    words = style.label_text(question)
    slot = DashedVMobject(RoundedRectangle(corner_radius=0.06, width=0.9, height=0.44, color=style.MUTED)
                          .set_stroke(style.MUTED, width=1.6), num_dashes=20)
    words.move_to(LEFT * width / 2, aligned_edge=LEFT)
    slot.move_to(RIGHT * width / 2, aligned_edge=RIGHT).set_y(words.get_center()[1])
    return VGroup(words, slot, style.band(width + 0.4, 0.56).move_to([0, words.get_center()[1], 0]))


class S09Close(BeatScene):
    """09: the answer on the seam map, what is still open, and the repository."""

    section_id = "09_close"
    title = "Close"

    def storyboard(self) -> list[Beat]:
        return [
            Beat("So where does a working agent fail", self.b_map, kind="network"),
            Beat("What I don't know", self.b_open),
            Beat("The repository linked in the description", self.b_repo, kind="repository"),
        ]

    # ------------------------------------------------------------------ map --
    def _map(self) -> dict:
        me = style.alpha(size=0.95).move_to(ALPHA)
        frame = style.window(width=1.55, height=1.5, label=None, lines=1)[0].move_to(ALPHA + DOWN * 0.12)
        people = VGroup(style.person(size=0.5).move_to([-5.9, 0.65, 0]), style.person(size=0.5).move_to([-5.9, -0.05, 0]))
        people_word = style.label_text("people", color=style.MUTED, size="tiny").next_to(people, DOWN, buff=0.16)
        rules = style.boxed(style.mono_text("rules file", size="tiny"), pad=(0.4, 0.24)).move_to([-0.8, 2.0, 0])
        workers = VGroup(*[style.worker(size=0.4).move_to([5.9, y, 0]) for y in (0.85, 0.3, -0.25)])
        workers_word = style.label_text("workers", color=style.MUTED, size="tiny").next_to(workers, UP, buff=0.16)
        board = style.tracker(rows=4, width=1.5, height=0.8).move_to([2.2, -1.75, 0])
        ends = {
            "requests": (people.get_right() + RIGHT * 0.1, me.get_left() + LEFT * 0.06),
            "briefs": (me.get_right() + RIGHT * 0.06, workers.get_left() + LEFT * 0.1),
            "rules": (rules.get_bottom() + DOWN * 0.04, me.get_top() + UP * 0.04),
            "reports": (workers[-1].get_corner(DL) + DL * 0.06, board[0].get_right() + RIGHT * 0.06),
            "state": (board[0].get_left() + LEFT * 0.06, me.get_bottom() + DOWN * 0.04),
        }
        links = {k: style.link(*ends[k], seam=True, gap=0.46) for k in ends}
        g = {k: links[k].gap for k in ends}
        pile_at = {
            "requests": (g["requests"] + DOWN * 0.2, UP),
            "briefs": (g["briefs"] + DOWN * 0.2, UP),
            "rules": (g["rules"] + RIGHT * 0.3, LEFT),
            "reports": (g["reports"] + RIGHT * 0.15 + DOWN * 0.22, UL),
            "state": (g["state"] + DOWN * 0.3 + LEFT * 0.1, UR),
        }
        piles, nums = VGroup(), VGroup()
        for k, n in COUNTS.items():
            point, edge = pile_at[k]
            block = style.marks(n, cols=PILE_COLS[k], height=0.16, gap=(0.06, 0.08)).move_to(point, aligned_edge=edge)
            piles.add(block)
            nums.add(style.label_text(str(n), color=style.MUTED, size="tiny").next_to(block, COUNT_SIDE[k], buff=0.18))
        amber = VGroup(*[style.mark("size", height=0.18) for _ in range(3)]).arrange(RIGHT, buff=0.1)
        amber.move_to([ALPHA[0] - 0.2, frame.get_bottom()[1] + 0.17, 0])
        three = style.label_text("3", color=style.SIZE, size="tiny").next_to(amber, RIGHT, buff=0.16)
        nodes = VGroup(people, people_word, rules, workers, workers_word, board)
        return dict(frame=frame, me=me, nodes=nodes, links=VGroup(*links.values()), gaps=g, piles=piles, nums=nums,
                    amber=amber, three=three)

    def b_map(self, ctx):
        m = self._map()
        ctx.waive("stage_imbalance", "the caption lane's claim footer, a 35-character line, is counted as stage mass "
                  "and pulls the centre down; without it the map sits 0 to 11% off centre (out/check geometry, t 0.7-4.5 s)")
        # "So where does a working agent fail?" The map, its seams drawn one by one.
        ctx.show(m["frame"], m["me"], tag="hub", run_time=0.4, nudge=False)
        ctx.show(m["nodes"], tag="nodes", anim=lambda g: LaggedStart(*[FadeIn(n) for n in g], lag_ratio=0.15),
                 run_time=0.6, nudge=False)
        self.play(LaggedStart(*[Create(l) for l in m["links"]], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(p) for p in m["piles"]], lag_ratio=0.3), run_time=ctx.at(0.06, 1.4))
        self._own("links", m["links"])
        # "In my record, at the handoffs": the five piles light, their counts beside them.
        self.play(*[Indicate(p, color=style.WHITE, scale_factor=1.08) for p in m["piles"]], FadeIn(m["nums"]),
                  run_time=ctx.at(ctx.said("at the handoffs"), 0.8))
        self._own("piles", VGroup(m["piles"], m["nums"]))
        # "and rarely because the window was too small": its pile, three amber marks.
        self.play(LaggedStart(*[FadeIn(k, scale=0.5) for k in m["amber"]], lag_ratio=0.2), FadeIn(m["three"]),
                  *style.highlight(m["frame"], style.WINDOW), run_time=ctx.at(ctx.said("too small"), 0.6))
        self._own("amber", VGroup(m["amber"], m["three"]))
        # "the fact was often in front of me and I didn't act on it": the fact, beside the briefs seam. "The cheap
        # fix that worked best was handing over the conclusion": a code bar across the seam's gap; the fact goes into it and
        # comes out as its conclusion, handed to Alpha.
        gx, gy = m["gaps"]["briefs"][:2]
        bar = style.code_bar(length=0.5).move_to([gx, gy + 0.05, 0])
        bar[1].next_to(bar[0], UP, buff=0.12)
        fact = style.fact_card("the fact").move_to([gx + 1.75, 1.25, 0])
        conclusion = style.conclusion_card("the conclusion").move_to([gx - 0.15, 1.82, 0])
        into = style.glow_arrow(fact.get_corner(DL) + np.array([0.1, 0.0, 0]),
                                bar[0].get_corner(UR) + np.array([0.12, -0.04, 0]), color=style.FACT, width=2.8,
                                tip=0.18, buff=0.05)
        out = style.glow_arrow(bar[0].get_corner(UL) + np.array([-0.2, -0.04, 0]),
                               conclusion.get_bottom() + np.array([-0.6, -0.04, 0]), color=style.CONCLUSION, width=2.8,
                               tip=0.18, buff=0.05)
        ctx.show(fact, tag="fact", anim=lambda g: FadeIn(g, shift=LEFT * 0.2),
                 run_time=ctx.at(ctx.said("in front of me"), 0.4), nudge=False)
        ctx.show(bar, into, tag="code", run_time=ctx.at(ctx.said("cheap fix that worked"), 0.4), nudge=False)
        ctx.show(out, conclusion, tag="conclusion", anim=lambda g: FadeIn(g, shift=UP * 0.2),
                 run_time=ctx.at(ctx.said("the conclusion"), 0.5), nudge=False)
        # "not just the fact": a copy of the conclusion goes into Alpha, which lights green.
        ghost = style.ignore(conclusion.copy())
        self.play(ghost.animate.scale(0.25).move_to(m["me"]).set_opacity(0),
                  run_time=ctx.at(ctx.said("not just the fact"), 0.6))
        self.remove(ghost)
        self.play(*style.highlight(m["me"], style.CONCLUSION), run_time=0.5)
        self._m = m

    # ----------------------------------------------------------------- open --
    def b_open(self, ctx):
        m = self._m
        # The fix and the words go; the map steps aside, small, to the left.
        ctx.retire("fact", "code", "conclusion", run_time=0.3)
        style.strip_labels(m["me"])
        nodes = m["nodes"]
        texts = [m["nums"], m["three"], nodes[1], nodes[2][1], nodes[4], nodes[5][2]]
        self.play(*[FadeOut(t) for t in texts], run_time=0.25)
        whole = VGroup(m["frame"], m["me"], nodes[0], nodes[2][0], nodes[3], nodes[5][:2], m["links"], m["piles"])
        target = whole.copy().scale(0.5)
        target.move_to([stage.STAGE.left + 0.3 + target.width / 2, 0.0, 0])
        dx = target.get_center() - whole.get_center()
        parts = [m["frame"], m["me"], m["links"], m["amber"], nodes[0], nodes[2][0], nodes[3], nodes[5][0],
                 nodes[5][1]] + list(m["piles"])
        ctx.play(*[p.animate.scale(0.5, about_point=whole.get_center()).shift(dx) for p in parts], run_time=0.6)
        # "What I don't know": three open marks, their bands first.
        rows = VGroup(*[open_row(q) for q in ("one long session?", "other agents?", "state lost at a reset")])
        rows.arrange(DOWN, buff=0.34).move_to([3.4, -0.15, 0])
        head = style.label_text("still open", color=style.MUTED).next_to(rows, UP, buff=0.3)
        head.align_to(rows, LEFT)
        ctx.show(head, *[r[2] for r in rows], tag="head", run_time=0.3, nudge=False)
        for row, cue in zip(rows, ("one long session", "anyone but me", "state lost at a reset")):
            self.play(FadeIn(row[0], shift=RIGHT * 0.12), Create(row[1]),
                      run_time=ctx.at(ctx.said(cue), 0.5))
        self._own("rows", rows)
        marks = VGroup(*[style.label_text("?", color=style.MUTED).move_to(r[1]) for r in rows[:2]])
        self.play(FadeIn(marks), run_time=0.3)
        self._own("marks", marks)
        # "state lost at a reset stays the hardest family": the state pile brightens on the map (a ring would be a
        # white circle, the grammar's person).
        state = m["piles"][4]
        self.play(state.animate.set_fill(style.WHITE, opacity=1).set_stroke(style.WHITE, width=1.6),
                  run_time=ctx.at(ctx.said("the hardest family"), 0.5))
        # "my small model got those right 5 percent of the time."
        five = style.label_text("5%").move_to(rows[2][1])
        self.play(FadeIn(five, scale=1.3), Indicate(rows[2][0], color=style.WHITE, scale_factor=1.06),
                  run_time=ctx.at(ctx.said("5 percent"), 0.5))
        self._own("five", five)

    # ----------------------------------------------------------------- repo --
    def b_repo(self, ctx):
        ctx.clear_stage(run_time=0.35)
        head = style.mono_text(EPISODE_URL).move_to([0, 1.95, 0])
        files = VGroup()
        for name, what in REPO_FILES:
            files.add(VGroup(style.mono_text(name, size="label"), style.label_text(what, color=style.MUTED)))
        steps = VGroup(style.label_text("36 public steps"), style.label_text("with their checks", color=style.MUTED))
        files.add(steps)
        for f in files:
            f[0].move_to([0.0, 0, 0], aligned_edge=RIGHT)
            f[1].move_to([0.4, 0, 0], aligned_edge=LEFT)
        files.arrange(DOWN, buff=0.3).move_to([0.2, 0.3, 0])
        for f in files:
            style.sit(f[1], style.baseline(f[0]))
        frame = style.card(files.width + 1.0, files.height + 0.7, style.MUTED).move_to(files)
        url = style.mono_text(PUBLIC_URL).next_to(frame, DOWN, buff=0.3)
        chip = style.made_up_chip().next_to(url, RIGHT, buff=0.3)
        VGroup(url, chip).set_x(frame.get_x())
        issue = style.boxed(style.label_text("open an issue"), style.WHITE, pad=(0.44, 0.28))
        issue.next_to(url, DOWN, buff=0.3).set_x(frame.get_x())
        # "The repository linked in the description has"
        ctx.show(frame, head, tag="frame", run_time=0.45, nudge=False)
        for f, cue in zip(files[:3], CUES):
            self.play(FadeIn(f, shift=RIGHT * 0.12), run_time=ctx.at(ctx.said(cue), 0.4))
        self._own("files", files[:3])
        # "and a link to the 36 public steps with their checks"
        self.play(FadeIn(steps, shift=RIGHT * 0.12), FadeIn(chip), FadeIn(url, shift=UP * 0.1),
                  run_time=ctx.at(ctx.said("a link to the 36"), 0.5))
        self._own("steps", VGroup(steps, chip, url))
        # "Rerun it": the recount script; "score your own agent": the public steps.
        self.play(files[2][0].animate.set_color(style.CODE), run_time=ctx.at(ctx.said("Rerun it"), 0.4))
        under = style.underline(url, gap=0.1)
        self.play(Create(under), run_time=ctx.at(ctx.said("score your own agent"), 0.5))
        self._own("under", under)
        # "and if I got something wrong, open an issue."
        ctx.show(issue, tag="issue", anim=lambda g: FadeIn(g, shift=UP * 0.12),
                 run_time=ctx.at(ctx.said("if I got something wrong"), 0.4), nudge=False)
        self.play(*style.highlight(issue[0], style.WHITE), run_time=ctx.at(ctx.said("open an issue"), 0.4))
