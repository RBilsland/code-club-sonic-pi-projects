"""Shared drawing kit for the Start a Band illustrations (cairo, flat cartoon style)."""
import math
import cairocffi as cairo

INK = "#22303c"
TEAL = "#0faeb0"
ORANGE = "#f2a541"
PINK = "#e8197b"
YELLOW = "#ffd23f"
SKY = "#dff4f7"
CREAM = "#fff8ec"
NIGHT = "#2b2d5c"
WHITE = "#ffffff"
GREY = "#c9d1d9"
GREEN = "#5cc46b"
RED = "#e5484d"
PURPLE = "#7b5cd6"
FONT = "Fredoka Light"


def rgb(h, a=1.0):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def canvas(w, h):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surf)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    return surf, ctx


def save(surf, path):
    surf.write_to_png(path)


def bg(ctx, w, h, colour):
    ctx.set_source_rgba(*rgb(colour))
    ctx.rectangle(0, 0, w, h)
    ctx.fill()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def paint(ctx, fill=None, stroke=INK, lw=4):
    if fill:
        ctx.set_source_rgba(*rgb(fill))
        if stroke:
            ctx.fill_preserve()
        else:
            ctx.fill()
    if stroke:
        ctx.set_source_rgba(*rgb(stroke))
        ctx.set_line_width(lw)
        ctx.stroke()


def box(ctx, x, y, w, h, r=10, fill=WHITE, stroke=INK, lw=4):
    rrect(ctx, x, y, w, h, r)
    paint(ctx, fill, stroke, lw)


def circle(ctx, x, y, r, fill=WHITE, stroke=INK, lw=4):
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    paint(ctx, fill, stroke, lw)


def ellipse(ctx, x, y, rx, ry, fill=WHITE, stroke=INK, lw=4):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, fill, stroke, lw)


def line(ctx, x1, y1, x2, y2, colour=INK, lw=4):
    ctx.move_to(x1, y1)
    ctx.line_to(x2, y2)
    ctx.set_source_rgba(*rgb(colour))
    ctx.set_line_width(lw)
    ctx.stroke()


def poly(ctx, pts, fill=WHITE, stroke=INK, lw=4):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    paint(ctx, fill, stroke, lw)


def text(ctx, s, x, y, size=24, colour=INK, align="center", bold=True, mono=False):
    ctx.select_font_face("DejaVu Sans Mono" if mono else FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    xb, yb, tw, th, _, _ = ctx.text_extents(s)
    if align == "center":
        tx = x - tw / 2 - xb
    elif align == "right":
        tx = x - tw - xb
    else:
        tx = x - xb
    ty = y - th / 2 - yb
    ctx.move_to(tx, ty)
    ctx.set_source_rgba(*rgb(colour))
    ctx.show_text(s)
    return tw


def note_glyph(ctx, x, y, s=1.0, colour=INK, double=False):
    """A music note (eighth note) with its head at x, y."""
    ellipse(ctx, x, y, 11 * s, 8 * s, fill=colour, stroke=None)
    line(ctx, x + 10 * s, y - 2 * s, x + 10 * s, y - 42 * s, colour, 4 * s)
    if double:
        ellipse(ctx, x + 30 * s, y - 6 * s, 11 * s, 8 * s, fill=colour, stroke=None)
        line(ctx, x + 40 * s, y - 8 * s, x + 40 * s, y - 48 * s, colour, 4 * s)
        poly(ctx, [(x + 10 * s, y - 42 * s), (x + 40 * s, y - 48 * s), (x + 40 * s, y - 40 * s),
                   (x + 10 * s, y - 34 * s)], fill=colour, stroke=None)
    else:
        ctx.move_to(x + 10 * s, y - 42 * s)
        ctx.curve_to(x + 22 * s, y - 36 * s, x + 26 * s, y - 28 * s, x + 20 * s, y - 18 * s)
        ctx.set_source_rgba(*rgb(colour))
        ctx.set_line_width(4 * s)
        ctx.stroke()


def star(ctx, x, y, r, fill=YELLOW, stroke=INK, lw=3, points=5):
    pts = []
    for i in range(points * 2):
        ang = -math.pi / 2 + i * math.pi / points
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    poly(ctx, pts, fill, stroke, lw)


def sparkle(ctx, x, y, r, colour=YELLOW):
    for a in range(4):
        ang = a * math.pi / 2
        line(ctx, x, y, x + r * math.cos(ang), y + r * math.sin(ang), colour, 4)


def bubble(ctx, x, y, w, h, tail=(0, 30), fill=WHITE, lw=4):
    """Speech bubble with its tail pointing from the bottom centre by (dx, dy)."""
    rrect(ctx, x, y, w, h, min(22, h / 2))
    paint(ctx, fill, INK, lw)
    cx = x + w / 2
    poly(ctx, [(cx - 14, y + h - 2), (cx + 14, y + h - 2), (cx + tail[0], y + h + tail[1])], fill, None)
    ctx.move_to(cx - 14, y + h)
    ctx.line_to(cx + tail[0], y + h + tail[1])
    ctx.line_to(cx + 14, y + h)
    paint(ctx, None, INK, lw)


def robot(ctx, cx, cy, s=1.0, body=TEAL, mouth="smile", eyes="open", arms=(20, -20), legs=True,
          antenna=PINK, head_tilt=0):
    """A robot band member. cx, cy is the middle of the body. Arm angles are degrees from straight down
    (positive swings outwards). Returns the (x, y) of the left and right hands."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    lw = 4 / s if s < 1 else 4
    hands = []
    # arms
    for side, ang in ((-1, arms[0]), (1, arms[1])):
        sx, sy = side * 42, -18
        a = math.radians(ang)
        ex, ey = sx + side * 58 * math.sin(a), sy + 58 * math.cos(a)
        line(ctx, sx, sy, ex, ey, INK, 9)
        line(ctx, sx, sy, ex, ey, GREY, 5)
        circle(ctx, ex, ey, 11, fill=GREY, lw=lw)
        hands.append((cx + ex * s, cy + ey * s))
    # legs
    if legs:
        for side in (-1, 1):
            line(ctx, side * 18, 40, side * 20, 74, INK, 9)
            line(ctx, side * 18, 40, side * 20, 74, GREY, 5)
            box(ctx, side * 20 - 16, 70, 32, 14, 7, fill=INK, stroke=None)
    # body
    box(ctx, -44, -40, 88, 84, 20, fill=body, lw=lw)
    box(ctx, -24, -14, 48, 30, 8, fill=WHITE, lw=3)
    for i, c in enumerate((PINK, YELLOW, GREEN)):
        circle(ctx, -12 + i * 12, 1, 4.5, fill=c, stroke=None)
    # head
    ctx.save()
    ctx.translate(0, -78)
    ctx.rotate(math.radians(head_tilt))
    line(ctx, 0, -34, 0, -56, INK, 4)
    circle(ctx, 0, -60, 9, fill=antenna, lw=lw)
    box(ctx, -52, -36, 104, 72, 24, fill=body, lw=lw)
    box(ctx, -40, -24, 80, 48, 16, fill=INK, stroke=None)
    # eyes
    for side in (-1, 1):
        ex = side * 18
        if eyes == "open":
            ellipse(ctx, ex, -6, 8, 10, fill=WHITE, stroke=None)
            circle(ctx, ex + 2, -4, 3.5, fill=INK, stroke=None)
        elif eyes == "happy":
            ctx.new_sub_path()
            ctx.arc(ex, -2, 8, math.pi * 1.1, math.pi * 1.9)
            paint(ctx, None, WHITE, 4)
        elif eyes == "closed":
            line(ctx, ex - 8, -4, ex + 8, -4, WHITE, 4)
        elif eyes == "sad":
            ellipse(ctx, ex, -4, 7, 8, fill=WHITE, stroke=None)
            line(ctx, ex - 9, -16 - side * 3, ex + 9, -16 + side * 3, WHITE, 3)
        elif eyes == "wide":
            circle(ctx, ex, -6, 10, fill=WHITE, stroke=None)
            circle(ctx, ex, -6, 4, fill=INK, stroke=None)
    # mouth
    if mouth == "smile":
        ctx.new_sub_path()
        ctx.arc(0, 4, 12, math.pi * 0.15, math.pi * 0.85)
        paint(ctx, None, WHITE, 4)
    elif mouth == "open":
        ellipse(ctx, 0, 12, 9, 7, fill=PINK, stroke=WHITE, lw=3)
    elif mouth == "o":
        circle(ctx, 0, 12, 5, fill=WHITE, stroke=None)
    elif mouth == "sad":
        ctx.new_sub_path()
        ctx.arc(0, 22, 10, math.pi * 1.2, math.pi * 1.8)
        paint(ctx, None, WHITE, 4)
    elif mouth == "flat":
        line(ctx, -9, 13, 9, 13, WHITE, 4)
    elif mouth == "grin":
        ctx.new_sub_path()
        ctx.arc(0, 4, 13, 0.1, math.pi - 0.1)
        ctx.close_path()
        paint(ctx, WHITE, None)
    ctx.restore()
    ctx.restore()
    return hands


def mic(ctx, x, y, s=1.0, angle=-20):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(angle))
    box(ctx, -6 * s, -6 * s, 12 * s, 40 * s, 5 * s, fill=INK, stroke=None)
    circle(ctx, 0, -14 * s, 14 * s, fill=GREY)
    ctx.restore()


WHITE_STEPS = [0, 2, 4, 5, 7, 9, 11]
NAMES = ["C", "D", "E", "F", "G", "A", "B"]


def keyboard(ctx, x, y, w, h, start=48, octaves=1, highlights=None, labels=None, top_labels=None,
             extra_c=True, lw=3):
    """Draw a piano keyboard starting on C (MIDI start). highlights/labels map MIDI note to colour/text."""
    highlights = highlights or {}
    labels = labels or {}
    top_labels = top_labels or {}
    whites = []
    for o in range(octaves):
        for st in WHITE_STEPS:
            whites.append(start + 12 * o + st)
    if extra_c:
        whites.append(start + 12 * octaves)
    kw = w / len(whites)
    pos = {}
    for i, n in enumerate(whites):
        kx = x + i * kw
        box(ctx, kx, y, kw, h, 4, fill=highlights.get(n, WHITE), lw=lw)
        pos[n] = (kx + kw / 2, y + h)
        if n in labels:
            text(ctx, labels[n], kx + kw / 2, y + h - min(22, kw * 0.6), size=min(20, kw * 0.55),
                 colour=INK)
        if n in top_labels:
            text(ctx, top_labels[n], kx + kw / 2, y - 18, size=min(20, kw * 0.6), colour=INK)
    bw, bh = kw * 0.6, h * 0.6
    for i, n in enumerate(whites[:-1]):
        if (n % 12) in (0, 2, 5, 7, 9):
            b = n + 1
            bx = x + (i + 1) * kw - bw / 2
            box(ctx, bx, y, bw, bh, 3, fill=highlights.get(b, INK), lw=lw)
            pos[b] = (bx + bw / 2, y + bh)
            if b in labels:
                text(ctx, labels[b], bx + bw / 2, y + bh - 16, size=min(16, kw * 0.45),
                     colour=WHITE if b not in highlights else INK)
            if b in top_labels:
                text(ctx, top_labels[b], bx + bw / 2, y - 18, size=min(20, kw * 0.6), colour=INK)
    return pos


def ladder(ctx, x, y, w, h, rungs=8, rail=ORANGE, highlight=None, labels=None, gap_labels=None,
           crooked=0.0, rung_fill=WHITE, label_side="left", size=18):
    """Vertical ladder from bottom (y+h) to top (y). Rung 0 is at the bottom."""
    highlight = highlight or {}
    labels = labels or {}
    gap_labels = gap_labels or {}
    step = h / (rungs - 1 + 0.6)
    pts = []
    for i in range(rungs):
        ry = y + h - step * (i + 0.3)
        off = crooked * math.sin(i * 1.7) * 8
        pts.append((ry, off))
    # rails
    for rx in (x, x + w):
        ctx.move_to(rx + pts[0][1], y + h)
        for ry, off in pts:
            ctx.line_to(rx + off, ry)
        ctx.line_to(rx + pts[-1][1], y)
        paint(ctx, None, INK, 14)
        ctx.move_to(rx + pts[0][1], y + h)
        for ry, off in pts:
            ctx.line_to(rx + off, ry)
        ctx.line_to(rx + pts[-1][1], y)
        paint(ctx, None, rail, 8)
    for i, (ry, off) in enumerate(pts):
        tilt = crooked * math.cos(i * 2.3) * 6
        box(ctx, x + off - 4, ry - 7 + tilt * 0.3, w + 8, 14, 6, fill=highlight.get(i, rung_fill), lw=3)
        if i in labels:
            lx = x - 18 if label_side == "left" else x + w + 18
            text(ctx, labels[i], lx + off, ry, size=size, align="right" if label_side == "left" else "left")
        if i in gap_labels and i + 1 < len(pts):
            gy = (ry + pts[i + 1][0]) / 2
            gx = x + w + 18 if label_side == "left" else x - 18
            text(ctx, gap_labels[i], gx, gy, size=size * 0.8, colour=gap_colour(gap_labels[i]),
                 align="left" if label_side == "left" else "right")
    return pts


def gap_colour(label):
    return PINK if "small" in label else TEAL


def stage(ctx, w, h, floor_y, colour="#6b4e9b"):
    poly(ctx, [(0, floor_y), (w, floor_y), (w, h), (0, h)], fill="#8a5a3b", stroke=None)
    for i in range(0, int(w), 60):
        line(ctx, i, floor_y, i - 30, h, "#6e452c", 3)
    line(ctx, 0, floor_y, w, floor_y, INK, 5)


def spotlight(ctx, x_top, w_top, x1, x2, y_floor, colour=YELLOW, alpha=0.25):
    ctx.move_to(x_top - w_top / 2, 0)
    ctx.line_to(x_top + w_top / 2, 0)
    ctx.line_to(x2, y_floor)
    ctx.line_to(x1, y_floor)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(colour, alpha))
    ctx.fill()
    ellipse(ctx, (x1 + x2) / 2, y_floor, (x2 - x1) / 2, 14, fill=None, stroke=None)
    ctx.set_source_rgba(*rgb(colour, alpha + 0.15))
    ctx.save()
    ctx.translate((x1 + x2) / 2, y_floor + 4)
    ctx.scale((x2 - x1) / 2, 14)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()


def keyboard_stand(ctx, cx, top, w=170):
    """A keyboard instrument on a stand, seen from the front, top edge at y=top."""
    line(ctx, cx - w * 0.35, top + 20, cx + w * 0.25, top + 110, INK, 6)
    line(ctx, cx + w * 0.35, top + 20, cx - w * 0.25, top + 110, INK, 6)
    box(ctx, cx - w / 2, top, w, 30, 6, fill=INK, stroke=None)
    keyboard(ctx, cx - w / 2 + 8, top + 4, w - 16, 22, start=48, octaves=2, extra_c=False, lw=1.5)


def drum_kit(ctx, cx, floor, s=1.0, labels=False):
    """A simple drum kit standing on the floor at y=floor."""
    ctx.save()
    ctx.translate(cx, floor)
    ctx.scale(s, s)
    # hi-hat stand
    line(ctx, -120, 0, -120, -150, INK, 5)
    ellipse(ctx, -120, -150, 44, 9, fill=YELLOW)
    ellipse(ctx, -120, -160, 44, 9, fill=YELLOW)
    # snare
    line(ctx, -60, 0, -60, -80, INK, 5)
    box(ctx, -100, -110, 80, 34, 8, fill=WHITE)
    ellipse(ctx, -60, -110, 40, 9, fill=GREY)
    # kick
    circle(ctx, 30, -62, 62, fill=RED)
    circle(ctx, 30, -62, 46, fill=WHITE)
    text(ctx, "BAND", 30, -62, size=20, colour=PINK)
    # tom
    box(ctx, 10, -168, 64, 34, 8, fill=RED)
    ellipse(ctx, 42, -168, 32, 8, fill=GREY)
    # crash
    line(ctx, 130, 0, 130, -170, INK, 5)
    ellipse(ctx, 130, -175, 46, 10, fill=YELLOW)
    ctx.restore()
    if labels:
        return {
            "hihat": (cx - 120 * s, floor - 160 * s),
            "snare": (cx - 60 * s, floor - 95 * s),
            "kick": (cx + 30 * s, floor - 62 * s),
        }


def drumsticks(ctx, x, y, angle, length=60):
    a = math.radians(angle)
    line(ctx, x, y, x + length * math.cos(a), y + length * math.sin(a), "#a0682e", 7)
    circle(ctx, x + length * math.cos(a), y + length * math.sin(a), 5, fill="#d9a066", stroke=None)


def card(ctx, x, y, w, h, title, colour=TEAL, sub=None, title_size=30, angle=0):
    ctx.save()
    ctx.translate(x + w / 2, y + h / 2)
    ctx.rotate(math.radians(angle))
    box(ctx, -w / 2 + 5, -h / 2 + 6, w, h, 14, fill=INK, stroke=None)
    box(ctx, -w / 2, -h / 2, w, h, 14, fill=WHITE)
    box(ctx, -w / 2, -h / 2, w, 18, 8, fill=colour, stroke=None)
    line(ctx, -w / 2, -h / 2 + 18, w / 2, -h / 2 + 18, INK, 3)
    rrect(ctx, -w / 2, -h / 2, w, h, 14)
    paint(ctx, None, INK, 4)
    text(ctx, title, 0, 6 if not sub else -2, size=title_size)
    if sub:
        text(ctx, sub, 0, h / 2 - 22, size=15, colour="#5f6368", bold=False)
    ctx.restore()


def moon(ctx, x, y, r, sky):
    circle(ctx, x, y, r, fill="#fff3b0", stroke=None)
    circle(ctx, x + r * 0.45, y - r * 0.2, r * 0.85, fill=sky, stroke=None)


def sun(ctx, x, y, r):
    for i in range(12):
        a = i * math.pi / 6
        line(ctx, x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a),
             x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a), ORANGE, 6)
    circle(ctx, x, y, r, fill=YELLOW)


def cloud(ctx, x, y, s=1.0, colour=WHITE):
    for dx, dy, r in ((0, 0, 22), (26, -10, 28), (56, 0, 22), (28, 8, 22)):
        circle(ctx, x + dx * s, y + dy * s, r * s, fill=colour, stroke=None)
