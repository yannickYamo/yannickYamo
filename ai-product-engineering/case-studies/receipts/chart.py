"""Draw the three README charts from the checker and the saved decisions. No dependencies."""
from pathlib import Path
from lab import observations, score
from step1_build import check
from step2_break import SWAPPED

INK, MUTED, RULE = '#191919', '#5c5c5c', '#d9d9d9'
BLUE, AQUA, ORANGE, GREY = '#257de0', '#00b894', '#f47230', '#c9ced6'


def text(x, y, words, size=16, color=INK, anchor='start', bold=False):
    weight = ' font-weight="600"' if bold else ''
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}>{words}</text>'


def bar(x, y, width, color):
    return f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="24" fill="{color}"/>' if width > 0 else ''


def frame(height, description, parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{height}" viewBox="0 0 720 {height}" '
            f'role="img" aria-labelledby="title">\n<title id="title">{description}</title>\n'
            f'<rect x="0.5" y="0.5" width="719" height="{height - 1}" rx="8" fill="#ffffff" stroke="{RULE}"/>\n'
            '<g font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif">\n'
            + '\n'.join(p for p in parts if p) + '\n</g></svg>\n')


def swap():
    """The fooled check: same quote, buyer and seller reversed, and the verdict the code returns."""
    verdict = check(SWAPPED).reason
    if verdict != 'ok':
        raise ValueError('The code check now catches the swap. Rewrite step 2.')
    parts = [text(32, 42, 'The quote is real. The claim is backwards.', 19, bold=True)]
    for y, label, buyer, seller in ((70, 'Quote', 'Northstar', 'Meridian'), (138, 'Claim', 'Meridian', 'Northstar')):
        parts.append(text(32, y + 28, label, 16, MUTED))
        for x, name in ((110, buyer), (374, seller)):
            fill = BLUE if name == 'Northstar' else AQUA
            parts.append(f'<rect x="{x}" y="{y}" width="130" height="44" rx="6" fill="{fill}" fill-opacity="0.16"/>')
            parts.append(text(x + 65, y + 28, name, 17, anchor='middle', bold=True))
        parts.append(text(307, y + 28, 'will acquire', 16, anchor='middle'))
        parts.append(text(524, y + 28, 'for $42 million'))
    parts += [f'<path d="M32 206H688" stroke="{RULE}"/>', text(32, 236, 'Code verdict', 16, MUTED),
              text(150, 236, 'ok, claim accepted', 16, bold=True)]
    return frame(260, 'The quote says Northstar will acquire Meridian. The claim says Meridian will acquire '
                 'Northstar. The code check accepts the claim.', parts)


def escapes():
    """Where unsupported claims stopped, for each of the three test sets."""
    names = {'round1': ('First set', 'showed the gap'), 'round2': ('Fresh set', 'same kinds of error'),
             'attack': ('Attack set', 'written to beat it')}
    parts = [text(32, 42, 'Where were the unsupported claims stopped?', 19, bold=True)]
    for x, color, label in ((32, BLUE, 'by the code'), (150, AQUA, 'by the reader'), (282, ORANGE, 'got through')):
        parts += [f'<rect x="{x}" y="63" width="12" height="12" rx="2" fill="{color}"/>', text(x + 19, 74, label, 15)]
    parts.append(text(688, 74, 'got through', 15, MUTED, 'end'))
    left, width, summary = 200, 380, []
    for i, (group, (name, note)) in enumerate(names.items()):
        rows, y = observations(group), 104 + i * 62
        code, both = score(rows, 'code'), score(rows)
        total, through = code['leaked'] + code['blocked'], both['leaked']
        parts += [text(32, y + 10, name, 16, bold=True), text(32, y + 29, note, 14, MUTED)]
        x = left
        for n, color in ((code['blocked'], BLUE), (code['leaked'] - through, AQUA), (through, ORANGE)):
            size = width * n / total
            parts.append(bar(x, y, size - 2, color))
            if size > 40:
                parts.append(text(x + size / 2 - 1, y + 17, n, 15, '#ffffff' if color == BLUE else INK, 'middle', True))
            x += size
        parts.append(text(688, y + 17, f'{through} of {total}', 17, anchor='end', bold=True))
        summary.append(f'{name}: {through} of {total} got through.')
    return frame(286, ' '.join(summary), parts)


def results():
    """The same 59 real-page claims with and without the checker."""
    counts = score(observations('pages'))
    kept, lost = counts['useful'], counts['lost']
    total, left, width = kept + lost, 200, 460
    share = width * kept / total
    parts = [text(32, 42, f'{total} claims from real pages, all supported', 19, bold=True),
             text(32, 87, 'No checker', 16, bold=True), bar(left, 70, width, BLUE),
             text(left + width / 2, 87, f'{total} published', 15, '#ffffff', 'middle', True),
             text(32, 137, 'With the checker', 16, bold=True), bar(left, 120, share - 2, BLUE),
             text(left + share / 2, 137, f'{kept} published', 15, '#ffffff', 'middle', True),
             bar(left + share, 120, width - share, GREY),
             text(left + share + (width - share) / 2, 137, f'{lost} removed', 15, anchor='middle', bold=True),
             text(32, 184, f'Precision is 100% on both rows. Recall falls from 100% to {kept / total:.1%}.', 15, MUTED)]
    return frame(208, f'Without the checker all {total} supported claims are published. With it {kept} are '
                 f'published and {lost} are removed. Precision is 100% both ways.', parts)


CHARTS = {'swap.svg': swap, 'escapes.svg': escapes, 'results.svg': results}

if __name__ == '__main__':
    for name, draw in CHARTS.items():
        Path(__file__).with_name(name).write_text(draw(), encoding='utf-8')
