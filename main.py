#!/usr/bin/env python3
"""The Fridge at 3 A.M. — the ice-cube tray is a swimming pool.

One frame, one joke: a cherry dives off a spoon into the ice tray,
an olive floats in a lemon-slice ring, and the pickle stands lifeguard.
Drawn with Pillow at 2x and downscaled; bold shapes for thumbnail size.
"""
import math
import os

from PIL import Image, ImageDraw

S = 2
W = 1024 * S
INK = (24, 32, 48)


def sc(v):
    return int(v * S)


def box(d, xy, r=18, **kw):
    d.rounded_rectangle([sc(x) for x in xy], radius=sc(r), **kw)


def ell(d, xy, **kw):
    d.ellipse([sc(x) for x in xy], **kw)


def line(d, pts, fill, w=8):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint="curve")


def poly(d, pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def face(d, x, y, gap=36, r=10, mouth="smile"):
    for dx in (-gap // 2, gap // 2):
        ell(d, (x + dx - r, y - r, x + dx + r, y + r),
            fill=(255, 255, 255), outline=INK, width=sc(4))
        ell(d, (x + dx - 5, y - 5, x + dx + 5, y + 5), fill=INK)
    if mouth == "smile":
        d.arc([sc(x - 22), sc(y + 8), sc(x + 22), sc(y + 42)],
              15, 165, fill=INK, width=sc(6))
    else:  # thrilled open mouth mid-dive
        ell(d, (x - 13, y + 14, x + 13, y + 42),
            fill=(120, 40, 40), outline=INK, width=sc(4))


def cheeks(d, x, y, gap=80):
    for dx in (-gap // 2, gap // 2):
        ell(d, (x + dx - 18, y - 10, x + dx + 18, y + 12), fill=(255, 150, 150))


def fridge(d):
    d.rectangle([0, 0, W, W], fill=(10, 16, 34))
    box(d, (70, 40, 954, 990), r=42, fill=(196, 226, 238), outline=INK, width=sc(10))
    box(d, (105, 75, 919, 955), r=30, fill=(38, 78, 104), outline=INK, width=sc(6))
    # bulb glow: soft concentric pools of light, darkest at the edges
    for r, col in [(300, (52, 92, 112)), (215, (74, 112, 128)), (135, (112, 140, 140))]:
        ell(d, (512 - r, 120 - r, 512 + r, 120 + r), fill=col)
    ell(d, (472, 82, 552, 162), fill=(255, 240, 180), outline=INK, width=sc(6))
    box(d, (492, 58, 532, 88), r=8, fill=(120, 130, 145), outline=INK, width=sc(5))
    for y in (300, 610, 880):  # shelves
        box(d, (120, y, 904, y + 22), r=10, fill=(170, 205, 222), outline=INK, width=sc(5))
    for x in (128, 820):  # door bins
        for y in (360, 650):
            box(d, (x, y, x + 76, y + 150), r=14,
                fill=(150, 190, 210), outline=INK, width=sc(5))
    # wall clock, hands at 3:00 — the hour told without words
    ell(d, (790, 105, 895, 210), fill=(250, 248, 235), outline=INK, width=sc(7))
    line(d, [(842, 157), (842, 122)], INK, 9)
    line(d, [(842, 157), (875, 157)], INK, 9)
    ell(d, (834, 149, 850, 165), fill=(220, 60, 60))
    for x, y, r in [(220, 925, 90), (430, 945, 110), (700, 930, 100), (860, 945, 80)]:
        ell(d, (x - r, y - r // 3, x + r, y + r // 3), fill=(210, 235, 245))  # cold mist


def spoon_board(d):
    line(d, [(150, 470), (435, 428)], (190, 200, 215), 32)
    ell(d, (118, 432, 208, 508), fill=(205, 215, 228), outline=INK, width=sc(7))
    ell(d, (140, 452, 188, 490), fill=(175, 190, 208))


def diving_cherry(d):
    for r in (85, 122):  # motion arcs
        d.arc([sc(505 - r), sc(400 - r), sc(505 + r), sc(400 + r)],
              200, 330, fill=(200, 235, 250), width=sc(8))
    line(d, [(448, 392), (398, 332)], INK, 12)   # arms thrown up
    line(d, [(562, 392), (612, 332)], INK, 12)
    ell(d, (425, 320, 585, 480), fill=(225, 40, 70), outline=INK, width=sc(8))
    ell(d, (462, 352, 505, 398), fill=(255, 140, 160))  # shine
    line(d, [(505, 324), (548, 262)], (52, 140, 70), 12)  # stem
    ell(d, (542, 232, 606, 272), fill=(52, 160, 76), outline=INK, width=sc(6))
    face(d, 505, 395, gap=56, r=12, mouth="open")
    cheeks(d, 505, 432, gap=116)


def pool(d):
    # ice-cube tray body with its cube grid showing through the plastic
    poly(d, [(190, 600), (835, 600), (785, 862), (240, 862)],
         fill=(225, 242, 250), outline=INK, width=sc(9))
    for x in (350, 512, 675):
        line(d, [(x, 645), (x - 12, 848)], (160, 205, 228), 12)
    line(d, [(232, 748), (795, 748)], (160, 205, 228), 12)
    box(d, (175, 562, 850, 638), r=26, fill=(120, 205, 245), outline=INK, width=sc(8))
    ell(d, (205, 572, 820, 642), fill=(70, 180, 240), outline=INK, width=sc(6))
    for x, y in [(300, 605), (640, 612), (730, 600)]:  # floating ice cubes
        box(d, (x, y, x + 44, y + 34), r=10, fill=(225, 248, 255), outline=INK, width=sc(5))
    # splash crown where the cherry is about to land
    for dx, h in [(-72, 58), (-36, 90), (0, 105), (36, 90), (72, 58)]:
        line(d, [(505 + dx, 602), (505 + dx * 1.25, 602 - h)], (200, 240, 255), 13)
        ell(d, (505 + dx * 1.25 - 11, 590 - h, 505 + dx * 1.25 + 11, 612 - h),
            fill=(200, 240, 255))


def olive_float(d):
    ell(d, (248, 540, 425, 652), fill=(255, 225, 80), outline=INK, width=sc(7))
    for a in range(0, 360, 45):  # lemon segments
        x = 336 + 62 * math.cos(math.radians(a))
        y = 596 + 40 * math.sin(math.radians(a))
        line(d, [(336, 596), (x, y)], (240, 190, 40), 7)
    ell(d, (298, 566, 375, 628), fill=(70, 180, 240), outline=(240, 190, 40), width=sc(8))
    ell(d, (313, 495, 378, 578), fill=(110, 165, 70), outline=INK, width=sc(6))
    ell(d, (336, 508, 356, 530), fill=(225, 40, 70), outline=INK, width=sc(4))
    face(d, 345, 545, gap=30, r=8)
    cheeks(d, 345, 566, gap=58)


def pickle_lifeguard(d):
    box(d, (715, 372, 805, 602), r=44, fill=(90, 175, 85), outline=INK, width=sc(7))
    for x, y in [(742, 455), (775, 510), (745, 552)]:
        ell(d, (x - 9, y - 13, x + 9, y + 13), fill=(140, 210, 130))
    face(d, 760, 430, gap=38, r=10)
    cheeks(d, 760, 458, gap=78)
    ell(d, (683, 515, 837, 645), outline=(240, 90, 80), width=sc(32))  # rescue ring
    ell(d, (683, 515, 837, 645), outline=INK, width=sc(4))
    ell(d, (711, 543, 809, 617), outline=INK, width=sc(4))


def droplets(d):
    # stray splashes on the shelf, so the pool party feels lived-in
    for x, y, r in [(262, 668, 13), (300, 700, 9), (742, 688, 11), (700, 716, 8)]:
        ell(d, (x - r, y - r, x + r, y + r), fill=(150, 215, 250), outline=INK, width=sc(4))


def render():
    img = Image.new("RGB", (W, W))
    d = ImageDraw.Draw(img)
    fridge(d)
    spoon_board(d)
    pool(d)
    droplets(d)
    olive_float(d)
    pickle_lifeguard(d)
    diving_cherry(d)
    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    out = os.environ.get("ENTRY_OUT")
    if not out:
        out = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    render().save(out, optimize=True)
    print(out)


if __name__ == "__main__":
    main()
