"""Run from any directory with Python 3.10+ and authenticated GitHub CLI."""
import json
from html import escape
import re
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path
from xml.etree import ElementTree
from art import THEMES, hero, metrics

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT/'profile.config.json').read_text(encoding='utf8'))
URL = 'https://github.com/astifo'


def api(*args):
    return json.loads(subprocess.check_output(['gh', 'api', *args], timeout=90))


def collect():
    data = api('users/astifo/repos?per_page=100&type=owner', '--paginate', '--slurp')
    repos = {}
    for page in data:
        for r in page:
            n = r['name']
            if r['fork'] or r['private'] or r['archived'] or n == 'astifo' or n in CFG['hide']:
                continue
            if r['size'] or n in CFG['pin'] or 'featured' in r['topics']:
                repos[n] = r
    newest = sorted(repos, key=lambda n: repos[n]['pushed_at'], reverse=True)
    ranked = sorted(newest, key=lambda n: 'featured' not in repos[n]['topics'])
    if set(CFG['pin']) - repos.keys():
        raise ValueError('Pinned project unavailable or hidden')
    names = list(dict.fromkeys(CFG['pin']+ranked))[:max(3,len(CFG['pin']))]
    if not names:
        raise ValueError('No eligible repositories')
    langs = Counter()
    for n in names:
        measured = api(f'repos/astifo/{n}/languages')
        if not measured and repos[n]['language']:
            raise ValueError('Missing language data for '+n)
        langs.update(measured)
    if not sum(langs.values()):
        raise ValueError('Missing language data')
    stack = {'Code': [n for n,_ in langs.most_common() if n not in ('Makefile','Batchfile','CMake')][:4]}
    if 'graph_conversion' in names and 'JavaScript' in stack['Code'] and set(names)=={'graph_conversion','Malware_Analysis','RoguePlanet'}:
        # JavaScript here includes bundled visualization assets.
        stack['Code'].remove('JavaScript')
    if 'Malware_Analysis' in names:
        req = subprocess.check_output(['gh','api','repos/astifo/Malware_Analysis/contents/requirements.txt',
                                       '-H','Accept: application/vnd.github.raw+json'],timeout=40).decode()
        graph = [v for k,v in [('networkx','NetworkX'),('torch_geometric','PyG'),('pyvis','PyVis')]
                 if re.search('^'+k+r'\b', req, re.M|re.I)]
        if graph:
            stack['Graphs'] = graph
    if 'CMake' in langs:
        stack['Build'] = ['CMake']
    q = 'query {user(login:"astifo"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    weeks = api('graphql','-f','query='+q)['data']['user']['contributionsCollection']['contributionCalendar']['weeks'][-26:]
    if len(weeks)!=26 or not all(w['contributionDays'] for w in weeks):
        raise ValueError('Incomplete calendar')
    return repos, names, newest[0], langs, CFG['stack'] or stack, weeks


def picture(name, alt):
    return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">
  <img src="assets/{name}-light.svg" width="100%" alt="{escape(alt,quote=True)}">
</picture>'''


def readme(theme, repos, names, newest, langs, stack, weeks):
    li = CFG['linkedin']
    def link(n):
        return f"[{CFG['projects'].get(n,{}).get('title',n)}]({URL}/{n})"
    contact = f"[LinkedIn]({li['url']})  ·  [Repositories]({URL}?tab=repositories)"
    for k,v in CFG['links'].items():
        contact += f'  ·  [{k}]({v})'
    intro = picture('hero','Rajesh B · Astifo / 0ff5cr!pt — Hack Never Says Me Bye')
    intro += f"\n\n**{li['headline'] or CFG['role']}**\n\n{contact}"
    intro += '\n\n<!-- Replace when details arrive: manual bio -->\n'+(li['about'] or CFG['about'])
    projects = '## Follow the trace'
    for i,n in enumerate(names,1):
        blurb = CFG['projects'].get(n,{}).get('blurb') or repos[n]['description']
        projects += f'\n\n`0{i}`  **{link(n)}**'
        if blurb:
            projects += '<br>\n'+re.sub(r'[\[\]<>!*_`\\]', '', blurb.replace('\n',' '))
    kit = '## Toolkit\n\n'+'<br>\n'.join('**'+k+'**  '+ ' '.join(f'`{v}`' for v in vs) for k,vs in stack.items())
    if CFG.get('additional_stack') and not CFG['stack']:
        kit += ''.join('<br>\n**'+k+'**  '+' '.join(f'`{v}`' for v in vs) for k,vs in CFG['additional_stack'].items())
    now = CFG['now'] or f"Latest push · {link(newest)} · {repos[newest]['pushed_at'][:10]}"
    if CFG['learning']:
        now += '<br>\nLearning · '+CFG['learning']
    count = sum(d['contributionCount'] for w in weeks for d in w['contributionDays'])
    shares = []
    for n,v in langs.most_common(3):
        pct = 100*v/sum(langs.values())
        shares.append(f'{escape(n)} {pct:.1f}%')
    alt = f'{count} contributions over 26 weeks. More saturated cells indicate more activity.'
    if theme == 'echo':
        alt = f'{count} contributions in 26 weeks. A scout traces the busiest day of each week.'
    caption = '\n\n<sub>The scout follows each week’s busiest day. Gold marks 16+ contributions.</sub>' if theme == 'echo' else ''
    stats = ('## Activity\n\n'+now+'\n\n'+picture('activity',alt)+caption+
             f'\n\n**{count} contributions** · 26 weeks to '+date.fromisoformat(weeks[-1]['contributionDays'][-1]['date']).strftime('%d %b')+
             '<br>\nCode by language · featured projects<br>\n'+' · '.join(shares))
    egg = '''<details>
<summary><code>$ exit</code></summary>

```text
exit: 1 job still running
[1]  0ff5cr!pt   ↻   following the next edge
```

</details>'''
    extra = []
    for source,keys in [(li,['experience','education','skills','certifications','projects']),
                        (CFG,['goal','hobbies','music','games','philosophy','quotes','humor'])]:
        for k in keys:
            if source[k]:
                extra.append(f'**{k.capitalize()}**  {source[k]}')
    sections = {'orbit':[projects,kit,stats,egg], 'shell':[egg,kit,projects,stats],
                'echo':[projects,stats,kit,egg]}[theme]
    if extra:
        sections.append('## Beyond the trace\n\n'+'\n\n'.join(extra))
    sections.append('<!-- LATER:learning,linkedin,personal,links,pins -->\n\n---\n\n**0ff5cr!pt**  /  [LinkedIn]('+li['url']+')')
    return '\n\n'.join([intro]+sections)+'\n'


def main():
    if CFG['theme'] not in THEMES:
        raise ValueError('Unknown theme')
    data = collect()
    outputs = {}
    for theme in THEMES:
        folder = ROOT/'variants'/theme
        outputs[folder/'README.md'] = readme(theme,*data)
        for mode in ['light','dark']:
            dark = mode=='dark'
            outputs[folder/f'assets/hero-{mode}.svg'] = hero(theme,dark)
            outputs[folder/f'assets/activity-{mode}.svg'] = metrics(theme,dark,data[-1])
    selected = ROOT/'variants'/CFG['theme']
    outputs.update({ROOT/file.relative_to(selected): body for file,body in outputs.items() if file.is_relative_to(selected)})
    for file,body in outputs.items():
        if file.suffix=='.svg':
            ElementTree.fromstring(body)
    for file,body in outputs.items():
        file.parent.mkdir(parents=True,exist_ok=True)
        file.write_text(body,encoding='utf8',newline='\n')


if __name__ == '__main__':
    main()
