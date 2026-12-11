#!/usr/bin/env python3
"""Apply site.config.json origin across the files a domain cutover must flip.

One-line switch, when Luke ports the site to latinlink.com:

    Set "origin" in site.config.json to "https://latinlink.com", then run:
    python3 tools/apply_origin.py

What that rewrites:
  - canonical link hrefs and og:url (absolute URLs in HTML)
  - sitemap.xml loc values
  - llms.txt and llms-full.txt
  - JSON-LD @id and url
  - robots.txt Sitemap
  - the IndexNow host in tools/submit-indexnow.sh

It does not change DNS, MX, email addresses, or https://www.latinlink.com links.
Do not run it against a noindex preview host.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cfg = json.loads((ROOT / "site.config.json").read_text())
target = cfg["origin"].rstrip("/")
known = ["https://latinlinkmedical.com", "https://latinlink.com"]
if target not in known:
    raise SystemExit(f"origin {target} is not a known cutover host")

suffixes = {".html", ".xml", ".txt", ".csv"}
changed = []
for path in ROOT.rglob("*"):
    if path.suffix not in suffixes or any(p.startswith(".") for p in path.parts):
        continue
    text = path.read_text()
    new = text
    for host in known:
        if host != target:
            new = new.replace(host, target)
    if new != text:
        path.write_text(new)
        changed.append(str(path.relative_to(ROOT)))

script = ROOT / "tools" / "submit-indexnow.sh"
host = target.removeprefix("https://")
st = script.read_text()
import re
new_st = re.sub(r"^HOST=.*$", f"HOST={host}", st, count=1, flags=re.M)
if new_st != st:
    script.write_text(new_st)
    changed.append("tools/submit-indexnow.sh")

print(f"origin {target}")
print(f"{len(changed)} files")
for name in changed:
    print(" ", name)
