"""
Visual system for episode 007, "Where does a working AI agent actually fail?". This docstring is the frame review's
rubric (pipeline/gemini_review.py reads it). Written at the script stage, before any scene; the palette and type scale are
the channel's, as every episode's. Scenes never hardcode a colour or a font size: they ask for a role or a helper.

Grammar (a shape and its colour mean one thing for the whole video; emphasis brightens or thickens a shape in its own
colour, never turns it into another kind):

    Alpha      a white hexagon: the narrator, and the dispatcher in the record (the same agent)
    person     a white circle: someone in the household whose words come in or whose answer goes out
    worker     a small white square: a worker agent Alpha briefs
    tracker    a grey board of rows: the task tracker, where briefs start and reports land
    link       a grey line between two shapes: a handoff. A seam is a link drawn with a gap in it; the failures lost
               there pile under the gap
    mark       one failure: a small grey tick. Amber when its cause was size, crowding or position (the context
               window), and only then. Outlined gold when the person had to catch it
    window     a cyan frame round lines of text: one session's context window
    fact       a blue card: a fact as the agent read it ("the newest report is round 21")
    conclusion a green card joined to its fact by an arrow: what a rule concludes ("so the next round is 22")
    code       a cyan bar across a link: a refusal or a computation done in code, not asked of the model
    frozen     a dashed rounded box: a replayed step, frozen as the agent had it, one input slot open
    source     a violet page with its short name and date, its quoted line lit
    made up    a small grey chip "made-up household" on every example from the public replay set
    red        a wrong output (an inverted brief, a start that should not happen) or a struck claim; nothing else
    spine      the scorecard of fixes: one row per changed input, filled as each is tested; an untested row is grey

Claim kinds (rule 3.3), on a chip in the caption lane with the source: measured green, reported and argued muted,
guess amber.
"""
from __future__ import annotations

from manim import *

# ---------------------------------------------------------------- palette ---
BG = "#00020A"
PANEL = "#070C1A"
PANEL_HI = "#0C1426"
GRID = "#1F2B42"
WHITE = "#F4F7FF"
MUTED = "#8791A8"
DIM = "#4A5468"

CYAN = "#20F7D2"
BLUE = "#4D8DFF"
VIOLET = "#B45CFF"
GOLD = "#FFCB4D"
RED = "#FF4D6D"
GREEN = "#49F28D"
AMBER = "#FF9E45"

# Shape grammar: the contract the storyboard promises the viewer.
NODE_KINDS = {
    "model": {"color": WHITE, "shape": "hexagon"},   # Alpha, or a model in the replay
    "person": {"color": WHITE, "shape": "circle"},   # someone in the household
    "worker": {"color": WHITE, "shape": "square"},   # a worker agent Alpha briefs
}

# What this episode's colours mean (the grammar in the docstring).
FACT = BLUE         # a fact as the agent read it
CONCLUSION = GREEN  # what a rule concludes from the fact
CODE = CYAN         # a refusal or a computation done in code; and the context window's frame
WINDOW = CYAN
SIZE = AMBER        # a failure whose cause was size, crowding or position, and only then
CAUGHT = GOLD       # the outline of a failure the person had to catch
WRONG = RED         # a wrong output or a struck claim
SOURCE = VIOLET     # a published source

CLAIM_KINDS = {
    "measured": GREEN,
    "reported": MUTED,
    "argued": MUTED,
    "guess": AMBER,
}

# ------------------------------------------------------------- type scale ---
# Sizes are in Manim font_size units, tuned so the smallest is still legible
# after a 480p preview downscale. QA enforces MIN_FONT_SIZE.
TYPE = {
    "title": 40,
    "caption": 28,
    "label": 22,
    "node": 17,
    "field": 17,
    # 17, not 16. Pango's space advance rounds down a whole pixel below 17pt, so
    # every multi-word label set at 16 rendered with a ~3.5px word gap at review
    # size and read as one word — "makes an" as "makesan". At 17 the same phrases
    # come out at 6px. One point of type size, and a whole class of defect.
    "tiny": 17,
}
MIN_FONT_SIZE = 15
MONO = "DejaVu Sans Mono"

# Texts need air between them, not merely an absence of overlap. Below this gap
# two lines read as one block. Both the placement helper and the gate use this
# number, so a layout that satisfies the placer cannot fail the gate.
MIN_TEXT_GAP = 0.16

# The placer aims for MIN_TEXT_GAP + this, never for MIN_TEXT_GAP itself. Aiming
# exactly at a threshold lands on the wrong side of it about half the time once
# floating point is involved: the first version placed three labels at a
# computed 0.16 and the gate read all three back as 0.15999 and failed them.
PLACEMENT_MARGIN = 0.03

# ----------------------------------------------------------- draw layers ---
# Manim's renderer flattens the whole scene and sorts it by ``z_index`` with a
# *stable* sort, so a z_index is the only way to state a layering rule that
# holds across group boundaries. Sibling reordering cannot: an edge living
# inside a `chain` VGroup will always draw over a node that sits in a different
# top-level group, however carefully the two groups sort their own children.
#
# Lower draws earlier, i.e. further back.
Z_BACKDROP = -20   # zone bands, grids, anything content sits on top of
Z_EDGE = -10       # connectors: never in front of what they join
Z_SLATE = 50       # the review identifier, above everything


def _word_metrics(t: Text, source: str) -> tuple[float, float]:
    """
    (smallest gap between words, median gap between letters) — in scene units.

    Counting glyphs to find the word boundaries is the obvious approach and it is
    wrong: Pango ligates some pairs, so "verification" renders as eleven glyphs
    for twelve characters and every boundary after it is off by one. That made
    the check measure the gap between two letters and report the phrase as
    merged when it was fine.

    So don't rely on the mapping. There are exactly as many word gaps as there
    are spaces, and a word gap is normally wider than a letter gap — so take the
    N widest gaps as the word gaps. The estimate can only be too generous, which
    makes the check conservative: it under-reports rather than inventing faults.
    """
    import numpy as _np
    glyphs = [g for g in t.submobjects if len(g.get_all_points())]
    n_spaces = source.count(" ")
    if len(glyphs) < 2 or n_spaces == 0:
        return (99.0, 0.0)
    gaps = sorted(
        (glyphs[i + 1].get_left()[0] - glyphs[i].get_right()[0]
         for i in range(len(glyphs) - 1)), reverse=True)
    n = min(n_spaces, len(gaps))
    return (float(gaps[n - 1]), float(_np.median(gaps[n:])) if len(gaps) > n else 0.0)


def _stamp(t: Text, source: str | None = None) -> Text:
    """
    Remember how big this text was built, and how big its geometry was then.

    Manim computes ``Text.font_size`` from the mobject's height, which a 3D
    scene's upright rotation drives to zero. The pair recorded here lets QA
    recover the rendered size from the point cloud instead, which rotation
    cannot disturb and scaling still moves.
    """
    import numpy as _np
    pts = t.get_all_points()
    t.qa_pt0 = float(t.font_size)
    t.qa_diag0 = (float(_np.linalg.norm(pts.max(axis=0) - pts.min(axis=0)))
                  if len(pts) else 0.0)
    t.qa_word_gap0, t.qa_letter_gap0 = _word_metrics(t, source if source is not None else "")
    return t


def title_text(text: str) -> Text:
    return _stamp(Text(text, color=WHITE, font_size=TYPE["title"], weight=BOLD), text)


def caption_text(text: str, color: str = WHITE) -> Text:
    return _stamp(Text(text, color=color, font_size=TYPE["caption"], weight=MEDIUM), text)


def label_text(text: str, color: str = WHITE, size: str = "label") -> Text:
    return _stamp(Text(text, color=color, font_size=TYPE[size]), text)


def mono_text(text: str, color: str = WHITE, size: str = "field") -> Text:
    return _stamp(Text(text, font=MONO, color=color, font_size=TYPE[size]), text)


# ----------------------------------------------------------------- shapes ---
def _base_shape(kind: str, color: str, size: float) -> VMobject:
    shape_name = NODE_KINDS.get(kind, {}).get("shape", "record")
    if shape_name == "hexagon":
        shape = RegularPolygon(n=6, radius=size / 2, color=color)
    elif shape_name == "square":
        shape = Square(side_length=size, color=color)
    elif shape_name == "circle":
        shape = Circle(radius=size / 2, color=color)
    else:
        shape = RoundedRectangle(corner_radius=0.07, width=size * 1.3, height=size * 0.8, color=color)
    # Filled in its own colour at 0.18 over an opaque panel: outlines alone on a
    # dark ground read as confetti.
    shape.set_fill(interpolate_color(ManimColor(PANEL), ManimColor(color), 0.18), opacity=0.96)
    shape.set_stroke(color, width=2.6)
    return shape


def node(kind: str, text: str = "", size: float = 1.0, color: str | None = None,
         font_size: int | None = None) -> VGroup:
    """
    An artifact node. Returns VGroup(aura, shape, label) — always that order, so
    highlight helpers can stroke the shape without mangling the label.

    The label is auto-fitted inside the shape; a label that cannot fit at the
    minimum legible size raises, rather than silently overflowing.
    """
    if kind not in NODE_KINDS:
        # A misspelt or foreign kind used to fall back to a white record without a
        # word, which is how the selftest's video-2 kinds silently stopped one check.
        raise ValueError(f"node kind {kind!r} is not in this video's grammar: {sorted(NODE_KINDS)}")
    color = color or NODE_KINDS[kind]["color"]
    shape = _base_shape(kind, color, size)
    aura = shape.copy().set_stroke(color, width=9, opacity=0.12).set_fill(opacity=0)
    group = VGroup(aura, shape)
    group.qa_role = "node"
    group.qa_kind = kind
    if text:
        fs = font_size or TYPE["node"]
        label = _stamp(Text(text, color=WHITE, font_size=fs, weight=MEDIUM), text)
        inner = shape.width * 0.78
        if label.width > inner:
            scale = inner / label.width
            if fs * scale < MIN_FONT_SIZE:
                raise ValueError(
                    f"node({kind!r}, {text!r}) cannot fit its label at >= "
                    f"{MIN_FONT_SIZE}pt inside size={size}. Shorten the label or grow the node."
                )
            label.scale(scale)
        label.move_to(shape)
        label.qa_role = "label"
        group.qa_label = label
        group.add(label)
    return group


def highlight(n: Mobject, color: str = GOLD):
    """
    Animations that light a mobject without touching any text inside it.

    Nodes made by `node()` are VGroup(aura, shape, label) and get the aura
    treatment; anything else — a plain rectangle, a packet outline — just gets a
    heavier stroke. Assuming the node shape and indexing blindly turned every
    highlight on a plain shape into a render-time crash.
    """
    if getattr(n, "qa_role", None) == "node" and len(n.submobjects) >= 2:
        return [
            n[0].animate.set_stroke(color, width=13, opacity=0.6),
            n[1].animate.set_stroke(color, width=4),
        ]
    # Never stroke text. `set_stroke` on a group reaches the glyphs too, and a
    # 5-wide stroke on a letterform closes up its counters — the text goes bold,
    # muddy and harder to read, which is the opposite of highlighting it.
    targets = [s for s in n.get_family()
               if not _is_text_like(s) and len(getattr(s, "points", []))]
    if not targets:
        return [n.animate.set_color(color)]
    return [s.animate.set_stroke(color, width=5) for s in targets]


def _is_text_like(mob: Mobject) -> bool:
    if getattr(mob, "text", None) is not None:
        return True
    parent_text = getattr(mob, "qa_role", None) == "label"
    return parent_text or type(mob).__name__.startswith("VMobjectFromSVGPath")


def glow_arrow(start, end, color: str = CYAN, width: float = 3.4, buff: float = 0.16,
               tip: float | None = None) -> VGroup:
    # Manim thins a short arrow's stroke to a share of its length; no cap, so one width draws at one weight. It
    # shrinks the head the same way: `tip` fixes the head's length too, for arrows side by side.
    heads = dict(tip_length=tip, max_tip_length_to_length_ratio=1000) if tip else {}
    aura = Arrow(start, end, color=color, stroke_width=width * 2.6, buff=buff,
                 max_stroke_width_to_length_ratio=1000, **heads).set_opacity(0.16)
    core = Arrow(start, end, color=color, stroke_width=width, buff=buff, max_stroke_width_to_length_ratio=1000,
                 **heads)
    group = VGroup(aura, core)
    # Tag only the stroke that actually has points. The wrapping VGroup has none,
    # and asking it for an endpoint raises.
    core.qa_role = "edge"
    group.qa_layer = "edge"      # the stage sends these to the back on show
    # Belt and braces: the back-seating below is a scene-order fix, this is a
    # renderer-order fix, and only the second one survives being re-parented
    # into somebody else's VGroup.
    group.set_z_index(Z_EDGE, family=True)
    return group


def connect(a: Mobject, b: Mobject, color: str = CYAN, width: float = 3.4) -> VGroup:
    """
    Arrow between two mobjects, anchored on the line between their centres so the
    head always lands on the boundary it is pointing at — never inside the label.
    """
    start = a.get_center()
    end = b.get_center()
    direction = end - start
    norm = np.linalg.norm(direction)
    if norm < 1e-6:
        raise ValueError("connect() needs two mobjects at different positions")
    unit = direction / norm
    return glow_arrow(
        a.get_boundary_point(unit) + unit * 0.06,
        b.get_boundary_point(-unit) - unit * 0.06,
        color=color, width=width, buff=0.0,
    )


def text_rows(*mobs: Mobject, buff: float | None = None, align=LEFT) -> VGroup:
    """
    Stack label rows with a gap the crowding check will accept.

    Writing `arrange(DOWN, buff=MIN_TEXT_GAP)` looks exactly right and fails:
    the rows land at precisely the threshold, and the gate reads the same
    distance back as 0.15999. Rows built through here clear the bar instead of
    balancing on it.
    """
    if buff is None:
        buff = MIN_TEXT_GAP + PLACEMENT_MARGIN
    return VGroup(*mobs).arrange(DOWN, buff=buff, aligned_edge=align)


def strip_labels(*nodes: Mobject) -> None:
    """
    Remove the text from nodes, immediately and permanently.

    Deliberately not an animation. Two reasons, both learned the hard way:

    * `FadeOut` on a label is a no-op that then *restores* the opacity, because
      the label is a submobject the scene does not hold directly.
    * Returning `.animate` chains puts two animations on one family; the group's
      own `.animate.scale(...)` captured its target before the opacity changed,
      so it faithfully restored every label it was supposed to remove.

    Call this immediately before the play that moves or scales the node, so the
    text goes as the shape transforms. A label evaporating off a shape that then
    sits still reads as a rendering glitch — and the QA gate will say so.
    """
    for node in nodes:
        for sub in node.get_family():
            if getattr(sub, "text", None):
                sub.set_opacity(0)


def restroke(mob: Mobject, color: str, width: float = 3.0):
    """
    Change a mobject's stroke without touching any text inside it.

    `mob.animate.set_stroke(...)` reaches every submobject, so calling it on a
    node group strokes the label as well and thickens the letterforms until they
    are hard to read. Use this anywhere a group might contain text.
    """
    targets = [s for s in mob.get_family()
               if not _is_text_like(s) and len(getattr(s, "points", []))]
    if not targets:
        return [mob.animate.set_color(color)]
    return [s.animate.set_stroke(color, width=width) for s in targets]


# ------------------------------------------------------------ this video ---
def claim_footer(kind: str, source: str = "") -> VGroup:
    """
    A dot in the claim kind's colour, then one line: the kind word in that
    colour, a middle dot, the short source name in grey.

    One Text, not a chip plus a label: the caption lane holds one thing at a
    time (the gate's caption_stack). No pill round the word: any outline round
    part of a Text runs through the Text's box (outline_over_text). Set at the
    caption size: at 17 and 22 the word gaps of a source name merged.
    """
    color = CLAIM_KINDS[kind]
    word = kind
    # Single spaces only: the gate finds word gaps by counting spaces.
    text = f"{word} · {source}" if source else word
    line = _stamp(Text(text, color=MUTED, font_size=TYPE["caption"]), text)
    VGroup(*line[:len(word.replace(" ", ""))]).set_color(color if kind in ("measured", "guess") else WHITE)
    dot = RoundedRectangle(corner_radius=0.06, width=0.24, height=0.24)
    dot.set_fill(color, opacity=1.0).set_stroke(width=0)
    return VGroup(dot, line).arrange(RIGHT, buff=0.22)


def tile(width: float, height: float, color: str, opacity: float = 0.18) -> Rectangle:
    """A bar or panel filled in its own colour, never a bare outline."""
    r = Rectangle(width=width, height=height, color=color)
    r.set_fill(color, opacity=opacity).set_stroke(color, width=2.2)
    return r


def strike(mob: Mobject, color: str = RED, width: float = 5.0) -> Line:
    """A red line through a claim that did not survive. The shape stays what it was."""
    line = Line(mob.get_corner(DL) + LEFT * 0.08, mob.get_corner(UR) + RIGHT * 0.08,
                color=color, stroke_width=width)
    return line


# ------------------------------------------------------- shared helpers ---
def baseline(t: Text) -> float:
    """Where a line of text sits: the median of its glyphs' bottoms, which descenders (p, g, y) do not move."""
    import numpy as _np
    return float(_np.median([g.get_bottom()[1] for g in t.submobjects if len(g.get_all_points())]))


def sit(t: Text, y: float) -> Text:
    """Move a text up or down so its baseline is at y."""
    return t.shift(UP * (y - baseline(t)))


def card(width: float, height: float, color: str = MUTED, radius: float = 0.1, dashed: bool = False) -> VMobject:
    """A page, step or panel filled in its own colour over the panel, never a bare outline; dashed, unfilled, when
    it is a gap or an illustration, not a thing."""
    box = RoundedRectangle(corner_radius=radius, width=width, height=height, color=color)
    if dashed:
        return DashedVMobject(box.set_stroke(color, width=2.2), num_dashes=44)
    box.set_fill(interpolate_color(ManimColor(PANEL), ManimColor(color), 0.14), opacity=0.96)
    return box.set_stroke(color, width=2.2)


def band(width: float, height: float) -> RoundedRectangle:
    """A table's row behind its marks: faint, on the backdrop, so an empty table reads as one to fill."""
    row = RoundedRectangle(corner_radius=0.08, width=width, height=height, color=GRID)
    return row.set_fill(PANEL_HI, opacity=0.9).set_stroke(GRID, width=1.4).set_z_index(Z_BACKDROP)


def boxed(words: Mobject, color: str = MUTED, pad: tuple[float, float] = (0.5, 0.36)) -> VGroup:
    """Words centred on a card in their colour. VGroup(card, words)."""
    box = card(words.width + pad[0], words.height + pad[1], color)
    return VGroup(box, words.move_to(box))


def tick(color: str = WHITE, scale: float = 1.0, width: float = 5.0) -> VMobject:
    """A check mark: a step that worked, a source that measured it."""
    return VMobject(color=color, stroke_width=width).set_points_as_corners(
        [LEFT * 0.16 + UP * 0.02, DOWN * 0.13 + LEFT * 0.03, RIGHT * 0.19 + UP * 0.18]).scale(scale)


def page(body: Mobject, pad: tuple[float, float] = (0.5, 0.5)) -> VMobject:
    """A card framing `body`, centred on it, `pad` wider and taller than it."""
    return card(body.width + pad[0], body.height + pad[1]).move_to(body)


def underline(mob: Mobject, color: str = WHITE, width: float = 3.0, gap: float = 0.1) -> Line:
    """A line `gap` under some words: the phrase a beat is about (gold when it names the PIN route)."""
    return Line(mob.get_corner(DL) + DOWN * gap, mob.get_corner(DR) + DOWN * gap, color=color, stroke_width=width)


def end_mark(color: str, size: float = 0.26) -> RoundedRectangle:
    """A dumbbell's end: a small filled square (a dot would read as a run)."""
    sq = RoundedRectangle(corner_radius=0.04, width=size, height=size, color=color)
    return sq.set_fill(color, opacity=0.95).set_stroke(color, width=1.5)


def ignore(mob: Mobject) -> Mobject:
    """A ghost in passing (a copy flying into a card): not part of the composition the gate judges."""
    for sub in mob.get_family():
        sub.qa_ignore = True
    return mob




# ------------------------------------------------------------- episode 007 ---
def alpha(size: float = 0.9, name: str = "Alpha") -> VGroup:
    """Alpha, the narrator and the dispatcher in the record: a white hexagon with its name inside."""
    return node("model", name, size=size)


def person(name: str = "", size: float = 0.7) -> VGroup:
    """Someone in the household: a white circle (a name inside only when it fits; most are unnamed)."""
    return node("person", name, size=size)


def worker(size: float = 0.55, name: str = "") -> VGroup:
    """A worker agent: a small white square; its word below when given. VGroup(node[, word])."""
    sq = node("worker", "", size=size)
    if not name:
        return VGroup(sq)
    word = label_text(name, size="tiny")
    word.next_to(sq, DOWN, buff=0.14)
    return VGroup(sq, word)


def tracker(rows: int = 5, width: float = 1.6, height: float = 1.4, lit: int | None = None,
            name: str = "tracker") -> VGroup:
    """The task tracker: a grey board of rows, its name above. Row `lit` (0-based) is white. VGroup(board, rows,
    word); rows[i] is one row line."""
    board = card(width, height, MUTED, radius=0.08)
    gap = height / (rows + 1)
    lines = VGroup(*[Line(LEFT * width * 0.36, RIGHT * width * (0.36 if i % 2 else 0.18),
                          color=WHITE if i == lit else MUTED, stroke_width=3 if i == lit else 2,
                          stroke_opacity=1 if i == lit else 0.6)
                     .move_to(board.get_top() + DOWN * gap * (i + 1)).align_to(board.get_left() + RIGHT * width * 0.14, LEFT)
                     for i in range(rows)])
    word = label_text(name, color=MUTED, size="tiny").next_to(board, UP, buff=0.14)
    return VGroup(board, lines, word)


def link(start, end, seam: bool = False, gap: float = 0.36, color: str = MUTED, width: float = 3.0) -> VGroup:
    """A handoff: a grey line from start to end. A seam is the same line with a gap in its middle, where what is lost
    there piles up. VGroup of one or two Lines; .gap is the gap's centre (or the midpoint)."""
    start, end = np.array(start, dtype=float), np.array(end, dtype=float)
    mid = (start + end) / 2
    unit = (end - start) / max(np.linalg.norm(end - start), 1e-6)
    if seam:
        group = VGroup(Line(start, mid - unit * gap / 2, color=color, stroke_width=width),
                       Line(mid + unit * gap / 2, end, color=color, stroke_width=width))
    else:
        group = VGroup(Line(start, end, color=color, stroke_width=width))
    group.set_z_index(Z_EDGE, family=True)
    group.gap = mid
    return group


def mark(kind: str = "plain", height: float = 0.24, width: float = 0.07) -> VMobject:
    """One failure, a tally mark: grey; amber when its cause was size, crowding or position (`size`); outlined gold
    when the person had to catch it (`caught`); hatched-looking (dim amber outline) for `crowding`, a rule present
    and broken that crowding might explain."""
    bar = RoundedRectangle(corner_radius=width / 2, width=width, height=height)
    if kind == "size":
        return bar.set_fill(SIZE, opacity=1).set_stroke(SIZE, width=1.2)
    if kind == "caught":
        return bar.set_fill(MUTED, opacity=0.9).set_stroke(CAUGHT, width=2.6)
    if kind == "crowding":
        return bar.set_fill(PANEL_HI, opacity=1).set_stroke(SIZE, width=2.0)
    return bar.set_fill(MUTED, opacity=0.9).set_stroke(MUTED, width=1.0)


def marks(n: int, cols: int = 30, kinds: dict[int, str] | None = None, gap: tuple[float, float] = (0.06, 0.1),
          height: float = 0.24) -> VGroup:
    """`n` failure marks in rows of `cols`, row by row, so a count can be counted; `kinds` maps an index to a mark
    kind (size, caught, crowding)."""
    kinds = kinds or {}
    group = VGroup(*[mark(kinds.get(i, "plain"), height=height) for i in range(n)])
    group.arrange_in_grid(cols=cols, buff=gap, flow_order="rd")
    return group


def window(width: float = 3.0, height: float = 2.0, label: str | None = "context window", lines: int = 6) -> VGroup:
    """One session's context window: a cyan frame round faint lines of text, its word above. VGroup(frame, lines[,
    word])."""
    frame = RoundedRectangle(corner_radius=0.12, width=width, height=height, color=WINDOW)
    frame.set_fill(interpolate_color(ManimColor(PANEL), ManimColor(WINDOW), 0.06), opacity=0.96)
    frame.set_stroke(WINDOW, width=3.0)
    gap = height / (lines + 1)
    rows = VGroup(*[Line(LEFT * width * 0.38, RIGHT * width * (0.38 if i % 3 else 0.12), color=MUTED,
                         stroke_width=2, stroke_opacity=0.45)
                    .move_to(frame.get_top() + DOWN * gap * (i + 1)).align_to(frame.get_left() + RIGHT * width * 0.12, LEFT)
                    for i in range(lines)])
    group = VGroup(frame, rows)
    if label:
        group.add(label_text(label, color=WINDOW, size="tiny").next_to(frame, UP, buff=0.14))
    return group


def fact_card(text: str, size: str = "label") -> VGroup:
    """A fact as the agent read it: words on a blue card. VGroup(card, words)."""
    return boxed(label_text(text, color=WHITE, size=size), color=FACT, pad=(0.5, 0.34))


def conclusion_card(text: str, size: str = "label") -> VGroup:
    """What a rule concludes from a fact: words on a green card. VGroup(card, words)."""
    return boxed(label_text(text, color=WHITE, size=size), color=CONCLUSION, pad=(0.5, 0.34))


def fact_to_conclusion(fact: Mobject, conclusion: Mobject) -> VGroup:
    """The arrow that joins a fact to its conclusion, in the conclusion's green."""
    return connect(fact, conclusion, color=CONCLUSION, width=3.0)


def code_bar(length: float = 1.0, vertical: bool = True, word: str | None = "code") -> VGroup:
    """Code across a link: a cyan bar (a refusal, or a conclusion computed before the model reads it), its word
    beside it. VGroup(bar[, word])."""
    w, h = (0.16, length) if vertical else (length, 0.16)
    bar = RoundedRectangle(corner_radius=0.05, width=w, height=h, color=CODE)
    bar.set_fill(CODE, opacity=0.9).set_stroke(CODE, width=2.0)
    if not word:
        return VGroup(bar)
    label = mono_text(word, color=CODE, size="tiny")
    label.next_to(bar, UP if vertical else RIGHT, buff=0.14)
    return VGroup(bar, label)


def frozen(width: float = 2.6, height: float = 1.8) -> VMobject:
    """A replayed step, frozen as the agent had it: a dashed rounded box (contents go inside)."""
    return card(width, height, WHITE, radius=0.18, dashed=True)


def paper(name: str, width: float = 1.6, height: float = 2.0) -> VGroup:
    """A published source: a violet page card, its short name above ruled lines. VGroup(card, lines, name)."""
    body = RoundedRectangle(corner_radius=0.08, width=width, height=height, color=SOURCE)
    body.set_fill(interpolate_color(ManimColor(PANEL), ManimColor(SOURCE), 0.18), opacity=0.96)
    body.set_stroke(SOURCE, width=2.4)
    word = label_text(name, color=SOURCE, size="tiny")
    if word.width > width * 0.86:
        word.scale_to_fit_width(width * 0.86)
    word.next_to(body.get_top(), DOWN, buff=0.16)
    top = word.get_bottom()[1] - 0.16
    gap = (top - body.get_bottom()[1]) / 5
    lines = VGroup(*[Line(LEFT * width * 0.3, RIGHT * width * (0.3 if i % 3 else 0.1), color=SOURCE,
                          stroke_width=2, stroke_opacity=0.55)
                     .move_to([body.get_center()[0], top - gap * (i + 1), 0]) for i in range(4)])
    return VGroup(body, lines, word)


def made_up_chip() -> VGroup:
    """On every example from the public replay set: a small grey chip, "made-up household". VGroup(card, words)."""
    return boxed(label_text("made-up household", color=MUTED, size="tiny"), color=MUTED, pad=(0.32, 0.2))


# The scorecard of fixes (the spine): one row per changed input, filled as each is tested.
FIXES = (
    "the newest fact",
    "fact + conclusion",
    "think first",
    "a bigger model",
    "refuse in code",
    "quote word for word",
    "3x the rules",
    "pinned decisions",
)


def scorecard(rows: tuple[str, ...] = FIXES, values: dict[str, str] | None = None, lit: str | None = None,
              width: float = 7.0) -> VGroup:
    """The scorecard of fixes: one row per name in `rows`, its value at the right if given (else a dashed empty
    slot, untested, grey). A row named `lit` is white, the rest grey. VGroup of rows, each VGroup(name, slot); a
    beat fills a row by replacing rows[i][1]."""
    values = values or {}
    out = VGroup()
    for name in rows:
        color = WHITE if (lit is None and name in values) or lit == name else MUTED
        word = label_text(name, color=color)
        if name in values:
            slot = label_text(values[name], color=color)
        else:
            slot = DashedVMobject(RoundedRectangle(corner_radius=0.06, width=1.6, height=0.38, color=MUTED)
                                  .set_stroke(MUTED, width=1.6), num_dashes=18)
        word.move_to(LEFT * width / 2, aligned_edge=LEFT)
        slot.move_to(RIGHT * width / 2, aligned_edge=RIGHT)
        if hasattr(slot, "text"):
            sit(slot, baseline(word))
        else:
            slot.set_y(word.get_center()[1])
        out.add(VGroup(word, slot))
    out.arrange(DOWN, buff=0.26, aligned_edge=LEFT)
    return out
