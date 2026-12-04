#!/usr/bin/env python3
"""Build the static skill library and example chats for GitHub Pages."""
import argparse
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
from urllib.parse import quote
from urllib.parse import urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import markdown

from catalog import load_catalog

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/cmudrc/engineering-design-skills'
BASE = ''
REVISION = ''
ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
ZIP_FILE_MODE = 0o100644


class SafeFragment(HTMLParser):
    """Reject active content and unsafe links in rendered demo fragments."""

    def handle_starttag(self, tag, attrs):
        if tag in {'script', 'style', 'iframe', 'object', 'embed'}:
            raise ValueError(f'demo Markdown produced forbidden <{tag}> markup')
        for key, value in attrs:
            if key.lower().startswith('on'):
                raise ValueError(f'demo Markdown produced forbidden {key} attribute')
            if key in {'href', 'src'} and value:
                scheme = urlsplit(value).scheme.lower()
                if scheme not in {'', 'http', 'https', 'mailto'}:
                    raise ValueError(f'demo Markdown produced unsafe {key} scheme: {scheme}')


def url(path=''):
    return BASE + '/' + path.lstrip('/')


def render(text):
    if not isinstance(text, str):
        raise ValueError('demo Markdown must be text')
    # Escape source HTML before Markdown conversion so authored demos cannot add
    # arbitrary elements or attributes to the published page.
    safe_source = text.replace('&', '&amp;').replace('<', '&lt;')
    result = markdown.markdown(
        safe_source,
        extensions=['tables', 'fenced_code', 'sane_lists'],
    )
    guard = SafeFragment()
    guard.feed(result)
    guard.close()
    return result.replace('<table>', '<div class="table-scroll"><table>').replace('</table>', '</table></div>')


def skill_sources(directory, slug):
    """Return archive members after refusing symlinks in a skill tree."""
    sources = {}
    for source in sorted(directory.rglob('*')):
        if source.is_symlink():
            raise ValueError(f'{slug}: skill packages must not contain symlinks: {source.relative_to(directory)}')
        if source.is_file():
            member = f'{slug}/{source.relative_to(directory).as_posix()}'
            sources[member] = source.read_bytes()
    sources[f'{slug}/LICENSE'] = (ROOT / 'LICENSE').read_bytes()
    return sources


def write_skill_archive(target, sources):
    """Write a byte-reproducible ZIP with stable order and metadata."""
    with ZipFile(target, 'w', compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(sources):
            info = ZipInfo(name, ZIP_TIMESTAMP)
            info.create_system = 3
            info.compress_type = ZIP_DEFLATED
            info.external_attr = ZIP_FILE_MODE << 16
            archive.writestr(info, sources[name], compress_type=ZIP_DEFLATED, compresslevel=9)


def codex_install_url(slug):
    prompt = f'$skill-installer Install the skill from {REPO}/tree/main/skills/{slug}'
    return 'codex://new?prompt=' + quote(prompt, safe='')


def claude_install_url(slug, terminal=False):
    prompt = (f'Install the skill from {REPO}/tree/main/skills/{slug} '
              f'into ~/.claude/skills/{slug} for all my projects, including its assets and references. '
              'Preserve any existing local customizations.')
    route = 'claude-cli://open' if terminal else 'claude://code/new'
    return route + '?q=' + quote(prompt, safe='')


def install_options(slug):
    command = f'npx skills add cmudrc/engineering-design-skills --skill {slug} -a claude-code'
    zip_url = escape(url(f'downloads/{quote(slug, safe="")}.zip'), quote=True)
    return f'''<div class="install-options"><nav class="install-actions" aria-label="Install skill"><a href="{escape(codex_install_url(slug), quote=True)}">Open in Codex ↗</a><a href="{escape(claude_install_url(slug), quote=True)}">Open in Claude Code ↗</a></nav><details><summary>Install help</summary><p>The buttons open prefilled install requests in the desktop apps. Review and send the request to install for your user account, across projects.</p><p>Prefer the terminal? <a href="{escape(claude_install_url(slug, terminal=True), quote=True)}">Open Claude Code in a terminal ↗</a>. If the link does nothing, first send a prompt in an interactive Claude Code session to register its link handler.</p><p>Or run this in your project (requires Node.js 22.20+):</p><pre><code>{escape(command)}</code></pre><p>For another coding agent, omit <code>-a claude-code</code> and choose your agent. The command installs to the current project by default; add <code>-g</code> for all projects.</p><p>Using Claude chat? <a href="{zip_url}" download>Download the skill ZIP</a> and upload it under <a href="https://claude.ai/customize/skills">Customize → Skills</a>, then enable it.</p><p class="install-sources">Installation docs: <a href="https://learn.chatgpt.com/docs/reference/commands">Codex</a> · <a href="https://support.claude.com/en/articles/14729294-open-claude-desktop-with-a-link">Claude Desktop</a> · <a href="https://code.claude.com/docs/en/deep-links">Claude Code terminal</a> · <a href="https://github.com/vercel-labs/skills">Skills CLI</a></p></details></div>'''


def shell(title, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="AI skills for engineering design, with example conversations and reusable resources.">
<link rel="icon" type="image/svg+xml" href="{url('assets/favicon.svg')}">
<link rel="stylesheet" href="{url('assets/style.css')}?v={REVISION}">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header><a href="{url()}">Design Research Collective</a><a href="{REPO}">GitHub ↗</a></header>
{body}
<footer><a href="{REPO}/issues">Planned skills</a><a href="{REPO}/blob/main/LICENSE">MIT license</a></footer>
</body></html>'''


def homepage(skills, catalog):
    phase_sections = []
    for phase in catalog['phases']:
        members = [s for s in catalog['skills'] if s['status']=='draft' and s['slug']!='engineering-design-process' and phase['id'] in s['phases']]
        links = ''.join(f'<li><a href="{url("skills/"+s["slug"]+"/")}">{escape(s["name"])} <span aria-hidden="true">↗</span></a></li>' for s in members)
        if not links:
            links = '<li class="no-draft">No draft method yet.</li>'
        planned = sum(s['status']=='planned' and phase['id'] in s['phases'] for s in catalog['skills'])
        issue_url = REPO+'/issues?q=is%3Aopen%20label%3A%22phase%3A'+str(phase['id'])+'%22'
        phase_sections.append(f'<section class="phase-block" id="phase-{phase["id"]}"><h2><span>Phase {phase["id"]}</span>{escape(phase["name"])}</h2><ul>{links}</ul><a class="planned-link" href="{issue_url}">{planned} planned methods ↗</a></section>')
    body = f'''<main id="main" class="home"><h1>AI Skills for<br>Engineering Design</h1><p class="intro">Ulrich &amp; Eppinger’s six phases. Skills can belong to more than one.</p><a class="process-link" href="{url('skills/engineering-design-process/')}"><span>Engineering design process</span><small>All phases · 0–5</small><b aria-hidden="true">↗</b></a><div class="phase-grid">{''.join(phase_sections)}</div><p class="framework-note">Based on <em>Product Design and Development</em>, 6th edition. <a href="{REPO}/blob/main/docs/skill-catalog.md">Phase mapping ↗</a></p></main>'''
    return shell('AI Skills for Engineering Design', body)


def skillpage(skill, catalog):
    slug = skill['slug']
    directory = ROOT/'skills'/slug
    templates = sorted((directory/'assets').rglob('*.md'))
    if len(templates) != 1 or not templates[0].is_file() or templates[0].is_symlink():
        raise ValueError(f'{slug}: expected exactly one regular Markdown template in assets/')
    template_path = templates[0].relative_to(directory).as_posix()
    template_url = escape(url(f'downloads/{quote(slug, safe="")}/{quote(template_path, safe="/")}'), quote=True)
    membership = next(s['phases'] for s in catalog['skills'] if s['slug']==slug)
    if len(membership)==6:
        phase_links = '<a href="'+url('#phase-0')+'">All phases · 0–5</a>'
    else:
        phase_links = ' '.join(f'<a href="{url("#phase-"+str(i))}" title="{escape(catalog["phases"][i]["name"], quote=True)}" aria-label="Phase {i}: {escape(catalog["phases"][i]["name"], quote=True)}">{i}</a>' for i in membership)
    exchanges = []
    for i, turn in enumerate(skill['turns']):
        exchanges.append(f'''<article class="exchange" data-exchange="{i}"><div class="message user-message"><div class="speaker"><span class="avatar" aria-hidden="true">Y</span><span>You</span></div><div class="bubble"><p>{escape(turn['user'])}</p></div></div><div class="message assistant-message"><div class="speaker"><span class="avatar" aria-hidden="true">AI</span><span>Agent</span></div><div class="bubble prose">{render(turn['assistant'])}</div></div></article>''')
    body = f'''<main id="main" class="skill-page"><a class="back" href="{url()}">← All skills</a><h1>{escape(skill['title'])}</h1><p class="intro">{escape(skill['short'])}</p><div class="phase-membership"><span>Phases</span>{phase_links}</div>{install_options(slug)}<nav class="resources" aria-label="Skill resources"><a href="{REPO}/blob/main/skills/{slug}/SKILL.md">Instructions ↗</a><a href="{template_url}" download>Template ↓</a><a href="{REPO}/blob/main/skills/{slug}/references/worked-example.md">Worked example ↗</a></nav><div class="chat-window"><div class="chat-header"><span class="chat-title"><span class="chat-mark" aria-hidden="true">↳</span> Example chat</span><span>Illustrative · synthetic data</span></div><div class="conversation" role="region" aria-label="Example chat: {escape(skill['title'], quote=True)}" tabindex="0">{''.join(exchanges)}</div></div></main>'''
    return shell(skill['title']+' · AI Skills for Engineering Design', body)


def main():
    global BASE, REVISION
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-path', default='/engineering-design-skills')
    parser.add_argument('--output', default='_site')
    args=parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9/_-]*', args.base_path):
        parser.error('base path must contain URL path characters only')
    BASE='/' + args.base_path.strip('/') if args.base_path.strip('/') else ''
    output=(ROOT/args.output).resolve()
    if output == ROOT or not output.is_relative_to(ROOT):
        parser.error('output must be a generated subdirectory of the repository')
    if output.exists():
        if not (output/'.site-output').is_file():
            parser.error('refusing to replace an unmarked output directory')
        shutil.rmtree(output)
    output.mkdir(parents=True)
    (output/'.site-output').write_text('Generated by scripts/build_site.py\n', encoding='utf-8')
    (output/'.nojekyll').touch()
    skills=json.loads((ROOT/'site/demos.json').read_text(encoding='utf-8'))
    if not isinstance(skills, list) or any(not isinstance(skill, dict) or not isinstance(skill.get('slug'), str) for skill in skills):
        raise ValueError('site/demos.json must be a list of demo objects with string slugs')
    catalog=load_catalog()
    actual={p.parent.name for p in (ROOT/'skills').glob('*/SKILL.md')}
    if {s['slug'] for s in skills} != actual or len(skills) != len(actual):
        raise ValueError('Each implemented skill must have exactly one demo')
    REVISION=hashlib.sha256((ROOT/'site/style.css').read_bytes()).hexdigest()[:12]
    assets=output/'assets'
    assets.mkdir()
    for filename in ['style.css','favicon.svg']:
        shutil.copyfile(ROOT/'site'/filename, assets/filename)
    (output/'index.html').write_text(homepage(skills, catalog),encoding='utf-8')
    for skill in skills:
        slug=skill['slug']
        if not skill['turns'] or any(not t.get('user') or not t.get('assistant') for t in skill['turns']):
            raise ValueError(f'{slug}: demo exchanges need both roles')
        page=output/'skills'/slug
        page.mkdir(parents=True)
        (page/'index.html').write_text(skillpage(skill,catalog),encoding='utf-8')
        directory = ROOT/'skills'/slug
        sources = skill_sources(directory, slug)
        shutil.copytree(directory, output/'downloads'/slug)
        write_skill_archive(output/'downloads'/f'{slug}.zip', sources)
    print(f'Built {len(skills)+1} static pages with {sum(len(s["turns"]) for s in skills)} chat exchanges at {output}.')


if __name__ == '__main__':
    main()
