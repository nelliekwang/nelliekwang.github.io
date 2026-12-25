"""Draw the site icon, a small microglia, in the colors of the journal tiles.

    python3 tools/site-icon/make_icon.py

Writes assets/img/icon.png (browser tabs) and assets/img/icon-phone.png (phone home screens).
"""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[2] / "assets/img"
T, D, C, O = "#0b6e75", "#083f45", "#f3e9d2", "#c9744a"

# Each process: start angle, bend, length, then its branches (how far along, turn, length). Canvas is 100 x 100.
PROCESSES = [
    (-104, 12, 42, [(0.5, -56, 15), (0.66, 48, 14)]),
    (-42, 9, 43, [(0.52, 54, 15), (0.7, -46, 11)]),
    (14, 13, 41, [(0.5, -50, 15), (0.68, 50, 12)]),
    (74, 10, 42, [(0.5, -54, 15), (0.7, 46, 10)]),
    (133, -9, 43, [(0.44, -50, 12), (0.68, 50, 12)]),
    (190, 12, 42, [(0.52, 54, 15), (0.7, -46, 11)]),
]


def limb(x, y, angle, bend, length, w0, w1):
    """A curved process that tapers from w0 to w1. Returns its outline and the points along it."""
    pts, n = [], 14
    for i in range(n + 1):
        a = math.radians(angle + bend * math.sin(i / n * 4.2) * 1.5)
        pts.append((x, y, a))
        x, y = x + length / n * math.cos(a), y + length / n * math.sin(a)
    side = lambda s: [(px + s * (w0 + (w1 - w0) * (i / n) ** 0.6) / 2 * math.sin(a), py - s * (w0 + (w1 - w0) * (i / n) ** 0.6) / 2 * math.cos(a)) for i, (px, py, a) in enumerate(pts)]
    path = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in side(1) + side(-1)[::-1]) + "Z"
    ex, ey, _ = pts[-1]
    return path, f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{w1 / 2:.1f}"/>', pts


def microglia(body, nucleus):
    d, tips = "", ""
    for angle, bend, length, branches in PROCESSES:
        path, tip, pts = limb(50, 50, angle, bend, length, 13.5, 4.6)
        d, tips = d + path, tips + tip
        for along, turn, size in branches:
            x, y, a = pts[round(along * 14)]
            path, tip, _ = limb(x, y, math.degrees(a) + turn, -turn / 8, size, 6, 4.4)
            d, tips = d + path, tips + tip
    return f'<g fill="{body}"><path d="{d}"/>{tips}<ellipse cx="50" cy="50" rx="14.5" ry="12.5" transform="rotate(-20 50 50)"/></g><ellipse cx="50" cy="50" rx="7.2" ry="6" transform="rotate(-20 50 50)" fill="{nucleus}"/>'


def icon(background=T, body=C, nucleus=O, corner=22):
    back = f'<rect width="100" height="100" rx="{corner}" fill="{background}"/>' if background else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{back}{microglia(body, nucleus)}</svg>\n'


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 180, "height": 180})
        for name, corner in [("icon.png", 22), ("icon-phone.png", 0)]:  # phones round the corners themselves
            page.set_content(f"<style>*{{margin:0}}svg{{display:block}}</style>{icon(corner=corner)}")
            page.screenshot(path=str(OUT / name), omit_background=True)
            print("drew", name)
        browser.close()
