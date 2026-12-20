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
        return heatmap(weeks,dark)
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
  .shine{animation:ink 8s linear infinite}
  @keyframes ink{to{stroke-dashoffset:-2200}}
  @keyframes bob{50%{transform:translateY(-9px)}}
  @keyframes pulse{to{opacity:.28}}
  @keyframes blink{0%,46%,50%,100%{transform:scaleY(1)}48%{transform:scaleY(.08)}}
}
</style>
"""


# Hand-lettered paths keep the signature independent of the viewer's fonts.
SIGNATURE = (
    'M75 68L77 216 M12 78C23 8 169 -13 173 44C176 81 115 115 68 135'
    'Q63 139 79 141L163 159 '
    'M168 119C154 104 134 145 149 140Q157 139 169 119'
    'Q160 158 196 115L192 184C186 248 147 225 180 173Q191 154 226 131 '
    'M197 96l1 -2 '
    'M218 130C255 121 229 103 218 125C209 146 236 143 266 116'
    'C244 115 288 151 259 143Q252 137 289 120 '
    'M287 140C285 112 286 24 296 28C305 32 291 117 287 140'
    'Q311 85 309 128Q308 154 337 119 '
    'M398 33L398 143 M366 44C380 5 504 0 459 41Q445 55 387 89'
    'C499 66 517 169 409 211C335 239 337 156 486 132'
)
ALIAS = (
    'M2 31L12 5L23 31M6 22L19 21 '
    'M47 8Q21 12 39 18T31 29 '
    'M54 2L78 4M66 4L67 29 M86 8L87 29 '
    'M101 30L100 7L121 8M101 18L116 17 '
    'M140 8C122 8 124 32 139 30C153 29 155 8 140 8Z '
    'M2 38L21 37 M30 38L151 37'
)


def neon(dark):
    body = FX + '<rect width="960" height="398" rx="20" fill="url(#halo)"/>'
    for i in range(92):
        x,y = (i*173+19)%960,(i*i*7+31*i+8)%395
        body += f'<circle cx="{x}" cy="{y}" r="{.7+i%3*.3}" fill="#cbb8ff" class="spark" style="animation-delay:-{i%11*.3:.1f}s"/>'
    for x in range(-400,1450,64):
        body += path(f'M{x} 398L{480+(x-480)*.38:.1f} 305','#432069')
    for y in (308,317,330,348,372,395):
        body += path(f'M0 {y}H960','#432069')
    body += '<g transform="translate(216 12) scale(1.07)" stroke-linecap="round" stroke-linejoin="round">'
    for offset, color, width in [(6,'#261051',7),(4,'#7b3be0',6),(2,'#b787ff',5),(0,'#fff7ff',4.6)]:
        body += path(SIGNATURE,color,width,f'transform="translate(0 {offset})"')
    body += path(SIGNATURE,'#ffffff',5,'class="shine" stroke-dasharray="44 2156"')
    body += '</g><g transform="translate(386 264) scale(1.22)" stroke-linecap="round" stroke-linejoin="round">'
    body += path(ALIAS,'#62fff0',2.6) + '</g>'
    for x,angle in [(120,-12),(840,12)]:
        body += f'<g transform="translate({x} 178) rotate({angle}) scale(1.23)"><use href="#bot"/></g>'
    body += label(480,368,'Hack Never Says Me Bye','#ffe7a6',32,'text-anchor="middle" font-weight="bold"')
    if not dark:
        body += '<rect x="3" y="3" width="954" height="392" rx="18" fill="none" stroke="#9960ed" stroke-width="6"/>'
    return svg('Rajesh B · Astifo — Hack Never Says Me Bye',398,'#100923',body)


def heatmap(weeks, dark):
    colors = (['#2e214b','#6240a8','#9262ee','#d3a3ff','#55e5dd','#ffe093'] if dark else
              ['#e7def7','#c9aaff','#a173ee','#7130bb','#007e81','#b75a00'])
    body = FX
    frames = []
    for i,week in enumerate(weeks):
        days = week['contributionDays']
        peak = max(range(len(days)),key=lambda j: days[j]['contributionCount'])
        x = 42+i*35
        frames.append(f'{100*i/(len(weeks)-1):.2f}%{{transform:translate({x}px,{40+peak*35}px)}}')
        for j,day in enumerate(days):
            count = day['contributionCount']
            level = min(5,count.bit_length())
            body += (f'<rect x="{x-14}" y="{26+35*j}" width="28" height="28" rx="7" fill="{colors[level]}">'
                     f'<title>{day["date"]} · {count}</title></rect>')
    body += ('<style>@media (prefers-reduced-motion:reduce){.fly{display:none}}@media (prefers-reduced-motion:no-preference){'
             '.fly{animation:flight 20s ease-in-out infinite alternate}'
             '@keyframes flight{'+''.join(frames)+'}}</style>')
    body += '<g class="fly" transform="translate(42 40)"><circle r="21" stroke="#ffdc80" stroke-width="2" fill="#180b36"/>'
    body += '<g transform="scale(.48)"><use href="#bot"/></g></g>'
    return svg('26 weeks of contributions. The scout follows the busiest day each week.',290,
               '#100923' if dark else '#f7f1ff',body)
