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
    if theme == 'echo':
        return neon(dark)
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
    art += label(46, 56, '0ff5cr!pt   /   '+tag, accent, 25)
    art += label(36, 204, 'Astifo', ink, 142, 'class="name"')
    art += label(46, 274, 'Hack Never Says Me Bye', accent, 33)
    return svg('Astifo — Hack Never Says Me Bye', 328, bg, art)


def metrics(theme, dark, weeks):
    if theme == 'echo':
        return terrain(weeks,dark)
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


# Five by seven pixel lettering. Each lit cell is an extruded tile.
FONT = {
    'R': (30,17,17,30,20,18,17), 'A': (14,17,17,31,17,17,17),
    'J': (31,2,2,2,2,18,12), 'E': (31,16,16,30,16,16,31),
    'S': (15,16,16,14,1,1,30), 'H': (17,17,17,31,17,17,17),
    'B': (30,17,17,30,17,17,30), 'T': (31,4,4,4,4,4,4),
    'I': (31,4,4,4,4,4,31), 'F': (31,16,16,30,16,16,16),
    'O': (14,17,17,17,17,17,14),
}

FX = """
<defs>
  <radialGradient id="halo" cx=".5" cy=".45" r=".66">
    <stop stop-color="#54258e"/><stop offset="1" stop-color="#100923"/>
  </radialGradient>
  <linearGradient id="shell" x2=".3" y2="1">
    <stop stop-color="#fffaff"/><stop offset=".42" stop-color="#beacff"/>
    <stop offset=".75" stop-color="#7650e9"/><stop offset="1" stop-color="#3b208b"/>
  </linearGradient>
  <linearGradient id="wing" x2=".7" y2="1">
    <stop stop-color="#69fff0"/><stop offset="1" stop-color="#3167ed"/>
  </linearGradient>
  <g id="bot">
    <g class="hover">
      <path d="M-21 -5L-49 -23 -42 2 -24 14H24L42 2 49 -23 21 -5" fill="url(#wing)"/>
      <path d="M-46 -18L-29 1 -24 14 -42 2ZM46 -18L29 1 24 14 42 2Z" fill="#5144c4"/>
      <path d="M-10 20L0 40 10 20" fill="#66ffed" class="spark"/>
      <path d="M-29 -7Q-28 -30 0 -30T29 -7L26 10Q24 26 0 26T-26 10Z" fill="url(#shell)"/>
      <rect x="-24" y="-15" width="48" height="31" rx="14" fill="#120939" stroke="#8961df" stroke-width="2"/>
      <path d="M-12 3l6 -6M12 3L6 -3" stroke="#70fff4" stroke-width="5" stroke-linecap="round" class="blink"/>
      <path d="M-17 -21Q-6 -28 10 -25" fill="none" stroke="white" stroke-width="2" stroke-linecap="round"/>
    </g>
  </g>
</defs>
<style>
@media (prefers-reduced-motion:no-preference){
  .hover{animation:bob 3s ease-in-out infinite}
  .blink{animation:blink 5s infinite}
  .spark{animation:pulse 2s ease-in-out infinite alternate}
  .wave{animation:lift 6s ease-in-out infinite}
  .patrol{animation:patrol 16s ease-in-out infinite}
  .scout{animation:patrol 21s ease-in-out infinite reverse}
  @keyframes patrol{0%,100%{transform:translateX(0)}50%{transform:translateX(810px)}}
  @keyframes lift{0%,22%,100%{transform:translateY(0)}10%{transform:translateY(-5px);filter:brightness(1.32)}}
  @keyframes bob{50%{transform:translateY(-9px)}}
  @keyframes pulse{to{opacity:.28}}
  @keyframes blink{0%,46%,50%,100%{transform:scaleY(1)}48%{transform:scaleY(.08)}}
}
</style>
"""


def word(text, top, step, colors, shade):
    width = sum(3 if c == ' ' else 6 for c in text)-1
    x = (960-width*step)//2
    size = step-2
    depth = max(3,step//3)
    parts = []
    for c in text:
        if c == ' ':
            x += step*3
            continue
        for i in range(5):
            parts.append(f'<g class="wave" style="animation-delay:{x/330-5:.2f}s">')
            for j,row in enumerate(FONT[c]):
                if row & (16 >> i):
                    y = top+step*j
                    color = colors[(x//step*17+j*13+x//7)%len(colors)]
                    parts.append(f'<g transform="translate({x} {y})"><rect y="{depth}" width="{size}" height="{size}" rx="3" fill="{shade}"/>'
                                 f'<rect width="{size}" height="{size}" rx="3" fill="{color}"/>'
                                 f'<path d="M2 1h{size-4}" stroke="white" stroke-opacity=".48"/></g>')
            parts.append('</g>')
            x += step
        x += step
    return ''.join(parts)


def neon(dark):
    body = FX + '<rect width="960" height="412" rx="20" fill="url(#halo)"/>'
    for i in range(100):
        x,y = (i*173+19)%960,(i*i*7+31*i+8)%400
        body += f'<circle cx="{x}" cy="{y}" r="{.7+i%3*.3}" fill="#cbb8ff" class="spark" style="animation-delay:-{i%11*.3:.1f}s"/>'
    for x in range(-400,1450,64):
        body += path(f'M{x} 412L{480+(x-480)*.38:.1f} 305','#432069')
    for y in (308,317,330,348,372,403):
        body += path(f'M0 {y}H960','#432069')
    body += label(480,41,'0ff5cr!pt', '#c4adff',20,'text-anchor="middle" letter-spacing="4"')
    body += word('RAJESH B',72,19,['#d6bcff','#b790ff','#f0dcff','#a77bff','#ddacff'],'#6732bf')
    body += word('ASTIFO',246,10,['#6bf3ec','#a3fff8','#3edace','#70fff5'],'#08768f')
    for x,angle in [(171,-12),(789,12)]:
        body += f'<g transform="translate({x} 279) rotate({angle}) scale(1.18)"><use href="#bot"/></g>'
    body += label(480,380,'Hack Never Says Me Bye','#fff1c4',32,'text-anchor="middle" font-weight="bold"')
    if not dark:
        body += '<rect x="3" y="3" width="954" height="406" rx="18" fill="none" stroke="#9960ed" stroke-width="6"/>'
    return svg('Rajesh B · Astifo — Hack Never Says Me Bye',412,'#100923',body)


def terrain(weeks, dark):
    body = FX
    colors = (['#302050','#7445c8','#a978fc','#dcafff','#59f5ea','#ffe093'] if dark else
              ['#e1d5f5','#b797f0','#9260dc','#7630be','#0ea49d','#f5ac39'])
    for i,week in enumerate(weeks):
        for j,day in enumerate(week['contributionDays']):
            count = day['contributionCount']
            level = min(5,count.bit_length())
            x,y = 35+i*34+6*j,97+26*j
            h = 4+level*4
            body += (f'<g transform="translate({x} {y-h})"><title>{day["date"]} · {count}</title>'
                     f'<path d="M0 0l5 19h28v{h}H5l-5 -19Z" fill="#482483"/>'
                     f'<path d="M0 0h28l5 19H5Z" fill="{colors[level]}"/>'
                     f'<path d="M0 0h28" stroke="white" opacity=".4"/></g>')
    for cls,y,scale in [('patrol',44,.69),('scout',311,.56)]:
        mirror = 'translate(960 0) scale(-1 1)' if cls=='scout' else ''
        body += f'<g transform="{mirror}"><g class="{cls}"><g transform="translate(72 {y}) scale({scale})"><use href="#bot"/></g></g></g>'
    return svg('26 weeks of GitHub contributions. Higher towers show more contributions.',345,
               '#100923' if dark else '#f7f1ff',body)
