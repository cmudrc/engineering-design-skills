#!/usr/bin/env python3
"""Check generated pages, internal links, demo coverage, and source downloads."""
import argparse
from html.parser import HTMLParser
from io import BytesIO
import json
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from catalog import load_catalog

ROOT = Path(__file__).resolve().parents[1]
ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
ZIP_FILE_MODE = 0o100644
ALLOWED_LINK_SCHEMES = {'', 'http', 'https', 'mailto', 'codex', 'claude', 'claude-cli'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical_zip(sources):
    """Build the canonical archive bytes expected from the site builder."""
    buffer = BytesIO()
    with ZipFile(buffer, 'w', compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(sources):
            info = ZipInfo(name, ZIP_TIMESTAMP)
            info.create_system = 3
            info.compress_type = ZIP_DEFLATED
            info.external_attr = ZIP_FILE_MODE << 16
            archive.writestr(info, sources[name], compress_type=ZIP_DEFLATED, compresslevel=9)
    return buffer.getvalue()


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.scripts = 0
        self.unsafe_markup = []
        self.exchanges = 0
        self.hidden_exchanges = 0
        self.chat_windows = 0
        self.demo_controls = 0

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                self.links.append(attrs[key])
                scheme = urlsplit(attrs[key]).scheme.lower()
                if scheme not in ALLOWED_LINK_SCHEMES:
                    self.unsafe_markup.append(f'unsafe {key} scheme {scheme!r}')
        if tag == 'script':
            self.scripts += 1
        if tag in {'style', 'iframe', 'object', 'embed'}:
            self.unsafe_markup.append(f'forbidden <{tag}> element')
        for key, _ in attributes:
            if key.lower().startswith('on'):
                self.unsafe_markup.append(f'forbidden {key} attribute')
        if 'data-exchange' in attrs:
            self.exchanges += 1
            self.hidden_exchanges += 'hidden' in attrs
        if attrs.get('class') == 'conversation':
            require(
                attrs.get('role') == 'region' and attrs.get('aria-label'),
                'Chat window needs an accessible name',
            )
            require(attrs.get('tabindex') == '0', 'Chat window must support keyboard scrolling')
            self.chat_windows += 1
        if any(key.startswith('data-demo-') or key == 'data-model-reset' for key in attrs):
            self.demo_controls += 1
        if tag == 'input' and attrs.get('type') == 'range':
            self.demo_controls += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-path', default='/engineering-design-skills')
    parser.add_argument('--output', default='_site')
    args = parser.parse_args()
    output = (ROOT / args.output).resolve()
    base = '/' + args.base_path.strip('/') if args.base_path.strip('/') else ''
    require((output / '.site-output').is_file(), f'Not a generated site directory: {output}')

    pages = {}
    for path in output.rglob('*.html'):
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        page.close()
        require(len(page.ids) == len(set(page.ids)), f'Duplicate IDs in {path}')
        require(page.scripts == 0, f'Expected static pages without JavaScript: {path}')
        require(not page.unsafe_markup, f'Unsafe markup in {path}: {", ".join(page.unsafe_markup)}')
        pages[path] = page
    index = output / 'index.html'
    require(index in pages, 'Missing generated homepage')

    demos = json.loads((ROOT / 'site' / 'demos.json').read_text(encoding='utf-8'))
    require(isinstance(demos, list), 'site/demos.json must be a list')
    catalog = load_catalog()
    require(
        {f'phase-{i}' for i in range(6)} <= set(pages[index].ids),
        'Missing homepage phase groups',
    )
    require(len(pages) == len(demos) + 1, 'Missing or unexpected generated pages')

    for path, page in pages.items():
        for link in page.links:
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc:
                continue
            target = unquote(parsed.path)
            if not target:
                destination = path
            elif target.startswith('/'):
                require(
                    target == base or target.startswith(base + '/'),
                    f'Incorrect base path: {link}',
                )
                destination = output / target[len(base):].lstrip('/')
            else:
                destination = path.parent / target
            if destination.is_dir():
                destination = destination / 'index.html'
            require(destination.exists(), f'{path.relative_to(output)}: broken link {link}')
            require(destination.resolve().is_relative_to(output), f'Link escapes output: {link}')
            if parsed.fragment and destination.suffix == '.html':
                require(parsed.fragment in pages[destination].ids, f'Missing anchor: {link}')

    for demo in demos:
        require(isinstance(demo, dict) and isinstance(demo.get('slug'), str), 'Invalid demo entry')
        slug = demo['slug']
        require(isinstance(demo.get('turns'), list), f'{slug}: demo turns must be a list')
        page_path = output / 'skills' / slug / 'index.html'
        require(page_path in pages, f'Missing generated skill page for {slug}')
        page = pages[page_path]
        require(page.exchanges == len(demo['turns']), f'Demo exchanges missing for {slug}')
        require(page.hidden_exchanges == 0, f'Chat exchanges hidden for {slug}')
        require(page.chat_windows == 1, f'Expected one accessible chat window for {slug}')
        require(page.demo_controls == 0, f'Interactive demo controls remain for {slug}')
        membership = next(
            (entry['phases'] for entry in catalog['skills'] if entry['slug'] == slug),
            None,
        )
        require(membership is not None, f'{slug}: demo is missing from catalog')
        expected = {base + '/#phase-' + str(i) for i in (membership if len(membership) < 6 else [0])}
        require(expected <= set(page.links), f'Missing phase membership links for {slug}')

        install_links = [urlsplit(link) for link in page.links if urlsplit(link).scheme == 'codex']
        require(len(install_links) == 1, f'Expected one Codex install entry for {slug}')
        install_link = install_links[0]
        require(install_link.netloc == 'new' and not install_link.path, f'Invalid Codex route for {slug}')
        params = parse_qs(install_link.query, strict_parsing=True)
        prompt = (
            '$skill-installer Install the skill from '
            f'https://github.com/cmudrc/engineering-design-skills/tree/main/skills/{slug}'
        )
        require(params == {'prompt': [prompt]}, f'Incorrect or extra Codex install parameters for {slug}')

        claude_prompt = (
            f'Install the skill from https://github.com/cmudrc/engineering-design-skills/tree/main/skills/{slug} '
            f'into ~/.claude/skills/{slug} for all my projects, including its assets and references. '
            'Preserve any existing local customizations.'
        )
        for scheme, host, route in [('claude', 'code', '/new'), ('claude-cli', 'open', '')]:
            links = [urlsplit(link) for link in page.links if urlsplit(link).scheme == scheme]
            require(len(links) == 1, f'Expected one {scheme} install entry for {slug}')
            link = links[0]
            require((link.netloc, link.path) == (host, route), f'Invalid {scheme} route for {slug}')
            require(
                parse_qs(link.query, strict_parsing=True) == {'q': [claude_prompt]},
                f'Incorrect {scheme} install request for {slug}',
            )
        require(len(claude_prompt) <= 5000, f'Claude terminal prompt too long for {slug}')
        require(base + f'/downloads/{slug}.zip' in page.links, f'Missing skill ZIP link for {slug}')

        directory = ROOT / 'skills' / slug
        sources = {}
        for source in directory.rglob('*'):
            require(not source.is_symlink(), f'{slug}: source package contains a symlink')
            if source.is_file():
                sources[f'{slug}/{source.relative_to(directory).as_posix()}'] = source.read_bytes()
        sources[f'{slug}/LICENSE'] = (ROOT / 'LICENSE').read_bytes()
        archive_path = output / 'downloads' / f'{slug}.zip'
        require(archive_path.read_bytes() == canonical_zip(sources), f'ZIP is not reproducible for {slug}')
        with ZipFile(archive_path) as archive:
            infos = archive.infolist()
            require([info.filename for info in infos] == sorted(sources), f'ZIP member order differs for {slug}')
            require(archive.testzip() is None, f'ZIP integrity check failed for {slug}')
            for info in infos:
                require(info.date_time == ZIP_TIMESTAMP, f'Unstable ZIP timestamp for {slug}: {info.filename}')
                require(info.create_system == 3, f'Unstable ZIP platform for {slug}: {info.filename}')
                require(info.external_attr >> 16 == ZIP_FILE_MODE, f'Unstable ZIP mode for {slug}: {info.filename}')
                require(info.compress_type == ZIP_DEFLATED, f'Unexpected ZIP compression for {slug}: {info.filename}')
                require(not info.extra and not info.comment, f'Unexpected ZIP metadata for {slug}: {info.filename}')
                require(archive.read(info.filename) == sources[info.filename], f'ZIP differs from source for {slug}')

        for source in directory.rglob('*'):
            if source.is_file():
                download = output / 'downloads' / slug / source.relative_to(directory)
                require(download.read_bytes() == source.read_bytes(), f'Download changed: {download}')
    require(not list((output / 'downloads').rglob('agents')), 'Host-specific configuration in downloads')
    print(
        f'Checked {len(pages)} pages: safe links and markup, complete static accessible chats, '
        'Codex/Claude install requests, and reproducible exact source ZIPs.'
    )


if __name__ == '__main__':
    main()
