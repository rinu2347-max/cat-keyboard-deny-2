#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.
Flat illustration drawn programmatically with PIL.
Supersampled at 2048x2048, downscaled to 1024x1024.
No text, letters, numbers, logos or watermarks anywhere.
Deterministic: fixed seed, no external assets.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2048
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
rng = random.Random(20261217)

# palette
INK = (74, 38, 18)
ORANGE = (245, 145, 42)
ORANGE_D = (214, 105, 22)
ORANGE_L = (255, 178, 84)
CREAM = (255, 240, 214)
PINK = (248, 140, 160)
PINK_D = (232, 105, 135)
# deeper paw-pad pinks: stronger contrast against the cream raised paws
PAD = (240, 96, 130)
PAD_D = (205, 58, 98)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def capsule(d, p1, p2, width, fill, outline=None, ow=0):
    if outline:
        d.line([p1, p2], fill=outline, width=width + ow * 2)
        for p in (p1, p2):
            r = (width + ow * 2) / 2
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=outline)
    d.line([p1, p2], fill=fill, width=width)
    for p in (p1, p2):
        r = width / 2
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


def blob(d, cx, cy, rx, ry, wobble, fill, seed=1):
    r = random.Random(seed)
    pts = []
    for i in range(28):
        a = 2 * math.pi * i / 28
        k = 1 + wobble * math.sin(a * 3 + seed) + r.uniform(-0.06, 0.06)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    d.polygon(pts, fill=fill)


def sticky(base, cx, cy, size, angle, color):
    note = Image.new("RGBA", (size + 60, size + 60), (0, 0, 0, 0))
    nd = ImageDraw.Draw(note)
    nd.rounded_rectangle([30, 30, 30 + size, 30 + size], radius=14,
                         fill=color + (255,), outline=(0, 0, 0, 60), width=4)
    # abstract scribble lines only -- never letters
    r = random.Random(cx + cy)
    for i in range(3):
        y = 30 + size * (0.32 + 0.2 * i)
        pts = [(30 + size * (0.16 + 0.68 * j / 24),
                y + 9 * math.sin(j * 0.55 + i * 2.1)) for j in range(25)]
        nd.line(pts, fill=(90, 70, 60, 150), width=8)
    note = note.rotate(angle, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(note, (int(cx - note.width / 2), int(cy - note.height / 2)))


def main():
    img = Image.new("RGBA", (S, S), (29, 33, 64, 255))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- night wall gradient ----
    top, bot = (24, 28, 58), (74, 48, 78)
    for y in range(S):
        d.line([(0, y), (S, y)], fill=lerp(top, bot, y / S) + (255,))
    # faint wall dots
    for _ in range(70):
        x, y = rng.uniform(0, S), rng.uniform(0, 1300)
        r = rng.uniform(3, 8)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 230, 180, 55))

    # ---- warm lamp glow ----
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([180, -420, 2100, 1500], fill=(255, 190, 90, 110))
    gd.ellipse([520, -160, 1780, 1180], fill=(255, 214, 130, 90))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- desk ----
    d.polygon([(0, 1470), (S, 1470), (S, S), (0, S)], fill=(122, 76, 44, 255))
    d.polygon([(0, 1470), (S, 1470), (S, 1545), (0, 1545)], fill=(150, 98, 58, 255))
    for i, y in enumerate(range(1600, S, 150)):
        d.line([(0, y), (S, y - 30)], fill=(100, 60, 34, 160), width=7)
    for _ in range(26):  # wood grain
        x, y = rng.uniform(0, S), rng.uniform(1560, 2020)
        ln = rng.uniform(90, 320)
        d.arc([x, y, x + ln, y + 34], 180, 360, fill=(96, 58, 32, 120), width=5)

    # ---- laptop screen ----
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle([330, 290, 1750, 1230], radius=56, fill=(0, 0, 0, 130))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(38)))
    d = ImageDraw.Draw(img, "RGBA")

    d.rounded_rectangle([310, 235, 1738, 1195], radius=58,
                        fill=(34, 38, 54, 255), outline=(12, 14, 26, 255), width=10)
    d.rounded_rectangle([368, 293, 1680, 1137], radius=34, fill=(255, 243, 205, 255))
    # webcam dot
    d.ellipse([1008, 252, 1040, 284], fill=(90, 110, 150, 255))

    # chaotic document window (scribbles only, no readable letters)
    d.rounded_rectangle([448, 368, 1600, 1065], radius=26,
                        fill=(255, 253, 248, 255), outline=(190, 175, 150, 255), width=6)
    d.rounded_rectangle([448, 368, 1600, 452], radius=26, fill=(226, 232, 245, 255))
    d.rectangle([448, 420, 1600, 452], fill=(226, 232, 245, 255))
    for i, c in enumerate([(240, 100, 100), (250, 200, 80), (110, 205, 130)]):
        cx = 510 + i * 72
        d.ellipse([cx - 22, 388, cx + 22, 432], fill=c + (255,))
    # address-bar-like blank pill (empty)
    d.rounded_rectangle([760, 388, 1520, 432], radius=22, fill=(255, 255, 255, 255))

    r2 = random.Random(99)
    # tidy-ish lines on the left, degenerating into chaos
    for row in range(9):
        y = 520 + row * 58
        x = 510
        while x < 1520:
            seg = r2.uniform(70, 190)
            chaos = max(0.0, (row - 2) / 6)
            pts = [(x + seg * j / 6,
                    y + r2.uniform(-1, 1) * 34 * chaos) for j in range(7)]
            col = r2.choice([(70, 80, 120), (70, 80, 120), (200, 70, 70), (90, 90, 90)])
            d.line(pts, fill=col + (235,), width=13)
            x += seg + r2.uniform(28, 60)
    # big zigzag scrawl across the document
    pts = [(500 + i * 78, 900 + (95 if i % 2 else -95) + r2.uniform(-18, 18))
           for i in range(15)]
    d.line(pts, fill=(215, 60, 60, 240), width=17)
    # spiral doodle + crossed-out blob + stray shapes
    sp = []
    for i in range(90):
        a = i * 0.32
        rad = 6 + i * 1.15
        sp.append((1390 + rad * math.cos(a), 640 + rad * math.sin(a) * 0.8))
    d.line(sp, fill=(60, 90, 200, 235), width=12)
    d.ellipse([520, 700, 700, 830], outline=(200, 70, 70, 230), width=13)
    d.line([(520, 830), (700, 700)], fill=(200, 70, 70, 230), width=13)
    for (x, y, c) in [(620, 560, (250, 190, 60)), (1460, 500, (120, 200, 150)),
                      (560, 980, (150, 120, 220))]:
        d.polygon([(x, y - 42), (x + 40, y + 32), (x - 40, y + 32)], fill=c + (235,))
    # extra chaos in the screen margins the cat does not cover
    for (x0, x1, yb, col) in [(475, 660, 760, (215, 60, 60)),
                              (1390, 1575, 880, (215, 60, 60)),
                              (475, 640, 905, (60, 90, 200))]:
        pts = [(x0 + (x1 - x0) * i / 6, yb + (52 if i % 2 else -52))
               for i in range(7)]
        d.line(pts, fill=col + (240,), width=15)
    for (cx, cy) in [(565, 640), (1485, 760)]:
        loop = [(cx + (18 + i * 1.5) * math.cos(i * 0.42),
                 cy + (14 + i * 1.1) * math.sin(i * 0.42)) for i in range(46)]
        d.line(loop, fill=(200, 70, 70, 210), width=10)

    # ---- flying sticky notes ----
    sticky(img, 215, 430, 215, 18, (255, 224, 92))
    sticky(img, 1855, 520, 235, -22, (255, 170, 195))
    sticky(img, 1760, 210, 180, 30, (165, 235, 190))
    sticky(img, 150, 820, 185, -14, (170, 215, 255))
    sticky(img, 1905, 950, 175, 12, (255, 224, 92))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- laptop base / keyboard (perspective trapezoid) ----
    # thickness / front edge
    d.polygon([(150, 1745), (1898, 1745), (1845, 1845), (205, 1845)],
              fill=(70, 78, 98, 255), outline=(30, 34, 48, 255), width=8)
    # top deck
    d.polygon([(300, 1175), (1748, 1175), (1898, 1745), (150, 1745)],
              fill=(198, 208, 224, 255), outline=(52, 58, 76, 255), width=10)
    # hinge
    d.rounded_rectangle([430, 1148, 1618, 1212], radius=30, fill=(90, 98, 120, 255))

    def deck_x(y, t):
        # t in 0..1 across deck at height y
        k = (y - 1175) / (1745 - 1175)
        left = 300 + (150 - 300) * k
        right = 1748 + (1898 - 1748) * k
        return left + (right - left) * t

    # plain key grid -- blank keycaps, no letters
    rows, cols = 5, 13
    for ri in range(rows):
        y0 = 1252 + ri * 86
        y1 = y0 + 64
        for ci in range(cols):
            t0 = 0.045 + ci * (0.91 / cols)
            t1 = t0 + 0.91 / cols - 0.012
            quad = [(deck_x(y0, t0), y0), (deck_x(y0, t1), y0),
                    (deck_x(y1, t1), y1), (deck_x(y1, t0), y1)]
            shade = (245, 247, 252) if (ri + ci) % 2 == 0 else (222, 229, 242)
            if (ri, ci) in {(1, 3), (3, 10), (0, 11)}:
                shade = (255, 205, 120)  # a few warm accent keys
            d.polygon(quad, fill=shade + (255,), outline=(130, 142, 165, 255), width=5)
    # long blank spacebar row
    y0, y1 = 1688, 1732
    quad = [(deck_x(y0, 0.30), y0), (deck_x(y0, 0.70), y0),
            (deck_x(y1, 0.70), y1), (deck_x(y1, 0.30), y1)]
    d.polygon(quad, fill=(245, 247, 252, 255), outline=(130, 142, 165, 255), width=5)

    # popped-off blank keycaps scattered on desk
    for (cx, cy, ang) in [(660, 2005, 24), (1385, 1940, -18)]:
        cap = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        cd = ImageDraw.Draw(cap)
        cd.rounded_rectangle([18, 18, 132, 132], radius=22,
                             fill=(245, 247, 252, 255), outline=(130, 142, 165, 255), width=7)
        cap = cap.rotate(ang, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(cap, (cx - cap.width // 2, cy - cap.height // 2))
    d = ImageDraw.Draw(img, "RGBA")

    # soft shadow where cat sits
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([560, 1460, 1490, 1740], fill=(40, 30, 40, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(42)))
    # tighter, darker contact shadow under body + hind feet on the keys
    contact = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    cd2 = ImageDraw.Draw(contact)
    cd2.ellipse([640, 1505, 1410, 1738], fill=(32, 24, 38, 150))
    for side in (-1, 1):  # hind feet sit at cx=1024 +/- 330, y 1535..1700
        fcx = 1024 + side * 330
        cd2.ellipse([fcx - 185, 1585, fcx + 185, 1732], fill=(28, 20, 34, 165))
    img.alpha_composite(contact.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(img, "RGBA")

    # ================= CAT =================
    # tail curling around the right side of the keyboard
    tail_pts = [(1330, 1500), (1560, 1560), (1700, 1490), (1690, 1360), (1575, 1325)]
    for i in range(len(tail_pts) - 1):
        capsule(d, tail_pts[i], tail_pts[i + 1], 118, ORANGE + (255,), INK + (255,), 9)
    for (x, y) in [(1520, 1552), (1652, 1470), (1672, 1380)]:
        d.line([(x - 42, y - 48), (x + 42, y + 48)], fill=ORANGE_D + (255,), width=34)
    d.ellipse([1505, 1268, 1645, 1408], fill=CREAM + (255,), outline=INK + (255,), width=9)

    # body -- fat pear sitting upright
    d.ellipse([628, 860, 1420, 1655], fill=ORANGE + (255,), outline=INK + (255,), width=13)
    # side stripes
    for side in (-1, 1):
        for i in range(3):
            y = 1080 + i * 130
            x = 1024 + side * 352
            d.arc([x - 130, y - 70, x + 130, y + 90],
                  300 if side < 0 else 150, 60 if side < 0 else 210,
                  fill=ORANGE_D + (255,), width=30)
    # belly
    d.ellipse([790, 1080, 1258, 1620], fill=CREAM + (255,))

    # hind feet planted on the keyboard
    for side in (-1, 1):
        cx = 1024 + side * 330
        d.ellipse([cx - 165, 1535, cx + 165, 1700],
                  fill=ORANGE_L + (255,), outline=INK + (255,), width=11)
        for k in (-1, 1):
            d.line([(cx + k * 58, 1592), (cx + k * 44, 1648)],
                   fill=INK + (200,), width=10)

    # raised front arms -- "wasn't me" surrender pose
    capsule(d, (745, 1180), (505, 845), 168, ORANGE + (255,), INK + (255,), 10)
    capsule(d, (1303, 1180), (1543, 845), 168, ORANGE + (255,), INK + (255,), 10)
    # arm stripes
    d.line([(618, 1015), (700, 1075)], fill=ORANGE_D + (255,), width=32)
    d.line([(1430, 1015), (1348, 1075)], fill=ORANGE_D + (255,), width=32)

    # raised paws with pink pads facing camera
    for side in (-1, 1):
        cx = 1024 + side * 519
        cy = 800
        d.ellipse([cx - 128, cy - 140, cx + 128, cy + 140],
                  fill=CREAM + (255,), outline=INK + (255,), width=11)
        # toe beans (deep pink + darker outline for contrast on cream)
        for k, ang in enumerate((-38, 0, 38)):
            bx = cx + math.sin(math.radians(ang)) * 78
            by = cy - 72 + abs(ang) * 0.55
            d.ellipse([bx - 30, by - 38, bx + 30, by + 38],
                      fill=PAD + (255,), outline=PAD_D + (255,), width=6)
        # main pad
        d.ellipse([cx - 56, cy - 8, cx + 56, cy + 92],
                  fill=PAD_D + (255,), outline=(168, 38, 76, 255), width=6)
        d.ellipse([cx - 34, cy + 8, cx - 6, cy + 34], fill=(255, 205, 220, 255))

    # ears (left one slightly flopped/tilted -- extra innocent)
    d.polygon([(688, 585), (672, 318), (952, 478)],
              fill=ORANGE + (255,), outline=INK + (255,), width=12)
    d.polygon([(724, 545), (720, 392), (880, 482)], fill=PINK + (255,))
    d.polygon([(1360, 585), (1428, 300), (1096, 478)],
              fill=ORANGE + (255,), outline=INK + (255,), width=12)
    d.polygon([(1324, 545), (1368, 380), (1168, 482)], fill=PINK + (255,))

    # head -- big and round
    d.ellipse([612, 408, 1436, 1148], fill=ORANGE + (255,), outline=INK + (255,), width=13)
    # forehead tabby stripes
    for dx, ln in [(-150, 105), (-52, 135), (52, 135), (150, 105)]:
        d.line([(1024 + dx, 452), (1024 + dx * 0.92, 452 + ln)],
               fill=ORANGE_D + (255,), width=34)
    # cheek stripes
    for side in (-1, 1):
        for i in range(2):
            y = 820 + i * 78
            x0 = 1024 + side * 398
            d.line([(x0, y), (x0 - side * 118, y + 26)],
                   fill=ORANGE_D + (255,), width=28)
    # muzzle
    d.ellipse([820, 862, 1228, 1115], fill=CREAM + (255,))

    # innocent raised brows
    d.arc([742, 618, 962, 742], 195, 330, fill=INK + (255,), width=17)
    d.arc([1086, 618, 1306, 742], 210, 345, fill=INK + (255,), width=17)

    # huge round eyes staring at camera
    for side in (-1, 1):
        cx = 1024 + side * 172
        d.ellipse([cx - 108, 678, cx + 108, 928],
                  fill=(255, 255, 255, 255), outline=INK + (255,), width=10)
        d.ellipse([cx - 76, 712, cx + 76, 900], fill=(46, 30, 22, 255))
        d.ellipse([cx - 34, 736, cx + 22, 800], fill=(255, 255, 255, 255))
        d.ellipse([cx + 26, 828, cx + 58, 862], fill=(255, 255, 255, 230))

    # blush
    blush = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blush)
    bd.ellipse([660, 880, 830, 972], fill=(248, 140, 160, 120))
    bd.ellipse([1218, 880, 1388, 972], fill=(248, 140, 160, 120))
    img.alpha_composite(blush.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(img, "RGBA")

    # nose + tiny "o" mouth of innocence
    d.polygon([(984, 918), (1064, 918), (1024, 962)],
              fill=PINK_D + (255,), outline=INK + (255,), width=7)
    d.ellipse([1000, 978, 1048, 1032], outline=INK + (255,), width=11)

    # whiskers
    for side in (-1, 1):
        for i, dy in enumerate((-34, 6, 46)):
            x0 = 1024 + side * 190
            x1 = 1024 + side * 470
            d.line([(x0, 950 + dy), (x1, 930 + dy * 1.9)],
                   fill=(255, 250, 240, 235), width=11)

    # ================= desk chaos =================
    # spilled coffee puddle, bottom-left
    blob(d, 330, 1935, 265, 82, 0.16, (92, 52, 28, 255), seed=7)
    blob(d, 330, 1928, 205, 58, 0.14, (122, 74, 40, 255), seed=11)
    for (x, y, r) in [(640, 1990, 26), (700, 1935, 17), (95, 1855, 20), (560, 1870, 14)]:
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=(92, 52, 28, 255))
    # mug knocked onto its side, opening facing the puddle
    mug = Image.new("RGBA", (560, 430), (0, 0, 0, 0))
    md = ImageDraw.Draw(mug)
    md.arc([185, 62, 335, 212], 180, 360, fill=(28, 70, 96, 255), width=30)
    md.arc([185, 62, 335, 212], 180, 360, fill=(64, 150, 190, 255), width=16)
    md.rounded_rectangle([70, 130, 400, 375], radius=78,
                         fill=(64, 150, 190, 255), outline=(28, 70, 96, 255), width=11)
    md.ellipse([160, 205, 262, 307], fill=(255, 240, 214, 255))  # plain dot, no logo
    md.ellipse([348, 130, 478, 375], fill=(235, 244, 250, 255),
               outline=(28, 70, 96, 255), width=11)
    md.ellipse([378, 162, 452, 343], fill=(122, 74, 40, 255))
    mug = mug.rotate(-9, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(mug, (28, 1525))
    d = ImageDraw.Draw(img, "RGBA")
    d.line([(505, 1815), (470, 1885), (425, 1918)], fill=(92, 52, 28, 255), width=20)

    # upside-down mouse, bottom-right, cord trailing in a smooth curve
    cord = [(1735 + 150 * math.sin(i / 22 * math.pi * 1.15),
             1760 - 130 * math.sin(i / 22 * math.pi)) for i in range(23)]
    d.line(cord, fill=(40, 42, 56, 255), width=15)
    mouse = Image.new("RGBA", (320, 400), (0, 0, 0, 0))
    xd = ImageDraw.Draw(mouse)
    xd.ellipse([28, 20, 292, 380], fill=(88, 94, 112, 255),
               outline=(34, 38, 52, 255), width=11)
    xd.ellipse([68, 60, 252, 340], fill=(58, 62, 78, 255))  # underside
    xd.ellipse([136, 176, 184, 224], fill=(240, 70, 70, 255))  # sensor light
    for (x, y) in [(108, 100), (212, 100), (108, 300), (212, 300)]:
        xd.rounded_rectangle([x - 32, y - 12, x + 32, y + 12], radius=11,
                             fill=(200, 208, 224, 255))
    mouse = mouse.rotate(24, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(mouse, (1585, 1625))
    d = ImageDraw.Draw(img, "RGBA")

    # pencil rolled away
    capsule(d, (760, 1975), (1180, 1925), 34, (250, 190, 60, 255), INK + (255,), 6)
    d.polygon([(1180, 1908), (1265, 1918), (1185, 1945)],
              fill=CREAM + (255,), outline=INK + (255,), width=6)
    d.polygon([(1232, 1914), (1265, 1918), (1236, 1932)], fill=INK + (255,))

    # warm vignette
    vig = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-520, -520, S + 520, S + 520], outline=(20, 10, 30, 150), width=560)
    img.alpha_composite(vig.filter(ImageFilter.GaussianBlur(240)))

    final = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    final.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT}: {final.width}x{final.height}, {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
