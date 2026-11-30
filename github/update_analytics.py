#!/usr/bin/env python3
"""Generate the daily GitHub analytics card (analytics-dark.svg / analytics-light.svg) in the
portfolio's NYC Subway signage design.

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

# Same tokens and drawing helpers as the static profile SVGs (subway signage design)
from build_profile import THEMES, ROUTES, W, line_card, t, svg

HEAT = {   # greys, darkest = no activity; colour stays reserved for routes
    'dark':  ['#1e1e1e', '#3d3d3d', '#6b6b6b', '#a6a6a6', '#f2f2f2'],
    'light': ['#ebe7de', '#c9c4b9', '#97928a', '#5c5852', '#111111'],
}
LANG_ROUTES = ['blue', 'orange', 'green', 'purple', 'yellow', 'grey']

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
            'User-Agent': 'profile-analytics',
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


def render_analytics(data: dict, mode: str, th: dict) -> str:
    days = data['days']
    active_days, best_streak = compute_streaks(days)
    langs = summarize_languages(data['languages'])
    heat = HEAT[mode]

    last = days[-364:]
    while len(last) < 364:
        last.insert(0, ('', 0, 0))

    H = 286
    LW = 468                       # left card width; right card fills the rest
    b = [line_card(0, 0, LW, H, 'grey', th), line_card(LW + 12, 0, W - LW - 12, H, 'grey', th)]

    # ── Left: activity ──
    b.append(t(22, 38, 'GITHUB ACTIVITY · 12 MONTHS', 11, th['text'], 700, ls=0.9))
    b.append(t(LW - 22, 38, f"UPDATED {data['updated']}", 10, th['muted'], 600, 'end', cls='m'))
    stats = ((f"{data['total_contributions']:,}", 'contributions'), (str(data['own_repos']), 'original repos'),
             (str(active_days), f'active days · {best_streak}d best'))
    sx = 22
    for i, (val, lbl) in enumerate(stats):
        if i:
            b.append(f'<rect x="{sx - 16}" y="56" width="1" height="46" fill="{th["border"]}"/>')
        b.append(t(sx, 88, val, 32, th['text'], 700, ls=-1))
        b.append(t(sx, 104, lbl, 11.5, th['dim']))
        sx += 150

    gx, gy, cw, ch, gap = 22, 140, 6.2, 9, 1.8
    last_mo, last_col = '', -10
    for col in range(52):
        d = last[col * 7][0]
        if d and d[:7] != last_mo:
            last_mo = d[:7]
            if col - last_col >= 6 and col <= 48:
                mo = datetime.strptime(d, '%Y-%m-%d').strftime('%b')
                b.append(t(round(gx + col * (cw + gap), 1), gy - 8, mo, 9.5, th['muted'], 600, cls='m'))
                last_col = col
        for row in range(7):
            lv = max(0, min(4, int(last[col * 7 + row][1])))
            b.append(f'<rect x="{gx + col * (cw + gap):.1f}" y="{gy + row * (ch + gap):.1f}" width="{cw}" '
                     f'height="{ch}" rx="1" fill="{heat[lv]}"/>')
    b.append(t(22, 262, '52 weeks · refreshed daily by GitHub Actions', 10, th['muted'], 400, cls='m'))
    for lv in range(5):
        b.append(f'<rect x="{352 + lv * 14}" y="253" width="10" height="10" rx="1" fill="{heat[lv]}"/>')
    b.append(t(346, 262, 'Less', 9.5, th['muted'], 400, 'end', cls='m'))
    b.append(t(424, 262, 'More', 9.5, th['muted'], 400, cls='m'))

    # ── Right: languages as route lines ──
    rx0 = LW + 12 + 22
    rw = W - rx0 - 22
    b.append(t(rx0, 38, 'TOP LANGUAGES', 11, th['text'], 700, ls=0.9))
    b.append(t(W - 22, 38, 'PUBLIC · NON-FORK', 10, th['muted'], 600, 'end', cls='m'))
    total = sum(p for _, p in langs) or 100.0
    x = rx0
    for i, (name, pct) in enumerate(langs):
        w = rw - (x - rx0) if i == len(langs) - 1 else max(4, rw * pct / total - 2)
        b.append(f'<rect x="{x:.1f}" y="58" width="{w:.1f}" height="10" fill="{ROUTES[LANG_ROUTES[i % 6]][0]}"/>')
        x += w + 2
    for i, (name, pct) in enumerate(langs):
        col, row = i % 2, i // 2
        lx, ly = rx0 + col * (rw / 2 + 6), 98 + row * 36
        short = 'Jupyter' if name == 'Jupyter Notebook' else name
        # A short line in the segment's colour (lettered bullets would read as subway routes)
        b.append(f'<rect x="{lx}" y="{ly - 3}" width="16" height="6" fill="{ROUTES[LANG_ROUTES[i % 6]][0]}"/>')
        b.append(t(lx + 24, ly + 5, short, 13, th['text'], 500))
        b.append(t(lx + rw / 2 - 12, ly + 5, f'{pct:.1f}%', 12, th['dim'], 600, 'end', cls='m'))
        b.append(f'<rect x="{lx}" y="{ly + 16}" width="{rw / 2 - 12:.1f}" height="1" fill="{th["border"]}"/>')
    recent = ' · '.join('portfolio' if r == f'{USERNAME}.github.io' else r for r in data['recent_repos'][:3])
    b.append(t(rx0, 236, 'RECENT STOPS', 10, th['muted'], 700, ls=0.9))
    b.append(t(rx0, 256, recent, 11, th['dim'], 500, cls='m'))

    return svg(W, H, '\n'.join(b), f"GitHub activity: {data['total_contributions']} contributions in the last year "
               f"across {data['own_repos']} original repositories; top language {langs[0][0]} at {langs[0][1]} percent")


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
