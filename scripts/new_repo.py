"""Initialize new Astifo repositories with local, reviewed starter files."""
import argparse
import base64
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / 'reference/repository-baseline.json'
START = ROOT / 'starter'
OWNER = 'astifo'


def api(path, payload=None, *args):
    cmd = ['gh', 'api', '--hostname', 'github.com', path, *args]
    if payload is not None:
        cmd.extend(['--input', '-'])
    result = subprocess.run(cmd, input=json.dumps(payload).encode() if payload else None,
                            capture_output=True, timeout=90, check=True)
    return json.loads(result.stdout)


def encode(data):
    return base64.b64encode(data).decode()


def render(name, original, rules, has_agents):
    template = (START / 'banner.svg').read_text(encoding='utf8')
    if len(name) > 12:
        template = template.replace('font-size="87"', 'font-size="76" textLength="665" lengthAdjust="spacingAndGlyphs"')
    banner = template.replace('{{name}}', escape(name)).replace('{{subtitle}}', 'Built by Astifo')
    ElementTree.fromstring(banner)
    doc = (START / 'README.md').read_text(encoding='utf8').replace('{{name}}', name)
    if original.strip():
        doc = doc.replace('# ' + name + '\n', original.rstrip() + '\n', 1)
    files = {'README.md': doc.encode(), '.github/astifo/banner.svg': banner.encode(),
             '.github/astifo/signoff.svg': (ROOT / 'assets/signoff.svg').read_bytes()}
    if not has_agents:
        files['AGENTS.md'] = (START / 'AGENTS.md').read_bytes()
    ignore = (START / '.gitignore').read_text(encoding='utf8')
    if ignore not in rules:
        files['.gitignore'] = (rules.rstrip() + ('\n\n' if rules else '') + ignore).encode()
    return files


def install(repo):
    name = repo['name']
    if not re.fullmatch(r'[A-Za-z0-9_.-]+', name) or name in ('.', '..', '.github', OWNER):
        raise ValueError('reserved name')
    path = 'repos/' + OWNER + '/' + name
    live = api(path)
    if live['id'] != repo['id'] or live['full_name'] != OWNER + '/' + name or excluded(live):
        raise ValueError('repository changed')
    branch = live['default_branch']
    query = 'query($name:String!){repository(owner:"astifo",name:$name){isEmpty}}'
    if api('graphql', {'query': query, 'variables': {'name': name}})['data']['repository']['isEmpty']:
        api(path + '/contents/AGENTS.md', {'message': 'Add project agent guidance',
            'content': encode((START / 'AGENTS.md').read_bytes())}, '--method', 'PUT')
    from urllib.parse import quote
    head = api(path + '/commits/' + quote(branch, safe=''))['sha']
    tree = api(path + '/git/trees/' + head + '?recursive=1')
    if tree['truncated']:
        raise ValueError('tree too large')
    entries = {f['path']: f for f in tree['tree']}
    for key in entries:
        low = key.lower()
        if low.startswith('.github/astifo/') or re.fullmatch(r'(?:(?:docs|\.github)/)?readme(?:\..+)?', low) and key != 'README.md':
            raise ValueError('existing artwork or alternate README')
        if low in ('agents.md', '.gitignore', '.github') and key not in ('AGENTS.md', '.gitignore', '.github'):
            raise ValueError('case conflict')
    def read(key):
        f = entries.get(key)
        if not f:
            return ''
        if f['mode'] != '100644' or f['size'] > 250000:
            raise ValueError('nonstandard file')
        blob = api(path + '/git/blobs/' + f['sha'])
        return base64.b64decode(blob['content']).decode('utf8')
    md = read('README.md')
    if re.search(r'(?i)made with|\.github/astifo|\A(?:---|\+\+\+)', md):
        raise ValueError('existing branding or front matter')
    files = render(name, md, read('.gitignore'), 'AGENTS.md' in entries)
    change = {'branch': {'repositoryNameWithOwner': OWNER + '/' + name, 'branchName': branch},
              'expectedHeadOid': head, 'message': {'headline': 'Add Astifo project starter'},
              'fileChanges': {'additions': [{'path': k, 'contents': encode(v)} for k,v in files.items()]}}
    query = 'mutation($input:CreateCommitOnBranchInput!){createCommitOnBranch(input:$input){commit{oid}}}'
    return api('graphql', {'query': query, 'variables': {'input': change}})['data']['createCommitOnBranch']['commit']['oid']


def excluded(r):
    return r['fork'] or r['archived'] or r['disabled'] or r['is_template'] or r.get('mirror_url')


def save(state):
    STATE.parent.mkdir(exist_ok=True)
    temp = STATE.with_suffix('.tmp')
    temp.write_text(json.dumps(state, indent=2), encoding='utf8')
    temp.replace(STATE)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['baseline', 'preview', 'apply'])
    mode = parser.parse_args().mode
    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    if api('user')['login'] != OWNER:
        raise SystemExit('Wrong GitHub account')
    pages = api('user/repos?affiliation=owner&per_page=100', None, '--paginate', '--slurp')
    repos = [r for page in pages for r in page if r['owner']['login'] == OWNER]
    if mode == 'baseline':
        if STATE.exists() or not repos:
            raise SystemExit('Refusing to reset baseline')
        save({'start': now, 'ids': [r['id'] for r in repos]})
        print('Recorded', len(repos), 'repositories')
        return
    state = json.loads(STATE.read_text(encoding='utf8'))
    failed = False
    for repo in repos:
        if repo['id'] in state['ids'] or repo['created_at'] < state['start'] or excluded(repo):
            continue
        print(repo['name'])
        if mode == 'apply':
            try:
                print(install(repo))
                state['ids'].append(repo['id'])
                save(state)
            except (ValueError, KeyError, subprocess.SubprocessError) as error:
                print('Review required', type(error).__name__)
                failed = True
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
