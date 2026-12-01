#!/usr/bin/env python3
"""Build the static SVGs for the GitHub profile README, in the portfolio's NYC Subway
signage design (shravnchandr.github.io, after the 1970 NYCTA Graphics Standards Manual).

    python3 github/build_profile.py        # writes github/*.svg

Content mirrors the portfolio: update the portfolio first, then the dicts below.
The daily analytics card is drawn separately by update_analytics.py (same tokens).
Standard library only.

Signage rules (same as the portfolio's CLAUDE.md):
  · Colour = route. Accent colours only on route bullets and lines; text stays black/white.
  · Signs are black in both themes, with a thin white rule near the top.
  · Circles are reserved for route bullets; everything else is a 4px-radius rectangle.
  · One sans (Helvetica stack): names 500, bullets 700. No gradients, glows or shadows.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent

SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'Fira Code','SF Mono',ui-monospace,Menlo,Consolas,monospace"
W = 880          # README content width (GitHub renders ~830-890px; SVGs scale to 100%)
R = 4            # --radius

# Route fills + letter colour (css/variables.css)
ROUTES = {
    'blue':   ('#0062cf', '#ffffff'), 'purple': ('#b933ad', '#ffffff'),
    'orange': ('#ff6319', '#0a0a0a'), 'green':  ('#00873c', '#ffffff'),
    'yellow': ('#fccc0a', '#0a0a0a'), 'teal':   ('#00a1de', '#0a0a0a'),
    'red':    ('#d6302a', '#ffffff'), 'brown':  ('#996633', '#ffffff'),
    'grey':   ('#6d6e71', '#ffffff'), 'lime':   ('#6cbe45', '#0a0a0a'),
}
SIGN = {'bg': '#050505', 'text': '#f5f5f5', 'dim': '#bdbdbd', 'rule': '#f5f5f5', 'line': '#3a3a3a'}

THEMES = {
    'dark': {'surface': '#141414', 'hi': '#1e1e1e', 'border': '#2c2c2c', 'text': '#f2f2f2',
             'dim': '#cccccc', 'muted': '#949494', 'ring': 'rgba(255,255,255,0.22)', 'outline': 'none'},
    'light': {'surface': '#fdfcf9', 'hi': '#efebe4', 'border': '#d6d0c4', 'text': '#111111',
              'dim': '#333333', 'muted': '#57534c', 'ring': 'rgba(0,0,0,0.14)', 'outline': 'rgba(0,0,0,0.18)'},
}


# ── Helpers ────────────────────────────────────────────────────────────────
def text_w(s, size, bold=False):
    """Rough Helvetica advance width (no font metrics available in an <img> SVG)."""
    narrow = set('ilI.,:;|!\'1 ()[]-ftjr')
    wide = set('MWmw@%—')
    w = 0.0
    for ch in s:
        w += 0.30 if ch in narrow else 0.86 if ch in wide else 0.70 if ch.isupper() or ch.isdigit() else 0.55
    return w * size * (1.06 if bold else 1.0)


def svg(width, height, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{escape(label)}">\n'
            f'<style>.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}</style>\n{body}\n</svg>\n')


def t(x, y, s, size, fill, weight=400, anchor='start', cls='s', ls=None, extra=''):
    lsp = f' letter-spacing="{ls}"' if ls is not None else ''
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{lsp}{extra}>{escape(s)}</text>')


def bullet(cx, cy, d, letter, route, outline='none'):
    fill, on = ROUTES[route]
    stroke = f' stroke="{outline}" stroke-width="1"' if outline != 'none' else ''
    return (f'<circle cx="{cx}" cy="{cy}" r="{d / 2}" fill="{fill}"{stroke}/>'
            + t(cx, cy + d * 0.215, letter, round(d * 0.62, 1), on, 700, 'middle'))


def sign_rect(x, y, w, h, lg=False):
    ry = y + (10 if lg else 8)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{R}" fill="{SIGN["bg"]}"/>'
            f'<rect x="{x}" y="{ry}" width="{w}" height="{3 if lg else 2}" fill="{SIGN["rule"]}"/>')


def line_card(x, y, w, h, route, th):
    fill = ROUTES[route][0]
    cid = f'c{x}_{y}'
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{R}"/></clipPath>'
            f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{R}" fill="{th["surface"]}" stroke="{th["border"]}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="6" fill="{fill}" clip-path="url(#{cid})"/>')


def write(name, content):
    (OUT / name).write_text(content)
    print('wrote', name)


# ── Hero: one black sign, the same in both themes ─────────────────────────
def hero():
    H = 300
    b = [sign_rect(0, 0, W, H, lg=True)]
    # Availability tag (green enamel, like the portfolio's OPEN badge)
    b.append(f'<rect x="36" y="38" width="50" height="20" rx="2" fill="{ROUTES["green"][0]}"/>')
    b.append(t(61, 52, 'OPEN', 11, '#ffffff', 700, 'middle', ls=0.9))
    b.append(t(98, 52.5, 'FULL-TIME FROM JULY 2027', 12, SIGN['text'], 700, ls=0.6))
    b.append(t(34, 126, 'Shravan Chandra', 58, SIGN['text'], 700, ls=-1.6))
    b.append(t(36, 162, 'Machine Learning Engineer', 21, SIGN['text'], 500))
    x = 36
    for letter, route, name in (('M', 'blue', 'Production ML'), ('G', 'purple', 'Applied GenAI'),
                                ('A', 'yellow', 'Accessible AI')):
        b.append(bullet(x + 13, 199, 26, letter, route))
        b.append(t(x + 34, 205.5, name, 17, SIGN['text'], 500))
        x += 34 + text_w(name, 17) + 26
    b.append(t(36, 250, 'Nearly five years at Bosch: production ML, 40 TB-scale data pipelines', 14.5, SIGN['dim']))
    b.append(t(36, 271, 'and multi-agent GenAI. Now completing a Master of Data Science at UBC.', 14.5, SIGN['dim']))

    # Right: the hiring information board
    bx = 590
    b.append(f'<rect x="{bx - 22}" y="36" width="1" height="238" fill="{SIGN["line"]}"/>')
    b.append(t(bx, 52, 'HIRING INFORMATION', 11, SIGN['dim'], 700, ls=1.1))
    rows = (('BASED IN', 'Vancouver, BC', 'Relocation in Canada & the US, or remote'),
            ('LOOKING FOR', 'ML Engineer or Data Scientist', 'Full-time from July 2027'),
            ('WORK AUTHORIZATION', 'Eligible to work in Canada', 'PGWP-eligible · no sponsorship needed'))
    y = 86
    for dt, dd, sub in rows:
        b.append(t(bx, y, dt, 10, SIGN['dim'], 700, ls=1))
        b.append(t(bx, y + 21, dd, 16, SIGN['text'], 500))
        b.append(t(bx, y + 39, sub, 11.5, SIGN['dim']))
        y += 64
    return svg(W, H, '\n'.join(b), 'Shravan Chandra, Machine Learning Engineer: Production ML, Applied GenAI, '
               'Accessible AI. Open to full-time roles from July 2027; based in '
               'Vancouver, eligible to work in Canada.')


# ── Section header: a route strip (6px rule, bullet + name, summary right) ──
SECTIONS = {
    1: ('red', 'At a Glance', '3 projects · the result each one is measured by'),
    2: ('blue', 'Experience', 'Now at UBC · nearly 5 years at Bosch · nearly 3 in ML'),
    3: ('orange', 'Selected Work', '3 case studies · ownership → decision → result'),
    4: ('purple', 'Research', '3 projects · 1 IEEE publication'),
    5: ('yellow', 'Live Demo', 'Runs in your browser · nothing uploaded'),
    6: ('green', 'Stack', 'What I reach for'),
    7: ('brown', 'Now', 'Updated Nov 2026'),
    8: ('grey', 'Next Stop', "Let's build something real"),
}


def header(n, th):
    route, name, meta = SECTIONS[n]
    H = 62
    b = [f'<rect x="0" y="0" width="{W}" height="6" fill="{ROUTES[route][0]}"/>',
         bullet(19, 38, 36, str(n), route, th['outline']),
         t(48, 47, name, 28, th['text'], 500, ls=-0.4),
         t(W, 45, meta, 13, th['muted'], 400, 'end')]
    return svg(W, H, '\n'.join(b), f'{n} · {name}')


# ── 1 · At a Glance: three line cards ─────────────────────────────────────
TILES = (
    ('blue', [('M', 'blue')], 'BOSCH · PRODUCTION ML', 'Predictive maintenance', '4 months',
     ['shorter testing cycles · an estimated', '€300K+ a year'], ['Owned the anomaly-detection model,', 'from data to production.']),
    ('purple', [('G', 'purple')], 'BOSCH · APPLIED GENAI', 'Valfred: GenAI data assistant', '1–2 min',
     ['per data lookup, down from', '10–15 minutes'], ['Wrote the design doc and orchestrated', 'the multi-agent assistant on Databricks.']),
    ('yellow', [('A', 'yellow'), ('G', 'purple')], 'PERSONAL PROJECT · LIVE', 'ASL Guide', '84%',
     ['fingerspelling accuracy on people it', 'never saw · 36 classes'], ['Built and launched the whole platform:', 'recognition, translation, practice.']),
)


def transfer(x, cy, letters):
    """Two lines meeting: both bullets in a white station pill with a black ring."""
    d, gap = 16, 2
    w = len(letters) * d + (len(letters) - 1) * gap + 8
    out = [f'<rect x="{x}" y="{cy - 13}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="#0a0a0a" stroke-width="3"/>']
    cx = x + 4 + d / 2
    for letter, route in letters:
        out.append(bullet(cx, cy, d, letter, route))
        cx += d + gap
    return '\n'.join(out), w


def impact(th):
    H, gap = 250, 14
    cw = (W - 2 * gap) / 3
    b = []
    for i, (route, bullets, badge, name, val, label, owned) in enumerate(TILES):
        x = round(i * (cw + gap), 1)
        b.append(line_card(x, 0, cw, H, route, th))
        if len(bullets) == 1:
            b.append(bullet(x + 31, 36, 20, bullets[0][0], bullets[0][1], th['outline']))
            bx = x + 48
        else:
            pill, pw = transfer(x + 20, 36, bullets)
            b.append(pill)
            bx = x + 28 + pw
        b.append(t(bx, 40.5, badge, 11, th['text'], 700, ls=0.9))
        b.append(t(x + 21, 72, name, 17, th['text'], 700, ls=-0.2))
        b.append(t(x + 19, 122, val, 44, th['text'], 700, ls=-1.6))
        b.append(t(x + 21, 146, label[0], 12.5, th['text'], 700))
        b.append(t(x + 21, 163, label[1], 12.5, th['text'], 700))
        b.append(f'<rect x="{x + 21}" y="177" width="{cw - 42}" height="1" fill="{th["border"]}"/>')
        b.append(t(x + 21, 199, owned[0], 12.5, th['dim']))
        b.append(t(x + 21, 216, owned[1], 12.5, th['dim']))
        b.append(t(x + 21, 238, 'Case study', 12, th['text'], 700, extra=' text-decoration="underline"'))
        ax = round(x + 21 + text_w('Case study', 12, True) * 0.93 + 14, 1)     # NYCTA arrow, as on the buttons
        b.append(f'<g transform="translate({ax},234)" fill="{th["text"]}">'
                 f'<rect x="-6" y="-1.25" width="9" height="2.5"/><path d="M2 -5 L7 0 L2 5 Z"/></g>')
    return svg(W, H, '\n'.join(b), 'At a glance: predictive maintenance at Bosch shortened testing cycles by 4 months, '
               'an estimated €300K+ a year; Valfred cut data lookups to 1–2 minutes from 10–15; ASL Guide recognizes '
               'fingerspelling at 84% accuracy on people it never saw.')


# ── 2 · Experience: the career as a horizontal line map ───────────────────
# Tracks top→bottom: M G D S (as the portfolio's columns M 0 · G 1 · D 2 · S 3). Oldest stop left.
TRACKS = {'M': 'blue', 'G': 'purple', 'D': 'orange', 'S': 'green'}
ORDER = 'MGDS'
STOPS = (
    ('Jan–Jul 2021', 'Junior Analyst (Intern)', 'Goldman Sachs', 'S',
     ['Trade bookings 65% faster:', 'automated booking verification.']),
    ('Aug 2021 – Aug 2023', 'Software Developer', 'Bosch', 'DS',
     ['45% less manual analysis', 'for 25+ engineers.']),
    ('Aug 2023 – Dec 2024', 'ML Engineer', 'Bosch', 'MD',
     ['Errors predicted 30 s ahead', 'at 0.92 recall; drift detection.']),
    ('Jan 2025 – Jun 2026', 'Senior ML Engineer', 'Bosch', 'MGD',
     ['4-month shorter testing cycles;', 'Valfred, 10–15 → 1–2 min.']),
    ('Aug 2026 – Jun 2027', 'Master of Data Science', 'UBC · Vancouver', 'MGD',
     ['Now · graduating', 'in June 2027.']),
)


NEXT = ('Next stop', 'Full-time from July 2027')
KEY = (('M', 'blue', 'Production ML'), ('G', 'purple', 'Applied GenAI'),
       ('D', 'orange', 'Data infrastructure'), ('S', 'green', 'Software & tooling'))


def linemap(th):
    H = 312
    col = W / len(STOPS)
    ty0, tgap = 34, 16            # first track y, spacing
    ty = {k: ty0 + i * tgap for i, k in enumerate(ORDER)}
    xs = [round(col * i + 30, 1) for i in range(len(STOPS))]
    b = []
    # Stripes between consecutive stops for the lines they share
    for i in range(len(STOPS) - 1):
        shared = [k for k in ORDER if k in STOPS[i][3] and k in STOPS[i + 1][3]]   # fixed order: stable SVGs
        for k in shared:
            stroke = f' stroke="{th["outline"]}" stroke-width="1"' if th['outline'] != 'none' else ''
            b.append(f'<rect x="{xs[i]}" y="{ty[k] - 4}" width="{xs[i + 1] - xs[i]}" height="8" fill="{ROUTES[TRACKS[k]][0]}"{stroke}/>')
    # Track not yet run, to the next stop: dashed, as on the portfolio (8 on, 5 off)
    nx = W - 22
    for k in STOPS[-1][3]:
        b.append(f'<line x1="{xs[-1]}" y1="{ty[k]}" x2="{nx}" y2="{ty[k]}" stroke="{ROUTES[TRACKS[k]][0]}" '
                 f'stroke-width="8" stroke-dasharray="8 5"/>')
    nrows = [ty[k] for k in STOPS[-1][3]]
    ntop, nbot = min(nrows) - 9, max(nrows) + 9
    b.append(f'<rect x="{nx - 9}" y="{ntop}" width="18" height="{nbot - ntop}" rx="9" fill="#ffffff" stroke="#0a0a0a" stroke-width="3"/>')
    if th['outline'] == 'none':
        b.append(f'<rect x="{nx - 13}" y="{ntop - 4}" width="26" height="{nbot - ntop + 8}" rx="13" fill="none" stroke="{th["ring"]}" stroke-width="1"/>')
    b.append(t(nx + 11, 14, NEXT[0].upper(), 10, th['text'], 700, 'end', ls=1))
    b.append(t(nx + 11, ntop + (nbot - ntop) + 22, NEXT[1], 11, th['dim'], 400, 'end'))
    for i, (when, role, org, lines, out) in enumerate(STOPS):
        x = xs[i]
        rows = [ty[k] for k in lines]
        top, bot = min(rows) - 9, max(rows) + 9
        now = i == len(STOPS) - 1
        b.append(f'<rect x="{x - 9}" y="{top}" width="18" height="{bot - top}" rx="9" fill="#ffffff" '
                 f'stroke="#0a0a0a" stroke-width="3"/>')
        if th['outline'] == 'none':   # dark: a faint ring outside the black border, as on the portfolio
            b.append(f'<rect x="{x - 13}" y="{top - 4}" width="26" height="{bot - top + 8}" rx="13" fill="none" '
                     f'stroke="{th["ring"]}" stroke-width="1"/>')
        # Bullets for the lines this stop serves
        bx = x - 10
        by = ty0 + 4 * tgap + 24
        for k in lines:
            b.append(bullet(bx + 9, by, 18, k, TRACKS[k], th['outline']))
            bx += 21
        if now:   # the express diamond and a black-and-white NOW tag (colour stays for routes)
            dx = bx + 11
            b.append(f'<rect x="{dx - 6.5}" y="{by - 6.5}" width="13" height="13" fill="{ROUTES["yellow"][0]}" '
                     f'transform="rotate(45 {dx} {by})"/>')
            b.append(t(dx, by + 3, '★', 8, ROUTES['yellow'][1], 700, 'middle'))
            b.append(f'<rect x="{dx + 13}" y="{by - 9}" width="38" height="18" rx="2" fill="{th["text"]}"/>')
            b.append(t(dx + 32, by + 4, 'NOW', 10, th['surface'], 700, 'middle', ls=0.8))
        ly = by + 34
        b.append(t(x - 10, ly, when, 11, th['muted'], 700))
        b.append(t(x - 10, ly + 22, role, 14.5 if len(role) < 22 else 13.5, th['text'], 700, ls=-0.2))
        b.append(t(x - 10, ly + 40, org, 12, th['dim']))
        b.append(t(x - 10, ly + 66, out[0], 11.5, th['dim']))
        b.append(t(x - 10, ly + 82, out[1], 11.5, th['dim']))
    # Line key: what each track means
    kx, ky = 20, H - 14
    b.append(f'<rect x="0" y="{ky - 22}" width="{W}" height="1" fill="{th["border"]}"/>')
    for letter, route, name in KEY:
        b.append(bullet(kx, ky - 4, 16, letter, route, th['outline']))
        b.append(t(kx + 13, ky + 0.5, name, 12, th['dim']))
        kx += 13 + text_w(name, 12) * 0.93 + 30
    b.append(t(W - 4, ky + 0.5, 'Dashed: not yet running', 12, th['muted'], 400, 'end'))
    return svg(W, H, '\n'.join(b), 'Career line map: Goldman Sachs intern 2021, Bosch Software Developer 2021–2023, '
               'ML Engineer 2023–2024, Senior ML Engineer 2025–2026, now Master of Data Science at UBC until June 2027; '
               'next stop: full-time from July 2027. Lines: M Production ML, G Applied GenAI, D Data infrastructure, '
               'S Software and tooling.')


# ── 6 · Stack: five route tiles ───────────────────────────────────────────
STACK = (
    ('M', 'blue', 'Machine Learning & Deep Learning', ['PyTorch', 'TensorFlow', 'Keras', 'Scikit-Learn', 'Transformers',
                                                       'OpenCV', 'MediaPipe', 'TensorFlow.js', 'ONNX', 'NLTK', 'XGBoost']),
    ('G', 'purple', 'Generative AI & LLMs', ['Gemini API', 'GPT-4o', 'LangGraph', 'LangChain', 'RAG', 'Prompt Eng.',
                                            'AI Agents', 'LLM evaluation', 'Chroma']),
    ('D', 'orange', 'Data & MLOps', ['PySpark', 'Databricks', 'Pandas', 'Azure ML', 'Power BI', 'MLflow']),
    ('S', 'green', 'Infrastructure & tooling', ['Docker', 'Kubernetes', 'Cloud Run', 'GitHub Actions', 'Git', 'FastAPI',
                                                'PostgreSQL', 'Redis', 'Flask', 'Jupyter']),
    ('L', 'grey', 'Languages', ['Python', 'JavaScript', 'TypeScript', 'SQL', 'R', 'HTML/CSS']),
)


def stack(th):
    gap = 10
    cw = (W - 4 * gap) / 5
    inner = cw - 28
    tag_h, tag_gap, fs = 22, 5, 11.5
    layouts, heights = [], []
    for _, _, title, tags in STACK:
        rows, cur, cur_w = [], [], 0
        for tag in tags:
            w = text_w(tag, fs, True) + 14
            if cur and cur_w + w > inner:
                rows.append(cur); cur, cur_w = [], 0
            cur.append((tag, w)); cur_w += w + tag_gap
        rows.append(cur)
        layouts.append(rows)
        heights.append(len(rows))
    H = 98 + max(heights) * (tag_h + tag_gap) + 10
    b = []
    for i, (letter, route, title, _) in enumerate(STACK):
        x = round(i * (cw + gap), 1)
        b.append(line_card(x, 0, cw, H, route, th))
        b.append(bullet(x + 27, 36, 26, letter, route, th['outline']))
        words = title.split(' ')
        l1, l2 = title, ''
        if text_w(title, 14, True) > inner:
            for j in range(len(words), 0, -1):
                if text_w(' '.join(words[:j]), 14, True) <= inner:
                    l1, l2 = ' '.join(words[:j]), ' '.join(words[j:]); break
        b.append(t(x + 14, 70, l1, 14, th['text'], 700))
        if l2:
            b.append(t(x + 14, 87, l2, 14, th['text'], 700))
        y = 100
        for row in layouts[i]:
            tx = x + 14
            for tag, w in row:
                b.append(f'<rect x="{tx}" y="{y}" width="{round(w, 1)}" height="{tag_h}" rx="{R}" fill="{th["hi"]}" stroke="{th["border"]}"/>')
                b.append(t(round(tx + w / 2, 1), y + 15, tag, fs, th['text'], 500, 'middle'))
                tx += w + tag_gap
            y += tag_h + tag_gap
    names = '; '.join(f'{title}: {", ".join(tags)}' for _, _, title, tags in STACK)
    return svg(W, int(H), '\n'.join(b), f'Stack. {names}')


# ── Buttons: rectangles, like the portfolio's .v2-btn-* (black signs, both themes) ──
BUTTONS = {
    'portfolio': ('Portfolio', True), 'live': ('Try ASL Guide live', True), 'resume': ('Résumé (PDF)', False),
    'linkedin': ('LinkedIn', False), 'contact': ('Say hi', False), 'source': ('Source on GitHub', False),
    'log': ('Experiment log', False), 'case': ('Case studies', False), 'paper': ('IEEE paper', False),
    'demo': ('Open the live demo', True),
}


def button(label, primary):
    fs, h = 13, 34
    w = round(text_w(label, fs, True) * 0.93 + 50)
    arrow_x = w - 22
    fill, ink, stroke = ('#f5f5f5', '#0a0a0a', '#0a0a0a') if primary else ('#050505', '#f5f5f5', '#5a5a5a')
    b = [f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{R}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
         t(16, 21.5, label, fs, ink, 700),
         # NYCTA arrow, pointing up-right (opens elsewhere)
         f'<g transform="translate({arrow_x},{h / 2}) rotate(-45)" fill="{ink}">'
         f'<rect x="-6" y="-1.25" width="9" height="2.5"/><path d="M2 -5 L7 0 L2 5 Z"/></g>']
    return svg(w, h, '\n'.join(b), label)


def route_bullet(letters):
    """Inline bullet for README headings: one route bullet, or a transfer pill for two."""
    if len(letters) == 1:
        letter, route = letters[0]
        return svg(24, 24, bullet(12, 12, 22, letter, route), f'Line {letter}')
    pill, w = transfer(2, 13, letters)
    return svg(round(w + 4), 26, pill, 'Transfer: lines ' + ' and '.join(l for l, _ in letters))


def main():
    for name, letters in (('m', [('M', 'blue')]), ('g', [('G', 'purple')]), ('a', [('A', 'yellow')]),
                          ('r', [('R', 'teal')]), ('ag', [('A', 'yellow'), ('G', 'purple')])):
        write(f'bullet-{name}.svg', route_bullet(letters))
    write('hero.svg', hero())
    for mode, th in THEMES.items():
        write(f'glance-{mode}.svg', impact(th))
        write(f'line-{mode}.svg', linemap(th))
        write(f'stack-{mode}.svg', stack(th))
        for n in SECTIONS:
            write(f'h{n}-{mode}.svg', header(n, th))
    for key, (label, primary) in BUTTONS.items():
        write(f'btn-{key}.svg', button(label, primary))


if __name__ == '__main__':
    main()
