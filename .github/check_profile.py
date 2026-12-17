"""Check profile pages from the repository root. Set CHECK_EXTERNAL=true for live links."""

import os
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from markdown_it import MarkdownIt
from PIL import Image


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src'):
                self.urls.add(value)
            elif key == 'srcset':
                self.urls.update(item.split()[0] for item in value.split(','))


profile = Path('profile')
links = Links()
markdown = MarkdownIt()
for page in ('README.md', 'README.ko.md'):
    links.feed(markdown.render((profile / page).read_text(encoding='utf-8')))
links.close()

errors = []
for url in sorted(links.urls):
    target = urlsplit(url)
    if target.scheme == 'mailto':
        if '@' not in target.path:
            errors.append(f'Invalid contact address: {url}')
    elif not target.scheme:
        path = profile / target.path
        if not path.is_file():
            errors.append(f'Missing file: {path}')
        elif path.parent == profile / 'assets':
            with Image.open(path) as image:
                image.load()
    elif target.scheme != 'https':
        errors.append(f'Expected an HTTPS link: {url}')
    elif os.getenv('CHECK_EXTERNAL') == 'true':
        try:
            request = Request(url, headers={
                'User-Agent': 'BitterSecurity-Profile/1.0 (+https://github.com/BitterSecurity/.github)'
            })
            with urlopen(request, timeout=15) as response:
                print(response.status, url)
        except (URLError, TimeoutError) as error:
            # LinkedIn often requires an interactive login even for public profiles.
            if (target.hostname == 'www.linkedin.com' and isinstance(error, HTTPError)
                    and error.code in (403, 429, 999)):
                print(f'::warning::Manual verification needed: {url} ({error})')
            else:
                errors.append(f'{url}: {error}')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'Checked {len(links.urls)} unique references.')
