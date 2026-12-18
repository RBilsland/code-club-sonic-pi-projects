"""Banner artworks. Each function draws to any width/height (600x400 step images, 1200x600 banners)."""
import math
from kit import *


def _scale(W, H):
    return H / 400


def sound_check(ctx, W, H):
    s = _scale(W, H)
    bg(ctx, W, H, NIGHT)
    for i, (x, y) in enumerate([(0.08, 0.12), (0.2, 0.3), (0.85, 0.15), (0.92, 0.38), (0.7, 0.08), (0.32, 0.1)]):
        star(ctx, x * W, y * H, 6 * s, fill=YELLOW, stroke=None)
    floor = H * 0.8
    stage(ctx, W, H, floor)
    spotlight(ctx, W / 2, 30 * s, W / 2 - 120 * s, W / 2 + 120 * s, floor, alpha=0.3)
    hands = robot(ctx, W / 2, floor - 84 * s, 1.15 * s, body=TEAL, mouth="open", eyes="happy", arms=(140, 30))
    mic(ctx, hands[0][0] + 6 * s, hands[0][1] - 14 * s, s, angle=20)
    note_glyph(ctx, W / 2 + 110 * s, H * 0.3, 1.2 * s, YELLOW)
    note_glyph(ctx, W / 2 + 170 * s, H * 0.2, 1.0 * s, PINK, double=True)
    note_glyph(ctx, W / 2 - 170 * s, H * 0.25, 1.0 * s, WHITE)


def sirens(ctx, W, H):
    s = _scale(W, H)
    bg(ctx, W, H, "#ffe7b8")
    for i in range(14):
        a = i * math.pi / 7
        ctx.move_to(W / 2, H * 0.55)
        ctx.line_to(W / 2 + math.cos(a) * W, H * 0.55 + math.sin(a) * W)
        ctx.line_to(W / 2 + math.cos(a + 0.2) * W, H * 0.55 + math.sin(a + 0.2) * W)
        ctx.close_path()
        ctx.set_source_rgba(*rgb(ORANGE, 0.25))
        ctx.fill()
    cx, cy = W / 2 - 60 * s, H * 0.58
    hands = robot(ctx, cx, cy, 1.1 * s, body=ORANGE, mouth="open", eyes="wide", arms=(30, 100), antenna=RED)
    hx, hy = hands[1]
    poly(ctx, [(hx - 6 * s, hy - 16 * s), (hx + 20 * s, hy - 22 * s), (hx + 80 * s, hy - 46 * s),
               (hx + 80 * s, hy + 34 * s), (hx + 20 * s, hy + 12 * s), (hx - 6 * s, hy + 8 * s)], fill=RED)
    ellipse(ctx, hx + 80 * s, hy - 6 * s, 10 * s, 40 * s, fill=YELLOW)
    for k in range(3):
        x0 = hx + 110 * s + k * 34 * s
        pts = []
        for j in range(7):
            pts.append((x0 + (j % 2) * 16 * s, hy - 60 * s + j * 18 * s))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        paint(ctx, None, PINK if k % 2 == 0 else TEAL, 7 * s)


def sunny_spooky(ctx, W, H):
    s = _scale(W, H)
    bg(ctx, W, H, "#bfe9ff")
    ctx.move_to(W / 2, 0)
    ctx.line_to(W, 0)
    ctx.line_to(W, H)
    ctx.line_to(W / 2, H)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(NIGHT))
    ctx.fill()
    sun(ctx, W * 0.16, H * 0.22, 34 * s)
    cloud(ctx, W * 0.24, H * 0.5, 1.1 * s)
    moon(ctx, W * 0.84, H * 0.22, 34 * s, NIGHT)
    for x, y in ((0.7, 0.12), (0.93, 0.48), (0.62, 0.4)):
        star(ctx, x * W, y * H, 6 * s, stroke=None)
    poly(ctx, [(0, H * 0.82), (W / 2, H * 0.82), (W / 2, H), (0, H)], fill=GREEN, stroke=None)
    poly(ctx, [(W / 2, H * 0.82), (W, H * 0.82), (W, H), (W / 2, H)], fill="#3a3f6b", stroke=None)
    line(ctx, 0, H * 0.82, W, H * 0.82, INK, 4)
    for x in (0.62, 0.76, 0.9):
        box(ctx, x * W - 16 * s, H * 0.82 - 40 * s, 32 * s, 44 * s, 14 * s, fill=GREY, lw=3)
    robot(ctx, W / 2, H * 0.82 - 84 * s, 1.15 * s, body=TEAL, mouth="open", eyes="open", arms=(120, 120))
    note_glyph(ctx, W * 0.36, H * 0.32, 1.1 * s, ORANGE)
    note_glyph(ctx, W * 0.64, H * 0.3, 1.1 * s, "#b9a8ff")


def keyboard_player(ctx, W, H):
    s = _scale(W, H)
    bg(ctx, W, H, "#ffe3ef")
    for i in range(0, int(W), int(40 * s)):
        line(ctx, i, 0, i, H, "#ffd0e3", 18 * s)
    floor = H * 0.86
    poly(ctx, [(0, floor), (W, floor), (W, H), (0, H)], fill="#8a5a3b", stroke=INK)
    hands = robot(ctx, W / 2, H * 0.5, 1.1 * s, body=PINK, mouth="smile", eyes="happy", arms=(130, 130),
                  legs=False, antenna=TEAL)
    kw = 300 * s
    top = H * 0.58
    line(ctx, W / 2 - kw * 0.35, top + 20 * s, W / 2 + kw * 0.25, floor, INK, 7 * s)
    line(ctx, W / 2 + kw * 0.35, top + 20 * s, W / 2 - kw * 0.25, floor, INK, 7 * s)
    box(ctx, W / 2 - kw / 2, top, kw, 46 * s, 8 * s, fill=INK, stroke=None)
    keyboard(ctx, W / 2 - kw / 2 + 10 * s, top + 6 * s, kw - 20 * s, 34 * s, start=48, octaves=2,
             highlights={55: YELLOW, 59: YELLOW, 62: YELLOW}, extra_c=False, lw=2 * s)
    for hx, hy in hands:
        circle(ctx, hx, top + 2 * s, 11 * s, fill=GREY)
    note_glyph(ctx, W * 0.22, H * 0.35, 1.2 * s, TEAL)
    note_glyph(ctx, W * 0.74, H * 0.28, 1.2 * s, ORANGE, double=True)


def drummer(ctx, W, H):
    s = _scale(W, H)
    bg(ctx, W, H, "#e6f7e8")
    for r in range(6, 0, -1):
        circle(ctx, W / 2, H * 0.52, r * 52 * s, fill="#d3f0d7" if r % 2 else "#e6f7e8", stroke=None)
    floor = H * 0.9
    poly(ctx, [(0, floor), (W, floor), (W, H), (0, H)], fill="#8a5a3b", stroke=INK)
    hands = robot(ctx, W / 2 + 10 * s, H * 0.42, 1.0 * s, body=GREEN, mouth="grin", eyes="happy",
                  arms=(150, 150), legs=False, antenna=ORANGE)
    for (hx, hy), ang in zip(hands, (-120, -60)):
        drumsticks(ctx, hx, hy, ang, 70 * s)
    drum_kit(ctx, W / 2, floor, 1.15 * s)
    for k, (x, y) in enumerate(((0.18, 0.25), (0.82, 0.22), (0.12, 0.6), (0.88, 0.58))):
        sparkle(ctx, x * W, y * H, 14 * s, PINK if k % 2 else ORANGE)


def big_gig(ctx, W, H):
    s = _scale(W, H)
    bg(ctx, W, H, "#1c1b3a")
    floor = H * 0.72
    stage(ctx, W, H, floor)
    for x, c in ((0.25, PINK), (0.5, YELLOW), (0.75, TEAL)):
        spotlight(ctx, x * W, 24 * s, x * W - 90 * s, x * W + 90 * s, floor, colour=c, alpha=0.22)
    # drummer at the back
    drum_kit(ctx, W * 0.5, floor - 4 * s, 0.75 * s)
    hd = robot(ctx, W * 0.5 + 8 * s, floor - 150 * s, 0.7 * s, body=GREEN, mouth="grin", eyes="happy",
               arms=(150, 150), legs=False, antenna=ORANGE)
    for (hx, hy), ang in zip(hd, (-120, -60)):
        drumsticks(ctx, hx, hy, ang, 45 * s)
    # keyboard player
    hk = robot(ctx, W * 0.75, floor - 100 * s, 0.8 * s, body=PINK, mouth="smile", eyes="happy", arms=(40, 40),
               legs=True, antenna=TEAL)
    keyboard_stand(ctx, W * 0.75, floor - 92 * s, 150 * s)
    # singer
    hs = robot(ctx, W * 0.25, floor - 70 * s, 0.85 * s, body=TEAL, mouth="open", eyes="happy", arms=(140, 30))
    mic(ctx, hs[0][0] + 6 * s, hs[0][1] - 12 * s, 0.85 * s, angle=20)
    # audience
    for i in range(int(W / (50 * s)) + 1):
        x = i * 50 * s + 25 * s
        c = ["#3d3a6b", "#4a4680", "#35325e"][i % 3]
        circle(ctx, x, H - 18 * s, 26 * s, fill=c, stroke=None)
        if i % 3 == 1:
            line(ctx, x + 14 * s, H - 30 * s, x + 30 * s, H - 70 * s, c, 10 * s)
    note_glyph(ctx, W * 0.1, H * 0.25, 1.1 * s, YELLOW)
    note_glyph(ctx, W * 0.9, H * 0.2, 1.1 * s, PINK, double=True)


BANNERS = {
    "sound-check": sound_check,
    "sirens-and-signals": sirens,
    "sunny-or-spooky": sunny_spooky,
    "keyboard-player": keyboard_player,
    "drummer-wanted": drummer,
    "the-big-gig": big_gig,
}


def home(ctx, W, H):
    """Main page header: the whole robot band on a bright stage with a keyboard strip along the bottom."""
    s = _scale(W, H)
    bg(ctx, W, H, TEAL)
    for i in range(0, int(W) + 1, int(70 * s)):
        circle(ctx, i, H * 0.42, 26 * s, fill="#26b8ba", stroke=None)
    floor = H * 0.8
    poly(ctx, [(0, floor), (W, floor), (W, H), (0, H)], fill=INK, stroke=None)
    keyboard(ctx, 0, floor + 6 * s, W, H - floor - 6 * s, start=36, octaves=int(W / (90 * s)) // 7 + 2,
             extra_c=False, lw=2 * s)
    cx = W / 2
    # drummer at the back centre
    drum_kit(ctx, cx, floor, 0.8 * s)
    hd = robot(ctx, cx + 8 * s, floor - 160 * s, 0.72 * s, body=GREEN, mouth="grin", eyes="happy",
               arms=(150, 150), legs=False, antenna=ORANGE)
    for (hx, hy), ang in zip(hd, (-120, -60)):
        drumsticks(ctx, hx, hy, ang, 46 * s)
    # singer left
    hs = robot(ctx, cx - 230 * s, floor - 72 * s, 0.85 * s, body=YELLOW, mouth="open", eyes="happy",
               arms=(140, 30), antenna=PINK)
    mic(ctx, hs[0][0] + 6 * s, hs[0][1] - 12 * s, 0.85 * s, angle=20)
    # keyboard player right
    robot(ctx, cx + 240 * s, floor - 100 * s, 0.8 * s, body=PINK, mouth="smile", eyes="happy", arms=(40, 40),
          antenna=TEAL)
    keyboard_stand(ctx, cx + 240 * s, floor - 92 * s, 150 * s)
    # notes across the sky
    rng = [(0.06, 0.3, YELLOW, False), (0.16, 0.18, WHITE, True), (0.28, 0.32, PINK, False),
           (0.72, 0.25, YELLOW, True), (0.84, 0.35, WHITE, False), (0.94, 0.16, PINK, False)]
    for x, y, c, dbl in rng:
        note_glyph(ctx, x * W, y * H, 1.1 * s, c, double=dbl)


HEADERS = dict(BANNERS, home=home)
