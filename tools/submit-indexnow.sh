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
if grep -R -l 'noindex' "$ROOT" --include='*.html' >/dev/null 2>&1; then
  echo "IndexNow not run: a page is marked noindex."
  exit 0
fi
KEY=19d1c5411687c0c75facd9db8b5f2c39
HOST=latinlinkmedical.com
echo "Would submit sitemap URLs for https://$HOST to IndexNow. Live curl is intentionally not called from this draft."
exit 0
