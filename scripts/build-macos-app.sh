#!/bin/sh
set -eu
root="$(cd "$(dirname "$0")/.." && pwd)"
app="$root/build/Inkboard.app"
mkdir -p "$app/Contents/MacOS" "$app/Contents/Resources"
cp "$root/scripts/launcher.sh" "$app/Contents/MacOS/Inkboard"
chmod +x "$app/Contents/MacOS/Inkboard"
/usr/bin/clang -fobjc-arc -fmodules-cache-path="${TMPDIR:-/tmp}/inkboard-clang-cache" -framework Foundation -framework Vision -framework ImageIO -framework CoreGraphics "$root/scripts/recognize.m" -o "$app/Contents/Resources/inkboard-recognize"
cp "$root/scripts/lecture-server.py" "$app/Contents/Resources/lecture-server.py"
cp "$root/index.html" "$app/Contents/Resources/index.html"
cp "$root/assets/Inkboard.icns" "$app/Contents/Resources/Inkboard.icns"
cp "$root/scripts/Info.plist" "$app/Contents/Info.plist"
/usr/bin/codesign --force --deep --sign - "$app"
