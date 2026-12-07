import json, base64, html
from urllib.parse import quote

# Short white SVG icons for badges that Simple Icons lacks (GitHub's image proxy rejects very long URLs).
_ICONS = {
    'website': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg>',
    'linkedin': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="white"><path d="M4 9h3v11H4zM5.5 3.5a1.75 1.75 0 1 1 0 3.5 1.75 1.75 0 0 1 0-3.5zM9 9h3v1.6c.5-.9 1.7-1.8 3.4-1.8 3.4 0 4.1 2.2 4.1 5.1V20h-3v-5.4c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V20H9z"/></svg>',
}
_COLORS = {'website': '0ea5e9', 'linkedin': '0A66C2', 'github': '24292f'}


def badge(label):
    key = label.lower()
    url = f'https://img.shields.io/badge/{quote(label)}-{_COLORS.get(key, "555555")}?style=for-the-badge'
    if key == 'github':
        url += '&logo=github&logoColor=white'
    elif key in _ICONS:
        logo = 'data:image/svg+xml;base64,' + base64.b64encode(_ICONS[key].encode()).decode()
        url += '&logo=' + quote(logo, safe='')
    return url


P = json.load(open('profile.json', encoding='utf-8'))
e = html.escape
card = [(k, v) for k, v in P.get('card', []) if v.strip()]
b64 = base64.b64encode(open('photo.png', 'rb').read()).decode()
rows = ''
y = 106
for k, v in card:
    rows += f'<text x="390" y="{y}" class="m k">{e(k)}</text><text x="525" y="{y}" class="m v">{e(v)}</text><line x1="390" y1="{y+8}" x2="952" y2="{y+8}" stroke="#22303f" stroke-dasharray="1 3"/>\n'
    y += 27
h = max(460, y + 40)
gh = P.get('github', '').strip()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}">
<style>.m{{font-family:'JetBrains Mono',Consolas,monospace}}.k{{font-size:13px;fill:#7d8590}}.v{{font-size:13px;fill:#e6edf3;font-weight:600}}.t{{font-size:11px;fill:#3fb6d8;letter-spacing:2px}}</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b69cff" stop-opacity=".35"/><stop offset="1" stop-color="#3fb6d8" stop-opacity=".05"/></linearGradient>
<clipPath id="c"><rect x="48" y="84" width="300" height="{h-120}" rx="8"/></clipPath></defs>
<rect x="8" y="8" width="984" height="{h-16}" rx="10" fill="#0d1117" stroke="#22303f"/>
<circle cx="30" cy="28" r="5" fill="#ff5f57"/><circle cx="46" cy="28" r="5" fill="#febc2e"/><circle cx="62" cy="28" r="5" fill="#28c840"/>
<text x="500" y="32" text-anchor="middle" class="m" font-size="11" fill="#7d8590">profile.sh{' @'+e(gh) if gh else ''}</text>
<line x1="8" y1="46" x2="992" y2="46" stroke="#22303f"/>
<text x="48" y="72" class="m t">VISUAL.MAP</text>
<rect x="48" y="84" width="300" height="{h-120}" rx="8" fill="url(#g)" stroke="#22303f"/>
<image href="data:image/png;base64,{b64}" x="48" y="84" width="300" height="{h-120}" preserveAspectRatio="xMidYMax slice" clip-path="url(#c)"/>
<text x="390" y="72" class="m t">SYSTEM.INFO</text>
<text x="390" y="{y-6 if False else 0}" opacity="0"></text>
{rows}</svg>'''
import os; os.makedirs('assets', exist_ok=True)
open('assets/profile-card.svg', 'w', encoding='utf-8').write(svg)

o = ['<p align="center">\n  <img src="./assets/profile-card.svg" width="100%" alt="' + e(P['name']) + '">\n</p>\n']
if P.get('tagline'): o.append(f'<h3 align="center">{e(P["tagline"])}</h3>\n')
links = {k: v for k, v in P.get('links', {}).items() if v.strip()}
if links:
    o.append('<p align="center">\n' + '\n'.join(f'  <a href="{v}"><img src="{badge(k)}" alt="{k}"></a>' for k, v in links.items()) + '\n</p>\n')
o.append('---\n')
if P.get('about'):
    o.append('### `$ whoami`\n\n' + '\n'.join('- ' + a for a in P['about']) + '\n')
stack = {k: v for k, v in P.get('stack', {}).items() if v}
if stack:
    o.append('### `$ ls ~/stack`\n\n| Area | Tools |\n|---|---|\n' + '\n'.join(f'| **{k}** | {" · ".join(v)} |' for k, v in stack.items()) + '\n')
if P.get('spoken'):
    o.append('### `$ ls ~/languages`\n\n' + '\n'.join('- ' + a for a in P['spoken']) + '\n')
pr = [p for p in P.get('projects', []) if p.get('name')]
if pr:
    o.append('### `$ ls ~/projects`\n\n| Project | What it is | Stack |\n|---|---|---|\n' + '\n'.join(
        f'| {"[%s](%s)" % (p["name"], p["url"]) if p.get("url") else p["name"]} | {p.get("desc","")} | {p.get("stack","")} |' for p in pr) + '\n')
if P.get('show_streak') and gh:
    o.append(f'<p align="center">\n  <img src="https://streak-stats.demolab.com?user={gh}&theme=tokyonight&hide_border=true&background=0d1117" alt="streak">\n</p>\n')
if P.get('footer'):
    o.append('---\n\n<p align="center">\n  <i>' + e(P['footer']) + '</i>\n</p>\n')
open('README.md', 'w', encoding='utf-8').write('\n'.join(o))
print('built')
