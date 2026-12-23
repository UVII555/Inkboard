#!/usr/bin/env python3
"""Loopback-only player page for Inkboard's local YouTube lecture panel."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from socketserver import ThreadingMixIn
from urllib.parse import urlsplit, parse_qs
import base64
import json
from pathlib import Path
import subprocess
import re
import time

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<meta name="referrer" content="strict-origin-when-cross-origin">
<style>html,body,#player{width:100%;height:100%;margin:0;background:#151515;color:white}body{font:14px system-ui}</style>
</head><body><div id="player"></div><script>
const videoId=VIDEO_ID;
setInterval(()=>fetch('/health').catch(()=>{}),60000);
function report(state,title,code){
 parent.postMessage({type:'inkboard-lecture',state,title,code},'*')
}
function onYouTubeIframeAPIReady(){
 new YT.Player('player',{host:'https://www.youtube-nocookie.com',videoId,
  playerVars:{origin:location.origin,playsinline:1,rel:0},
  events:{
   onReady:e=>report('ready',e.target.getVideoData().title),
   onStateChange:e=>{
    const state=({0:'ended',1:'playing',2:'paused'})[e.data];
    if(state)report(state,e.target.getVideoData().title)
   },
   onError:e=>report('error','',e.data)
  }
 })
}
</script><script src="https://www.youtube.com/iframe_api" onerror="report('error','', 'network')"></script>
</body></html>"""
last_request = time.monotonic()


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        global last_request
        last_request = time.monotonic()
        if urlsplit(self.path).path != '/recognize':
            self.send_error(404)
            return
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 4000000:
                raise ValueError('Invalid image size')
            encoded = self.rfile.read(size).decode('ascii')
            if not encoded.startswith('data:image/png;base64,'):
                raise ValueError('Expected PNG')
            image = base64.b64decode(encoded.split(',', 1)[1], validate=True)
            executable = Path(__file__).resolve().parent / 'inkboard-recognize'
            result = subprocess.run([str(executable)], input=image, capture_output=True, timeout=120, check=True)
            body, status = result.stdout, 200
        except (ValueError, OSError, subprocess.SubprocessError):
            body, status = b'{"error":"Native recognition unavailable"}', 503
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(body)


    def do_GET(self):
        global last_request
        last_request = time.monotonic()
        url = urlsplit(self.path)
        if url.path == '/health':
            body, mime, status = 'inkboard-lecture', 'text/plain', 200
        elif url.path == '/player':
            video = parse_qs(url.query).get('v', [''])[0]
            if re.fullmatch(r'[A-Za-z0-9_-]{11}', video):
                body, mime, status = PAGE.replace('VIDEO_ID', json.dumps(video)), 'text/html', 200
            else:
                body, mime, status = 'Invalid video', 'text/plain', 400
        else:
            body, mime, status = 'Not found', 'text/plain', 404
        data = body.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


class Server(ThreadingMixIn, HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == '__main__':
    try:
        server = Server(('127.0.0.1', 48732), Handler)
    except OSError:
        raise SystemExit(0)
    server.timeout = 60
    with server:
        while time.monotonic() - last_request < 1800:
            server.handle_request()
