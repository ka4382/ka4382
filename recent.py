"""Refresh only the public repository list in the profile."""
import json
import re
from pathlib import Path
from urllib.request import urlopen

def render(rows):
    items = []
    for r in rows:
        name = r["name"]
        if (r["fork"] or r["archived"] or r["private"] or name.lower() == "ka4382"
                or not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*", name)):
            continue
        items.append(f'- {r["pushed_at"][:10]} · [`{name}`](https://github.com/ka4382/{name})')
        if len(items) == 3:
            break
    if not items:
        raise ValueError("No public projects found")
    path = Path("README.md")
    before, rest = path.read_text().split("<!-- recent:start -->")
    _, after = rest.split("<!-- recent:end -->")
    path.write_text(before + "<!-- recent:start -->\n" + "\n".join(items) + "\n<!-- recent:end -->" + after)

if __name__ == "__main__":
    with urlopen("https://api.github.com/users/ka4382/repos?per_page=100&sort=pushed", timeout=30) as response:
        render(json.load(response))
