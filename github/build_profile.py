#!/usr/bin/env python3
"""Build the static SVGs for the GitHub profile README, in the portfolio's "Record" design
(shravnchandr.github.io: the site is an LP, SC-2027, with an industry Side A and a research Side B).

    python3 github/build_profile.py        # writes github/*.svg

Content mirrors the portfolio: update the portfolio first (html/*.html), then the data below.
The daily analytics card is drawn separately by update_analytics.py (same tokens and helpers).
Standard library only.

Design rules (same as the portfolio's css/variables.css):
  · Two themes: "sleeve" (light: cream paper, ink) and "vinyl" (dark: the record, cream ink).
  · Colour means one thing: red = Side A (industry), blue = Side B (research & accessible AI),
    gold = "now" (the thing in progress). The album art stays dark in both themes.
  · Archivo Black uppercase for titles and big numbers, Newsreader for text, IBM Plex Mono for labels.
    In an <img> SVG GitHub can't load web fonts, so each stack falls back to a close system font
    (Arial Black, Georgia, the system mono).
  · Rectangles everywhere; circles only for records (and the album art's shapes).
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent

DISP = "'Archivo Black','Arial Black',Impact,sans-serif"
SERIF = "Newsreader,Georgia,'Times New Roman',serif"
MONO = "'IBM Plex Mono','SF Mono',ui-monospace,Menlo,Consolas,monospace"
W = 880          # README content width (GitHub renders ~830-890px; SVGs scale to 100%)

THEMES = {
    'light': {'bg': '#EFE7D6', 'card': '#FFFDF8', 'ink': '#17171A', 'dim': '#4A4740', 'muted': '#6B665C',
              'line': '#D3C9B4', 'a': '#B5351A', 'b': '#1E44C2', 'a_fill': '#D2421B', 'b_fill': '#1E44C2',
              'gold': '#E3A92B', 'on_fill': '#FFFDF8'},
    'dark': {'bg': '#141416', 'card': '#202024', 'ink': '#EFE7D6', 'dim': '#B9B2A3', 'muted': '#8F897D',
             'line': '#3A3A40', 'a': '#F07A55', 'b': '#9DB2FF', 'a_fill': '#E4572E', 'b_fill': '#3B5FE0',
             'gold': '#E9B23C', 'on_fill': '#FFFDF8'},
}
ART = {'bg': '#16161A', 'ink': '#F4EFE3', 'red': '#D2421B', 'blue': '#1E44C2', 'gold': '#E3A92B'}   # album art (the record's label too)


def cover_art(th):
    """The hero's sleeve. As on the site, it swaps paper and ink with the theme: dark in light mode, cream in dark mode."""
    if th is THEMES['light']:
        return ART
    return {'bg': th['ink'], 'ink': th['bg'], 'red': th['a_fill'], 'blue': th['b_fill'], 'gold': th['gold']}


# ── Helpers ────────────────────────────────────────────────────────────────
def text_w(s, size, font='serif', ls=0.0):
    """Rough advance width (no font metrics in an <img> SVG): mono 0.6em, display caps ~0.8em, serif ~0.5em."""
    per = {'mono': 0.6, 'disp': 0.8, 'serif': 0.56}[font]   # serif generous: GitHub falls back to the reader's fonts
    return len(s) * (size * per + ls)


def svg(width, height, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{escape(label)}">\n'
            f'<style>.d{{font-family:{DISP};font-weight:900;text-transform:uppercase}}'
            f'.s{{font-family:{SERIF}}}.m{{font-family:{MONO}}}</style>\n{body}\n</svg>\n')


def t(x, y, s, size, fill, weight=400, anchor='start', cls='s', ls=None, extra=''):
    lsp = f' letter-spacing="{ls}"' if ls is not None else ''
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{lsp}{extra}>{escape(s)}</text>')


def chip(x, y, label, fill, ink='#FFFDF8', size=11):
    """A side label, as on the site's tracklist (SIDE A, B1 …): a filled rectangle, mono caps."""
    w = round(text_w(label, size, 'mono', 1.1) + 14, 1)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{size + 9}" fill="{fill}"/>'
            + t(x + 7, y + size + 3.5, label, size, ink, 600, cls='m', ls=1.1)), w


def side_fill(th, code):
    return th['a_fill'] if code[0].upper() == 'A' else th['b_fill']


def side_ink(th, code):
    return th['a'] if code[0].upper() == 'A' else th['b']


def panel(w, h, th):
    """Every block sits on its own paper (or vinyl) card, so it reads the same on GitHub's white or dark."""
    return f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="{th["bg"]}" stroke="{th["ink"]}" stroke-width="1"/>'


def write(name, content):
    (OUT / name).write_text(content)
    print('wrote', name)


# ── Hero: the album cover with its record, and the pitch ────────────────────
def album(x, y, s, art=ART):
    """The site's cover art: a sleeve with a blue circle, a red circle and a gold bar, the name below."""
    cid = f'art{x}_{y}'
    return '\n'.join([
        f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{s}" height="{s}"/></clipPath>',
        f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{art["bg"]}"/>',
        f'<g clip-path="url(#{cid})">',
        f'<circle cx="{x + s * 0.83}" cy="{y + s * 0.19}" r="{s * 0.31}" fill="{art["blue"]}"/>',
        f'<circle cx="{x + s * 0.27}" cy="{y + s * 0.49}" r="{s * 0.19}" fill="{art["red"]}"/>',
        f'<rect x="{x + s * 0.52}" y="{y + s * 0.22}" width="{s * 0.24}" height="{s * 0.09}" fill="{art["gold"]}"/>',
        '</g>',
        t(x + 16, y + 26, 'SC-2027', 10, art['ink'], 400, cls='m', ls=1.4),
        t(x + 16, y + 40, 'MACHINE LEARNING ENGINEER', 10, art['ink'], 400, cls='m', ls=1.4),
        t(x + 14, y + s - 52, 'Shravan', 40, art['ink'], 900, cls='d', ls=-0.5),
        t(x + 14, y + s - 16, 'Chandra', 40, art['ink'], 900, cls='d', ls=-0.5),
    ])


def record(cx, cy, r):
    rings = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="#23232A" stroke-width="1.4"/>'
                    for rr in range(int(r * 0.38), int(r) - 2, 5))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#121214" stroke="#3A3A40" stroke-width="2.5"/>{rings}'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.3}" fill="{ART["red"]}"/><circle cx="{cx}" cy="{cy}" r="{r * 0.06}" fill="#EFE7D6"/>')


def hero(th):
    H, s = 320, 272
    b = [panel(W, H, th), record(24 + s - 40, 24 + s / 2, s / 2 - 6), album(24, 24, s, cover_art(th))]
    x = 410
    b.append(t(x, 52, 'THE DEBUT LP · VANCOUVER, BC', 11, th['ink'], 400, cls='m', ls=1.4))
    b.append(t(x, 92, 'I build AI that actually works', 28, th['ink'], 600))
    b.append(t(x, 124, 'for the people who need it.', 28, th['ink'], 600))
    for i, line in enumerate(('Nearly five years at Bosch: production ML, 40 TB-scale',
                              'data pipelines and multi-agent GenAI. Now completing a',
                              'Master of Data Science at UBC, graduating June 2027.')):
        b.append(t(x, 160 + i * 21, line, 15, th['dim']))
    y = 238
    n = counts()
    for code, fill, text in (('SIDE A', th['a_fill'], f"Industry · {n['a']} tracks"),
                             ('SIDE B', th['b_fill'], f"Research & accessible AI · {n['b']} tracks + a hidden track")):
        c, w = chip(x, y, code, fill)
        b.append(c)
        b.append(t(x + w + 10, y + 14.5, text, 12, th['ink'], 400, cls='m'))
        y += 30
    return svg(W, H, '\n'.join(b), 'Shravan Chandra, Machine Learning Engineer, Vancouver. I build AI that actually works '
               'for the people who need it. Nearly five years at Bosch: production ML, 40 TB-scale data pipelines and '
               'multi-agent GenAI; now completing a Master of Data Science at UBC, graduating June 2027.')


# ── Section heads: double rule, mono kicker, display title (as on the site) ──
SECTIONS = {
    # {…} slots are counted from TRACKS and STACK (counts()), so adding a track can't leave them behind
    'tracklist': ('THE RECORD · SIDE A + SIDE B', 'Tracklist', '{n} tracks + a hidden track'),
    'side-a': ('SIDE A · INDUSTRY · {a_min} MIN', 'Side A', 'Bosch · Goldman Sachs'),
    'side-b': ('SIDE B · RESEARCH & ACCESSIBLE AI · {b_min} MIN + LIVE', 'Side B', 'Personal project · research · UBC'),
    'discography': ('EXPERIENCE · NEWEST FIRST', 'Discography', 'Now at UBC · nearly five years at Bosch'),
    'hidden': ('SIDE B · {hid} · HIDDEN TRACK', 'Try ASL Guide live', 'Runs in your browser · nothing uploaded'),
    'personnel': ('SKILLS · THE CREDITS', 'Personnel', '{tools} tools · bold ones play on a track'),
    'now': ('LINER NOTES · UPDATED DEC 2026', 'Now playing', 'What I’m working on'),   # change with the notes
    'booking': ('BACK COVER · CONTACT', 'Let’s make the next record', 'ML Engineer · Data Scientist'),
}


def counts():
    played = {s: [x for x in TRACKS[s] if x[3] != 'live'] for s in TRACKS}
    mins = {s: sum(int(x[3].split()[0]) for x in played[s]) for s in played}
    return {'a': len(played['A']), 'b': len(played['B']), 'n': len(played['A']) + len(played['B']),
            'a_min': mins['A'], 'b_min': mins['B'], 'hid': f"{len(played['B']) + 1:02d}",
            'tools': sum(len(tools) for _, tools in STACK)}


def header(key, th):
    k, title, meta = (x.format(**counts()) for x in SECTIONS[key])
    H = 92
    accent = {'side-a': th['a_fill'], 'side-b': th['b_fill']}.get(key)
    b = [f'<rect x="0" y="0" width="{W}" height="3" fill="{th["ink"]}"/>',
         f'<rect x="0" y="7" width="{W}" height="1" fill="{th["ink"]}"/>']
    if accent:   # a side's head carries its colour, as the side buttons on the site do
        b.append(f'<rect x="0" y="{H - 5}" width="120" height="5" fill="{accent}"/>')
    b += [t(0, 34, k, 11, th['ink'], 400, cls='m', ls=1.4),
          t(-2, 76, title, 40, th['ink'], 900, cls='d', ls=-0.4),
          t(W, 74, meta, 12, th['muted'], 400, 'end', cls='m')]
    return svg(W, H, '\n'.join(b), f'{title}. {k.title()}')


# ── Tracklist: both sides, as on the site ─────────────────────────────────
TRACKS = {
    'A': [('A1', 'Predictive maintenance', '€300K+ a year · testing 4 months shorter', '1 min', True),
          ('A2', 'Valfred', 'Data requests: hours → 2 minutes', '2 min', True),
          ('A3', '40 TB telemetry pipeline', 'Half the processing time and compute', '1 min', False),
          ('A4', 'Circuit-board cost estimates', '60–90 minutes → 5–10, with 30% less error', '1 min', False),
          ('A5', 'Goldman Sachs', 'Trade bookings 65% faster', '1 min', False)],
    'B': [('B1', 'ASL Guide', '84% on signers it never saw', '2 min', True),
          ('B2', 'Signer-independent recognition', '53% → 73% for new Deaf signers', '2 min', True),
          ('B3', 'A Skip Is Not a No', '38% more artists people come to love', '2 min', True),
          ('B4', 'IEEE ICCAR 2022', '90%+ on 15 sign phrases, in real time', '1 min', False),
          ('B5', 'Retinopathy classifier', '0.96 kappa · interpretable grading', '1 min', False),
          ('B6', 'Try ASL Guide live', 'Hidden track · fingerspell to your camera', 'live', False)],
}


def tracklist(th):
    rh, top, gap = 52, 52, 24
    cw = (W - 48 - gap) / 2
    H = top + rh * max(len(v) for v in TRACKS.values()) + 26
    b = [panel(W, H, th)]
    for col, side in enumerate('AB'):
        x = 24 + col * (cw + gap)
        fill = side_fill(th, side)
        c, _ = chip(x, 20, f'SIDE {side}', fill)
        b.append(c)
        label = f"INDUSTRY · {counts()['a_min']} MIN" if side == 'A' else f"RESEARCH & ACCESSIBLE AI · {counts()['b_min']} MIN + LIVE"
        b.append(t(x + 74, 34, label, 10.5, th['ink'], 400, cls='m', ls=1.1))
        y = top
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="2" fill="{th["ink"]}"/>')
        for code, title, sub, length, case in TRACKS[side]:
            hidden = length == 'live'
            b.append(t(x + 2, y + 31, code[1:].zfill(2), 12, side_ink(th, code), 600, cls='m'))
            b.append(t(x + 36, y + 24, title, 17, th['ink'], 600))
            # Right column: the reading time, and under it the tag (FULL CASE opens a gatefold on the site)
            b.append(t(x + cw - 2, y + 22, length, 11, th['muted'], 400, 'end', cls='m'))
            if case or hidden:
                tw = 66 if case else 46
                tx = x + cw - 2 - tw
                if case:
                    b.append(f'<rect x="{tx}" y="{y + 29}" width="{tw}" height="15" fill="none" stroke="{th["ink"]}" stroke-width="1"/>')
                else:
                    b.append(f'<rect x="{tx}" y="{y + 29}" width="{tw}" height="15" fill="{th["gold"]}"/>')
                b.append(t(tx + tw / 2, y + 40, 'FULL CASE' if case else 'BONUS', 9, th['ink'] if case else '#17171A', 600, 'middle', cls='m', ls=0.8))
            b.append(t(x + 36, y + 42, sub, 13.5, th['dim'], 400, extra=' font-style="italic"'))
            y += rh
            b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="1" fill="{th["line"]}"/>')
    label = '; '.join(f'{c} {ti}: {s}' for side in 'AB' for c, ti, s, _, _ in TRACKS[side])
    return svg(W, H, '\n'.join(b), f'Tracklist. Side A, industry; Side B, research and accessible AI. {label}.')


# ── Discography: experience, newest first ─────────────────────────────────
ROLES = (   # mirrors html/discography.html
    ('2026–27', 'Master of Data Science', 'University of British Columbia · Vancouver',
     'Graduate study, alongside the sign-recognition research on Side B.', ['B2'], True),
    ('2025–26', 'Senior Machine Learning Engineer', 'Bosch Global Software Technologies · Bengaluru',
     'Production ML, applied GenAI and data infrastructure; point of contact for 5+ initiatives.', ['A1', 'A2', 'A3'], False),
    ('2023–24', 'Machine Learning Engineer', 'Bosch Global Software Technologies · Bengaluru',
     'Failure prediction, drift detection and training infrastructure on vehicle diagnostic data.', [], False),
    ('2021–23', 'Software Developer', 'Bosch Global Software Technologies · Bengaluru',
     'Automation tools, GUIs and analysis pipelines for hardware engineering teams.', ['A4'], False),
    ('2021', 'Junior Analyst (Intern)', 'Goldman Sachs · Bengaluru · Remote', 'Automated booking verification.', ['A5'], False),
    ('2017–21', 'BTech, Electrical & Electronics', 'PES University', 'Capstone published at IEEE ICCAR 2022.', ['B4'], False),
)


def discography(th):
    rh = 64
    H = 20 + rh * len(ROLES) + 8
    b = [panel(W, H, th)]
    y = 20
    for yrs, role, org, what, feat, now in ROLES:
        b.append(t(24, y + 24, yrs, 18, th['ink'], 900, cls='d'))
        b.append(t(150, y + 20, role, 17, th['ink'], 600))
        rx = round(150 + text_w(role, 17, 'serif') + 12, 1)
        if now:
            b.append(f'<rect x="{rx}" y="{y + 6}" width="40" height="18" fill="{th["gold"]}"/>')
            b.append(t(rx + 20, y + 19, 'NOW', 10, '#17171A', 600, 'middle', cls='m', ls=1))
        b.append(t(150, y + 37, org, 10.5, th['muted'], 400, cls='m', ls=0.6))
        b.append(t(150, y + 54, what, 13.5, th['dim']))
        fx = W - 24
        for code in reversed(feat):
            c, w = chip(0, 0, code, side_fill(th, code), size=10)
            fx = round(fx - w, 1)
            b.append(f'<g transform="translate({fx},{y + 8})">{c}</g>')
            fx -= 6
        if feat:
            b.append(t(fx - 4, y + 21, 'FEATURED ON', 9.5, th['muted'], 400, 'end', cls='m', ls=0.8))
        y += rh
        if yrs != ROLES[-1][0]:
            b.append(f'<rect x="24" y="{y - 2}" width="{W - 48}" height="1" fill="{th["line"]}"/>')
    label = '; '.join(f'{r[0]}, {r[1]}, {r[2]}' for r in ROLES)
    return svg(W, H, '\n'.join(b), f'Discography, newest first: {label}.')


# ── Personnel: the credits, as on the site ────────────────────────────────
STACK = (   # mirrors html/personnel.html: (tool, tracks it plays on)
    ('Machine Learning & Deep Learning', [('PyTorch', 'B1 B2 B3 B5'), ('TensorFlow', ''), ('Scikit-learn', ''), ('XGBoost', 'B3 B4'),
        ('Transformers', ''), ('OpenCV', 'B4 B5'), ('MediaPipe', 'B1 B2 B4'), ('TensorFlow.js', 'B1'), ('ONNX', 'B2'), ('NLTK', '')]),
    ('Generative AI & LLMs', [('Gemini API', 'B1'), ('GPT-4o', 'A2'), ('LangGraph', ''), ('LangChain', ''), ('RAG', 'A2'),
        ('Prompt engineering', ''), ('AI agents', 'A2'), ('LLM evaluation', 'A2 B1'), ('Chroma', '')]),
    ('Data & MLOps', [('PySpark', 'A1 A3'), ('Databricks', 'A1 A2 A3'), ('Azure ML', ''), ('MLflow', 'A2'), ('Unity Catalog', 'A2'), ('Polars', 'B3')]),
    ('Infrastructure & tooling', [('Docker', 'B1'), ('Kubernetes', ''), ('Cloud Run', 'B1'), ('Git', ''), ('FastAPI', 'B1'),
        ('PostgreSQL', 'B1'), ('Redis', 'B1'), ('Flask', 'A4')]),
    ('Languages', [('Python', 'A1 A2 A3 A4 B1 B2 B3 B4 B5'), ('JavaScript', ''), ('TypeScript', ''), ('SQL', 'A2'), ('R', '')]),
)


def personnel(th):
    gap = 14
    cw = (W - 48 - 4 * gap) / 5
    rows = max(len(tools) for _, tools in STACK)
    lh = 36
    H = 74 + rows * lh + 10
    b = [panel(W, H, th)]
    for i, (group, tools) in enumerate(STACK):
        x = round(24 + i * (cw + gap), 1)
        words, l1, l2 = group.split(' '), group, ''
        if text_w(group, 10.5, 'mono', 0.8) > cw:
            for j in range(len(words), 0, -1):
                if text_w(' '.join(words[:j]), 10.5, 'mono', 0.8) <= cw:
                    l1, l2 = ' '.join(words[:j]), ' '.join(words[j:]); break
        b.append(t(x, 32 if l2 else 46, l1, 10.5, th['ink'], 600, cls='m', ls=0.8))
        if l2:
            b.append(t(x, 46, l2, 10.5, th['ink'], 600, cls='m', ls=0.8))
        b.append(f'<rect x="{x}" y="56" width="{cw}" height="2" fill="{th["ink"]}"/>')
        y = 78
        for tool, credits in tools:
            played = bool(credits)
            b.append(t(x, y, tool, 15, th['ink'] if played else th['muted'], 600 if played else 400))
            if played:   # the tracks it plays on, in each side's colour
                cx = x
                for code in credits.split():
                    if cx + 20 > x + cw:
                        break
                    b.append(t(cx, y + 14, code, 9.5, side_ink(th, code), 600, cls='m'))
                    cx += 21
            y += lh
    names = '; '.join(f'{g}: ' + ', '.join(n + (f' (on {c})' if c else '') for n, c in tl) for g, tl in STACK)
    return svg(W, int(H), '\n'.join(b), f'Personnel. Bold tools play on at least one track. {names}')


# ── Buttons and track chips (one version: they read on GitHub's white and dark alike) ──
BUTTONS = {
    'portfolio': ('Play the record', True), 'live': ('Try ASL Guide live', True), 'resume': ('Résumé (PDF)', False),
    'linkedin': ('LinkedIn', False), 'contact': ('Booking', False), 'source': ('Source on GitHub', False),
    'log': ('Experiment log', False), 'case': ('Read the full case', False), 'paper': ('IEEE paper', False),
    'demo': ('Open the hidden track', True),
}


def button(label, primary, th):
    """Primary: solid in the theme's ink (as the site's Play button). Secondary: an outline on paper."""
    fs, h = 13, 34
    w = round(text_w(label, fs, 'mono') + 52)
    if primary:
        fill, ink, stroke = th['ink'], th['bg'], th['ink']
    else:
        fill, ink, stroke = th['bg'], th['ink'], th['ink']
    b = [f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
         t(16, 21.5, label, fs, ink, 600, cls='m'),
         t(w - 16, 21.5, '↗', fs, ink, 600, 'end', cls='m')]
    return svg(w, h, '\n'.join(b), label)


def track_chip(code):
    fill = THEMES['light']['a_fill'] if code[0] == 'A' else THEMES['light']['b_fill']
    c, w = chip(1, 1, code, fill, size=12)
    return svg(round(w + 2), 23, c, f'Side {code[0]}, track {code[1]}')


def main():
    for code in [x[0] for side in TRACKS.values() for x in side if x[3] != 'live']:
        write(f'track-{code.lower()}.svg', track_chip(code))
    for mode, th in THEMES.items():
        write(f'hero-{mode}.svg', hero(th))
        write(f'tracklist-{mode}.svg', tracklist(th))
        write(f'discography-{mode}.svg', discography(th))
        write(f'personnel-{mode}.svg', personnel(th))
        for key in SECTIONS:
            write(f'h-{key}-{mode}.svg', header(key, th))
    for key, (label, primary) in BUTTONS.items():
        for mode, th in THEMES.items():
            write(f'btn-{key}-{mode}.svg', button(label, primary, th))


if __name__ == '__main__':
    main()
