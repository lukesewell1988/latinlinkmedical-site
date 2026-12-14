#!/usr/bin/env python3
"""SEO lint for the static site. Exits 1 on errors."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = __import__("json").loads((ROOT / "site.config.json").read_text())["origin"].rstrip("/")

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.meta = ""
        self.canon = ""
        self.robots = ""
        self.h1 = []
        self._tag = None
        self._buf = []
        self.text = []
        self.skip = False
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._tag = "title"
            self._buf = []
        elif tag in ("script", "style"):
            self.skip = True
        elif tag == "h1":
            self._tag = "h1"
            self._buf = []
        elif tag == "meta" and a.get("name") == "description":
            self.meta = a.get("content", "")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canon = a.get("href", "")
        elif tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = False
        if tag == self._tag:
            val = "".join(self._buf).strip()
            if tag == "title":
                self.title = val
            elif tag == "h1":
                self.h1.append(val)
            self._tag = None
    def handle_data(self, data):
        if self._tag:
            self._buf.append(data)
        if not self.skip:
            self.text.append(data)

def main():
    pages = sorted(ROOT.rglob("index.html"))
    errors = []
    rows = []
    locs = set()
    for p in pages:
        raw = p.read_text()
        if 'http-equiv="refresh"' in raw:
            continue  # redirect stub (GitHub Pages ignores _redirects)
        parser = P()
        parser.feed(raw)
        rel = p.relative_to(ROOT).as_posix()
        url = ORIGIN + "/" if rel == "index.html" else ORIGIN + "/" + rel[:-len("index.html")]
        locs.add(url)
        wc = len(re.findall(r"[A-Za-z0-9’']+", " ".join(parser.text)))
        rows.append((rel, len(parser.title), parser.title, len(parser.meta), len(parser.h1), wc, parser.canon))
        if len(parser.title) > 60 or len(parser.title) < 15:
            errors.append(f"title {len(parser.title)} {rel}: {parser.title}")
        if not parser.title.endswith("| Latin Link") and "Latin Link" not in parser.title:
            errors.append(f"brand missing {rel}")
        if len(parser.meta) < 70 or len(parser.meta) > 165:
            errors.append(f"meta {len(parser.meta)} {rel}")
        if len(parser.h1) != 1:
            errors.append(f"h1 count {len(parser.h1)} {rel}")
        if parser.canon != url:
            errors.append(f"canonical {parser.canon} != {url}")
        if "Latin Link Medical" in raw:
            errors.append(f"bad brand {rel}")
        if "luke.sewell@" in raw:
            errors.append(f"personal email {rel}")
        if re.search(r"ISO\s*17100[^\n]{0,24}certif", raw, re.I) and not re.search(r"not a certification", raw, re.I):
            if re.search(r"certified to ISO|ISO 17100-certified|ISO-certified", raw, re.I):
                errors.append(f"certified claim {rel}")
        for href in parser.hrefs:
            if href.startswith(("http", "mailto:", "tel:", "#")):
                continue
            target = (p.parent / href.split("#")[0]).resolve()
            if href.endswith("/") or href.endswith(".html"):
                if not target.exists() and not (target / "index.html").exists() and not target.exists():
                    # directory index
                    if not target.exists():
                        errors.append(f"broken {rel} -> {href}")
            elif href.endswith(".pdf") or href.endswith(".txt") or href.endswith(".svg") or href.endswith(".png"):
                if not target.exists():
                    errors.append(f"missing asset {rel} -> {href}")
    sm = (ROOT / "sitemap.xml").read_text()
    for url in locs:
        if url not in sm:
            errors.append(f"sitemap missing {url}")
    print(f"{'page':62} {'T':>3} {'M':>3} {'H1':>3} {'words':>6}")
    for rel, tl, title, ml, h1, wc, canon in rows:
        print(f"{rel:62} {tl:3} {ml:3} {h1:3} {wc:6}")
    print("--- errors", len(errors))
    for e in errors:
        print(e)
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
