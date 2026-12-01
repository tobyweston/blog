#!/usr/bin/env python3
"""
Render a hero for a post in a template-driven series, and install it.

Series heroes are not generated. They are drawn from a fixed SVG layout plus one
icon per post, so the text is always spelled right and every post in the series
matches. Installing (1600x900, size budget, frontmatter, card check, build) is
shared with generate_hero.py.

    series_hero.py <slug> --fallacy false-dilemma   # first time: registers the post
    series_hero.py <slug>                           # re-render a registered post
    series_hero.py --sheet                          # contact sheet of every icon
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).parent))
import generate_hero as gh  # noqa: E402

SERIES_ROOT = Path(__file__).resolve().parents[1] / "series"
PAPER, INK, SAGE = "#F2EADB", "#1E3B3F", "#8EA597"
FONT = "'Helvetica Neue',Helvetica,Arial,sans-serif"

RENDER_JS = """
const { chromium } = require('playwright');
const [svg, png, w, h] = process.argv.slice(1);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w, height: +h } });
  await page.goto('file://' + svg);
  await page.screenshot({ path: png });
  await browser.close();
})().catch(e => { console.error(e.message); process.exit(1); });
"""

DEFS = f"""
<filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>
  <feColorMatrix values="0 0 0 0 0.12  0 0 0 0 0.2  0 0 0 0 0.2  0 0 0 0.55 -0.18"/></filter>
<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">
  <circle cx="7" cy="7" r="2.6" fill="{INK}" opacity=".18"/></pattern>
"""


def text(x, y, s, size, colour=INK, anchor="start", weight=800, spacing=2, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" fill="{colour}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def symbol(series_dir: Path, key: str) -> str:
    path = series_dir / "icons" / f"{key}.svg"
    if not path.is_file():
        gh.fail(f"no icon at {path.relative_to(gh.REPO)}",
                "draw one first — see the icon rules in styles/rhetological-swiss.md")
    inner = re.search(r"<svg[^>]*>(.*)</svg>", path.read_text(), re.S).group(1)
    return f'<symbol id="icon-{key}" viewBox="-50 -50 100 100">{inner}</symbol>'


def use(key, x, y, size, colour=INK):
    return (f'<use href="#icon-{key}" x="{x - size / 2}" y="{y - size / 2}" '
            f'width="{size}" height="{size}" style="color:{colour}"/>')


def wrap(name: str, width: int = 11) -> list[str]:
    lines: list[str] = []
    for word in name.upper().split():
        if lines and len(lines[-1]) + 1 + len(word) <= width:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def hero_svg(series: dict, series_dir: Path, key: str, number: int) -> str:
    fallacy = series["fallacies"][key]
    colour = series["categories"][fallacy["category"]]["colour"]
    # A sage disc against a sage numeral loses the numeral, so it drops to ink.
    numeral = (INK, ".1") if colour.upper() == SAGE else (SAGE, ".55")

    lines = wrap(fallacy["name"])
    size, lead = (54, 58) if len(lines) <= 2 else (44, 50)
    title = "".join(text(900, 352 + i * lead, line, size, weight=900, spacing=4)
                    for i, line in enumerate(lines))
    kicker = f'{series["kicker"]} · Nº {number:02d}'

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">
<defs>{DEFS}{symbol(series_dir, key)}</defs>
<rect width="1600" height="900" fill="{PAPER}"/>
{text(1560, 760, f"{number:02d}", 640, numeral[0], "end", 900, -20, f'opacity="{numeral[1]}"')}
<rect y="560" width="1600" height="110" fill="url(#dots)"/>
<circle cx="560" cy="450" r="250" fill="{colour}"/>
<circle cx="700" cy="470" r="170" fill="{INK}" opacity=".12"/>
{use(key, 560, 450, 380)}
<path d="M900 300 H1180" stroke="{INK}" stroke-width="6"/>
{title}
{text(900, 352 + (len(lines) - 1) * lead + 48, kicker, 20, INK, "start", 600, 5, 'opacity=".7"')}
<rect width="1600" height="900" filter="url(#grain)" opacity=".6"/>
</svg>"""


def sheet_svg(series: dict, series_dir: Path) -> tuple[str, int]:
    keys = list(series["fallacies"])
    rows = (len(keys) + 3) // 4
    height = 120 + rows * 330
    cells = []
    for i, key in enumerate(keys):
        f = series["fallacies"][key]
        cat = series["categories"][f["category"]]
        x, y = 200 + (i % 4) * 400, 230 + (i // 4) * 330
        cells.append(f'<circle cx="{x}" cy="{y}" r="100" fill="{cat["colour"]}"/>'
                     + use(key, x, y, 150)
                     + text(x, y + 150, f["name"].upper(), 22, anchor="middle", spacing=2)
                     + text(x, y + 180, cat["label"], 16, anchor="middle", weight=400,
                            spacing=1, extra='opacity=".7"'))
    symbols = "".join(symbol(series_dir, k) for k in keys)
    return (f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 {height}" width="1600" height="{height}">
<defs>{DEFS}{symbols}</defs><rect width="1600" height="{height}" fill="{PAPER}"/>
{text(60, 70, series["name"] + " — icon library", 30)}{"".join(cells)}</svg>""", height)


def render(svg: str, png: Path, width: int, height: int) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, encoding="utf-8") as tmp:
        tmp.write(svg)
    # Run from astro/ so require('playwright') resolves the project's own copy.
    r = subprocess.run(["node", "-e", RENDER_JS, tmp.name, str(png), str(width), str(height)],
                       cwd=gh.REPO / "astro", capture_output=True, text=True)
    Path(tmp.name).unlink(missing_ok=True)
    if r.returncode:
        gh.fail("could not render the SVG with Playwright", (r.stderr or r.stdout).strip()[:400]
                + "\n       run `npm install` in astro/ so playwright is available")


def main() -> None:
    ap = argparse.ArgumentParser(description="Render and install a series hero.")
    ap.add_argument("post", nargs="?", help="slug, filename or path")
    ap.add_argument("--series", default="rhetological", help="folder under series/")
    ap.add_argument("--fallacy", help="icon key from series.json; required the first time")
    ap.add_argument("--number", type=int, help="series number; defaults to the next free one")
    ap.add_argument("--sheet", action="store_true", help="render every icon to a contact sheet")
    ap.add_argument("--dry-run", action="store_true", help="resolve everything, render nothing")
    ap.add_argument("--no-build", action="store_true", help="skip the astro build")
    args = ap.parse_args()

    series_dir = SERIES_ROOT / args.series
    registry = series_dir / "series.json"
    if not registry.is_file():
        gh.fail(f"no series at {series_dir.relative_to(gh.REPO)}")
    series = json.loads(registry.read_text())

    if args.sheet:
        svg, height = sheet_svg(series, series_dir)
        out = Path(tempfile.gettempdir()) / f"{args.series}-icons.png"
        render(svg, out, 1600, height)
        print(f"sheet  {out}")
        return
    if not args.post:
        ap.error("give a post, or --sheet")

    post = gh.find_post(args.post)
    entry = next((p for p in series["posts"] if p["post"] == post.stem), None)
    changed = False
    if entry is None:
        if not args.fallacy:
            gh.fail(f"{post.stem} is not in {args.series}/series.json yet",
                    "pass --fallacy <key>; known: " + ", ".join(series["fallacies"]))
        taken = {p["number"] for p in series["posts"]}
        number = args.number or max(taken, default=0) + 1
        if number in taken:
            gh.fail(f"series number {number} is already used")
        entry = {"number": number, "post": post.stem, "fallacy": args.fallacy}
        series["posts"].append(entry)
        changed = True
    elif args.fallacy and args.fallacy != entry["fallacy"]:
        entry["fallacy"] = args.fallacy
        changed = True
    if entry["fallacy"] not in series["fallacies"]:
        gh.fail(f"unknown fallacy {entry['fallacy']!r}",
                "add it to series.json and draw its icon; known: " + ", ".join(series["fallacies"]))

    ref = f"/images/heroes/{post.stem}-hero.jpg"
    dest = gh.HEROES / f"{post.stem}-hero.jpg"
    print(f"post   {post.relative_to(gh.REPO)}")
    print(f"series {series['name']} Nº {entry['number']:02d}, {entry['fallacy']}")
    print(f"hero   {ref}")
    if args.dry_run:
        print("\ndry run — nothing rendered")
        return

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        raw = Path(tmp.name)
    render(hero_svg(series, series_dir, entry["fallacy"], entry["number"]), raw, gh.WIDTH, gh.HEIGHT)
    quality = gh.normalise(raw, dest)
    raw.unlink(missing_ok=True)
    if changed:
        series["posts"].sort(key=lambda p: p["number"])
        registry.write_text(json.dumps(series, indent=2, ensure_ascii=False) + "\n")

    print(f"\nwrote  {dest.relative_to(gh.REPO)}  {dest.stat().st_size / 1024:.0f} KB, q{quality}")
    print(f"       frontmatter: {gh.set_hero(post, ref)}")
    print(f"       card check:  {gh.card_check(dest)}")
    if not args.no_build:
        r = subprocess.run(["npx", "astro", "build"], cwd=gh.REPO / "astro",
                           capture_output=True, text=True)
        print(f"       build:       {'ok' if r.returncode == 0 else 'FAILED'}")
        if r.returncode:
            sys.exit(1)


if __name__ == "__main__":
    main()
