# CLAUDE.md: GitHub profile (shravnchandr/shravnchandr)

The README here is the GitHub profile page. It mirrors the portfolio
(`~/Projects/shravnchandr.github.io`, live at https://shravnchandr.github.io/) in content
and in design.

## Source of truth

The portfolio is the source. Change the portfolio (and the résumé) first, then copy the
change here. Never add a number here that the portfolio doesn't state. Keep the
portfolio's honest caveats, such as "on people it never saw", "in beta" and "estimated".

| README part | Comes from (portfolio) |
|---|---|
| Hero sign (`hero.svg`) | `html/hero.html`: status badge, routes, intro, hiring board |
| 1 · At a Glance (`glance-*.svg`) | `html/impact.html` tiles |
| 2 · Experience (`line-*.svg` + details) | `html/story.html` |
| 3 · Selected Work | `html/work.html` case summaries |
| 4 · Research | `html/research.html` |
| 5 · Live Demo (`h5-*.svg`, `btn-demo.svg`) | `html/demo.html` + the hero's Try live: a short pointer, since the demos only run on the portfolio |
| 6 · Stack (`stack-*.svg`) | `html/stack.html` (plus XGBoost, GPT-4o, GitHub Actions, LLM evaluation) |
| 7 · Now | `html/now.html` |
| 8 · Next Stop | `html/contact.html` + the personal note from the LinkedIn About |

Section numbers match the portfolio. 5 is a short pointer to the live demos, which can't run on GitHub.

The line map (`linemap()`) carries its lines on past the current stop (the line goes on) and has a line key (`KEY`) under it. Availability, start-date and work-eligibility lines are deliberately left off the profile and the hero (mentor feedback, Dec 2026). In dark mode every station gets a faint ring outside its black border; the current stop is marked by the yellow express diamond and a black-and-white NOW tag (never a route colour).

## Building

```bash
python3 github/build_profile.py                                # static SVGs: hero, headers, tiles, line map, stack, buttons, bullets
GITHUB_TOKEN=$(gh auth token) python3 github/update_analytics.py   # analytics card (CI runs this daily)
```

All text content of the SVGs lives in the dicts in `build_profile.py`: `SECTIONS`,
`TILES`, `STOPS`, `KEY`, `STACK`, `BUTTONS`. SVG text doesn't wrap, so lines are split by hand.
`text_w()` only estimates widths, so render and look after any copy change.
`.github/workflows/update-analytics.yml` refreshes `activity-*.svg` daily at 06:00 UTC
and commits only when they change.

To preview: `gh api markdown -f mode=gfm -f context=shravnchandr/shravnchandr -f text="$(cat README.md)"`,
wrap the result in a page with GitHub's dark (`#0d1117`) or light (`#fff`) background, and
open it from a file next to `github/` so the relative images load.

## Design rules (same as the portfolio)

- **Colour = route.** Accent colours only on route bullets and lines; text stays black/white.
  M blue Production ML · G purple Applied GenAI · D orange Data · S green Software ·
  A yellow Accessible AI · R teal Research & coursework · L grey Languages. Section strips use
  the portfolio's section colours (1 red · 2 blue · 3 orange · 4 purple · 5 yellow · 6 green · 7 brown · 8 grey).
- **Signs are black in both themes** (`hero.svg`, buttons), with a thin white rule near the top.
- **Circles only for route bullets.** Everything else is a 4px-radius rectangle. Two lines meeting
  (ASL Guide, A + G) get a transfer pill. Language legend uses line swatches, not lettered bullets.
- **One sans** (Helvetica stack), Fira Code only for live data. No gradients, glows or shadows.
- Themed images go in `<picture>` with a `prefers-color-scheme: dark` source; buttons are wrapped
  in `<p>` so they sit on one row.
- No email address in the README: "Say hi" links to the portfolio's `#contact`.
