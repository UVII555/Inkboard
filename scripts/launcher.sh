#!/bin/sh
resources="$(cd "$(dirname "$0")/../Resources" && pwd)"
/usr/bin/nohup /usr/bin/python3 "$resources/lecture-server.py" >/dev/null 2>&1 </dev/null &
/usr/bin/open -a "Google Chrome" "$resources/index.html" || /usr/bin/open "$resources/index.html"
