"""[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업 · 발표자료 8장·9장에 넣는 움직이는 화면 만들기

  chat   images/agent/chat-demo.gif   체험 접수 대화창: 말로 적기 → 빠진 시간 되묻기 → 비밀번호 → 확인 → 접수 번호
  home   video/home-tour.mp4          휴대폰으로 홍보 웹페이지를 쭉 보는 영상(소리 없음)
  qr     images/web/home-qr.svg       홍보 웹페이지로 가는 QR (다시 읽어서 주소가 맞는지 검사)

../nulgup-web 폴더를 이 컴퓨터 안에서만 여는 주소(127.0.0.1)로 띄우고 크롬으로 찍는다.
서버 없이 여는 것과 같아서 '체험판'으로 동작하고, 실제 접수 기록에는 남지 않는다.

다시 만들기: python tools/make_demo_media.py chat home qr
"""
import base64
import functools
import http.server
import io
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT.parent / 'nulgup-web'
SITE = 'https://nulgup-web.vercel.app'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
W, H, SCALE = 390, 780, 2
CHAT_W, CHAT_H = 360, 540   # 발표 화면에서 글자가 크게 보이도록 짧은 창


def serve(folder):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


class Page:
    """크롬 개발자 도구 연결 (추가 설치 없이 표준 라이브러리만)"""

    def __init__(self, tmp):
        self.proc = subprocess.Popen([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=0',
                                      '--autoplay-policy=no-user-gesture-required', '--no-first-run', f'--user-data-dir={tmp}', 'about:blank'],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        port_file = Path(tmp) / 'DevToolsActivePort'
        for _ in range(100):
            if port_file.exists() and port_file.read_text().strip():
                break
            time.sleep(.1)
        port = int(port_file.read_text().split()[0])
        tabs = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json'))
        path = next(t for t in tabs if t['type'] == 'page')['webSocketDebuggerUrl'].split(str(port), 1)[1]
        self.s = socket.create_connection(('127.0.0.1', port), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(f'GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                       f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'.encode())
        self.f = self.s.makefile('rb')
        while self.f.readline().strip():
            pass
        self.n = 0
        self('Page.enable')

    def __call__(self, method, **params):
        self.n += 1
        data = json.dumps({'id': self.n, 'method': method, 'params': params}).encode()
        head = b'\x81' + (bytes([0x80 | len(data)]) if len(data) < 126 else b'\xfe' + struct.pack('>H', len(data)) if len(data) < 65536
                          else b'\xff' + struct.pack('>Q', len(data)))
        mask = os.urandom(4)
        self.s.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
        while True:
            msg = json.loads(self._read())
            if msg.get('id') == self.n:
                if 'error' in msg:
                    raise RuntimeError(f'{method}: {msg["error"]}')
                return msg['result']

    def _read(self):
        out = b''
        while True:
            a, b = self.f.read(2)
            size = b & 127
            if size == 126:
                size = struct.unpack('>H', self.f.read(2))[0]
            elif size == 127:
                size = struct.unpack('>Q', self.f.read(8))[0]
            body = self.f.read(size)
            if a & 15 in (0, 1):
                out += body
                if a & 128:
                    return out

    def js(self, code):
        r = self('Runtime.evaluate', expression=code, awaitPromise=True, returnByValue=True)
        if 'exceptionDetails' in r:
            raise RuntimeError(r['exceptionDetails'].get('exception', {}).get('description', 'js error'))
        return r['result'].get('value')

    def size(self, w, h, scale, mobile=True):
        self('Emulation.setDeviceMetricsOverride', width=w, height=h, deviceScaleFactor=scale, mobile=mobile)

    def go(self, url):
        self('Page.navigate', url=url)
        for _ in range(100):
            time.sleep(.1)
            if self.js('document.readyState') == 'complete' and self.js('location.href') != 'about:blank':
                break
        self.js('document.fonts.ready.then(() => 1)')

    def shot(self, fmt='png', **kw):
        return base64.b64decode(self('Page.captureScreenshot', format=fmt, optimizeForSpeed=True, **kw)['data'])

    def close(self):
        self.s.settimeout(3)
        try:
            self('Browser.close')
        except Exception:
            pass
        try:
            self.proc.wait(10)
        except subprocess.TimeoutExpired:
            self.proc.kill()


def make_chat(page, site):
    page.size(CHAT_W, CHAT_H, SCALE)
    page.go(site + '/index.html?nointro')
    page.js('NulgupAgent.open()')
    time.sleep(1)
    page.js("document.head.insertAdjacentHTML('beforeend','<style>*{animation:none!important;transition:none!important;caret-color:transparent!important}</style>')")
    frames = []

    def snap(ms):
        frames.append((Image.open(io.BytesIO(page.shot())).convert('RGB'), ms))

    def type_in(sel, text, step, ms):
        for i in range(step, len(text) + step, step):
            page.js(f"document.querySelector('{sel}').value = {json.dumps(text[:i])}")
            snap(ms)

    def click(label):
        page.js(f"[...document.querySelectorAll('.ag button')].filter(b => b.textContent.trim() === {json.dumps(label)}).pop().click()")
        time.sleep(.6)

    snap(1100)
    type_in('.ag-foot input', '토요일에 키링 2명', 2, 110)
    snap(350)
    page.js("document.querySelector('.ag-form').requestSubmit()")
    time.sleep(1.2)
    snap(1700)
    page.js("[...document.querySelectorAll('.ag-times button')].find(b => b.textContent.includes('14:00')).click()")
    time.sleep(.8)
    snap(1100)
    type_in('.ag-pin input', '0000', 1, 130)      # 화면에는 점으로만 보이는 시험용 값
    page.js("document.querySelector('.ag-pin').requestSubmit()")
    time.sleep(.8)
    snap(2300)
    click('접수하기')
    snap(3200)
    if not page.js("document.querySelector('.ag-ticket .code')?.textContent"):
        raise SystemExit('접수 번호까지 가지 못했어요')
    strip = Image.new('RGB', (frames[0][0].width, frames[0][0].height * 3))
    for i, k in enumerate((0, len(frames) // 2, -1)):
        strip.paste(frames[k][0], (0, i * frames[0][0].height))
    pal = strip.quantize(192, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    imgs = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f, _ in frames]
    out = ROOT / 'images' / 'agent' / 'chat-demo.gif'
    imgs[0].save(out, save_all=True, append_images=imgs[1:], duration=[ms for _, ms in frames], loop=0, optimize=False)
    frames[0][0].save(ROOT / 'images' / 'agent' / 'chat-demo-start.webp', quality=88)
    print(f'chat {len(frames)}장 {sum(ms for _, ms in frames) / 1000:.1f}초 {out.stat().st_size // 1024}KB')


FPS = 30


def make_home(page, site, tmp):
    fdir = Path(tmp) / 'frames'
    fdir.mkdir()
    page.size(W, H, 1.5)
    page('Page.addScriptToEvaluateOnNewDocument', source="""
      const _a = Element.prototype.animate;
      Element.prototype.animate = function (...x) { const a = _a.apply(this, x); a.pause(); (window.__an ??= []).push(a); return a; };""")
    page.go(site + '/index.html')
    page.js("document.head.insertAdjacentHTML('beforeend','<style>html{scroll-behavior:auto!important}#intro .skip{display:none}</style>')")
    n = 0

    def snap(repeat=1):
        nonlocal n
        data = page.shot('jpeg', quality=92)
        for _ in range(repeat):
            (fdir / f'{n}.jpg').write_bytes(data)
            n += 1

    # 인트로: 로고 쓰기(0~2초), 문 열리고 들어가기(3.9~6.5초). 가운데 멈춤 2초는 덜어 냄
    for start, end in ((0, 2000), (3900, 6600)):
        t = start
        while t < end:
            page.js(f'__an.forEach(a => a.currentTime = {t})')
            snap()
            t += 1000 / FPS
    page.js('__an.forEach(a => a.finish())')
    time.sleep(.3)
    snap(12)
    # 끝까지 쭉 내려가기: 천천히 출발해서 천천히 멈춤
    bottom = page.js('document.documentElement.scrollHeight - innerHeight')
    total = round(FPS * max(5, bottom / 170))
    for i in range(1, total + 1):
        k = i / total
        e = k * k * (3 - 2 * k)
        page.js(f'scrollTo(0, {bottom * e:.2f})')
        snap()
    snap(30)
    # 크롬으로 이어 붙여 MP4로 저장
    page.size(800, 600, 1, mobile=False)
    (fdir / 'rec.html').write_text('<canvas id=c></canvas>', encoding='utf-8')
    page.go(serve(fdir) + '/rec.html')
    data = page.js("""(async () => {
      const N = %d, FPS = %d, imgs = [];
      for (let i = 0; i < N; i += 40) imgs.push(...await Promise.all([...Array(Math.min(40, N - i))].map(async (_, k) => createImageBitmap(await (await fetch((i + k) + '.jpg')).blob()))));
      const c = document.getElementById('c'); c.width = imgs[0].width - imgs[0].width %% 2; c.height = imgs[0].height - imgs[0].height %% 2;
      const g = c.getContext('2d'), st = c.captureStream(FPS), type = 'video/mp4;codecs=avc1.4d0028';
      if (!MediaRecorder.isTypeSupported(type)) throw Error('MP4 녹화를 지원하지 않는 크롬');
      const rec = new MediaRecorder(st, {mimeType: type, videoBitsPerSecond: 3500000}), parts = [];
      rec.ondataavailable = e => parts.push(e.data);
      g.drawImage(imgs[0], 0, 0); rec.start();
      const t0 = performance.now();
      await new Promise(done => { const f = () => { const i = Math.floor((performance.now() - t0) / 1000 * FPS); g.drawImage(imgs[Math.min(i, N - 1)], 0, 0); i >= N ? done() : requestAnimationFrame(f); }; f(); });
      const end = new Promise(r => rec.onstop = r); rec.stop(); await end;
      const b = new Uint8Array(await new Blob(parts).arrayBuffer()); let s = '';
      for (let i = 0; i < b.length; i += 32768) s += String.fromCharCode(...b.subarray(i, i + 32768));
      return btoa(s);
    })()""" % (n, FPS))
    out = ROOT / 'video' / 'home-tour.mp4'
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(base64.b64decode(data))
    shutil.copy(fdir / f'{n - 1}.jpg', ROOT / 'images' / 'web' / 'home-tour-end.jpg')
    print(f'home {n}장 {n / FPS:.1f}초 {out.stat().st_size // 1024}KB, 페이지 아래로 {bottom}px')


def make_qr(page, site):
    page.size(800, 600, 1, mobile=False)
    page.go(site + '/favicon-none')
    r = page.js("""(async () => {
      const add = u => new Promise((ok, no) => { const s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = () => no(Error(u)); document.head.append(s); });
      await add('https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js');
      await add('https://cdn.jsdelivr.net/npm/jsqr@1.4.0/dist/jsQR.js');
      const q = qrcode(0, 'M'); q.addData('%s'); q.make();
      const n = q.getModuleCount(), M = 4, S = n + M * 2; let d = '';
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) d += `M${x + M} ${y + M}h1v1h-1z`;
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${S} ${S}" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h${S}v${S}H0z"/><path fill="#303234" d="${d}"/></svg>`;
      const im = new Image(); im.src = 'data:image/svg+xml,' + encodeURIComponent(svg); await im.decode();
      const c = document.createElement('canvas'); c.width = c.height = S * 8; const g = c.getContext('2d'); g.drawImage(im, 0, 0, c.width, c.height);
      return {svg, read: jsQR(g.getImageData(0, 0, c.width, c.height).data, c.width, c.height)?.data};
    })()""" % SITE)
    if r['read'] != SITE:
        raise SystemExit(f'QR을 다시 읽은 값이 달라요: {r["read"]}')
    (ROOT / 'images' / 'web' / 'home-qr.svg').write_text(r['svg'], encoding='utf-8')
    print('qr 다시 읽은 주소', r['read'])


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    want = sys.argv[1:] or ['chat', 'home', 'qr']
    tmp = tempfile.mkdtemp(prefix='nulgup-')
    page = Page(tmp)
    try:
        site = serve(WEB)
        if 'chat' in want:
            make_chat(page, site)
        if 'qr' in want:
            make_qr(page, site)
        if 'home' in want:
            make_home(page, site, tmp)
    finally:
        page.close()
        shutil.rmtree(tmp, ignore_errors=True)
