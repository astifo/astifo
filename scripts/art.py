"""Local SVG artwork. No external resources or scripts."""
from math import cos, sin, pi
from html import escape

THEMES = {
    'orbit': ('#65ffce', '#006954'),
    'shell': ('#ffb675', '#943e00'),
    'echo': ('#c5abff', '#6432aa'),
}


def palette(theme, dark):
    return (('#070e18', '#f2f7ff', '#aec0d7', '#1c3041') if dark else
            ('#f1f6fb', '#101927', '#40556a', '#cedce6')) + (THEMES[theme][0 if dark else 1],)


def label(x, y, message, color, size, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {extra}>{escape(message)}</text>'


def svg(title, h, bg, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}">
<title>{escape(title)}</title>
<style>
text{{font-family:Consolas,"Liberation Mono",monospace}}
.name{{font:900 italic 142px Arial,"Liberation Sans",sans-serif;letter-spacing:-9px}}
@media (prefers-reduced-motion:no-preference){{
.flow{{animation:drift 12s linear infinite}}
.snake{{animation:crawl 40s linear infinite}}
@keyframes crawl{{to{{stroke-dashoffset:-6400}}}}
@keyframes drift{{to{{stroke-dashoffset:-320}}}}
}}
</style>
<rect width="960" height="{h}" rx="20" fill="{bg}"/>
{body}
</svg>
'''


def path(d, color, width=1, attr=''):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none" {attr}/>'


def hero(theme, dark):
    bg, ink, dim, grid, accent = palette(theme, dark)
    art = ''
    for x in range(490, 950, 36):
        for y in range(26, 320, 36):
            art += f'<circle cx="{x}" cy="{y}" r="1.4" fill="{grid}"/>'
    if theme == 'orbit':
        # Twist a family of figure eights around a common crossing.
        for j in range(33):
            a = 2*pi*j/33
            w, h, z = 177+31*cos(a), 81+26*sin(a), 35*sin(a)
            d = (f'M0 {z:.1f} C{w*1.33:.1f} {-h*2:.1f} {w*1.33:.1f} {h*2:.1f} 0 {z:.1f} '
                 f'C{-w*1.33:.1f} {-h*2:.1f} {-w*1.33:.1f} {h*2:.1f} 0 {z:.1f}Z')
            art += path(d, accent, 1.25, f'transform="translate(711 163) rotate(-22)" opacity="{.48+.32*cos(a):.2f}"')
            if j == 4:
                trace = d
        art += path(trace, ink, 4, 'transform="translate(711 163) rotate(-22)" class="flow" stroke-dasharray="4 316" stroke-linecap="round"')
        tag = 'HOST FORENSICS'
    elif theme == 'shell':
        art += f'<rect x="507" y="54" width="406" height="220" rx="14" fill="{bg}" stroke="{accent}" stroke-width="2"/>'
        for i, line in enumerate(['$ exit', '↳ child still running', '$ wait', '   ...']):
            art += label(537, 105+i*44, line, accent if i%2 else ink, 25)
        art += path('M605 230h280', accent, 8, 'class="flow" stroke-dasharray="14 306"')
        tag = 'PERSISTENT SHELL'
    else:
        for i in range(13):
            d = 'M500 165' + ''.join(f'L{x} {165+sin(x/16+i*.22)*110*sin((x-500)*pi/420)**2:.1f}' for x in range(500,921,4))
            art += path(d, accent, 1.6)
        art += path(d, ink, 4, 'class="flow" stroke-dasharray="30 290"')
        tag = 'SIGNAL RETURN'
    art += label(46, 56, '0ff5cr!pt   /   '+tag, accent, 25)
    art += label(36, 204, 'Astifo', ink, 142, 'class="name"')
    art += label(46, 274, 'Hack Never Says Me Bye', accent, 33)
    return svg('Astifo — Hack Never Says Me Bye', 328, bg, art)


def metrics(theme, dark, weeks):
    bg, ink, dim, grid, accent = palette(theme, dark)
    art = ''
    # A serpentine path through the day cells. The trail never hides the data.
    route = ''
    for i, week in enumerate(weeks):
        x = 30+i*35
        for j, day in enumerate(week['contributionDays']):
            y = 22+35*j
            count = day['contributionCount']
            art += f'<rect x="{x}" y="{y}" width="30" height="30" rx="6" fill="{grid}"/>'
            if count:
                art += f'<rect x="{x}" y="{y}" width="30" height="30" rx="6" fill="{accent}" opacity="{min(1,.36+.09*count):.2f}"/>'
        last = 37+35*(len(week['contributionDays'])-1)
        if i and i%2 and last < 247:
            route += f'V{last}'
        route += ('M' if not i else 'L') + f'{x+15} {last if i%2 else 37}V{37 if i%2 else last}'
    art += path(route, ink, 5, 'class="snake" stroke-linecap="round" stroke-dashoffset="0" stroke-dasharray="58 12 8 12 4 6306"')
    return svg('GitHub contributions over 26 weeks', 284, bg, art)
