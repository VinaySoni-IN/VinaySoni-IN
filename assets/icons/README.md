# Vendored tech icons

These SVGs are copied from [tandpfun/skill-icons](https://github.com/tandpfun/skill-icons)
(and its underlying icon set), so the Tech Stack section renders without depending on
`skillicons.dev` at runtime. The same local files are used by the website
(`index.html`) and by `README.md` on the GitHub profile.

- Files are recoloured to a **black & white** variant (`#000000` / `#FFFFFF` tiles),
  matching the black-&-white portfolio build. (Unused upstream gradient defs are
  normalised to black as well, so no colour values remain.)
- File names are the slugs used by the page (`js`, `ts`, `tailwind`, `postgres`,
  `androidstudio`, …), mapped from the source names (`Javascript`, `Typescript`,
  `TailwindCSS`, `PostgreSQL`, `AndroidStudio`, …).
- To refresh: re-run the fetch step (`tools/` — see the repo history) or copy the new
  files in from the upstream `icons/` directory and keep the same slugs, then re-apply
  the black & white recolouring (`#000000` / `#FFFFFF`) before committing.
