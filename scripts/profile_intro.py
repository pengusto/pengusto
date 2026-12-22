"""Profile card and terminal window, drawn locally from the public GitHub data."""
from pathlib import Path
import re
from profile_projects import FONT, MONO, text, wrap_svg

STATIC = Path(__file__).resolve().parents[1] / 'assets' / 'static'
CARD = {'dark': ('#141120', '#4b3a6b', '#f5efff', '#cbbfe0', '#b79cf7', '#231c36'),
        'light': ('#f7f8ff', '#ddd0ee', '#30203f', '#554568', '#6b3fb0', '#efe7fb')}
ROLE = 'Frontend and Full-Stack Engineer'
TOPICS = (('AI agents', 112), ('Local-first tools', 156), ('Developer tools', 156), ('Games', 90))


def chips(origin_x, origin_y, per_row, fill, edge, color, scale=1):
    svg, x, y = '', origin_x, origin_y
    for index, (label, width) in enumerate(TOPICS):
        if index and index % per_row == 0:
            x, y = origin_x, y + 44 * scale
        svg += f'<rect x="{x}" y="{y}" width="{width * scale}" height="{34 * scale}" rx="{17 * scale}" fill="{fill}" stroke="{edge}"/>'
        svg += text(x + width * scale / 2, y + 22 * scale, label, 15 * scale, color, 600, anchor='middle')
        x += width * scale + 12
    return svg


def card(theme, mobile):
    background, edge, title, body, accent, fill = CARD[theme]
    avatar = (STATIC / 'avatar.txt').read_text().strip()
    width, height = (420, 432) if mobile else (860, 230)
    cx, cy = (210, 92) if mobile else (110, 115)
    svg = f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="{background}" stroke="{edge}"/>'
    svg += f'<clipPath id="round"><circle cx="{cx}" cy="{cy}" r="64"/></clipPath>'
    svg += f'<image href="{avatar}" x="{cx - 64}" y="{cy - 64}" width="128" height="128" clip-path="url(#round)" preserveAspectRatio="xMidYMid slice"/>'
    svg += f'<circle cx="{cx}" cy="{cy}" r="69" fill="none" stroke="{accent}" stroke-width="2"/>'
    if mobile:
        svg += text(210, 208, 'Hey, I’m Enis.', 36, title, 700, anchor='middle')
        svg += text(210, 242, ROLE, 20, accent, 700, anchor='middle')
        for row, line in enumerate(('I build the layer between', 'human intent and useful software.')):
            svg += text(210, 278 + row * 28, line, 20, body, anchor='middle')
        svg += chips(68, 330, 2, fill, edge, accent)
    else:
        svg += text(220, 56, 'Hey, I’m Enis.', 34, title, 700)
        svg += text(220, 88, ROLE, 20, accent, 700)
        svg += text(220, 124, 'I build the layer between human intent and useful software.', 20, body)
        svg += text(220, 150, 'AI agents, local-first tools and developer workflows.', 20, body)
        svg += chips(220, 174, 4, fill, edge, accent)
    return wrap_svg(width, height, 'Hey, I am Enis, ' + ROLE + '. I build the layer between human intent and useful software.', svg)


def portrait(x, y, size):
    art = (STATIC / 'portrait-ascii.svg').read_text()
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="609 69 362 362">{art}</svg>'


def wordmark(x, y, width, view, stroke=0):
    art = (STATIC / 'wordmark-ascii.svg').read_text()
    if stroke:
        art = re.sub(r'<text ([^>]*?)fill="(#[0-9a-fA-F]{6})"', rf'<text stroke="\2" stroke-width="{stroke}" \1fill="\2"', art)
    height = width * view[3] / view[2]
    return f'<svg x="{x}" y="{y}" width="{width}" height="{height:.0f}" viewBox="{" ".join(map(str, view))}">{art}</svg>'


def rows(data):
    total = sum(day['count'] for day in data['days'])
    active = sum(day['count'] > 0 for day in data['days'])
    peak = max(day['count'] for day in data['days'])
    return (('focus', 'AI agents, local-first tools'),
            ('building', 'small useful software'),
            ('based in', 'Germany'),
            None,
            ('commits+', f'{total:,} contributions, last year'),
            ('active', f'{active} days, busiest {peak}'),
            ('repos', f"{data['public_repos']} public"),
            ('followers', str(data['followers'])))


def terminal(data, mobile):
    width, height = (420, 820) if mobile else (860, 450)
    svg = f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" fill="#0e0c16" stroke="#4b3a6b"/>'
    svg += f'<path d="M1 36H{width - 1}" stroke="#2c2342"/>'
    for index, color in enumerate(('#ff5f57', '#febc2e', '#28c840')):
        svg += f'<circle cx="{22 + index * 18}" cy="19" r="5.5" fill="{color}"/>'
    svg += text(width / 2, 23, 'pengusto@github: ~', 12, '#8d82a8', mono=True, anchor='middle')
    if mobile:
        # Two rows so the letters stay readable on a phone.
        svg += wordmark(16, 48, 388, (30, 68, 603, 192), 1.1) + wordmark(16, 176, 388, (633, 68, 603, 192), 1.1)
        svg += portrait(90, 306, 240)
        x, y, size, label_width = 24, 590, 16, 108
    else:
        svg += wordmark(24, 46, 812, (30, 68, 1206, 192))
        svg += f'<path d="M24 186H836" stroke="#2c2342"/>'
        svg += portrait(18, 196, 240)
        x, y, size, label_width = 292, 226, 17, 128
    svg += text(x, y, 'pengusto', size + 5, '#d9c7ff', 700, mono=True)
    svg += f'<path d="M{x} {y + 10}H{width - 24}" stroke="#2c2342"/>'
    line = y + 34
    for row in rows(data):
        if row is None:
            line += 8
            continue
        label, value = row
        label = 'activity' if label == 'commits+' else label
        svg += text(x, line, label, size - 2, '#b79cf7', 700, mono=True)
        svg += text(x + label_width, line, value, size - 2, '#e8e2f5', mono=True)
        line += 24
    for index, color in enumerate(('#46335f', '#67458b', '#9767c7', '#c197f0', '#e7caff')):
        svg += f'<rect x="{width - 160 + index * 26}" y="{height - 30}" width="22" height="12" rx="3" fill="{color}"/>'
    summary = ', '.join(f'{label}: {value}' for label, value in (row for row in rows(data) if row))
    return wrap_svg(width, height, 'Terminal with Franky portrait. ' + summary.replace('commits+', 'activity'), svg)


def render_intro(assets, data):
    for theme, suffix in (('dark', ''), ('light', '-light')):
        (assets / f'card{suffix}.svg').write_text(card(theme, False))
        (assets / f'card{suffix}-mobile.svg').write_text(card(theme, True))
    (assets / 'terminal.svg').write_text(terminal(data, False))
    (assets / 'terminal-mobile.svg').write_text(terminal(data, True))


INTRO_FILES = tuple('assets/' + name for name in ('card.svg', 'card-mobile.svg', 'card-light.svg', 'card-light-mobile.svg', 'terminal.svg', 'terminal-mobile.svg'))
