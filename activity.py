"""Build a self-contained flight path from the public GitHub contribution calendar."""
from collections import Counter
from datetime import date
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import urlopen

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
    def handle_starttag(self, tag, pairs):
        a = dict(pairs)
        if tag == "td" and "data-date" in a and "data-level" in a:
            self.days[date.fromisoformat(a["data-date"])] = int(a["data-level"])

def build(html, repos):
    parser = Calendar()
    parser.feed(html)
    days = parser.days
    if len(days) < 360 or not repos:
        raise ValueError("Incomplete data, preserving previous snapshot")
    start, end = min(days), max(days)
    langs = Counter(r['language'] for r in repos if not r['fork'] and r['language'])
    total = int(re.search(r'([0-9,]+)\s+contributions?\s+in the last year',html)[1].replace(',',''))
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 338" width="1100" height="338"><rect width="1100" height="338" rx="20" fill="#0d0e26"/>']
    def label(x,y,txt,size=19,color='#a5a8ce'):
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-family="monospace">{txt}</text>')
    label(40,43,'CONTRIBUTION ORBIT',22,'#84fff1')
    label(767,43,f'{start} — {end}',21)
    for i,(n,desc) in enumerate([(total,'contributions'),(sum(v>0 for v in days.values()),'active days'),(len(repos),'public repos'),(len(langs),'primary languages¹')]):
        label(40+265*i,99,n,42,'#fff')
        label(40+265*i,128,desc,19)
    points=[]
    for day,level in sorted(days.items()):
        col,row = divmod((day-start).days,7)
        x,y = 40+col*19.3,152+row*19
        color = ['#252746','#675cc5','#aa7cff','#fc9ac9','#7affea'][level]
        s.append(f'<rect x="{x:.1f}" y="{y}" width="15" height="15" rx="4" fill="{color}"/>')
        if level:
            points.append(f'{x+7.5:.1f},{y+7.5}')
    label(40,315,'¹ Distinct primary languages across non-fork repositories',16)
    label(912,315,'@ka4382',18,'#84fff1')
    if points:
        path = 'M-20,230 L'+' '.join(points)+' 1140,190'
        s.append(f'<path d="{path}" stroke="#94fff4" stroke-width="1.5" stroke-dasharray="3 5" opacity=".48" fill="none"/>')
        s.append(f'<g><animateMotion dur="22s" repeatCount="indefinite" rotate="auto" path="{path}"/><circle r="22" fill="#7dfff5" opacity=".18"/><path d="M-8 -4 L-29 0 -8 4" fill="#ff9c60"/><path d="M16 0 L-12 -11 -6 0 -12 11Z" fill="white" stroke="#67ffff" stroke-width="2"/></g>')
    s.append('</svg>')
    Path("assets/activity.svg").write_text(''.join(s))

if __name__ == "__main__":
    with urlopen("https://github.com/users/ka4382/contributions", timeout=30) as response:
        html = response.read().decode()
    repos = []
    for page in range(1,101):
        with urlopen(f"https://api.github.com/users/ka4382/repos?per_page=100&page={page}",timeout=30) as response:
            batch = json.load(response)
        repos.extend(batch)
        if len(batch)<100:
            break
    build(html,repos)
    from recent import render
    render(sorted(repos, key=lambda r: r["pushed_at"] or "", reverse=True))
