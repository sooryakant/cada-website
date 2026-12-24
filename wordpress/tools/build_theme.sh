#!/usr/bin/env bash
# Rebuild the installable theme zip from the static site.
#   1. export_content.py reads src/build.py and regenerates the starter content, form markup, CSS and JS
#   2. the pictures the content uses are copied from /assets into the theme (not kept in git twice)
#   3. everything is zipped as wordpress/cada-theme.zip (upload this in wp-admin > Appearance > Themes)
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 wordpress/tools/export_content.py > /dev/null
rm -rf wordpress/cada/assets && mkdir -p wordpress/cada/assets
python3 - <<'PY'
import json, re, shutil, pathlib
d = json.load(open('wordpress/cada/data/content.json'))
need = set(d['images']) | {'cada-logo.svg', 'favicon.ico', 'favicon-16.png', 'favicon-32.png', 'apple-touch-icon.png', 'og-share.jpg'} | set(re.findall(r'url\(\.\./assets/([^)]+)\)', open('wordpress/cada/css/site.css').read()))
for f in sorted(need): shutil.copy2(pathlib.Path('assets') / f, pathlib.Path('wordpress/cada/assets') / f)
print(len(need), 'assets copied')
PY
for f in $(find wordpress/cada -name '*.php'); do php -l "$f" > /dev/null; done
rm -f wordpress/cada-theme.zip
(cd wordpress && zip -qr -X cada-theme.zip cada -x '*.DS_Store')
ls -la wordpress/cada-theme.zip
