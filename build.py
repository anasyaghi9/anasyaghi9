import json, base64, html
from urllib.parse import quote

# White SVG icons for the link badges (LinkedIn is no longer in Simple Icons, so all are embedded).
_ICONS = {
    'website': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg>',
    'linkedin': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="white"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.064 2.064 0 1 1 0-4.128 2.064 2.064 0 0 1 0 4.128zM7.119 20.452H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>',
    'github': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="white"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>',
}
_COLORS = {'website': '0ea5e9', 'linkedin': '0A66C2', 'github': '24292f'}


def badge(label):
    key = label.lower()
    url = f'https://img.shields.io/badge/{quote(label)}-{_COLORS.get(key, "555555")}?style=for-the-badge'
    if key in _ICONS:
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
