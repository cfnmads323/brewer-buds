#!/usr/bin/env python3
"""
Generates the Brewer Buds pixel-art sprites into public/.
Run from the project root:   python tools/generate_sprites.py

Every sprite is a 64x64 pixel grid on the SAME canvas, exported at 8x
(512x512, nearest-neighbor) so the layers stack with no extra positioning.
Edit the colors/shapes below and re-run to change the art.
"""
import os
import random
from PIL import Image

S = 64
SCALE = 8
HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "..", "public")


# ---------- helpers ----------
def C(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def mul(c, f):
    return (min(255, int(c[0] * f)), min(255, int(c[1] * f)), min(255, int(c[2] * f)), c[3])


def tint(c, f):
    return (int(c[0] + (255 - c[0]) * f), int(c[1] + (255 - c[1]) * f),
            int(c[2] + (255 - c[2]) * f), c[3])


def new():
    return Image.new("RGBA", (S, S), (0, 0, 0, 0))


def px(im, x, y, c):
    if 0 <= x < S and 0 <= y < S:
        im.putpixel((x, y), c)


def rect(x0, y0, x1, y1):
    return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}


def rrect(x0, y0, x1, y1):
    m = rect(x0, y0, x1, y1)
    for p in [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]:
        m.discard(p)
    return m


def ellipse(cx, cy, rx, ry):
    return {(x, y) for x in range(S) for y in range(S)
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1}


def shape(im, mask, fill, shade, light, outline):
    """Fill a pixel mask with an outline, a shaded bottom/right and a lit left edge."""
    for (x, y) in mask:
        edge = any((x + dx, y + dy) not in mask for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if edge:
            c = outline
        elif (x, y + 2) not in mask or (x + 2, y) not in mask:
            c = shade
        elif (x - 2, y) not in mask:
            c = light
        else:
            c = fill
        px(im, x, y, c)


def save(im, folder, name):
    os.makedirs(os.path.join(PUBLIC, folder), exist_ok=True)
    im.resize((S * SCALE, S * SCALE), Image.NEAREST).save(os.path.join(PUBLIC, folder, name))


def stack(*layers):
    out = new()
    for l in layers:
        out = Image.alpha_composite(out, l)
    return out


def shifted(im, dx, dy):
    out = new()
    out.paste(im, (dx, dy), im)
    return out


# ---------- geometry shared by every cup ----------
IX0, IX1 = 19, 44      # inside of the cup (liquid width)
RIM = 12               # top of the cup
FLOOR = 55             # bottom row of the liquid
LIQ_TOP = 22           # top of the drink
OUT = C("#7a5c4a")
GLASS_IN = (205, 222, 228, 150)
WHITE = (255, 255, 255, 200)


# ---------- cups ----------
def cup_back():
    im = new()
    for x in range(IX0, IX1 + 1):
        for y in range(RIM, FLOOR + 1):
            px(im, x, y, (255, 255, 255, 70))
    return im


def cup_front(style):
    im = new()
    wall = 3 if style == "mug" else 2
    for y in range(RIM, 59):
        for i in range(wall):
            px(im, 17 + i, y, OUT if i == 0 else GLASS_IN)
            px(im, 46 - i, y, OUT if i == 0 else GLASS_IN)
    for x in range(17, 47):
        px(im, x, 58, OUT)
        px(im, x, 57, (190, 210, 218, 255))
        px(im, x, 56, (205, 222, 228, 255))
    for p in [(17, RIM), (18, RIM), (45, RIM), (46, RIM)]:
        px(im, p[0], p[1], C("#f4f1ea"))

    if style == "glass":
        for y in range(16, 45):
            px(im, 21, y, WHITE)
        for y in range(47, 51):
            px(im, 21, y, WHITE)
        for y in range(16, 23):
            px(im, 24, y, (255, 255, 255, 120))
    elif style == "fluted":
        for x in range(21, 44, 3):
            for y in range(14, 56):
                px(im, x, y, (255, 255, 255, 95))
                px(im, x + 1, y, (122, 92, 74, 45))
    elif style == "mug":
        for y in range(16, 45):
            px(im, 22, y, WHITE)
        handle = set()
        for x in range(47, 58):
            for y in range(18, 48):
                outer = ((x - 46) / 11) ** 2 + ((y - 33) / 15) ** 2 <= 1
                inner = ((x - 46) / 7) ** 2 + ((y - 33) / 11) ** 2 < 1
                if outer and not inner:
                    handle.add((x, y))
        for (x, y) in handle:
            edge = any((nx, ny) not in handle and nx > 46
                       for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
            px(im, x, y, OUT if edge else (205, 222, 228, 235))
    return im


CUPS = ["glass", "fluted", "mug"]


# ---------- drink bases ----------
def liquid(main, dark, light):
    im = new()
    for y in range(LIQ_TOP, FLOOR + 1):
        for x in range(IX0, IX1 + 1):
            c = main
            if x in (IX0, IX1, IX1 - 1):
                c = dark
            elif x in (IX0 + 3, IX0 + 4) and LIQ_TOP + 2 <= y <= FLOOR - 3:
                c = light
            if y == LIQ_TOP:
                c = light
            if y == FLOOR:
                c = dark
            px(im, x, y, c)
    return im


BASES = {
    "coffee": ("#7b4a2b", "#5e3520", "#94603c"),
    "tea": ("#c98a3c", "#a86f2c", "#e0a85a"),
    "matcha": ("#abbf9b", "#8aa27a", "#c6d6b8"),
    "water": ("#bfe0ea", "#9bc7d6", "#e3f4f8"),
    "smoothie": ("#e7a6b5", "#cf8497", "#f5c9d3"),
}


def base_layer(name):
    main, dark, light = (C(h) for h in BASES[name])
    im = liquid(main, dark, light)
    rng = random.Random(name)
    if name == "water":
        for _ in range(7):
            x, y = rng.randint(24, 40), rng.randint(27, 51)
            px(im, x, y, C("#f4fbfd"))
    if name == "smoothie":
        for _ in range(9):
            x, y = rng.randint(23, 41), rng.randint(27, 51)
            px(im, x, y, C("#b05a6e"))
    return im


# ---------- milks ----------
MILKS = {  # fill, shade, light, carton label color
    "whole": ("#f6f1e6", "#ded6c4", "#ffffff", "#6aa0d8"),
    "oat": ("#e8d2ae", "#cfb68e", "#f4e4c8", "#d9a55b"),
    "almond": ("#efe0c8", "#d6c3a3", "#f9efdd", "#b77a54"),
    "soy": ("#f1e7c6", "#d8cca6", "#fbf4dc", "#7fb069"),
}


def milk_layer(name):
    main, dark, light, _ = (C(h) for h in MILKS[name])
    im = new()
    for y in range(LIQ_TOP, LIQ_TOP + 12):
        for x in range(IX0, IX1 + 1):
            c = main
            if x in (IX0, IX1, IX1 - 1):
                c = dark
            elif x in (22, 23) and LIQ_TOP + 1 <= y <= LIQ_TOP + 9:
                c = light
            if y == LIQ_TOP:
                c = light
            px(im, x, y, c)
    for x in range(IX0, IX1 + 1):  # dithered edge where milk blends into the drink
        if (x + LIQ_TOP) % 2 == 0:
            px(im, x, LIQ_TOP + 12, main)
        if x % 4 == 0:
            px(im, x, LIQ_TOP + 13, main)
    return im


def carton(name):
    im = new()
    white, shade, light = C("#faf8f0"), C("#ddd6c8"), C("#ffffff")
    shape(im, rect(28, 19, 35, 21), white, shade, light, OUT)
    gable = {(x, y) for y in range(22, 28) for x in range(24 + (27 - y), 40 - (27 - y))}
    shape(im, rect(24, 28, 39, 56) | gable, white, shade, light, OUT)
    if name == "none":
        slash = C("#b8504a")
        for i in range(0, 29):
            x, y = 25 + int(i * 13 / 28), 26 + i
            for dx in (0, 1):
                px(im, x + dx, y, slash)
    else:
        label = C(MILKS[name][3])
        for y in range(36, 47):
            for x in range(25, 39):
                px(im, x, y, mul(label, 0.85) if y == 46 else label)
        for p in [(31, 39), (32, 39), (30, 40), (33, 40), (30, 41), (33, 41), (31, 42), (32, 42)]:
            px(im, p[0], p[1], C("#ffffff"))
    return im


# ---------- syrups ----------
SYRUPS = {
    "vanilla": "#f2dfa4",
    "caramel": "#c98a4b",
    "chocolate": "#3b1b0e",
    "lavender": "#b9a6d8",
    "strawberry": "#d9576b",
}


def syrup_layer(name):
    main = C(SYRUPS[name])
    dark, light = mul(main, 0.78), tint(main, 0.35)
    im = new()
    bottom = FLOOR
    for y in range(bottom - 3, bottom + 1):
        for x in range(IX0, IX1 + 1):
            c = dark if (x in (IX0, IX1, IX1 - 1) or y == bottom) else main
            px(im, x, y, c)
    for x in range(IX0, IX1 + 1):
        if (x // 3) % 2 == 0:
            px(im, x, bottom - 4, light)
    return im


def bottle(name):
    main = C(SYRUPS[name])
    dark, light = mul(main, 0.78), tint(main, 0.35)
    metal, metal_d, metal_l = C("#5c483e"), C("#46362e"), C("#7d675a")
    im = new()
    shape(im, rect(35, 19, 41, 21), metal, metal_d, metal_l, OUT)
    shape(im, rect(28, 19, 35, 25), metal, metal_d, metal_l, OUT)
    shape(im, rrect(25, 32, 38, 56) | rect(29, 25, 34, 32), main, dark, light, OUT)
    for y in range(40, 51):
        for x in range(27, 37):
            edge = y in (40, 50) or x in (27, 36)
            px(im, x, y, C("#b9a283") if edge else C("#f6eede"))
    for p in [(31, 44), (32, 44), (31, 45), (32, 45)]:
        px(im, p[0], p[1], main)
    return im


# ---------- toppings ----------
CREAM, CREAM_S, CREAM_L, CREAM_O = C("#fcf8ee"), C("#e2d6c4"), C("#ffffff"), C("#9a7a64")


def whipped():
    im = new()
    # three rounded tiers plus a little curl on top
    shape(im, ellipse(31.5, 17.5, 13, 5.2) & rect(19, 0, 44, 22), CREAM, CREAM_S, CREAM_L, CREAM_O)
    shape(im, ellipse(31.5, 11.5, 9.5, 4.2), CREAM, CREAM_S, CREAM_L, CREAM_O)
    shape(im, ellipse(31.5, 6.5, 6.2, 3.8), CREAM, CREAM_S, CREAM_L, CREAM_O)
    shape(im, {(32, 1), (33, 1), (31, 2), (32, 2), (33, 2), (34, 2), (33, 3), (34, 3)},
          CREAM, CREAM_S, CREAM_L, CREAM_O)
    return im


def foam():
    im = new()
    m = set()
    for x in range(IX0, IX1 + 1):
        top = 15 - int(3 * max(0, 1 - abs(x - 31.5) / 12.5))
        if (x * 7) % 5 == 0:
            top += 1
        for y in range(top, LIQ_TOP + 1):
            m.add((x, y))
    shape(im, m, C("#f0e9da"), C("#d9cdb3"), C("#fffaf0"), C("#a38a6c"))
    inner = sorted(p for p in m if all(n in m for n in
                   ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))))
    for (x, y) in random.Random("foam").sample(inner, 8):
        px(im, x, y, C("#d9cdb3"))
    return im


def foam_thumb():
    im = new()
    m = ellipse(24, 38, 9, 7) | ellipse(33, 33, 10, 9) | ellipse(42, 38, 8, 7)
    m = {p for p in m if p[1] <= 45}
    shape(im, m, C("#f0e9da"), C("#d9cdb3"), C("#fffaf0"), C("#a38a6c"))
    inner = sorted(p for p in m if all(n in m for n in
                   ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))))
    for (x, y) in random.Random("foamthumb").sample(inner, 6):
        px(im, x, y, C("#d9cdb3"))
    return im


# ---------- export ----------
def main():
    back = cup_back()
    fronts = {c: cup_front(c) for c in CUPS}
    glass_front = fronts["glass"]

    for c in CUPS:
        save(back, "cups", f"{c}-back.png")
        save(fronts[c], "cups", f"{c}-front.png")
        save(stack(back, fronts[c]), "cups", f"{c}.png")  # thumbnail

    for b in BASES:
        layer = base_layer(b)
        save(layer, "bases", f"{b}.png")
        save(stack(back, layer, glass_front), "bases", f"{b}-thumb.png")

    for m in MILKS:
        save(milk_layer(m), "milks", f"{m}.png")
        save(carton(m), "milks", f"{m}-thumb.png")
    save(carton("none"), "milks", "none-thumb.png")

    for s in SYRUPS:
        save(syrup_layer(s), "syrups", f"{s}.png")
        save(bottle(s), "syrups", f"{s}-thumb.png")

    save(whipped(), "toppings", "whipped.png")
    save(shifted(whipped(), 0, 18), "toppings", "whipped-thumb.png")
    save(foam(), "toppings", "foam.png")
    save(foam_thumb(), "toppings", "foam-thumb.png")
    print("sprites written to", os.path.abspath(PUBLIC))


if __name__ == "__main__":
    main()
