"""Read-only availability and freshness checks for the six public SVGs."""
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from build import LIVE


def check(name):
    url = LIVE + name + '.svg'
    request = Request(url, headers={'User-Agent': 'Astifo-Profile-Check/1.0'})
    with urlopen(request, timeout=18) as response:
        if response.url != url or response.headers.get_content_type() != 'image/svg+xml':
            raise ValueError('Unexpected image response for ' + name)
        stamp = response.headers['X-Profile-Updated']
        if not stamp or stamp == 'snapshot':
            raise ValueError('Live data unavailable for ' + name)
        updated = datetime.fromisoformat(stamp.replace('Z', '+00:00'))
        age = datetime.now(timezone.utc) - updated
        if not timedelta(minutes=-2) <= age <= timedelta(hours=2):
            raise ValueError('Check refresh time for ' + name)
        svg = ElementTree.fromstring(response.read(512_000))
    if svg.tag != '{http://www.w3.org/2000/svg}svg' or svg.findall('.//{*}script'):
        raise ValueError('Unexpected SVG for ' + name)
    if name.startswith('activity') and len(svg.findall('.//{*}rect/{*}title')) < 365:
        raise ValueError('Incomplete calendar')
    print(name, stamp)


if __name__ == '__main__':
    for kind in ('activity', 'tools', 'trace'):
        for mode in ('dark', 'light'):
            check(kind + '-' + mode)
