#!/bin/sh
# IndexNow submitter. Disabled for previews and until Luke approves a live run.
# Does not ping when robots.txt disallows the site, when pages are noindex,
# or when INDEXNOW_ENABLED is not exactly "yes".
set -eu
ROOT=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
if [ "${INDEXNOW_ENABLED:-}" != "yes" ]; then
  echo "IndexNow not run: set INDEXNOW_ENABLED=yes after Luke approves a live submission."
  exit 0
fi
if grep -q "Disallow: /" "$ROOT/robots.txt"; then
  echo "IndexNow not run: robots.txt disallows crawling (preview)."
  exit 0
fi
if grep -R -l 'noindex' "$ROOT" --include='*.html' | grep -v '/404.html$' | xargs -r grep -L 'http-equiv="refresh"' | grep -q .; then
  echo "IndexNow not run: a content page is marked noindex."
  exit 0
fi
KEY=19d1c5411687c0c75facd9db8b5f2c39
HOST=latinlinkmedical.com
python3 - "$ROOT/sitemap.xml" << 'PY'
import json, sys, urllib.request
xml = open(sys.argv[1], encoding="utf-8").read()
urls = [line.split("<loc>")[1].split("</loc>")[0] for line in xml.splitlines() if "<loc>" in line]
body = json.dumps({
    "host": "latinlinkmedical.com",
    "key": "19d1c5411687c0c75facd9db8b5f2c39",
    "keyLocation": "https://latinlinkmedical.com/19d1c5411687c0c75facd9db8b5f2c39.txt",
    "urlList": urls,
}).encode()
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=body,
    headers={"Content-Type": "application/json; charset=utf-8"},
)
try:
    with urllib.request.urlopen(req, timeout=60) as res:
        print(res.status)
        print(res.read().decode()[:500])
except Exception as e:
    code = getattr(getattr(e, "code", None), "__int__", lambda: None)()
    if hasattr(e, "code"):
        print(e.code)
        print(getattr(e, "read", lambda: b"")().decode()[:500])
    else:
        raise
print("urls", len(urls))
PY
