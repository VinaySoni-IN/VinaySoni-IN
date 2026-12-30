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

It also writes one sprite per README icon group to
assets/icons/bw/sprites/<group>.svg, laid out like the original
skillicons.dev rows they replace: a single image per group, 48px icons
with an 8px gap on the original per-line grid. As one image, a sprite
keeps its original size/alignment and scales as a unit on narrow
screens, instead of the individual <img> tags wrapping per-icon.
Internal ids are prefixed per icon so combined sprites cannot collide.
Icons in KEEP_COLOR (owner-selected) are placed outside the filtered
group in sprites, so they stay in their original colours; the
single-icon bw/ files remain grayscale for every icon. The website
mirrors this with class="keep-color" on those icons in index.html.

Run from the repo root:  python3 tools/generate-bw-icons.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "assets" / "icons"
OUT_DIR = SRC_DIR / "bw"
SPRITE_DIR = OUT_DIR / "sprites"

# Icons the owner marked to stay in colour: no grayscale filter in the
# README sprites, and class="keep-color" (filter: none) on the website.
# Every other icon is black & white. Keep the two in sync: KEEP_COLOR
# here == .keep-color <img>s in index.html.
KEEP_COLOR = {
    "python", "js", "html", "css", "c", "cpp",
    "firebase", "supabase", "git", "github",
}

# Original icon geometry (matches the skillicons.dev rows in README.md):
# every source icon is a 256x256 tile, displayed at 48px.
ICON_PX = 48
GAP_PX = 8
SCALE = ICON_PX / 256

# README icon groups, in order, with the original per-line counts.
GROUPS = {
    "cloud": (
        ["aws", "gcp", "azure", "firebase"],
        5,
    ),
    "databases": (
        ["sqlite", "supabase", "mongodb", "postgres", "mysql", "firebase"],
        6,
    ),
    "backend": (
        [
            "nodejs", "java", "python", "ruby", "cs", "net", "php", "go",
            "swift", "kotlin", "rust", "haskell", "perl", "dart", "crystal",
        ],
        5,
    ),
    "master": (
        [
            "js", "ts", "html", "css", "c", "cpp", "tailwind", "vue",
            "nuxt", "mongodb", "prisma", "docker",
        ],
        6,
    ),
    "android": (
        [
            "kotlin", "java", "gradle", "androidstudio", "ts", "js", "html",
            "css", "tailwind", "react", "nodejs", "vite", "git", "github",
        ],
        7,
    ),
}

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


def inner_content(svg: str) -> str:
    """Markup between the root <svg> tags of an icon file."""
    opening = re.search(r"<svg[^>]*>", svg)
    closing = svg.rfind("</svg>")
    if not opening or closing == -1:
        raise ValueError("icon is missing <svg> tags")
    return svg[opening.end() : closing]


def prefixed(fragment: str, slug: str) -> str:
    """Prefix every id in an icon fragment with '<slug>-' (and its refs),
    so icons combined into one sprite document cannot collide."""
    ids = sorted(set(re.findall(r'id="([^"]+)"', fragment)), key=len, reverse=True)
    for icon_id in ids:
        fragment = fragment.replace(f'id="{icon_id}"', f'id="{slug}-{icon_id}"')
        fragment = fragment.replace(f"url(#{icon_id})", f"url(#{slug}-{icon_id})")
        fragment = fragment.replace(f'href="#{icon_id}"', f'href="#{slug}-{icon_id}"')
    return fragment


def make_sprite(slugs: list, perline: int) -> str:
    cols = min(perline, len(slugs))
    rows = (len(slugs) + perline - 1) // perline
    width = cols * ICON_PX + (cols - 1) * GAP_PX
    height = rows * ICON_PX + (rows - 1) * GAP_PX
    grey_cells = []   # filtered (black & white)
    color_cells = []  # KEEP_COLOR icons: placed outside the filter, original colours
    for i, slug in enumerate(slugs):
        x = (i % perline) * (ICON_PX + GAP_PX)
        y = (i // perline) * (ICON_PX + GAP_PX)
        fragment = prefixed(inner_content((SRC_DIR / f"{slug}.svg").read_text()), slug)
        cell = f'<g transform="translate({x},{y}) scale({SCALE})">{fragment}</g>'
        (color_cells if slug in KEEP_COLOR else grey_cells).append(cell)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none">'
        '<defs><filter id="bw" x="-10%" y="-10%" width="120%" height="120%">'
        '<feColorMatrix type="saturate" values="0"/></filter></defs>'
        '<g filter="url(#bw)">'
        + "".join(grey_cells)
        + "</g><g>"
        + "".join(color_cells)
        + "</g></svg>\n"
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SPRITE_DIR.mkdir(parents=True, exist_ok=True)
    sources = sorted(SRC_DIR.glob("*.svg"))
    if not sources:
        raise SystemExit(f"no icons found in {SRC_DIR}")
    for src in sources:
        OUT_DIR.joinpath(src.name).write_text(make_bw(src.read_text()))
        print(f"assets/icons/{src.name} -> assets/icons/bw/{src.name}")
    print(f"\n{len(sources)} black-&-white icons written to assets/icons/bw/")
    for name, (slugs, perline) in GROUPS.items():
        SPRITE_DIR.joinpath(f"{name}.svg").write_text(make_sprite(slugs, perline))
        print(f"assets/icons/bw/sprites/{name}.svg ({len(slugs)} icons, per-line {perline})")


if __name__ == "__main__":
    main()
