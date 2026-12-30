"""Render weekly forecast errors from the saved E24 scores."""
from pathlib import Path
from lab import DATA


def chart():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="320" viewBox="0 0 760 320">',
           '<rect width="760" height="320" rx="14" fill="#10273c"/>',
           '<g font-family="DejaVu Sans,sans-serif" fill="#f2f7fc">',
           '<text x="26" y="35" font-size="21" font-weight="bold">Chicago · One-hour forecast error over 26 weeks</text>']
    for tick in (0, 5, 10, 15, 20):
        y = 270 - 9 * tick
        svg.append(f'<path d="M70 {y}H720" stroke="#395266"/><text x="24" y="{y+5}">{tick}%</text>')
    for name, label, color, dash, x in [('last_week','Last week','#ffbd73','8 4',28),
                                         ('average','8 weeks','#dcadff','9 3 2 3',207),
                                         ('trained_here','XGBoost','#75baff','3 3',382),
                                         ('pretrained','Chronos-2','#57edd0','none',563)]:
        values = DATA['errors']['1h'][name]
        points = ' '.join(f'{70+i*26},{270-v*900:.2f}' for i,v in enumerate(values))
        svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="{dash}"/>')
        svg.append(f'<path d="M{x} 63h30" stroke="{color}" stroke-width="3" stroke-dasharray="{dash}"/>')
        svg.append(f'<text x="{x+35}" y="69" font-size="14" fill="{color}">{label} {sum(values)/len(values):.2%}</text>')
    return ''.join(svg) + '<text x="70" y="300">Mar 2, 2026</text><text x="720" y="300" text-anchor="end">Aug 24, 2026</text></g></svg>\n'


if __name__ == '__main__':
    Path(__file__).with_name('forecast.svg').write_text(chart(), encoding='utf-8')


def panels():
    """Draw the comparisons from the exact same rows as the exercises."""
    from step1_build import HISTORY
    from step6_monitor import recorded
    c = DATA['constraints']
    missed = [round((1 - v) * 10000) for v in recorded('1000').values()]
    for name, title, labels, series, legend in [
        ('rush', 'Can you call week four?   /   ride requests', [f'Hour {i}' for i in range(1,7)],
         [HISTORY[-2], HISTORY[-1]], ['Week two', 'Week three']),
        ('limits', 'Requests served   /   four forecasts',
         ['Last week','Local model','Perfect foresight','Broken feed'],
         [[c[k+'_'+regime]['served'] for k in ('last_week','model','perfect_foresight','broken_feed')]
          for regime in ('energy_bound','vehicles_bound')], ['Power limit','Vehicle limit']),
        ('fallback', 'Missed rides per 10,000 requests   /   1,000 cars',
         ['Healthy forecast', 'Broken forecast', 'Broken + fallback', 'Simple rule all week'], [missed], [])]:
        step = 29 * len(series)
        top = 90 if legend else 62
        height = top + 14 + step*len(labels)
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}" width="760" height="{height}">',
               '<rect width="100%" height="100%" rx="14" fill="#10273c"/>',
               '<g font-family="DejaVu Sans,sans-serif" font-size="18" fill="white">',
               f'<text x="24" y="34" font-weight="bold" font-size="22">{title}</text>']
        for i, label in enumerate(labels):
            svg.append(f'<text x="24" y="{top+13*len(series)+step*i}">{label}</text>')
        for j, color in zip(range(len(series)), ('#ffbd73', '#57edd0')):
            if legend:
                svg.append(f'<text x="{24+j*300}" y="66" fill="{color}">■ {legend[j]}</text>')
            for i, value in enumerate(series[j]):
                y = top + step*i + 22*j
                width = round(value*405/{'rush': 160, 'fallback': 1300}.get(name, 1), 2)
                text = f'{value:.2%}' if name == 'limits' else f'{value:,}'
                if name == 'fallback':
                    color = '#ffbd73' if i == 2 else '#57edd0'
                svg.append(f'<rect x="225" y="{y}" width="{width}" height="13" rx="4" fill="{color}"/>'
                           f'<text x="730" text-anchor="end" y="{y+13}" fill="{color}">{text}</text>')
        yield name, ''.join(svg) + '</g></svg>\n'


if __name__ == '__main__':
    for name, image in panels():
        Path(__file__).with_name(name+'.svg').write_text(image, encoding='utf-8')
