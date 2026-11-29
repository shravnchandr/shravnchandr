#!/usr/bin/env python3
"""Generate Material 3 Expressive (Jade & Terracotta, zero purple) GitHub Analytics SVGs.

Writes analytics-dark.svg and analytics-light.svg into the same directory as this script.
- In GitHub Actions: reads GITHUB_TOKEN and queries GitHub GraphQL API (100% live, no rate limits).
- Locally with --from-cache: reads /tmp/gh_stats.json + /tmp/gh_contrib.html for offline preview.
Standard library only — zero external dependencies.
"""
import argparse
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.environ.get('GITHUB_USERNAME', 'shravnchandr')
OUT_DIR = Path(__file__).resolve().parent

FONT = "'Roboto Flex','Google Sans','SF Pro Display',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'Fira Code','SF Mono',ui-monospace,Menlo,Consolas,monospace"
CLOVER = "M50 8 C64 8 74 16 74 28 C86 28 94 38 94 50 C94 64 84 74 72 74 C72 86 62 94 50 94 C36 94 26 84 26 72 C14 72 6 62 6 50 C6 36 16 26 28 26 C28 14 38 8 50 8 Z"

THEMES = {
    'dark': {
        'surface': '#1C221F',
        'surface_hi': '#252D29',
        'border': '#3B4741',
        'text': '#F2F6F3',
        'dim': '#C7D2CB',
        'muted': '#A0AEA6',
        'pri': '#6CE5BA', 'pri_c': '#07543E', 'on_pri_c': '#A6F7D8',
        'sec': '#FFB77C', 'sec_c': '#6E3906', 'on_sec_c': '#FFDCC2',
        'ter': '#89CEFF', 'ter_c': '#004C72', 'on_ter_c': '#CBE7FF',
        'coral': '#FF8A7A',
        'lime': '#7AD44A',
        'sage': '#8A968F',
        'heat': ['#232C28', '#0A4A38', '#147A5D', '#3BB991', '#6CE5BA'],
        'deco_op': '0.07',
    },
    'light': {
        'surface': '#FFFFFF',
        'surface_hi': '#E7EFE9',
        'border': '#C9D5CD',
        'text': '#151B18',
        'dim': '#3A4640',
        'muted': '#536058',
        'pri': '#006C51', 'pri_c': '#B5F2D6', 'on_pri_c': '#002117',
        'sec': '#A64B00', 'sec_c': '#FFDCC2', 'on_sec_c': '#361700',
        'ter': '#006494', 'ter_c': '#CBE6FF', 'on_ter_c': '#001E30',
        'coral': '#B8361E',
        'lime': '#3C7E14',
        'sage': '#6D7B73',
        'heat': ['#E4EDE7', '#A6E8CD', '#52C89C', '#14936B', '#006C51'],
        'deco_op': '0.08',
    },
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        pushedAt
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
    }
  }
}
"""

LEVEL_MAP = {
    'NONE': 0,
    'FIRST_QUARTILE': 1,
    'SECOND_QUARTILE': 2,
    'THIRD_QUARTILE': 3,
    'FOURTH_QUARTILE': 4,
}


def fetch_graphql(token: str) -> dict:
    payload = json.dumps({'query': GRAPHQL_QUERY, 'variables': {'login': USERNAME}}).encode()
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=payload,
        headers={
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json',
            'User-Agent': 'shravnchandr-m3e-analytics',
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode())
    if 'errors' in body:
        raise RuntimeError(f"GraphQL error: {body['errors']}")

    user = body['data']['user']
    cal = user['contributionsCollection']['contributionCalendar']
    days = []
    for w in cal['weeks']:
        for d in w['contributionDays']:
            days.append((d['date'], LEVEL_MAP.get(d['contributionLevel'], 0), d['contributionCount']))

    langs = {}
    recent = []
    repo_nodes = user['repositories']['nodes']
    for r in repo_nodes:
        if r['name'] != USERNAME and len(recent) < 3:
            recent.append(r['name'])
        for edge in r['languages']['edges']:
            name = edge['node']['name']
            langs[name] = langs.get(name, 0) + edge['size']

    return {
        'total_contributions': cal['totalContributions'],
        'own_repos': user['repositories']['totalCount'],
        'days': days,
        'languages': langs,
        'recent_repos': recent,
        'updated': datetime.now(timezone.utc).strftime('%b %d').upper(),
    }


def load_from_cache() -> dict:
    stats = json.loads(Path('/tmp/gh_stats.json').read_text())
    html = Path('/tmp/gh_contrib.html').read_text()

    m_tot = re.search(r'([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year', html)
    total_header = int(m_tot.group(1).replace(',', '')) if m_tot else 0

    cells = {}
    for m in re.finditer(r'<td\b([^>]+)>', html):
        attrs = m.group(1)
        id_m = re.search(r'id="(contribution-day-component-[^"]+)"', attrs)
        dt_m = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', attrs)
        lv_m = re.search(r'data-level="(\d)"', attrs)
        if id_m and dt_m and lv_m:
            cells[id_m.group(1)] = [dt_m.group(1), int(lv_m.group(1)), 0]

    for m in re.finditer(r'for="(contribution-day-component-[^"]+)"[^>]*>([^<]+)<', html):
        cid, txt = m.groups()
        if cid in cells:
            cm = re.match(r'(\d+)\s+contribution', txt.strip())
            cells[cid][2] = int(cm.group(1)) if cm else 0

    days = [tuple(v) for v in sorted(cells.values(), key=lambda x: x[0])]
    total = total_header or sum(d[2] for d in days)
    recent = [r['name'] for r in stats['recent_repos'] if r['name'] != USERNAME][:3]

    return {
        'total_contributions': total,
        'own_repos': stats['own_repos_count'],
        'days': days,
        'languages': stats['languages'],
        'recent_repos': recent,
        'updated': datetime.now(timezone.utc).strftime('%b %d').upper(),
    }


def compute_streaks(days):
    best = 0
    run = 0
    active_days = 0
    for _, _, cnt in days:
        if cnt > 0:
            active_days += 1
            run += 1
            if run > best:
                best = run
        else:
            run = 0
    return active_days, best


def summarize_languages(raw_langs: dict):
    # Merge HTML + CSS into "HTML / CSS" and minor languages into "R / Shell / Other"
    buckets = {}
    for name, size in raw_langs.items():
        if name in ('HTML', 'CSS', 'SCSS'):
            key = 'HTML / CSS'
        elif name in ('Python', 'TypeScript', 'Jupyter Notebook', 'JavaScript'):
            key = name
        else:
            key = 'R / Shell'
        buckets[key] = buckets.get(key, 0) + size

    total = sum(buckets.values()) or 1
    ordered = sorted(buckets.items(), key=lambda x: -x[1])
    top = ordered[:6]
    return [(k, round(v * 100.0 / total, 1)) for k, v in top]


def rrect_path(x, y, w, h, tl, tr, br, bl):
    return (
        f"M {x + tl} {y} "
        f"H {x + w - tr} Q {x + w} {y} {x + w} {y + tr} "
        f"V {y + h - br} Q {x + w} {y + h} {x + w - br} {y + h} "
        f"H {x + bl} Q {x} {y + h} {x} {y + h - bl} "
        f"V {y + tl} Q {x} {y} {x + tl} {y} Z"
    )


def render_analytics(data: dict, mode: str, t: dict) -> str:
    days = data['days']
    active_days, best_streak = compute_streaks(days)
    langs = summarize_languages(data['languages'])

    # Build full 52-week (364-day) heatmap grid matching the 12-month stats above
    last_days = days[-364:]
    while len(last_days) < 364:
        last_days.insert(0, ('', 0, 0))

    # Month labels across the 52 columns (placed where a new month starts, spaced ≥6 cols apart)
    month_labels = []
    last_mo = ''
    last_col = -10
    gx0, gy0 = 24, 140
    cw, ch, gax, gay = 6, 9, 2, 3.5   # 52*6 + 51*2 = 414px exact (x=24..438), height = 84px
    for col in range(52):
        col_date = last_days[col * 7][0]
        if col_date and len(col_date) >= 7:
            ym = col_date[:7]
            if ym != last_mo:
                last_mo = ym
                if col - last_col >= 6 and col <= 48:
                    mo_abbr = datetime.strptime(col_date, '%Y-%m-%d').strftime('%b')
                    mx = gx0 + col * (cw + gax)
                    month_labels.append(
                        f'<text x="{mx}" y="133" class="mono" font-size="9" font-weight="600" fill="{t["muted"]}">{mo_abbr}</text>'
                    )
                    last_col = col

    grid_rects = []
    for col in range(52):
        for row in range(7):
            idx = col * 7 + row
            _, level, _ = last_days[idx]
            level = max(0, min(4, int(level)))
            cx = gx0 + col * (cw + gax)
            cy = gy0 + row * (ch + gay)
            grid_rects.append(
                f'<rect x="{cx}" y="{cy:.1f}" width="{cw}" height="{ch}" rx="2" fill="{t["heat"][level]}"/>'
            )

    # Legend squares
    legend_rects = []
    for lv in range(5):
        lx = 342 + lv * 14
        legend_rects.append(
            f'<rect x="{lx}" y="246" width="10" height="10" rx="3" fill="{t["heat"][lv]}"/>'
        )

    # Segmented M3E language bar (total width 360px across 6 segments with 3px gaps)
    lang_colors = [t['pri'], t['ter'], t['sec'], t['coral'], t['lime'], t['sage']]
    bar_x, bar_y, bar_w, bar_h = 500, 62, 356, 16
    seg_gap = 3
    usable = bar_w - seg_gap * max(0, len(langs) - 1)
    bar_parts = []
    cur_x = bar_x
    pct_sum = sum(p for _, p in langs) or 100.0
    for i, (lname, pct) in enumerate(langs):
        if i == len(langs) - 1:
            sw = max(12, round(bar_x + bar_w - cur_x, 1))
        else:
            sw = max(12, round(usable * (pct / pct_sum), 1))
        # Clamp remaining space so last segment always keeps ≥12px width
        remaining_min = (len(langs) - 1 - i) * (12 + seg_gap)
        max_here = (bar_x + bar_w) - cur_x - remaining_min
        if i < len(langs) - 1 and sw > max_here:
            sw = round(max_here, 1)
        # Outer segments pill-rounded, inner segments crisp 4px M3E joints
        tl = bl = 8 if i == 0 else 4
        tr = br = 8 if i == len(langs) - 1 else 4
        d = rrect_path(cur_x, bar_y, sw, bar_h, tl, tr, br, bl)
        bar_parts.append(f'<path d="{d}" fill="{lang_colors[i % len(lang_colors)]}"/>')
        cur_x += sw + seg_gap

    # 2x3 language breakdown grid
    lang_rows = []
    for i, (lname, pct) in enumerate(langs):
        col = i % 2
        row = i // 2
        lx = 500 + col * 184
        ly = 104 + row * 34
        dot_c = lang_colors[i % len(lang_colors)]
        short_name = 'Jupyter' if lname == 'Jupyter Notebook' else lname
        lang_rows.append(f'''    <g transform="translate({lx}, {ly})">
      <rect x="0" y="0" width="172" height="26" rx="13" fill="{t['surface_hi']}"/>
      <circle cx="13" cy="13" r="4.5" fill="{dot_c}"/>
      <text x="24" y="17" class="sans" font-size="11.5" font-weight="700" fill="{t['text']}">{short_name}</text>
      <text x="161" y="17" text-anchor="end" class="mono" font-size="11" font-weight="700" fill="{t['dim']}">{pct:.1f}%</text>
    </g>''')

    recent_label = ' · '.join(
        'portfolio' if r == f'{USERNAME}.github.io' else r
        for r in data['recent_repos'][:3]
    )

    left_path = rrect_path(0, 0, 462, 272, 30, 16, 30, 30)
    right_path = rrect_path(476, 0, 404, 272, 16, 30, 30, 30)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 272" width="880" height="272" role="img" aria-label="GitHub Analytics: {data['total_contributions']} contributions in the last year across {data['own_repos']} original repositories, top language {langs[0][0]} at {langs[0][1]} percent">
  <defs>
    <clipPath id="clip-left"><path d="{left_path}"/></clipPath>
    <clipPath id="clip-right"><path d="{right_path}"/></clipPath>
    <style>
      .sans {{ font-family: {FONT}; }}
      .mono {{ font-family: {MONO}; }}
    </style>
  </defs>

  <!-- Left Card: Contribution Telemetry + 26-Week M3E Heatmap -->
  <g clip-path="url(#clip-left)">
    <path d="{left_path}" fill="{t['surface']}"/>
  </g>
  <path d="{left_path}" fill="none" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Left Header -->
  <rect x="24" y="20" width="210" height="24" rx="12" fill="{t['pri_c']}"/>
  <circle cx="36" cy="32" r="3.5" fill="{t['pri']}"/>
  <text x="46" y="35.5" class="sans" font-size="10" font-weight="800" letter-spacing="0.5" fill="{t['on_pri_c']}">GITHUB ACTIVITY · 12 MONTHS</text>
  <rect x="348" y="20" width="90" height="24" rx="12" fill="{t['surface_hi']}"/>
  <text x="393" y="35.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">SYNC {data['updated']}</text>

  <!-- 3 Expressive Stat Pills -->
  <g transform="translate(24, 58)">
    <rect x="0" y="0" width="136" height="54" rx="18" fill="{t['pri_c']}"/>
    <text x="14" y="29" class="sans" font-size="24" font-weight="900" letter-spacing="-0.8" fill="{t['on_pri_c']}">{data['total_contributions']:,}</text>
    <text x="14" y="45" class="sans" font-size="10.5" font-weight="700" fill="{t['on_pri_c']}" opacity="0.86">contributions</text>

    <rect x="144" y="0" width="132" height="54" rx="18" fill="{t['sec_c']}"/>
    <text x="158" y="29" class="sans" font-size="24" font-weight="900" letter-spacing="-0.8" fill="{t['on_sec_c']}">{data['own_repos']}</text>
    <text x="158" y="45" class="sans" font-size="10.5" font-weight="700" fill="{t['on_sec_c']}" opacity="0.86">original repos</text>

    <rect x="284" y="0" width="130" height="54" rx="18" fill="{t['ter_c']}"/>
    <text x="298" y="29" class="sans" font-size="24" font-weight="900" letter-spacing="-0.8" fill="{t['on_ter_c']}">{active_days}</text>
    <text x="298" y="45" class="sans" font-size="10.5" font-weight="700" fill="{t['on_ter_c']}" opacity="0.86">active days · {best_streak}d best</text>
  </g>

  <!-- 52-Week (12-Month) Jade Heatmap -->
  <g>
    {chr(10).join("    " + m for m in month_labels)}
    {chr(10).join("    " + r for r in grid_rects)}
  </g>

  <!-- Heatmap Footer Legend -->
  <text x="24" y="255" class="mono" font-size="10" font-weight="600" fill="{t['muted']}">52-week heatmap · live via GitHub Actions</text>
  <text x="334" y="255" text-anchor="end" class="mono" font-size="9.5" fill="{t['muted']}">Less</text>
  {chr(10).join("  " + r for r in legend_rects)}
  <text x="417" y="255" class="mono" font-size="9.5" fill="{t['muted']}">More</text>

  <!-- Right Card: Top Languages + Active Repositories -->
  <g clip-path="url(#clip-right)">
    <path d="{right_path}" fill="{t['surface']}"/>
    <g transform="translate(746, -24) scale(1.5)" opacity="{t['deco_op']}">
      <path d="{CLOVER}" fill="{t['sec']}"/>
    </g>
  </g>
  <path d="{right_path}" fill="none" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Right Header -->
  <rect x="500" y="20" width="174" height="24" rx="12" fill="{t['sec_c']}"/>
  <circle cx="512" cy="32" r="3.5" fill="{t['sec']}"/>
  <text x="522" y="35.5" class="sans" font-size="10" font-weight="800" letter-spacing="0.5" fill="{t['on_sec_c']}">TOP LANGUAGES · CODE</text>
  <rect x="780" y="20" width="76" height="24" rx="12" fill="{t['surface_hi']}"/>
  <text x="818" y="35.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">NON-FORK</text>

  <!-- Segmented M3E Pill Progress Bar -->
  <g>
    {chr(10).join("    " + b for b in bar_parts)}
  </g>

  <!-- 2x3 Language Tonal Chips -->
  <g>
{chr(10).join(lang_rows)}
  </g>

  <!-- Active Repos Footer -->
  <line x1="500" y1="224" x2="856" y2="224" stroke="{t['border']}" stroke-width="1"/>
  <rect x="500" y="236" width="56" height="20" rx="10" fill="{t['pri_c']}"/>
  <text x="528" y="249.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{t['on_pri_c']}">RECENT</text>
  <text x="564" y="249.5" class="mono" font-size="9.5" font-weight="600" fill="{t['dim']}">{recent_label}</text>
</svg>
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--from-cache', action='store_true', help='Use /tmp/gh_stats.json + /tmp/gh_contrib.html')
    args = parser.parse_args()

    if args.from_cache:
        data = load_from_cache()
    else:
        token = os.environ.get('GITHUB_TOKEN')
        if not token:
            raise SystemExit('Set GITHUB_TOKEN (or pass --from-cache for offline generation)')
        data = fetch_graphql(token)

    for mode, tokens in THEMES.items():
        out_path = OUT_DIR / f'analytics-{mode}.svg'
        out_path.write_text(render_analytics(data, mode, tokens))
        print(f'Wrote {out_path} ({data["total_contributions"]} contributions, {data["own_repos"]} repos)')


if __name__ == '__main__':
    main()
