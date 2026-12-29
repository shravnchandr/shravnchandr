# CLAUDE.md: GitHub profile (shravnchandr/shravnchandr)

The README here is the GitHub profile page. It mirrors the portfolio
(https://shravnchandr.github.io/, kept in the portfolio repo's `dev/shravnchandr/`) in content and
design: the same record, SC-2027, with Side A (industry), Side B (research), a hidden track,
Discography, Personnel, Now and Booking.

## Source of truth

The portfolio is the source. Change the portfolio (and the résumé) first, then copy the change here.
Never add a number the portfolio doesn't state, and keep its caveats ("on people it never saw",
"estimated", "in beta"). No email address and no phone number here: Booking links to the portfolio.
No availability, start-date or work-eligibility lines (mentor feedback, Dec 2026).

| README part | Comes from (portfolio) |
|---|---|
| Hero (`hero-*.svg`) | `html/cover.html` |
| Tracklist (`tracklist-*.svg`), side heads, track sections | `html/tracks.html` and the full cases in `html/overlays.html` |
| Discography (`discography-*.svg` + details) | `html/discography.html` |
| Hidden track | `html/bonus.html` (a pointer: the demo only runs on the portfolio) |
| Personnel (`personnel-*.svg`) | `html/personnel.html` |
| Now, Booking | the portfolio's back cover |

## Building

```bash
python3 github/build_profile.py                                    # every static SVG, both themes
GITHUB_TOKEN=$(gh auth token) python3 github/update_analytics.py   # the activity card (CI runs it daily)
```

All text in the SVGs lives in `build_profile.py`: `TRACKS`, `ROLES`, `STACK`, `SECTIONS`, `BUTTONS`.
Counts (tracks per side, minutes, the hidden track's number, the tool total) are worked out from
`TRACKS` and `STACK` by `counts()`, so add a track there and they follow. The README's `alt` text
is written by hand: update it with the images. `update_analytics.py` imports its styles from
`build_profile.py`, so push the two together. `.github/workflows/update-analytics.yml` refreshes
`github/activity-*.svg` daily at 06:00 UTC and commits only when they change.

SVG text doesn't wrap and `text_w()` only estimates widths (GitHub can't load web fonts, so the
SVGs fall back to Arial Black, Georgia and the system mono), so render and look after any copy change.

`previews/card.py` makes the social-preview images for the public repos (ASL-App, Diabetic-Retinopathy,
music_discovery, Sign-Language-Translation); upload them in each repo's Settings → Social preview. Not committed.

## Design

As on the portfolio: paper (`#EFE7D6`) and ink, red for Side A, blue for Side B, gold for "now".
Every image comes in a light and a dark version inside `<picture>` with a
`prefers-color-scheme: dark` source. Buttons: primary actions solid ink, the rest outlined.
