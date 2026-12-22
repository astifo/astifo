"""Run from any directory with Python 3.10+ and authenticated GitHub CLI."""
import json
import hashlib
import os
from html import escape
import re
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path
from xml.etree import ElementTree
from art import THEMES, hero, metrics, arsenal, contact_icon, signoff, scanner, streaks, terminal, HANDS, match, availability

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
            if r.get('is_template') or r.get('visibility') != 'public' or r['fork'] or r['private'] or r['archived'] or n == 'astifo' or n in CFG['hide']:
                continue
            if r['language'] or (r['size'] and n in CFG['projects']) or n in CFG['pin'] or 'featured' in r['topics']:
                repos[n] = r
    newest = sorted(repos, key=lambda n: repos[n]['pushed_at'], reverse=True)
    ranked = sorted(newest, key=lambda n: 'featured' not in repos[n]['topics'])
    if set(CFG['pin']) - repos.keys():
        raise ValueError('Pinned project unavailable or hidden')
    names = list(dict.fromkeys(CFG['pin']+ranked))[:max(3,len(CFG['pin']))]
    if not names:
        raise ValueError('No eligible repositories')
    langs = Counter()
    for n in repos:
        measured = api(f'repos/astifo/{n}/languages')
        if not measured and repos[n]['language']:
            raise ValueError('Missing language data for '+n)
        langs.update(measured)
    if not sum(langs.values()):
        raise ValueError('Missing language data')
    stack = {'Code': [n for n,_ in langs.most_common() if n not in ('Makefile','Batchfile','CMake')][:4]}
    if 'graph_conversion' in repos and 'JavaScript' in stack['Code'] and set(repos)=={'graph_conversion','Malware_Analysis','RoguePlanet'}:
        # JavaScript here includes bundled visualization assets.
        stack['Code'].remove('JavaScript')
    if 'Malware_Analysis' in repos and any(f['name']=='requirements.txt' for f in api('repos/astifo/Malware_Analysis/contents')):
        req = subprocess.check_output(['gh','api','repos/astifo/Malware_Analysis/contents/requirements.txt',
                                       '-H','Accept: application/vnd.github.raw+json'],timeout=40).decode()
        graph = [v for k,v in [('networkx','NetworkX'),('torch_geometric','PyG'),('pyvis','PyVis')]
                 if re.search('^'+k+r'\b', req, re.M|re.I)]
        if graph:
            stack['Graphs'] = graph
    if 'CMake' in langs:
        stack['Build'] = ['CMake']
    q = 'query {user(login:"astifo"){contributionsCollection{contributionCalendar{weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}'
    weeks = api('graphql','-f','query='+q)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    if sum(len(w["contributionDays"]) for w in weeks)<365 or not all(w['contributionDays'] for w in weeks):
        raise ValueError('Incomplete calendar')
    days = [day for week in weeks for day in week['contributionDays']]
    dates = [date.fromisoformat(d['date']).toordinal() for d in days]
    if dates != list(range(dates[0], dates[-1]+1)):
        raise ValueError('Calendar has missing or duplicate days')
    for group, tools in CFG.get('additional_stack', {}).items():
        stack[group] = list(dict.fromkeys(stack.get(group, []) + tools))
    return repos, names, newest[0], langs, CFG['stack'] or stack, weeks


LIVE = 'https://astifo-profile-images.astifohub.workers.dev/'


def picture(name, alt):
    if name in ('activity', 'tools', 'trace'):
        label = {
            'activity': 'GitHub contribution calendar · Current streak, best streak and active days over the last 365 days',
            'tools': 'Open the workbench · Languages and tools from public projects',
            'trace': 'Current project highlights · Browse all repositories',
        }[name]
        return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{LIVE}{name}-dark.svg">
  <img src="{LIVE}{name}-light.svg" width="100%" alt="{label}">
</picture>'''
    return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg?v=5">
  <img src="assets/{name}-light.svg?v=5" width="100%" alt="{escape(alt,quote=True)}">
</picture>'''


def readme(theme, repos, names, newest, langs, stack, weeks):
    li = CFG['linkedin']
    def link(n):
        return f"[{CFG['projects'].get(n,{}).get('title',n)}]({URL}/{n})"
    hero_image = picture('hero','Rajesh B · Astifo — Hack Never Says Me Bye. Jack in to view the terminal.')
    intro = f'''<details>
<summary>{hero_image}</summary>

<img width="100%" src="assets/terminal.svg?v=5" alt="0ff5cr!pt:~$ whoami · Rajesh B, Astifo · {escape(li['headline'] or CFG['role'])} · B.Tech CSE (Cybersecurity), VIT Chennai · Digital forensics, Windows telemetry and graph neural networks · 0ff5cr!pt:~$ exit · Logged out. Scout still on patrol.">

<sub>Click the banner again to close the terminal.</sub>

</details>

<p align="center">
  <strong>{escape(li['headline'] or CFG['role'])}</strong>
</p>

<p align="center">
  <a href="{escape(li['url'])}"><img src="assets/linkedin.svg?v=5" height="40" alt="LinkedIn" title="LinkedIn" align="middle"></a>
  &nbsp;
  <a href="mailto:{escape(CFG['email'])}"><img src="assets/email.svg?v=5" height="40" alt="Email Rajesh" title="{escape(CFG['email'])}" align="middle"></a>
  &nbsp;
  <a href="{URL}"><img src="assets/scanner.svg?v=5" height="28" alt="" align="middle"><img src="https://komarev.com/ghpvc/?username=astifo&amp;color=7844cc&amp;style=for-the-badge&amp;label=PROFILE+VIEWS" height="28" alt="Profile views" align="middle"></a>
</p>'''
    if CFG['links']:
        intro += '\n\n'+' · '.join(f'[{k}]({v})' for k,v in CFG['links'].items())
    scout = date.fromisoformat(weeks[-1]['contributionDays'][-1]['date']).toordinal()%3
    signs = ('✊','✋','✌️')
    intro += (f'\n\n### 🎮 &nbsp; Unlock my intro\n\nThe scout picked **{signs[scout]} {HANDS[scout]}**. '
              'Choose the hand that beats it to unlock my intro.')
    for i,hand in enumerate(HANDS):
        if i == (scout+1)%3:
            alt = escape((li['about'] or CFG['about']).replace('**','').replace('\n',' '))
            result = f'<img src="assets/{hand.lower()}.svg?v=6" width="100%" alt="You win! {alt}">'
        elif i == scout:
            result = 'A tie. Try another hand.'
        else:
            result = f'{HANDS[scout]} beats {hand.lower()}. Try again.'
        intro += f'\n\n<details>\n<summary>{signs[i]} &nbsp; {hand}</summary>\n\n{result}\n\n</details>'
    intro += '\n\n[Shuffle the scout’s hand ↗](https://astifo.github.io/astifo/intro.html)'
    if CFG['now'] or CFG['learning']:
        intro += '\n\n'+' · '.join(filter(None,[CFG['now'],CFG['learning']]))
    projects = '## 🛰️ &nbsp; Follow the trace'
    projects += f'\n\n<a href="{URL}?tab=repositories">' + picture('trace', '') + '</a>'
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
    alt = f'GitHub calendar through {weeks[-1]["contributionDays"][-1]["date"]} · Last 365 days · Current streak {current} days · Best streak {best} days · {active} active days'
    stats = '## 🟣 &nbsp; Activity\n\n'+picture('activity',alt)
    if theme != 'echo':
        stats += '\n\n'+alt
    sections = [intro,projects,stats,kit]
    extra = []
    if CFG['goal'] or CFG['hobbies']:
        alt = escape(CFG['goal']+' '+CFG['hobbies'])
        extra.append(f'<img src="assets/status.svg?v=6" width="100%" alt="{alt}">')
    for source,keys in [(li,['experience','education','skills','certifications','projects']),
                        (CFG,['music','games','philosophy','quotes','humor'])]:
        for k in keys:
            if source[k]:
                extra.append(f'**{k.capitalize()}**  {source[k]}')
    if extra:
        sections.append('## 🌙 &nbsp; 0ff5cr!pt\n\n'+'\n\n'.join(extra))
    sections.append('<!-- LATER:learning,linkedin,personal,links,pins -->\n\n---\n\n<p align="center"><a href="https://github.com/astifo"><img src="assets/signoff.svg?v=5" width="300" alt="Made with 🤍 by Astifo"></a></p>')
    return '\n\n'.join(sections)+'\n'


def verify_calendar(svg, days):
    cells = ElementTree.fromstring(svg).findall('.//{*}rect/{*}title')
    expected = [f"{day['date']} \u00b7 {day['contributionCount']}" for day in days]
    if [cell.text for cell in cells] != expected:
        raise ValueError('Rendered calendar differs from GitHub contribution data')


def main():
    if CFG['theme'] not in THEMES:
        raise ValueError('Unknown theme')
    data = collect()
    icons = json.loads((ROOT/'scripts/icons.json').read_text())
    outputs = {}
    for theme in THEMES:
        folder = ROOT/'variants'/theme
        outputs[folder/'README.md'] = readme(theme,*data)
        first = data[1][0]
        project = CFG['projects'].get(first,{}).get('title',first)
        outputs[folder/'assets/terminal.svg'] = terminal(CFG['linkedin']['headline'] or CFG['role'], project)
        for i,hand in enumerate(HANDS):
            outputs[folder/f'assets/{hand.lower()}.svg'] = match(i,CFG['linkedin']['about'] or CFG['about'])
        outputs[folder/'assets/status.svg'] = availability(CFG['goal'],CFG['hobbies'])
        outputs[folder/'assets/linkedin.svg'] = contact_icon('LinkedIn')
        outputs[folder/'assets/email.svg'] = contact_icon('Email')
        outputs[folder/'assets/signoff.svg'] = signoff()
        outputs[folder/'assets/scanner.svg'] = scanner()
        for mode in ['light','dark']:
            dark = mode=='dark'
            outputs[folder/f'assets/tools-{mode}.svg'] = arsenal(data[4],icons,dark)
            outputs[folder/f'assets/hero-{mode}.svg'] = hero(theme,dark)
            outputs[folder/f'assets/activity-{mode}.svg'] = metrics(theme,dark,data[-1])
        # Version the changing images so cached README links track the rendered data.
        for asset in ('hero', 'activity', 'tools', 'terminal', 'status', 'rock', 'paper', 'scissors'):
            variants = [asset+'-dark', asset+'-light'] if asset in ('hero','activity','tools') else [asset]
            content = ''.join(outputs[folder/f'assets/{key}.svg'] for key in variants)
            version = hashlib.sha256(content.encode()).hexdigest()[:12]
            for key in variants:
                outputs[folder/'README.md'] = re.sub(
                    rf'(assets/{key}\.svg\?v=)[a-f0-9]+', lambda m:m[1]+version,
                    outputs[folder/'README.md'])
    selected = ROOT/'variants'/CFG['theme']
    outputs.update({ROOT/file.relative_to(selected): body for file,body in outputs.items() if file.is_relative_to(selected)})
    for file,body in outputs.items():
        if file.suffix=='.svg':
            ElementTree.fromstring(body)
    days = [d for w in data[-1] for d in w['contributionDays']]
    for mode in ('dark', 'light'):
        verify_calendar(outputs[ROOT/f'assets/activity-{mode}.svg'], days)
    total = sum(d['contributionCount'] for d in days)
    summary = f"Verified both calendars: {len(days)} days through {days[-1]['date']}, {total} contributions."
    print(summary)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf8') as log:
            print(summary, file=log)
    for file,body in outputs.items():
        file.parent.mkdir(parents=True,exist_ok=True)
        file.write_text(body,encoding='utf8',newline='\n')


if __name__ == '__main__':
    main()
