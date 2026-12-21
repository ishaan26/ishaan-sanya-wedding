#!/bin/sh
# Remakes public/art/og.jpg (the picture chat apps show when the link is shared). Needs Google Chrome and macOS "sips".
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP="$(mktemp -d)"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1200,630 --allow-file-access-from-files --virtual-time-budget=4000 --screenshot="$TMP/og.png" "file://$PWD/tools/og.html"
sips -s format jpeg -s formatOptions 88 "$TMP/og.png" --out public/art/og.jpg >/dev/null
rm -rf "$TMP"
sips -g pixelWidth -g pixelHeight public/art/og.jpg
