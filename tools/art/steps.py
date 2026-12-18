"""Step illustrations, all drawn at 600x400."""
import math
from kit import *

W, H = 600, 400


def arrow(ctx, x1, y1, x2, y2, colour=INK, lw=5, head=14):
    line(ctx, x1, y1, x2, y2, colour, lw)
    a = math.atan2(y2 - y1, x2 - x1)
    poly(ctx, [(x2, y2), (x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45)),
               (x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45))], fill=colour, stroke=None)


def curved_arrow(ctx, x1, y1, x2, y2, lift, colour=INK, lw=5, label=None, size=22):
    mx, my = (x1 + x2) / 2, min(y1, y2) - lift
    ctx.move_to(x1, y1)
    ctx.curve_to(x1, my, x2, my, x2, y2 - 10)
    paint(ctx, None, colour, lw)
    poly(ctx, [(x2, y2), (x2 - 9, y2 - 16), (x2 + 9, y2 - 16)], fill=colour, stroke=None)
    if label:
        box(ctx, mx - 34, my + lift * 0.25 - 18, 68, 34, 17, fill=WHITE, stroke=colour, lw=3)
        text(ctx, label, mx, my + lift * 0.25 - 1, size=size, colour=colour)


# ---------------------------------------------------------------- Sound Check
def sc_high_low(ctx):
    bg(ctx, W, H, SKY)
    robot(ctx, 170, 250, 1.0, mouth="o", eyes="wide", arms=(25, 25))
    bubble(ctx, 330, 40, 120, 70, tail=(-60, 40))
    note_glyph(ctx, 370, 85, 0.8, PINK)
    text(ctx, "80", 420, 72, 30, PINK)
    bubble(ctx, 300, 200, 250, 130, tail=(-100, 20))
    note_glyph(ctx, 360, 290, 1.6, TEAL)
    text(ctx, "40", 470, 262, 54, TEAL)
    arrow(ctx, 570, 330, 570, 50, INK, 4)
    text(ctx, "higher", 560, 30, 18, align="right")


def sc_staircase(ctx):
    bg(ctx, W, H, CREAM)
    nums = [60, 62, 64, 65, 67]
    rises = [0, 2, 4, 5, 7]
    base = 360
    for i, (n, r) in enumerate(zip(nums, rises)):
        x = 60 + i * 100
        top = base - 60 - r * 26
        box(ctx, x, top, 100, base - top + 10, 6, fill=[TEAL, "#3dbfc1", "#6fd0d1", ORANGE, PINK][i])
        text(ctx, str(n), x + 50, top + 32, 30, WHITE)
        note_glyph(ctx, x + 44, top - 22, 0.9, INK)
    line(ctx, 0, base + 8, W, base + 8, INK, 5)


def sc_keyboard(ctx):
    bg(ctx, W, H, SKY)
    labels = {n: NAMES[i] for i, n in enumerate([60, 62, 64, 65, 67, 69, 71])}
    labels[72] = "C"
    keyboard(ctx, 40, 110, 520, 240, start=60, octaves=1, labels=labels, highlights={60: YELLOW})
    box(ctx, 40, 30, 150, 56, 16, fill=YELLOW)
    text(ctx, "C4 = 60", 115, 58, 28)
    arrow(ctx, 86, 86, 74, 128, INK, 4)


def sc_octaves(ctx):
    bg(ctx, W, H, CREAM)
    hl = {48: TEAL, 60: TEAL, 72: TEAL}
    keyboard(ctx, 20, 150, 560, 170, start=48, octaves=3, highlights=hl, extra_c=True)
    kw = 560 / 22
    for idx, lab in ((0, "C3"), (7, "C4"), (14, "C5")):
        x = 20 + idx * kw + kw / 2
        box(ctx, x - 30, 100, 60, 34, 12, fill=TEAL)
        text(ctx, lab, x, 117, 20, WHITE)
        line(ctx, x, 134, x, 150, INK, 3)
    # a family of robots above their Cs
    kw = 560 / 22
    for i, (n, sc) in enumerate(((48, 0.62), (60, 0.5), (72, 0.38))):
        idx = [48, 50, 52, 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72].index(n)
        x = 20 + idx * kw + kw / 2
    text(ctx, "Same letter, higher up", 300, 50, 32)



def sc_robot_song(ctx):
    bg(ctx, W, H, NIGHT)
    floor = 330
    stage(ctx, W, H, floor)
    spotlight(ctx, 300, 30, 190, 410, floor, alpha=0.3)
    for i, (x, y, r) in enumerate(((150, 70, 18), (220, 40, 12), (380, 45, 14), (450, 80, 20), (300, 25, 10))):
        star(ctx, x, y, r)
    hands = robot(ctx, 300, 246, 0.95, mouth="open", eyes="happy", arms=(140, 30))
    mic(ctx, hands[0][0] + 6, hands[0][1] - 13, 0.95, angle=20)
    note_glyph(ctx, 430, 200, 1.0, YELLOW)
    note_glyph(ctx, 150, 210, 1.0, PINK, double=True)


# ---------------------------------------------------------------- Sirens and Signals
def sirens_small_step(ctx):
    bg(ctx, W, H, CREAM)
    keyboard(ctx, 60, 150, 480, 220, start=60, octaves=1, highlights={60: YELLOW, 61: PINK},
             labels={60: "60", 61: "61"})
    box(ctx, 230, 40, 280, 60, 30, fill=WHITE)
    text(ctx, "One small step", 370, 70, 30, PINK)
    curved_arrow(ctx, 90, 145, 122, 150, 40, PINK, 5)


def sirens_big_jumps(ctx):
    bg(ctx, W, H, "#9bd8f0")
    for x, y in ((80, 310), (190, 290), (300, 300), (520, 260)):
        pass
    pads = [(60, 320), (150, 320), (240, 320), (400, 300), (545, 280)]
    for x, y in pads:
        ellipse(ctx, x, y, 46, 18, fill=GREEN)
        poly(ctx, [(x, y), (x + 40, y - 6), (x + 36, y + 8)], fill="#9bd8f0", stroke=None)
    labels = ["+1", "+2", "+7", "+12"]
    heights = [40, 50, 110, 150]
    for i in range(4):
        (x1, y1), (x2, y2) = pads[i if i < 2 else (i if i == 2 else 0)], pads[i + 1]
    curved_arrow(ctx, 60, 300, 150, 300, 40, TEAL, 4, "+1", 18)
    curved_arrow(ctx, 150, 300, 240, 300, 50, TEAL, 4, "+2", 18)
    curved_arrow(ctx, 240, 300, 400, 280, 110, PINK, 4, "+7", 18)
    curved_arrow(ctx, 400, 280, 545, 260, 120, PINK, 4, "+12", 18)
    # frog
    fx, fy = 60, 300
    ellipse(ctx, fx, fy, 30, 22, fill="#3fae4f")
    circle(ctx, fx - 14, fy - 22, 10, fill=WHITE)
    circle(ctx, fx + 14, fy - 22, 10, fill=WHITE)
    circle(ctx, fx - 12, fy - 22, 4, fill=INK, stroke=None)
    circle(ctx, fx + 16, fy - 22, 4, fill=INK, stroke=None)
    ctx.new_sub_path()
    ctx.arc(fx, fy - 4, 12, 0.3, math.pi - 0.3)
    paint(ctx, None, INK, 3)


def sirens_variable_box(ctx):
    bg(ctx, W, H, CREAM)
    # number card sticking out
    box(ctx, 290, 70, 120, 110, 12, fill=WHITE)
    text(ctx, "60", 350, 122, 56, TEAL)
    # box
    poly(ctx, [(200, 150), (500, 150), (520, 340), (180, 340)], fill="#d9a066")
    poly(ctx, [(200, 150), (150, 110), (300, 110), (320, 150)], fill="#e8b77e")
    poly(ctx, [(500, 150), (550, 110), (400, 110), (380, 150)], fill="#e8b77e")
    box(ctx, 260, 220, 180, 70, 10, fill=WHITE)
    text(ctx, "start", 350, 255, 40, INK, mono=True)
    robot(ctx, 90, 260, 0.75, mouth="smile", eyes="open", arms=(20, 120))


def sirens_nee_naw(ctx):
    bg(ctx, W, H, "#d8f0ff")
    line(ctx, 0, 330, W, 330, INK, 5)
    poly(ctx, [(0, 330), (W, 330), (W, H), (0, H)], fill=GREY, stroke=None)
    box(ctx, 70, 190, 400, 120, 14, fill=RED)
    box(ctx, 350, 150, 150, 160, 14, fill=RED)
    box(ctx, 380, 170, 100, 60, 8, fill="#bfe8ff")
    for x in (100, 160, 220, 280):
        line(ctx, x, 180, x + 40, 180, INK, 4)
    line(ctx, 90, 180, 330, 180, INK, 6)
    box(ctx, 400, 125, 50, 26, 8, fill="#3b82f6")
    for x in (140, 410):
        circle(ctx, x, 315, 34, fill=INK, stroke=None)
        circle(ctx, x, 315, 14, fill=GREY, stroke=None)
    for i, (word, x, y, c) in enumerate((("NEE", 120, 80, PINK), ("NAW", 260, 120, TEAL), ("NEE", 400, 60, PINK),
                                         ("NAW", 530, 100, TEAL))):
        text(ctx, word, x, y, 40, c)
    for x, y in ((425, 112), (455, 100), (395, 100)):
        line(ctx, 425, 125, x + (x - 425) * 0.6, y - 18, YELLOW, 5)


def sirens_level_up(ctx):
    bg(ctx, W, H, CREAM)
    for x0, title, good in ((30, "LEVEL UP!", True), (315, "GAME OVER", False)):
        box(ctx, x0, 50, 255, 300, 22, fill=INK)
        box(ctx, x0 + 16, 66, 223, 200, 12, fill="#16323f" if good else "#3a1f2b", stroke=None)
        text(ctx, title, x0 + 127, 100, 30, YELLOW if good else RED)
        if good:
            for i in range(3):
                star(ctx, x0 + 70 + i * 58, 150, 18)
            for i in range(3):
                arrow(ctx, x0 + 70 + i * 58, 245, x0 + 70 + i * 58, 190, GREEN, 6)
        else:
            ctx.save()
            ctx.translate(x0 + 127, 175)
            box(ctx, -45, -32, 90, 64, 18, fill=GREY, lw=3)
            box(ctx, -34, -22, 68, 44, 12, fill=INK, stroke=None)
            line(ctx, -20, -2, -8, -8, WHITE, 3)
            line(ctx, 20, -2, 8, -8, WHITE, 3)
            ctx.new_sub_path()
            ctx.arc(0, 22, 10, math.pi * 1.2, math.pi * 1.8)
            paint(ctx, None, WHITE, 3)
            ctx.restore()
            for i in range(3):
                arrow(ctx, x0 + 70 + i * 58, 215, x0 + 70 + i * 58, 258, RED, 6, 12)
        for i in range(4):
            circle(ctx, x0 + 60 + i * 45, 305, 13, fill=[PINK, YELLOW, GREEN, TEAL][i], lw=3)


# ---------------------------------------------------------------- Sunny or Spooky?
def sunny_list(ctx):
    bg(ctx, W, H, SKY)
    ctx.save()
    ctx.translate(300, 205)
    ctx.rotate(math.radians(-4))
    box(ctx, -150, -175, 300, 350, 10, fill=WHITE)
    for i in range(7):
        line(ctx, -130, -110 + i * 42, 130, -110 + i * 42, "#bfe3ff", 2)
    line(ctx, -100, -170, -100, 170, "#ffb3c7", 2)
    text(ctx, "My list", 0, -140, 30, PINK)
    for i, n in enumerate([60, 62, 64, 65, 67]):
        text(ctx, str(n), -60, -88 + i * 42, 30, INK, align="left")
        circle(ctx, -82, -88 + i * 42, 6, fill=TEAL, stroke=None)
    ctx.restore()
    note_glyph(ctx, 520, 150, 1.0, PINK)
    note_glyph(ctx, 80, 300, 1.0, TEAL, double=True)


def _ladder_labels():
    return {i: str(n) for i, n in enumerate([60, 62, 64, 65, 67, 69, 71, 72])}


def sunny_ladder(ctx):
    bg(ctx, W, H, "#bfe9ff")
    sun(ctx, 500, 80, 36)
    cloud(ctx, 60, 70, 0.9)
    poly(ctx, [(0, 370), (W, 370), (W, H), (0, H)], fill=GREEN, stroke=None)
    gaps = ["big", "big", "small", "big", "big", "big", "small"]
    ladder(ctx, 230, 20, 90, 360, rungs=8, rail=ORANGE, labels=_ladder_labels(),
           gap_labels={i: g for i, g in enumerate(gaps)}, size=20)


def spooky_ladder(ctx):
    bg(ctx, W, H, NIGHT)
    moon(ctx, 500, 70, 34, NIGHT)
    for x, y in ((80, 60), (140, 120), (420, 160), (560, 190)):
        star(ctx, x, y, 6, stroke=None)
    poly(ctx, [(0, 370), (W, 370), (W, H), (0, H)], fill="#3a3f6b", stroke=None)
    for x in (70, 470, 540):
        box(ctx, x - 22, 320, 44, 56, 20, fill=GREY, lw=3)
        line(ctx, x - 8, 340, x + 8, 340, INK, 3)
    labels = {i: str(n) for i, n in enumerate([60, 62, 63, 65, 67, 68, 70, 72])}
    gaps = ["big", "small", "big", "big", "small", "big", "big"]
    for k, v in labels.items():
        pass
    ladder(ctx, 230, 20, 90, 360, rungs=8, rail="#8f7cd9", labels={}, gap_labels={}, crooked=1.0,
           rung_fill="#e6e1ff")
    step = 360 / (8 - 1 + 0.6)
    for i in range(8):
        ry = 20 + 360 - step * (i + 0.3)
        text(ctx, labels[i], 210, ry, 20, WHITE, align="right")
        if i < 7:
            gy = ry - step / 2
            text(ctx, gaps[i], 345, gy, 16, PINK if gaps[i] == "small" else "#7fe3e4", align="left")


def sunny_builder(ctx):
    bg(ctx, W, H, CREAM)
    ladder(ctx, 60, 60, 60, 300, rungs=6, rail=ORANGE)
    ladder(ctx, 470, 60, 60, 300, rungs=6, rail="#8f7cd9", crooked=1.0, rung_fill="#e6e1ff")
    robot(ctx, 300, 250, 1.0, mouth="grin", eyes="happy", arms=(110, 110))
    star(ctx, 500, 40, 14)
    poly(ctx, [(0, 375), (W, 375), (W, H), (0, H)], fill="#e2d3b8", stroke=None)
    line(ctx, 0, 375, W, 375, INK, 4)


def sunny_random_hat(ctx):
    bg(ctx, W, H, "#efe6ff")
    # hat
    ellipse(ctx, 300, 330, 150, 30, fill=INK, stroke=None)
    poly(ctx, [(200, 330), (210, 220), (390, 220), (400, 330)], fill=INK, stroke=None)
    box(ctx, 205, 270, 190, 22, 4, fill=PINK, stroke=None)
    ellipse(ctx, 300, 220, 92, 22, fill="#3a4a58", stroke=None)
    # cards flying out
    names = ["C", "E", "G", "A", "D", "F"]
    spots = [(170, 120, -18), (250, 70, -6), (340, 60, 8), (420, 110, 18), (120, 200, -25), (470, 190, 24)]
    for (x, y, a), n in zip(spots, names):
        card(ctx, x - 34, y - 44, 68, 88, n, ORANGE, title_size=36, angle=a)
    sparkle(ctx, 300, 160, 16, ORANGE)


# ---------------------------------------------------------------- Keyboard Player
def keyboard_stack(ctx):
    bg(ctx, W, H, "#fff0f6")
    hl = {0: YELLOW, 2: YELLOW, 4: YELLOW}
    ladder(ctx, 240, 20, 90, 360, rungs=8, rail=ORANGE, labels=_ladder_labels(), highlight=hl, size=20)
    step = 360 / (8 - 1 + 0.6)
    for i in (1, 3):
        ry = 20 + 360 - step * (i + 0.3)
        text(ctx, "skip", 350, ry, 18, PINK, align="left")
    for i in (0, 2, 4):
        ry = 20 + 360 - step * (i + 0.3)
        text(ctx, "take", 350, ry, 18, TEAL, align="left")
    box(ctx, 430, 270, 150, 90, 16, fill=YELLOW)
    text(ctx, "60  64  67", 505, 300, 22)
    text(ctx, "a chord", 505, 334, 20, PINK)


def keyboard_chord_builder(ctx):
    bg(ctx, W, H, CREAM)
    poly(ctx, [(0, 370), (W, 370), (W, H), (0, H)], fill="#e2d3b8", stroke=None)
    line(ctx, 0, 370, W, 370, INK, 4)
    hands = robot(ctx, 200, 270, 1.0, body=PINK, mouth="smile", eyes="happy", arms=(30, 95), antenna=TEAL)
    bx = 300
    for i, (lab, c) in enumerate((("60", TEAL), ("64", ORANGE), ("67", PINK))):
        box(ctx, bx, 250 - i * 62, 150, 58, 10, fill=c)
        text(ctx, lab, bx + 75, 279 - i * 62, 30, WHITE)
    sparkle(ctx, 490, 90, 16, ORANGE)
    sparkle(ctx, 290, 90, 12, PINK)


def keyboard_journey(ctx):
    bg(ctx, W, H, "#bfe9ff")
    poly(ctx, [(0, 120), (W, 140), (W, 330), (0, 310)], fill="#5ab6e8", stroke=None)
    for i in range(6):
        line(ctx, 30 + i * 100, 200 + (i % 2) * 40, 80 + i * 100, 200 + (i % 2) * 40, "#9fd8f5", 4)
    poly(ctx, [(0, 310), (W, 330), (W, H), (0, H)], fill=GREEN, stroke=None)
    poly(ctx, [(0, 0), (W, 0), (W, 140), (0, 120)], fill="#bfe9ff", stroke=None)
    poly(ctx, [(0, 90), (W, 100), (W, 140), (0, 120)], fill=GREEN, stroke=None)
    chords = [("C", TEAL), ("G", TEAL), ("Am", PINK), ("F", TEAL)]
    for i, (n, c) in enumerate(chords):
        x = 70 + i * 130
        y = 175 + (i % 2) * 40
        ellipse(ctx, x + 40, y + 70, 54, 14, fill="#3f8fbf", stroke=None)
        card(ctx, x, y, 80, 70, n, c, title_size=30)
    robot(ctx, 110, 120, 0.45, mouth="grin", eyes="happy", arms=(120, 120))


def keyboard_loop(ctx):
    bg(ctx, W, H, CREAM)
    ellipse(ctx, 300, 210, 240, 140, fill="#c9b18f")
    ellipse(ctx, 300, 210, 180, 90, fill=CREAM)
    for i in range(16):
        a = i * math.pi / 8
        x, y = 300 + 210 * math.cos(a), 210 + 115 * math.sin(a)
        line(ctx, x - 6, y, x + 6, y, WHITE, 3)
    pos = [(300, 70, "C", TEAL), (520, 210, "G", TEAL), (300, 350, "Am", PINK), (80, 210, "F", TEAL)]
    for x, y, n, c in pos:
        card(ctx, x - 40, y - 35, 80, 70, n, c, title_size=28)
    arrow(ctx, 420, 95, 470, 125, INK, 4)
    arrow(ctx, 480, 300, 430, 325, INK, 4)
    arrow(ctx, 180, 325, 130, 300, INK, 4)
    arrow(ctx, 120, 125, 170, 95, INK, 4)
    robot(ctx, 300, 225, 0.55, body=PINK, mouth="grin", eyes="happy", arms=(120, 120), antenna=TEAL)


def keyboard_styles(ctx):
    bg(ctx, W, H, "#fff0f6")
    for i, (x, mouth, eyes) in enumerate(((100, "smile", "closed"), (300, "grin", "happy"), (500, "o", "open"))):
        robot(ctx, x, 175, 0.62, body=PINK, mouth=mouth, eyes=eyes, arms=(150, 150), legs=False, antenna=TEAL)
        keyboard_stand(ctx, x, 220, 150)
    # calm: long wavy lines
    for k in range(2):
        ctx.move_to(36, 40 + k * 16)
        for j in range(9):
            ctx.line_to(36 + j * 16, 40 + k * 16 + (6 if j % 2 else -6))
        paint(ctx, None, TEAL, 4)
    # bouncy: motion arcs
    for k in range(3):
        ctx.new_sub_path()
        ctx.arc(300, 150, 95 + k * 14, math.pi * 1.25, math.pi * 1.45)
        paint(ctx, None, ORANGE, 4)
        ctx.new_sub_path()
        ctx.arc(300, 150, 95 + k * 14, math.pi * 1.55, math.pi * 1.75)
        paint(ctx, None, ORANGE, 4)
    # single notes one after another
    for j in range(3):
        note_glyph(ctx, 460 + j * 32, 95 - j * 18, 0.6, PINK)
    for x, lab in ((100, "smooth"), (300, "bouncy"), (500, "one at a time")):
        text(ctx, lab, x, 370, 22)


# ---------------------------------------------------------------- Drummer Wanted
def drummer_kit(ctx):
    bg(ctx, W, H, "#e6f7e8")
    poly(ctx, [(0, 350), (W, 350), (W, H), (0, H)], fill="#8a5a3b", stroke=INK)
    pos = drum_kit(ctx, 370, 350, 1.2, labels=True)
    for key, (lx, ly), lab, (tx, ty) in (
            ("hihat", (110, 60), "hi-hat", (pos["hihat"][0] - 20, pos["hihat"][1] - 10)),
            ("snare", (110, 250), "snare drum", (pos["snare"][0] - 40, pos["snare"][1])),
            ("kick", (500, 60), "kick drum", (pos["kick"][0] + 40, pos["kick"][1] - 50))):
        w = len(lab) * 13 + 30
        box(ctx, lx - w / 2, ly - 20, w, 40, 20, fill=WHITE)
        text(ctx, lab, lx, ly, 22)
        sx = lx + (w / 2 if key == "snare" else 0)
        sy = ly if key == "snare" else ly + 20
        arrow(ctx, sx, sy, tx, ty, INK, 3, 10)


def drummer_heartbeat(ctx):
    bg(ctx, W, H, "#fff0f3")
    y = 220
    ctx.move_to(20, y)
    for i in range(4):
        x0 = 40 + i * 140
        ctx.line_to(x0 + 30, y)
        ctx.line_to(x0 + 45, y - 90)
        ctx.line_to(x0 + 62, y + 50)
        ctx.line_to(x0 + 75, y)
    ctx.line_to(580, y)
    paint(ctx, None, RED, 7)
    for i in range(4):
        x0 = 40 + i * 140 + 45
        circle(ctx, x0, 320, 28, fill=YELLOW)
        text(ctx, str(i + 1), x0, 321, 30)
    # heart
    hx, hy = 300, 70
    ctx.move_to(hx, hy + 34)
    ctx.curve_to(hx - 60, hy - 6, hx - 30, hy - 46, hx, hy - 16)
    ctx.curve_to(hx + 30, hy - 46, hx + 60, hy - 6, hx, hy + 34)
    paint(ctx, RED, INK, 4)


def drummer_three_loops(ctx):
    bg(ctx, W, H, "#e6f7e8")
    items = [("kick", 100, RED, 1), ("snare", 300, WHITE, 2), ("hi-hat", 500, YELLOW, 4)]
    for name, x, colour, beats in items:
        # drum
        if name == "hi-hat":
            line(ctx, x, 360, x, 290, INK, 5)
            ellipse(ctx, x, 290, 60, 12, fill=YELLOW)
        elif name == "snare":
            box(ctx, x - 55, 280, 110, 50, 10, fill=WHITE)
            ellipse(ctx, x, 280, 55, 12, fill=GREY)
        else:
            circle(ctx, x, 300, 60, fill=RED)
            circle(ctx, x, 300, 42, fill=WHITE)
        # robot arm from the top
        line(ctx, x, 0, x, 140, INK, 12)
        line(ctx, x, 0, x, 140, GREY, 7)
        circle(ctx, x, 140, 16, fill=GREY)
        drumsticks(ctx, x, 140, 80, 90)
        for k in range(beats):
            ctx.new_sub_path()
            ctx.arc(x, 140, 50 + k * 14, math.pi * 0.05, math.pi * 0.35)
            paint(ctx, None, PINK, 4)
        text(ctx, name, x, 385, 22)


def drummer_threes(ctx):
    bg(ctx, W, H, CREAM)

    def foot(x, y, big):
        s = 1.3 if big else 0.9
        ellipse(ctx, x, y, 11 * s, 17 * s, fill=TEAL if big else "#8fd8d9", stroke=None)
        for t in range(3):
            circle(ctx, x - 7 * s + t * 7 * s, y - 22 * s, 3.5 * s, fill=TEAL if big else "#8fd8d9", stroke=None)

    text(ctx, "Count in fours", 300, 40, 26)
    for g in range(3):
        for k in range(4):
            foot(60 + g * 180 + k * 40, 120 + (k % 2) * 16, k == 0)
    line(ctx, 30, 200, 570, 200, GREY, 3)
    text(ctx, "Count in threes", 300, 240, 26, PINK)
    for g in range(4):
        for k in range(3):
            foot(60 + g * 140 + k * 38, 320 + (k % 2) * 16, k == 0)


def drummer_grid(ctx):
    bg(ctx, W, H, "#e6f7e8")
    rows = [("hi-hat", "xxxxxxxx", YELLOW), ("snare", "--x---x-", TEAL), ("kick", "x---x---", RED)]
    x0, y0, cw, rh = 140, 70, 54, 86
    for c in range(8):
        text(ctx, str(c // 2 + 1) if c % 2 == 0 else "and", x0 + c * cw + cw / 2, 45, 18 if c % 2 == 0 else 13,
             INK if c % 2 == 0 else "#5f6368")
    for r, (name, pat, colour) in enumerate(rows):
        text(ctx, name, x0 - 14, y0 + r * rh + rh / 2, 22, align="right")
        for c, ch in enumerate(pat):
            box(ctx, x0 + c * cw + 3, y0 + r * rh + 6, cw - 6, rh - 12, 8,
                fill=colour if ch == "x" else WHITE, lw=3)
            if ch == "x":
                text(ctx, "x", x0 + c * cw + cw / 2, y0 + r * rh + rh / 2 - 2, 32, INK)
    line(ctx, x0 + 4 * cw, y0 - 6, x0 + 4 * cw, y0 + 3 * rh + 6, PINK, 3)


# ---------------------------------------------------------------- The Big Gig
def gig_plan(ctx):
    bg(ctx, W, H, "#ece9ff")
    box(ctx, 120, 30, 360, 360, 18, fill="#c9a26b")
    box(ctx, 140, 55, 320, 320, 8, fill=WHITE)
    box(ctx, 250, 18, 100, 34, 10, fill=GREY)
    text(ctx, "Song plan", 300, 85, 28, PINK)
    for i, (k, v) in enumerate((("Mood", "sunny"), ("Speed", "100"), ("Drums", "rock"), ("Chords", "C G Am F"))):
        y = 125 + i * 42
        text(ctx, k, 160, y, 20, align="left")
        box(ctx, 255, y - 16, 185, 32, 8, fill=CREAM, lw=2)
        text(ctx, v, 265, y, 18, TEAL, align="left")
    secs = [("Intro", TEAL), ("Verse", ORANGE), ("Chorus", PINK), ("Ending", PURPLE)]
    for i, (n, c) in enumerate(secs):
        x = 152 + i * 75
        box(ctx, x, 305, 70, 50, 8, fill=c, lw=2)
        text(ctx, n, x + 35, 330, 15, WHITE)


def gig_band_arrives(ctx):
    bg(ctx, W, H, "#1c1b3a")
    floor = 330
    stage(ctx, W, H, floor)
    spotlight(ctx, 470, 24, 380, 560, floor, alpha=0.25)
    poly(ctx, [(0, 0), (70, 0), (90, floor), (0, floor)], fill="#a3263c", stroke=INK)
    members = [(450, GREEN, ORANGE), (310, PINK, TEAL), (180, TEAL, PINK)]
    for x, body, ant in members:
        robot(ctx, x, floor - 84, 0.7, body=body, mouth="grin", eyes="happy", arms=(-30, 40), antenna=ant)
        for k in range(3):
            line(ctx, x - 52 - k * 4, floor - 120 + k * 22, x - 70 - k * 4, floor - 120 + k * 22, WHITE, 4)


def gig_effects(ctx):
    bg(ctx, W, H, "#2a2340")
    ctx.move_to(0, H)
    ctx.line_to(0, 120)
    ctx.curve_to(80, -40, 520, -40, W, 120)
    ctx.line_to(W, H)
    ctx.close_path()
    paint(ctx, "#4b3d6e", None)
    for x, y, r in ((80, 160, 30), (520, 150, 26), (140, 70, 18), (460, 60, 20)):
        circle(ctx, x, y, r, fill="#5c4d85", stroke=None)
    poly(ctx, [(0, 360), (W, 360), (W, H), (0, H)], fill="#3a2f57", stroke=None)
    hands = robot(ctx, 150, 276, 0.8, mouth="open", eyes="happy", arms=(140, 30))
    mic(ctx, hands[0][0] + 5, hands[0][1] - 10, 0.8, angle=20)
    for i, (x, y, s, a) in enumerate(((260, 170, 1.1, 1.0), (360, 130, 0.9, 0.75), (440, 200, 0.72, 0.5),
                                      (510, 140, 0.55, 0.32))):
        ctx.push_group()
        note_glyph(ctx, x, y, s, YELLOW)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    for k in range(3):
        ctx.new_sub_path()
        ctx.arc(200, 190, 60 + k * 40, -0.6, 0.6)
        paint(ctx, None, "#8f7cd9", 3)


def gig_switches(ctx):
    bg(ctx, W, H, "#1c1b3a")
    poly(ctx, [(40, 230), (560, 230), (590, 380), (10, 380)], fill="#3d3f55", stroke=INK)
    box(ctx, 40, 200, 520, 40, 10, fill="#55586f")
    for i, (name, on) in enumerate((("drums", True), ("keys", True), ("singer", False))):
        x = 140 + i * 160
        box(ctx, x - 40, 260, 80, 100, 12, fill="#2a2b3c")
        box(ctx, x - 20, 270 if on else 310, 40, 40, 10, fill=GREEN if on else RED)
        circle(ctx, x, 222, 9, fill=GREEN if on else "#55586f", stroke=None)
        text(ctx, name, x, 388 if False else 182, 22, WHITE)
        text(ctx, "ON" if on else "OFF", x + 58, 290 if on else 330, 16, GREEN if on else RED)
    robot(ctx, 300, 80, 0.55, mouth="smile", eyes="happy", arms=(140, 140), legs=False)


def gig_bow(ctx):
    bg(ctx, W, H, "#1c1b3a")
    floor = 280
    stage(ctx, W, H, floor)
    for x, c in ((150, PINK), (300, YELLOW), (450, TEAL)):
        spotlight(ctx, x, 20, x - 80, x + 80, floor, colour=c, alpha=0.2)
    for x, body, ant in ((150, TEAL, PINK), (300, GREEN, ORANGE), (450, PINK, TEAL)):
        robot(ctx, x, floor - 80, 0.65, body=body, mouth="grin", eyes="happy", arms=(-20, -20), antenna=ant,
              head_tilt=18)
    for i in range(13):
        x = i * 50 + 10
        circle(ctx, x, H - 12, 28, fill=["#3d3a6b", "#4a4680", "#35325e"][i % 3], stroke=None)
        if i % 2 == 0:
            for k in range(2):
                line(ctx, x - 14 + k * 28, H - 50, x - 22 + k * 44, H - 64, YELLOW, 3)
    for x, y in ((60, 60), (540, 70), (300, 40)):
        star(ctx, x, y, 12)


def gig_trophy(ctx):
    bg(ctx, W, H, "#fff6d6")
    rng = [(37, 60), (120, 30), (210, 80), (400, 40), (480, 90), (560, 50), (80, 160), (520, 170), (250, 30),
           (350, 90)]
    for i, (x, y) in enumerate(rng):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(i)
        box(ctx, -8, -4, 16, 8, 2, fill=[PINK, TEAL, ORANGE, GREEN, PURPLE][i % 5], stroke=None)
        ctx.restore()
    # trophy
    box(ctx, 250, 330, 100, 30, 6, fill="#c98b2b")
    box(ctx, 280, 280, 40, 52, 4, fill=YELLOW)
    ctx.move_to(230, 140)
    ctx.line_to(370, 140)
    ctx.curve_to(370, 250, 330, 280, 300, 280)
    ctx.curve_to(270, 280, 230, 250, 230, 140)
    ctx.close_path()
    paint(ctx, YELLOW, INK, 4)
    for side in (-1, 1):
        ctx.new_sub_path()
        ctx.arc(300 + side * 72, 180, 26, -math.pi / 2 if side > 0 else math.pi / 2,
                math.pi / 2 if side > 0 else 3 * math.pi / 2)
        paint(ctx, None, INK, 8)
        ctx.new_sub_path()
        ctx.arc(300 + side * 72, 180, 26, -math.pi / 2 if side > 0 else math.pi / 2,
                math.pi / 2 if side > 0 else 3 * math.pi / 2)
        paint(ctx, None, YELLOW, 4)
    star(ctx, 300, 195, 30, fill=WHITE)
    robot(ctx, 110, 280, 0.6, mouth="grin", eyes="happy", arms=(150, 30))
    robot(ctx, 490, 280, 0.6, body=PINK, mouth="grin", eyes="happy", arms=(30, 150), antenna=TEAL)
    line(ctx, 0, 362, W, 362, INK, 4)


STEPS = {
    "sound-check": {
        "sound-check-high-low.png": sc_high_low,
        "sound-check-staircase.png": sc_staircase,
        "sound-check-keyboard.png": sc_keyboard,
        "sound-check-octaves.png": sc_octaves,
        "sound-check-robot-song.png": sc_robot_song,
    },
    "sirens-and-signals": {
        "sirens-small-step.png": sirens_small_step,
        "sirens-big-jumps.png": sirens_big_jumps,
        "sirens-variable-box.png": sirens_variable_box,
        "sirens-nee-naw.png": sirens_nee_naw,
        "sirens-level-up.png": sirens_level_up,
    },
    "sunny-or-spooky": {
        "sunny-list.png": sunny_list,
        "sunny-ladder.png": sunny_ladder,
        "spooky-ladder.png": spooky_ladder,
        "sunny-builder.png": sunny_builder,
        "sunny-random-hat.png": sunny_random_hat,
    },
    "keyboard-player": {
        "keyboard-stack.png": keyboard_stack,
        "keyboard-chord-builder.png": keyboard_chord_builder,
        "keyboard-journey.png": keyboard_journey,
        "keyboard-loop.png": keyboard_loop,
        "keyboard-styles.png": keyboard_styles,
    },
    "drummer-wanted": {
        "drummer-kit.png": drummer_kit,
        "drummer-heartbeat.png": drummer_heartbeat,
        "drummer-three-loops.png": drummer_three_loops,
        "drummer-threes.png": drummer_threes,
        "drummer-grid.png": drummer_grid,
    },
    "the-big-gig": {
        "gig-plan.png": gig_plan,
        "gig-band-arrives.png": gig_band_arrives,
        "gig-effects.png": gig_effects,
        "gig-switches.png": gig_switches,
        "gig-bow.png": gig_bow,
        "gig-trophy.png": gig_trophy,
    },
}
