"""Local SVG artwork. No external resources or scripts."""
from math import cos, sin, pi
from html import escape
import json
from base64 import b64encode
from textwrap import wrap
from pathlib import Path

ROBOTO = b64encode(Path(__file__).with_name('Roboto.woff').read_bytes()).decode()
FONT = ("@font-face{font-family:Roboto;src:url(data:font/woff;base64,"+ROBOTO+") format('woff')}"
        "text{font-family:Roboto,Arial,sans-serif}")

LETTERING = json.loads(Path(__file__).with_name('lettering.json').read_text())


def lettering(font, x, y, width, color, attr=''):
    d,(left,top,right,_) = LETTERING[font]
    return (f'<path fill="{color}" transform="translate({x} {y}) scale({width/(right-left):.7f}) '
            f'translate({-left} {-top})" {attr} d="{d}"/>')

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
{FONT}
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
    weeks = weeks[-26:]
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


# The same pilot appears at full scale in the masthead and on the calendar.
PILOT = """
<defs>
 <linearGradient id="enamel" x2=".3" y2="1">
  <stop stop-color="#fff"/><stop offset=".38" stop-color="#e8ddff"/>
  <stop offset=".76" stop-color="#9468ff"/><stop offset="1" stop-color="#432694"/>
 </linearGradient>
 <linearGradient id="glass" x2=".25" y2="1">
  <stop stop-color="#6758ac"/><stop offset=".43" stop-color="#191238"/><stop offset="1" stop-color="#05091e"/>
 </linearGradient>
 <linearGradient id="gold" x2=".2" y2="1">
  <stop stop-color="#fff59a"/><stop offset=".55" stop-color="#ffc049"/><stop offset="1" stop-color="#e76863"/>
 </linearGradient>
 <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4"/></filter>
 <g id="pilot" stroke-linejoin="round">
  <path d="M-22 82Q-15 124 -6 130L1 105L9 137L25 79" fill="#49e8ff" class="spark"/>
  <path d="M-8 85L1 116 13 81" fill="#fff"/>
  <path d="M-48 45Q-42 101 0 98T48 45" fill="url(#enamel)" stroke="#251957" stroke-width="4"/>
  <path d="M-16 71L0 80 16 71" stroke="#462696" stroke-width="6" fill="none"/>
  <path d="M12 44Q70 42 91 15L83 36 120 32Q89 65 31 59" fill="url(#gold)"/>
  <path d="M-46 39Q0 63 47 38L40 61Q1 78 -44 59Z" fill="url(#gold)"/>
  <g id="ear">
   <path d="M-77 -24L-86 -104Q-86 -115 -73 -107L-16 -66" fill="url(#enamel)" stroke="#311868" stroke-width="4"/>
   <path d="M-68 -48L-75 -93 -40 -65" fill="#281c55"/>
   <path d="M-67 -66L-69 -81 -53 -69" fill="#57ffec"/>
  </g>
  <use href="#ear" transform="scale(-1 1)"/>
  <rect x="-99" y="-36" width="198" height="59" rx="22" fill="url(#gold)" stroke="#32185e" stroke-width="5"/>
  <rect x="-87" y="-79" width="174" height="137" rx="63" fill="url(#enamel)" stroke="#513798" stroke-width="3"/>
  <path d="M-61 -61Q-29 -83 29 -71" fill="none" stroke="white" stroke-width="4" stroke-linecap="round"/>
  <rect x="-76" y="-55" width="152" height="100" rx="47" fill="url(#glass)" stroke="#372864" stroke-width="4"/>
  <path d="M-63 -27Q-46 -60 38 -46Q-20 -46 -63 -27" fill="#b6a1ff"/>
  <g fill="#63fff3" class="blink">
   <rect id="eye" x="-44" y="-21" width="19" height="37" rx="9"/>
   <use href="#eye" transform="translate(64)"/>
   <g filter="url(#glow)"><use href="#eye"/><use href="#eye" transform="translate(64)"/></g>
  </g>
  <path d="M-12 12Q-6 20 0 12Q6 20 12 12" fill="none" stroke="#70fdeb" stroke-width="4" stroke-linecap="round"/>
  <path d="M-61 14h11M50 14h11" stroke="#ff91cb" stroke-width="5" stroke-linecap="round"/>
  <g fill="url(#enamel)" stroke="#332368" stroke-width="3">
   <ellipse cx="-61" cy="69" rx="17" ry="23" transform="rotate(30 -61 69)"/>
   <ellipse cx="61" cy="69" rx="17" ry="23" transform="rotate(-30 61 69)"/>
  </g>
 </g>
</defs>
<style>
@media (prefers-reduced-motion:no-preference){
 .hover{animation:bob 4s ease-in-out infinite}
 .blink{animation:blink 5s infinite}
 .spark{animation:pulse 2s ease-in-out infinite alternate}
 .glitch{animation:split 2s steps(1) infinite}
 .ink{animation:trace 2s linear infinite}
 @keyframes trace{to{stroke-dashoffset:-300}}
 .signal{animation:signal 2s ease-in-out infinite}
 @keyframes signal{50%{opacity:.5;transform:translateY(-2px)}}
 .comet{animation:shoot 8s linear infinite}
 @keyframes shoot{to{stroke-dashoffset:-1800}}
 @keyframes bob{50%{transform:translateY(-12px) rotate(3deg)}}
 @keyframes pulse{to{opacity:.25}}
 @keyframes blink{0%,46%,50%,100%{transform:scaleY(1)}48%{transform:scaleY(.08)}}
 @keyframes split{0%,83%,91%,100%{opacity:0}84%,89%{opacity:1;transform:translate(5px,-1px)}86%{opacity:.8;transform:translate(-5px,2px)}}
}
</style>
"""


SIGNATURE = (
    'M75 68L77 216 M5 89C-1 8 173 -21 173 44C176 81 115 115 68 135'
    'Q63 139 79 141C133 151 183 183 253 164 '
    'M168 119C154 104 134 145 149 140Q157 139 169 119'
    'Q160 158 196 115L192 184C186 248 147 225 180 173Q191 154 226 131 '
    'M197 96l1 -2 '
    'M218 130C255 121 229 103 218 125C209 146 236 143 266 116'
    'C244 115 288 151 259 143Q252 137 289 120 '
    'M287 140C285 112 286 24 296 28C305 32 291 117 287 140'
    'Q311 85 309 128Q308 154 337 119 '
    'M398 33L398 143 M366 44C380 5 504 0 459 41Q445 55 387 89'
    'C499 66 517 169 409 211C333 245 322 157 498 127'
)
ALIAS = (
    'M3 31L12 7L24 48M3 26L20 25 '
    'M47 10Q29 7 33 16C34 21 50 20 48 26Q47 31 30 30 '
    'M55 1L77 5M65 4L67 34 M82 13L84 35 '
    'M94 34L92 11L119 11M89 21L108 22 '
    'M139 12C125 11 116 34 133 34C150 34 155 12 139 12Z '
    'M3 48L17 47.5 M31 47Q82 45 149 46'
)


def neon(dark):
    body = PILOT + """
    <defs>
      <radialGradient id="night" cx=".76" cy=".54" r=".8">
        <stop stop-color="#9149e8"/><stop offset=".5" stop-color="#361569"/><stop offset="1" stop-color="#0d0824"/>
      </radialGradient>
      <linearGradient id="ember" x2=".15" y2="1"><stop stop-color="#fff7b4"/><stop offset=".55" stop-color="#ffc53e"/><stop offset="1" stop-color="#ff5340"/></linearGradient>
      <linearGradient id="sun" x2="0" y2="1">
        <stop stop-color="#ffcf79"/><stop offset=".42" stop-color="#ff72b8"/><stop offset="1" stop-color="#9b44df"/>
      </linearGradient>
      <clipPath id="disc"><circle cx="747" cy="174" r="141"/></clipPath>
      <pattern id="tiles" width="12" height="12" patternUnits="userSpaceOnUse">
    """
    for j in range(4):
        for i in range(4):
            color = ['#fff','#ccacff','#ae84ff','#fff1fe','#ebdcff'][(i*7+j*3+i*j)%5]
            body += f'<rect x="{3*i}" y="{3*j}" width="2.52" height="2.52" fill="{color}"/>'
    body += '</pattern></defs><rect width="960" height="396" rx="20" fill="url(#night)"/>'
    for i in range(125):
        x,y = (i*173+19)%960,(i*i*7+31*i+8)%320
        body += f'<circle cx="{x}" cy="{y}" r="{.6+i%3*.4}" fill="#ddceff" class="spark" style="animation-delay:-{i%11*.3:.1f}s"/>'
    for x,y in [(52,53),(553,73),(917,114),(349,251),(604,204)]:
        body += f'<path d="M{x} {y}l3 10 8 2 -8 2 -3 10 -3 -10 -8 -2 8 -2Z" fill="#ffdf9d"/>'
    body += '<g clip-path="url(#disc)"><rect x="600" y="30" width="300" height="300" fill="url(#sun)"/>'
    for y in range(162,320,15):
        body += path(f'M600 {y}h300','#582183',1+(y-160)/17)
    body += '</g>'
    orbit = 'M547 244C562 300 976 136 937 91C911 48 521 187 547 244Z'
    body += path(orbit,'#e6a6ff',1.6)+path(orbit,'#fff6b2',5,'class="comet" stroke-dasharray="22 878"')
    for i in range(2):
        ridge = 'M0 318' + ''.join(f'L{x} {int(305+17*i+11*sin(x/43)+14*sin(x/14+i))}' for x in range(0,961,20))
        body += f'<path d="{ridge}V396H0Z" fill="{["#321262","#130c31"][i]}"/>'
    for x in range(-500,1600,78):
        body += path(f'M{x} 396L{480+(x-480)*.45:.0f} 333','#412169')
    for y in (333,340,351,370,393):
        body += path(f'M0 {y}H960','#432069')
    body += '<g transform="translate(747 164) rotate(9)"><g class="hover"><use href="#pilot"/></g></g>'
    body += '<g transform="translate(30 17) scale(1.08)" stroke-linecap="round" stroke-linejoin="round">'
    for offset,color,width in [(4,'#6026c2',6),(0,'#633fa3',5.1),(0,'url(#tiles)',5.1)]:
        body += path(SIGNATURE,color,width,f'transform="translate(0 {offset})"')
    body += path(SIGNATURE,'#fff',3,'class="ink" stroke-dasharray="29 271"') + '</g>'
    body += '<g transform="translate(807 334) scale(.8)" stroke-linecap="round" stroke-linejoin="round">'
    body += path(ALIAS,'#ff3521',7,'filter="url(#glow)"') + path(ALIAS,'url(#ember)',4.1)
    body += path(ALIAS,'#ff432c',3.5,'class="glitch" opacity="0"')+'</g>'
    body += '<defs>'+lettering('RubikGlitch',48,276,506,'currentColor','id="motto"')+'</defs>'
    body += '<use href="#motto" y="3" color="#b03366"/><use href="#motto" color="#ffe491"/>'
    body += '<g class="signal">'+lettering('Gafata',424,343,132,'#ff4258','filter="url(#glow)" opacity=".55"')
    body += lettering('Gafata',424,343,132,'#ff8990','stroke="#ff8990" stroke-width="26"')+'</g>'
    body += label(46,370,'[ + ]  JACK IN','#94fff2',22,'letter-spacing="2"')
    return svg('Rajesh B · Astifo — Hack Never Says Me Bye',396,'#100923' if dark else '#53298d',body)


def streaks(weeks):
    days = [day['contributionCount'] for w in weeks for day in w['contributionDays']][-365:]
    run = best = 0
    for n in days:
        run = run+1 if n else 0
        best = max(best,run)
    return run,best,sum(n>0 for n in days)


def heatmap(weeks, dark):
    colors = (['#30214b','#613da0','#8651dd','#c49bff','#56e7df','#ffda85'] if dark else
              ['#e4daf6','#c09cff','#9661e6','#7536bb','#007e81','#b75a00'])
    body = PILOT
    route = []
    for i,week in enumerate(weeks[-26:]):
        column = []
        for j,day in enumerate(week['contributionDays']):
            x,y = 42+i*35,38+32*j
            count = day['contributionCount']
            body += (f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="5" fill="{colors[min(5,count.bit_length())]}">'
                     f'<title>{day["date"]} · {count}</title></rect>')
            column.append((x,y))
        route.extend(column[::-1] if i%2 else column)
    # Turn only at the ends of columns. Keep the train on the grid on the return trip.
    points = route+route[-2:0:-1]
    frames = []
    for i,(x,y) in enumerate(points):
        if i and i<len(points)-1 and points[i-1][0]==x==points[i+1][0]:
            continue
        frames.append(f'{100*i/len(points):.3f}%{{transform:translate({x}px,{y}px)}}')
    body += ('<style>.train{display:none}@media (prefers-reduced-motion:no-preference){'
             '.train{display:inline;animation:flight 52s linear infinite}'
             '@keyframes flight{'+''.join(frames)+'100%{transform:translate(42px,38px)}}}</style>')
    # Clip a moving pool of light to the tiles, synchronized with the pilot.
    body += '<defs><clipPath id="cells">'+''.join(
        f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="5"/>' for x,y in route)
    body += ('</clipPath><radialGradient id="pool"><stop stop-color="#8ffff8" stop-opacity=".94"/>'
             '<stop offset="1" stop-color="#60eaff" stop-opacity="0"/></radialGradient></defs>'
             '<g clip-path="url(#cells)"><circle class="train" r="67" fill="url(#pool)" style="animation-delay:-6s"/></g>')
    for i in range(10,0,-1):
        body += f'<circle class="train" r="{12-i}" fill="{["#fff2b4","#5ffff0","#ff90dc"][i//4]}" style="animation-delay:{i*.132-6:.3f}s"/>'
    body += '<g class="train" style="animation-delay:-6s"><g transform="scale(.203)"><use href="#pilot"/></g></g>'
    ink = '#f8f2ff' if dark else '#1c0c39'
    for i,(name,n) in enumerate(zip(['Current streak','Best streak','Active days'],streaks(weeks))):
        x = 166+i*314
        body += label(x,309,str(n),['#68f8e9','#ffd485','#d3baff'][i] if dark else '#682bb9',48,'text-anchor="middle" font-weight="bold"')
        body += label(x,343,name,ink,26,'text-anchor="middle"')
    body += label(480,390,'DAYS  /  LAST 365','#b89fda' if dark else '#583784',19,'text-anchor="middle" letter-spacing="4"')
    return svg('GitHub activity and streaks in days over the last year',410,'#100923' if dark else '#f7f1ff',body)

def arsenal(stack, icons, dark):
    items = list(dict.fromkeys(v for group in stack.values() for v in group))
    colors = ['#c9a6ff','#65fff0','#ffcc79','#fca3df','#a9cfff']
    body = """<style>@media (prefers-reduced-motion:no-preference){
    .icon{animation:lift 4s ease-in-out infinite}
    @keyframes lift{0%,32%,100%{transform:translateY(0)}16%{transform:translateY(-6px);filter:brightness(1.35)}}
    }</style>"""
    for i,name in enumerate(items):
        x,y = 10+158*(i%6),10+114*(i//6)
        c = colors[i%5]
        body += f'<g transform="translate({x} {y})"><rect width="148" height="104" rx="17" fill="#341760"/>'
        body += f'<rect width="148" height="99" rx="17" fill="#1a1036" stroke="{c}" stroke-opacity=".4"/>'
        body += f'<g transform="translate(54 13) scale(1.65)" fill="{c}"><g class="icon" style="animation-delay:-{i*.28:.2f}s">'
        if name in icons:
            body += f'<path d="{icons[name]}"/>'
        elif name in ('NetworkX','PyG','PyVis'):
            nodes = {'NetworkX':[(4,5),(19,4),(12,12),(4,19),(21,20)],
                     'PyG':[(12,2),(3,8),(3,17),(12,22),(21,17),(21,8),(12,2),(12,12),(3,17),(21,17)],
                     'PyVis':[(3,11),(12,3),(21,11),(12,21),(3,11),(21,11)]}[name]
            body += path('M'+'L'.join(f'{a} {b}' for a,b in nodes),c,1.4)
            body += ''.join(f'<circle cx="{a}" cy="{b}" r="2.3"/>' for a,b in nodes)
        else:
            body += label(0,17,'>_',c,16)
        body += '</g></g>'+label(74,84,name,c,min(22,218//max(1,len(name))),'text-anchor="middle" font-weight="bold"')+'</g>'
    return svg('Tools · '+', '.join(items),114*((len(items)+5)//6)+10,'#100923' if dark else '#efe6ff',body)


def contact_icon(network):
    glyph = ('<rect x="13" y="10" width="24" height="24" rx="4" fill="#fff"/>'
             '<text x="16" y="29" font-family="Arial,sans-serif" font-size="19" font-weight="bold" fill="#5123af">in</text>'
             if network=='LinkedIn' else
             '<rect x="11" y="12" width="28" height="20" rx="4" fill="#fff"/>'
             '<path d="M12 14L25 24 38 14" stroke="#5624bc" stroke-width="3" fill="none"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="50" height="48" viewBox="0 0 50 48">
<title>{network}</title>
<defs><linearGradient id="face" x2=".9" y2=".4"><stop stop-color="#854af4"/><stop offset="1" stop-color="#421790"/></linearGradient></defs>
<style>@media (prefers-reduced-motion:no-preference){{.lit{{animation:light 2s linear infinite}}@keyframes light{{to{{stroke-dashoffset:-168}}}}}}</style>
<rect y="4" width="50" height="44" rx="12" fill="#290763"/>
<rect x="1" y="1" width="48" height="42" rx="11" fill="url(#face)" stroke="#c8a6ff"/>
<rect class="lit" x="2" y="2" width="46" height="40" rx="10" fill="none" stroke="#80fff6" stroke-width="2" stroke-dasharray="28 140"/>
{glyph}</svg>
"""


def signoff():
    return """<svg xmlns="http://www.w3.org/2000/svg" width="320" height="78" viewBox="0 0 320 78">
<title>Made with 🤍 by Astifo</title><style>""" + FONT + """</style>
<defs>
 <filter id="aura" x="-120%" y="-120%" width="340%" height="340%"><feGaussianBlur stdDeviation="5"/></filter>
 <path id="heart" d="M130 51C101 32 122 22 130 33C138 22 159 32 130 51Z" fill="white"/>
</defs>
<style>@media(prefers-reduced-motion:no-preference){.halo{animation:pulse 2s ease-in-out infinite}
@keyframes pulse{50%{opacity:.5;transform:translateY(-3px)}}}</style>
<rect x="1" y="3" width="318" height="72" rx="36" fill="#170e31"/>
<g font-size="18" font-family="Roboto,Arial,sans-serif" font-style="italic" fill="#eadbff">
<text x="20" y="45">Made with</text><text x="157" y="45">by</text></g>
<g class="halo"><use href="#heart" filter="url(#aura)"/></g><use href="#heart"/>
""" + lettering('Hugh',191,10,109,'#edd4ff')+'</svg>\n'


def scanner():
    return """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="32" viewBox="0 0 36 32">
<title>Profile views</title>
<style>@media(prefers-reduced-motion:no-preference){g{animation:look 3s ease-in-out infinite}@keyframes look{25%{transform:translateX(4px)}75%{transform:translateX(-4px)}}}</style>
<path fill="#51259b" d="M36 0H9Q0 0 0 9V23Q0 32 9 32H36Z"/>
<path d="M6 16Q18 0 30 16Q18 32 6 16Z" fill="#190d35" stroke="#8ffff7" stroke-width="1.8"/>
<g><circle cx="18" cy="16" r="5" fill="#80fff5"/><circle cx="18" cy="16" r="2.5" fill="#190d35"/></g>
</svg>
"""



def terminal(role, project, goal):
    lines = [('name','Rajesh B'),('alias','Astifo'),('role','')]
    lines.extend(('',part) for part in role.split(' · '))
    lines += [('studying','B.Tech CSE (Cybersecurity)'),('campus','VIT Chennai'),
              ('focus',''),('','Digital forensics & network defense'),
              ('','Windows telemetry & malware analysis'),('','Graph neural networks'),
              ('project',project),('offscreen','Editing & digital design'),
              ('motto','"Hack Never Says Me Bye"'),('status',goal)]
    h = 196+len(lines)*26
    body = """<style>
    @media(prefers-reduced-motion:no-preference){
      .reveal{animation:appear 20s steps(1,end) infinite}
    }
    </style>
    <path d="M0 40V20Q0 0 20 0H940Q960 0 960 20V40Z" fill="#251937"/>
    <circle cx="27" cy="20" r="6" fill="#ff687e"/><circle cx="48" cy="20" r="6" fill="#ffd676"/>
    <circle cx="69" cy="20" r="6" fill="#4bf4bd"/>
    <text x="480" y="26" fill="#d3c0ff" font-size="17" text-anchor="middle">astifo · bash</text>"""
    timing = {}
    def show(content, t, tag='g'):
        # All elements share one clock. Hold the completed session before replay.
        key = f't{round(t*100)}'
        timing[key] = f'@keyframes {key}{{0%{{opacity:0}}{t*5:.2f}%,100%{{opacity:1}}}}'
        return f'<{tag} class="reveal" style="animation-name:{key}">{content}</{tag}>'

    def command(y,cmd,start):
        prompt = label(28,y,'0ff5cr!pt:~$', '#7bfbe1',21,'font-weight="bold"')
        result = show(prompt,start) if start else prompt
        letters = ''.join(show(c,start+.4+.32*i,'tspan') for i,c in enumerate(cmd))
        return result + f'<text x="159" y="{y}" fill="#ffda88" font-size="21">{letters}</text>'

    body += command(76,'whoami',0)
    for i,(key,value) in enumerate(lines):
        y = 113+26*i
        row = ''
        if key:
            row = label(28,y,key,'#c4a2ff',21)+label(153,y,':','#8b78ae',21)
        text = value if key else '- '+value
        row += label(180,y,text,'#6bffdd' if key=='status' else '#eae5ff',min(21,1350//max(1,len(text))))
        body += show(row,2.55+i*.095)
    body += command(h-60,'exit',5.4)
    body += show(label(28,h-24,'Logged out. Scout still on patrol.','#ff9aaa',21),7.3)
    body += '<style>'+''.join(timing.values())+'</style>'
    return svg('0ff5cr!pt:~$ whoami · '+role+' · 0ff5cr!pt:~$ exit · Logged out. Scout still on patrol.',h,'#0b0917',body)


HANDS = ('Rock','Paper','Scissors')


def match(pick, start, about):
    """One timeline keeps the scout move and score together, including on replay."""
    body = """<style>
    .round{opacity:0}.won{opacity:1}
    @media(prefers-reduced-motion:no-preference){
      .round{animation:turn 9s steps(1,end) infinite}
      @keyframes turn{0%{opacity:1}33.3333%,100%{opacity:0}}
      @keyframes unlock{from{opacity:0}to{opacity:1}}
    }
    </style>"""
    win = (pick-1)%3
    delay = (win-start)%3*3
    for i in range(3):
        opponent = (start+i)%3
        outcome = (pick-opponent)%3
        result = ['Draw','You win','Scout wins'][outcome]
        color = ['#debbff','#75ffdc','#ffadbc'][outcome]
        body += f'<g class="round{" won" if opponent==win else ""}" style="animation-delay:{i*3-9}s">'
        body += label(30,49,'You  /  '+HANDS[pick],'#f8f5ff',31)
        body += label(345,49,'Scout  /  '+HANDS[opponent],'#ffdb8c',31)
        body += label(925,49,result,color,31,'text-anchor="end" font-weight="bold"')+'</g>'
    # Leave the intro visible after the first winning hand.
    body += path('M30 75H930','#563782')
    body += label(30,132,'Waiting for your first win…','#ccb3ff',30)
    lines = []
    for paragraph in about.replace('**','').splitlines():
        lines.extend(wrap(paragraph,57))
    h = 156+len(lines)*39
    body += f'<style>@media(prefers-reduced-motion:no-preference){{.bio{{animation:unlock .25s {delay}s both}}}}</style>'
    body += f'<g class="bio"><rect x="15" y="85" width="925" height="{h-105}" fill="#100923"/>'
    body += label(30,125,'INTRO UNLOCKED','#75ffdc',23,'letter-spacing="3"')
    for i,line in enumerate(lines):
        body += label(30,169+i*39,line,'#f0ecff',30)
    return svg('Rock, paper, scissors · '+HANDS[pick],h,'#100923',body+'</g>')


def availability(goal, hobbies):
    body = '<circle cx="33" cy="39" r="8" fill="#73ffdf"/>'
    y = 48
    for text,color in [(goal,'#81ffe8'),(hobbies,'#e2ceff')]:
        for line in wrap(text,61):
            body += label(58,y,line,color,28)
            y += 40
    return svg('0ff5cr!pt · '+goal,y-5,'#140c2b',body)
