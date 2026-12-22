#!/bin/sh
resources="$(cd "$(dirname "$0")/../Resources" && pwd)"
/usr/bin/open -a "Google Chrome" "$resources/index.html" || /usr/bin/open "$resources/index.html"
