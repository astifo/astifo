"""Run from any directory with Python 3.10+ and authenticated GitHub CLI."""
import json
from html import escape
import re
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path
from xml.etree import ElementTree
from art import THEMES, hero, metrics, arsenal, contact_icon, signoff, scanner, streaks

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
    weeks = api('graphql','-f','query='+q)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    if sum(len(w["contributionDays"]) for w in weeks)<365 or not all(w['contributionDays'] for w in weeks):
        raise ValueError('Incomplete calendar')
    stack.update(CFG.get('additional_stack',{}))
    return repos, names, newest[0], langs, CFG['stack'] or stack, weeks


def picture(name, alt):
    return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg?v=2">
  <img src="assets/{name}-light.svg?v=2" width="100%" alt="{escape(alt,quote=True)}">
</picture>'''


def readme(theme, repos, names, newest, langs, stack, weeks):
    li = CFG['linkedin']
    def link(n):
        return f"[{CFG['projects'].get(n,{}).get('title',n)}]({URL}/{n})"
    hero_image = picture('hero','Rajesh B · Astifo — Hack Never Says Me Bye. Open terminal.')
    roles = '\n  - '.join((li['headline'] or CFG['role']).split(' · '))
    intro = f'''<details>
<summary>{hero_image}</summary>

```yaml
0ff5cr!pt@astifo:~$ whoami

name      : Rajesh B
alias     : Astifo
role      :
  - {roles}
studying  : B.Tech CSE (Cybersecurity)
campus    : VIT Chennai
focus     :
  - Digital forensics & network defense
  - Windows telemetry & malware analysis
  - Graph neural networks
project   : {CFG['projects'].get(names[0],{}).get('title',names[0])}
offscreen : Editing & digital design
motto     : "Hack Never Says Me Bye"
```

**`$ ls projects/`** &nbsp; {" · ".join(link(n) for n in names)}

```console
0ff5cr!pt@astifo:~$ exit
Logged out. Scout still on patrol.
```

<sub>Click the banner again to close the terminal.</sub>

</details>

<p align="center">
  <strong>{escape(li['headline'] or CFG['role'])}</strong>
</p>

<p align="center">
  <a href="{escape(li['url'])}"><img src="assets/linkedin.svg?v=2" height="40" alt="LinkedIn" title="LinkedIn" align="middle"></a>
  &nbsp;
  <a href="mailto:{escape(CFG['email'])}"><img src="assets/email.svg?v=2" height="40" alt="Email Rajesh" title="{escape(CFG['email'])}" align="middle"></a>
  &nbsp;
  <a href="{URL}"><img src="assets/scanner.svg?v=2" height="28" alt="" align="middle"><img src="https://komarev.com/ghpvc/?username=astifo&amp;color=7844cc&amp;style=for-the-badge&amp;label=PROFILE+VIEWS" height="28" alt="Profile views" align="middle"></a>
</p>'''
    if CFG['links']:
        intro += '\n\n'+' · '.join(f'[{k}]({v})' for k,v in CFG['links'].items())
    intro += f'''

### 🎮 &nbsp; Unlock my intro

The scout found one broken pattern. **Open the odd row.**

<details>
<summary><code>01 ▸  ◆ ◇ ◆ ◇ ◆ ◇</code></summary>

`↻` Still alternating. Try another row.

</details>
<details>
<summary><code>02 ▸  ◆ ◇ ◆ ◆ ◇ ◆</code></summary>

`✓ ACCESS GRANTED`

{li['about'] or CFG['about']}

</details>
<details>
<summary><code>03 ▸  ◇ ◆ ◇ ◆ ◇ ◆</code></summary>

`↻` This one alternates too. Look for two filled diamonds together.

</details>'''
    if CFG['now'] or CFG['learning']:
        intro += '\n\n'+' · '.join(filter(None,[CFG['now'],CFG['learning']]))
    projects = '## 🛰️ &nbsp; Follow the trace'
    for i,n in enumerate(names,1):
        blurb = CFG['projects'].get(n,{}).get('blurb') or repos[n]['description']
        projects += f'\n\n`0{i}`  **{link(n)}**'
        if blurb:
            projects += '<br>\n'+re.sub(r'[\[\]<>!*_`\\]', '', blurb.replace('\n',' '))
    kit = ('## ⚡ &nbsp; Astifo’s Workbench\n\n<details>\n<summary>'+
           picture('tools','Open the workbench · '+', '.join(v for vs in stack.values() for v in vs))+
           '</summary>\n\n'+'<br>\n'.join('**'+group+'** · '+', '.join(values) for group,values in stack.items())+
           '\n\n**See it in use** · ' + ' · '.join(link(n) for n in names) + '\n\n</details>')
    current,best,active = streaks(weeks)
    alt = f'Last 365 days · Current streak {current} days · Best streak {best} days · {active} active days'
    stats = '## 🟣 &nbsp; Activity\n\n'+picture('activity',alt)
    if theme == 'echo':
        stats = ('## 🟣 &nbsp; Activity\n\n<p><a href="https://astifo.github.io/astifo/">'+picture('activity',alt)+
                 '</a></p>\n\n[Play chase ↗](https://astifo.github.io/astifo/) · Move your pointer or drag across the grid.')
    if theme != 'echo':
        stats += '\n\n'+alt
    sections = [intro,projects,stats,kit]
    extra = []
    for source,keys in [(li,['experience','education','skills','certifications','projects']),
                        (CFG,['goal','hobbies','music','games','philosophy','quotes','humor'])]:
        for k in keys:
            if source[k]:
                extra.append(source[k] if k in ('goal','hobbies') else f'**{k.capitalize()}**  {source[k]}')
    if extra:
        sections.append('## 🌙 &nbsp; Off script\n\n'+'\n\n'.join(extra))
    sections.append('<!-- LATER:learning,linkedin,personal,links,pins -->\n\n---\n\n<p align="center"><a href="https://github.com/astifo"><img src="assets/signoff.svg?v=2" width="260" alt="Made with 🤍 by Astifo"></a></p>')
    return '\n\n'.join(sections)+'\n'


def main():
    if CFG['theme'] not in THEMES:
        raise ValueError('Unknown theme')
    data = collect()
    icons = json.loads((ROOT/'scripts/icons.json').read_text())
    outputs = {}
    for theme in THEMES:
        folder = ROOT/'variants'/theme
        outputs[folder/'README.md'] = readme(theme,*data)
        outputs[folder/'assets/linkedin.svg'] = contact_icon('LinkedIn')
        outputs[folder/'assets/email.svg'] = contact_icon('Email')
        outputs[folder/'assets/signoff.svg'] = signoff()
        outputs[folder/'assets/scanner.svg'] = scanner()
        for mode in ['light','dark']:
            dark = mode=='dark'
            outputs[folder/f'assets/tools-{mode}.svg'] = arsenal(data[4],icons,dark)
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
