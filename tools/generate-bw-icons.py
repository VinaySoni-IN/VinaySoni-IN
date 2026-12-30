#!/usr/bin/env python3
"""Generate black-&-white copies of the vendored tech icons.

GitHub strips `style="filter: grayscale(1)"` (and <style>/class CSS) from
README.md, so a CSS filter cannot make the profile icons render in B&W
on github.com. The equivalent that *does* survive is an SVG filter inside
the image itself: `feColorMatrix type="saturate" values="0"` is exactly
CSS `grayscale(1)` — luminance shades are kept, hue is removed (icons are
NOT flattened to solid black).

This writes assets/icons/bw/<slug>.svg for every assets/icons/<slug>.svg.
The original files are never modified; the generated copy is the original
markup, unchanged, wrapped in <g filter="url(#bw)">, plus the filter def.

Run from the repo root:  python3 tools/generate-bw-icons.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "assets" / "icons"
OUT_DIR = SRC_DIR / "bw"

FILTER_DEF = (
    '<defs><filter id="bw" x="-10%" y="-10%" width="120%" height="120%">'
    '<feColorMatrix type="saturate" values="0"/></filter></defs>'
    '<g filter="url(#bw)">'
)


def make_bw(svg: str) -> str:
    if 'id="bw"' in svg:
        raise ValueError('icon already contains id="bw"; refusing to double-wrap')
    opening = re.search(r"<svg[^>]*>", svg)
    if not opening:
        raise ValueError("no opening <svg> tag found")
    closing = svg.rfind("</svg>")
    if closing == -1:
        raise ValueError("no closing </svg> tag found")
    head, rest = svg[: opening.end()], svg[opening.end() : closing]
    tail = svg[closing:]
    return f"{head}{FILTER_DEF}{rest}</g>{tail}"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sources = sorted(SRC_DIR.glob("*.svg"))
    if not sources:
        raise SystemExit(f"no icons found in {SRC_DIR}")
    for src in sources:
        OUT_DIR.joinpath(src.name).write_text(make_bw(src.read_text()))
        print(f"assets/icons/{src.name} -> assets/icons/bw/{src.name}")
    print(f"\n{len(sources)} black-&-white icons written to assets/icons/bw/")


if __name__ == "__main__":
    main()
