# Vendored tech icons

These SVGs are copied from [tandpfun/skill-icons](https://github.com/tandpfun/skill-icons)
(and its underlying icon set), so the Tech Stack section renders without depending on
`skillicons.dev` at runtime.

## Black & white (`bw/`) copies

`bw/<slug>.svg` are generated copies for `README.md`: the original markup wrapped in
`<g filter="url(#bw)">` with `<feColorMatrix type="saturate" values="0"/>` — the SVG
equivalent of CSS `filter: grayscale(1)` (shades kept, hue removed; icons are not
flattened to solid black). This indirection exists because GitHub strips inline
`style`/CSS from README Markdown, so a CSS filter alone renders nothing on
github.com. The originals in this directory are never modified; regenerate the
copies after a refresh with:

```
python3 tools/generate-bw-icons.py
```

`README.md` uses `bw/sprites/<group>.svg` — one sprite image per icon group
(48px icons, 8px gap, the original skillicons per-line grid), so size and
alignment match the original rows and scale as a unit on narrow screens.
The single-icon `bw/<slug>.svg` files are generated too.

Selected icons stay in their original colours in both places (owner's picks:
`python`, `js`, `html`, `css`, `c`, `cpp`, `firebase`, `supabase`, `git`,
`github` — see `KEEP_COLOR` in `tools/generate-bw-icons.py`): in the sprites
they sit outside the filtered group, and on the website they carry
`class="keep-color"`. All other icons are black & white; the single-icon
`bw/<slug>.svg` files are grayscale for every icon.

On the website (`index.html` + `style.css`) the originals are used directly with
`.tiles img { filter: grayscale(1); }` and `.tiles img.keep-color { filter: none; }`.

- Files are the **light-theme** variant where the source repo provides one.
- File names are the slugs used by the page (`js`, `ts`, `tailwind`, `postgres`,
  `androidstudio`, …), mapped from the source names (`Javascript`, `Typescript`,
  `TailwindCSS`, `PostgreSQL`, `AndroidStudio`, …).
- To refresh: re-run the fetch step (`tools/` — see the repo history) or copy the new
  files in from the upstream `icons/` directory and keep the same slugs.
