"""Draw the fruit platter analogy for the spatial transcriptomics post, in the style of the journal tiles.

    python3 tools/blog-illustrations/fruit_platter.py

The labels under the picture are text in the post itself, so they stay readable on phones.
"""
import math
import random
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[2] / "assets/img/blog/fruit-platter.png"
W, H = 1200, 400

# Same colors as tools/journal-tiles, plus a red, a yellow and a leaf teal for the fruit
T, D, C, L, O, PEACH = "#0b6e75", "#083f45", "#f3e9d2", "#8cc7c3", "#c9744a", "#f0b48f"
RED, YELLOW, WHITE = "#b4502f", "#edc273", "#fffcf5"


# --- Fruit, each drawn around 0,0 at the same scale (about 9 units to a centimeter) ---
def strawberry(R):
    seeds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="1.1" ry="1.8" fill="{PEACH}"/>' for x, y in [(-8, -3), (0, -2), (8, -3), (-4, 5), (4, 5), (0, 12)])
    return (
        f'<path d="M0 20C-9 16 -17 4 -15 -6C-13 -13 -5 -13 0 -11C5 -13 13 -13 15 -6C17 4 9 16 0 20Z" fill="{RED}" stroke="{C}" stroke-width="1.6"/>{seeds}'
        f'<path d="M0 -8L-10 -10L-5 -13L0 -19L5 -13L10 -10Z" fill="{T}" stroke="{T}" stroke-width="2" stroke-linejoin="round"/>'
    )


def chunk(base, face):
    def draw(R):
        w, h = R.uniform(13, 15.5), R.uniform(11.5, 14)
        k = R.uniform(-2, 2)
        return (
            f'<path d="M{-w:.1f} {-h + k:.1f}L{w - 2:.1f} {-h:.1f}L{w:.1f} {h - k:.1f}L{-w + 2:.1f} {h:.1f}Z" fill="{base}" stroke="{C}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{-w:.1f} {-h + k:.1f}L{w - 2:.1f} {-h:.1f}L{w:.1f} {h - k:.1f}L{-w + 2:.1f} {h:.1f}Z" fill="{base}" stroke="{base}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="M{-w:.1f} {-h + k:.1f}L{w - 2:.1f} {-h:.1f}L{w - 6:.1f} {h - 9:.1f}L{-w + 1:.1f} {h - 8:.1f}Z" fill="{face}" stroke="{face}" stroke-width="2.5" stroke-linejoin="round"/>'
        )

    return draw


def kiwi(R):
    o = f'<circle r="20" fill="{T}" stroke="{C}" stroke-width="1.6"/><circle r="17.5" fill="{L}"/><ellipse rx="6" ry="5" fill="{C}"/>'
    for i in range(12):
        a = 2 * math.pi * i / 12
        o += f'<ellipse cx="{9.5 * math.cos(a):.1f}" cy="{9 * math.sin(a):.1f}" rx="1.9" ry="1" transform="rotate({math.degrees(a):.0f} {9.5 * math.cos(a):.1f} {9 * math.sin(a):.1f})" fill="{D}"/>'
    return o


def blueberry(R):
    return f'<circle r="8.6" fill="{D}" stroke="{C}" stroke-width="1.4"/><circle cx="1" cy="-1" r="3" fill="{T}"/><circle cx="1" cy="-1" r="1.3" fill="{D}"/>'


melon, pineapple = chunk(O, PEACH), chunk("#d9a24e", YELLOW)


def put(R, fruit, x, y, rot=0, s=1.0):
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.0f}) scale({s:.2f})">{fruit(R)}</g>'


# --- The three scenes ---
def smoothie():
    glass = "M82 120H222L204 340Q203 352 192 352H112Q101 352 100 340Z"
    return (
        f'<path d="M166 160L190 54L220 46" stroke="{RED}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<clipPath id="g"><path d="{glass}"/></clipPath><path d="{glass}" fill="{WHITE}"/>'
        f'<g clip-path="url(#g)"><path d="M70 158Q111 146 152 158T234 158V360H70Z" fill="#dd9468"/><path d="M96 190L106 316" stroke="{PEACH}" stroke-width="9" stroke-linecap="round"/></g>'
        f'<path d="{glass}" fill="none" stroke="{T}" stroke-width="6" stroke-linejoin="round"/>'
    )


def bowl():
    R = random.Random(8)
    cx, rim = 430, 212
    top = lambda x: -96 * (1 - (abs(x) / 136) ** 2.4)  # outline of the pile
    o = ""
    # big pieces from back to front, then blueberries tucked in between
    for fruits, spacing, inset in [((melon, pineapple, strawberry, kiwi), 24, 14), ((blueberry,), 34, 9)]:
        spots = []
        for _ in range(9000):
            x, y = R.uniform(-122, 122), R.uniform(-96, 14)
            if y > top(x) + inset and all((x - a) ** 2 + (y - b) ** 2 > spacing**2 for a, b, _k in spots):
                near = [k for a, b, k in spots if (x - a) ** 2 + (y - b) ** 2 < 40**2]
                spots.append((x, y, R.choice([k for k in fruits if k not in near] or fruits)))
        for x, y, kind in sorted(spots, key=lambda s: s[1]):
            o += put(R, kind, cx + x, rim + y, R.uniform(-55, 55))
    back = f'<path d="M{cx - 118} {rim + 8}' + "".join(f"L{cx + x} {rim + top(x) + 16:.0f}" for x in range(-112, 113, 8)) + f'L{cx + 118} {rim + 8}Z" fill="{RED}"/>'
    return (
        back + o + f'<path d="M{cx - 146} {rim}H{cx + 146}C{cx + 146} {rim + 82} {cx + 86} {rim + 130} {cx} {rim + 130}S{cx - 146} {rim + 82} {cx - 146} {rim}Z" fill="{T}"/>'
        f'<rect x="{cx - 44}" y="{rim + 124}" width="88" height="16" rx="6" fill="{T}"/>'
        f'<path d="M{cx - 118} {rim + 34}C{cx - 106} {rim + 72} {cx - 80} {rim + 94} {cx - 50} {rim + 104}" stroke="{L}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
    )


def platter():
    R = random.Random(5)
    cx, cy, rx, ry = 905, 200, 280, 172
    inside = lambda x, y, pad: (x / (rx - 24 - pad)) ** 2 + (y / (ry - 24 - pad)) ** 2 <= 1
    o = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{L}"/><ellipse cx="{cx}" cy="{cy}" rx="{rx - 9}" ry="{ry - 9}" fill="{WHITE}"/>'
    # fruit, left edge, right edge, column spacing, row spacing, tilt, padding from the rim
    rows = [
        (blueberry, 158, 262, 15, 15.5, 180, 3),
        (kiwi, 62, 146, 33, 24, 20, 12),
        (pineapple, -42, 42, 28, 27, 35, 10),
        (melon, -136, -58, 28, 27, 35, 10),
        (strawberry, -250, -152, 27, 31, 28, 11),
    ]
    for fruit, x0, x1, dx, dy, tilt, pad in rows:
        n = round((x1 - x0) / dx)
        pieces = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            m = int(ry / dy) + 1
            for j in range(-m, m + 1):
                px, py = x + R.uniform(-2.5, 2.5), (j + (i % 2) / 2) * dy + R.uniform(-2, 2)
                px += 9 * math.sin(py / 52)  # rows wander a little, as they would by hand
                if inside(px, py, pad):
                    pieces.append((py, px))
        for py, px in sorted(pieces):
            o += put(R, fruit, cx + px, cy + py, R.uniform(-tilt, tilt))
    return o


def main():
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{smoothie()}{bowl()}{platter()}</svg>'
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        page.set_content(f"<style>*{{margin:0}}svg{{display:block}}</style>{svg}")
        page.screenshot(path=str(OUT), omit_background=True)
        browser.close()
    print("drew", OUT.name)


if __name__ == "__main__":
    main()
