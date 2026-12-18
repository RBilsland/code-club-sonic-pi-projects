import os
from PIL import Image
from kit import *
from banners import BANNERS, HEADERS
from steps import STEPS

OUT = "out"
ORDER = ["sound-check", "sirens-and-signals", "sunny-or-spooky", "keyboard-player", "drummer-wanted", "the-big-gig"]
SHOT = {
    "sound-check": {"sound-check-finished.png": ("sc-finished", []),
                    "sound-check-play-60.png": ("sc-play60", [(25, 51, "Run")])},
    "sirens-and-signals": {"sirens-starter.png": ("sirens-starter", [])},
    "sunny-or-spooky": {"sunny-starter.png": ("sunny-starter", [])},
    "keyboard-player": {"keyboard-starter.png": ("keyboard-starter", [])},
    "drummer-wanted": {"drummer-starter.png": ("drummer-starter", [(25, 51, "Run"), (58, 51, "Stop")])},
    "the-big-gig": {"gig-starter.png": ("gig-starter", [])},
}


def shot(src, rings, dest, crop=None):
    im = Image.open(f"shots/{src}.jpg").convert("RGB")
    if crop:
        im = im.crop(crop)
    im.save("/tmp/_shot.png")
    surf = cairo.ImageSurface.create_from_png("/tmp/_shot.png")
    ctx = cairo.Context(surf)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (x, y, label) in enumerate(rings):
        circle(ctx, x, y, 20, fill=None, stroke=PINK, lw=5)
    for i, (x, y, label) in enumerate(rings):
        bx = 200 + i * 100
        ctx.move_to(bx, 51)
        ctx.curve_to(bx - 30, 51, x + 30, 18, x + 12, y - 16)
        paint(ctx, None, PINK, 4)
        box(ctx, bx, 33, 84, 36, 18, fill=PINK, stroke=None)
        text(ctx, label, bx + 42, 51, 20, WHITE)
    surf.write_to_png(dest)


count = 0
for i, proj in enumerate(ORDER):
    d = os.path.join(OUT, proj, "en", "images")
    os.makedirs(d, exist_ok=True)
    s, c = canvas(1200, 600); BANNERS[proj](c, 1200, 600); save(s, f"{d}/banner.png"); count += 1
    s, c = canvas(600, 400); BANNERS[proj](c, 600, 400); save(s, f"{d}/{proj}-banner.png"); count += 1
    if i + 1 < len(ORDER):
        nxt = ORDER[i + 1]
        s, c = canvas(600, 400); BANNERS[nxt](c, 600, 400); save(s, f"{d}/{nxt}-banner.png"); count += 1
    for name, f in STEPS[proj].items():
        s, c = canvas(600, 400); f(c); save(s, f"{d}/{name}"); count += 1
    for name, (src, rings) in SHOT[proj].items():
        crop = None if name == "sound-check-finished.png" else (0, 0, 540, 300)
        shot(src, rings, f"{d}/{name}", crop); count += 1
hd = os.path.join(OUT, "assets", "headers")
os.makedirs(hd, exist_ok=True)
for name, f in HEADERS.items():
    s, c = canvas(1600, 400); f(c, 1600, 400); save(s, f"{hd}/{name}.png"); count += 1
print("images:", count)
