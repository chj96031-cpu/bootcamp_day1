"""dos/발표대본.md를 읽기 좋은 화면(발표대본.html)으로 만든다.
장마다 나오는 예상 시간은 subtitles/cues.json에서 가져오니, 대본이 바뀌면 make_subtitles.py를 먼저 돌린다.
다시 만들기: python tools/make_script_view.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = '[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업'
NAMES = {1: '표지', 2: '기획 배경', 3: '구옥을 고른 이유', 4: '재방문 근거', 5: '브랜드', 6: '공간 배치도',
         7: '정낭에 거는 약속', 8: '체험 접수 에이전트', 9: '홍보', 10: '기대효과', 11: '마무리'}
md = (ROOT / 'dos' / '발표대본.md').read_text(encoding='utf-8')
rows = re.findall(r'^\| \d+ \| ([^|]+) \| (.+) \|$', md, re.M)

slides, slide = {}, 0
for no, text in rows:
    m = re.match(r'▶ (\d+)장', no)
    slide = int(m[1]) if m else slide
    steps = slides.setdefault(slide, [])
    if not steps or steps[-1][0] != no:
        steps.append((no, []))
    steps[-1][1].append(text)

cues = json.loads((ROOT / 'subtitles' / 'cues.json').read_text(encoding='utf-8'))
total = round(cues[-1]['end'])
start = {}
for c in cues:
    start.setdefault(c['slide'], round(c['start']))
if set(start) != set(slides):
    raise SystemExit('대본과 자막의 장 번호가 달라요. make_subtitles.py부터 다시 돌려 주세요.')


def mm(sec):
    return f'{sec // 60}:{sec % 60:02d}'


body = []
for n, steps in slides.items():
    items = []
    for no, texts in steps:
        entry = no.startswith('▶')
        if no == '시연':
            items.append(f'<li class="demo"><b>시연</b><p>{html.escape(texts[0])}</p></li>')
            continue
        label = '장 넘김' if entry else no
        items.append(f'<li><b class="{"entry" if entry else ""}">{label}</b><div>' + ''.join(
            f'<p class="{"skip" if t.startswith("(") else ""}">{html.escape(t)}</p>' for t in texts) + '</div></li>')
    body.append(f'<section data-start="{start[n]}"><h2><span>{n}</span>{NAMES[n]}<small>{mm(start[n])}부터 · {start.get(n + 1, total) - start[n]}초</small></h2><ol>{"".join(items)}</ol></section>')

page = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE} · 발표 대본</title>
<meta name="robots" content="noindex">
<meta property="og:title" content="{TITLE} · 발표 대본">
<meta property="og:description" content="슬라이드 11장, 움직임 번호 순서대로 읽는 대본">
<meta name="claude:search" content="눌굽 팝업 발표 대본. 슬라이드 11장의 읽을 문장을 움직임 번호 순서대로 보여 주는 읽기용 화면. 발표 연습, 스크립트, 큐 카드.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap">
<style>
:root{{color-scheme:light}}
*{{box-sizing:border-box}}
body{{margin:0;background:#f4f0e8;color:#303234;font:22px/1.6 "Gowun Dodum","Malgun Gothic",sans-serif;word-break:keep-all}}
main{{max-width:820px;margin:0 auto;padding:28px 18px 110px}}
h1{{font-size:24px;margin:0 0 6px}}
.how{{font-size:16px;color:#5d5f63;margin:0 0 24px}}
h2 small{{margin-left:auto;font-size:15px;font-weight:400;color:#5d5f63;white-space:nowrap}}
section.now{{box-shadow:0 0 0 3px #a8343c}}
.timer{{position:fixed;left:0;right:0;bottom:0;background:#303234;color:#f4f0e8;display:flex;align-items:center;justify-content:center;gap:12px;padding:10px 14px calc(10px + env(safe-area-inset-bottom))}}
.timer output{{font-size:32px;line-height:1.2;font-variant-numeric:tabular-nums;min-width:72px;text-align:right}}
.timer span{{font-size:15px;color:#d8d4cb;margin-right:auto}}
.timer button{{font:inherit;font-size:18px;border:0;border-radius:999px;padding:8px 20px;background:#a8343c;color:#fff;cursor:pointer;white-space:nowrap}}
.timer #reset{{background:#5d5f63}}
section{{scroll-margin:14px 0 90px;background:#fff;border-radius:14px;padding:18px 20px;margin-bottom:14px;break-inside:avoid}}
h2{{font-size:18px;margin:0 0 10px;color:#41594a;display:flex;align-items:center;gap:10px}}
h2 span{{background:#41594a;color:#fff;border-radius:8px;min-width:34px;text-align:center;padding:0 8px}}
ol{{list-style:none;margin:0;padding:0;display:grid;gap:12px}}
li{{display:grid;grid-template-columns:76px minmax(0,1fr);gap:14px;align-items:start}}
li b{{font-size:15px;background:#a8343c;color:#fff;border-radius:999px;text-align:center;padding:3px 0;margin-top:4px}}
li b.entry{{background:#303234}}
p{{margin:0}}
.skip{{color:#5d5f63;font-size:18px}}
.demo p{{font-weight:700;color:#a8343c}}
@media(max-width:480px){{body{{font-size:20px}}li{{grid-template-columns:1fr;gap:4px}}li b{{width:76px}}}}
@media print{{.timer{{display:none}}body{{background:#fff;font-size:14pt}}section{{border:1px solid #ccc}}}}
</style>
</head>
<body>
<main>
<h1>{TITLE} · 발표 대본</h1>
<p class="how">빨간 번호마다 오른쪽 화살표를 한 번 눌러요. "장 넘김"은 다음 슬라이드로 막 넘어온 때예요.<br>전체 예상 시간은 {mm(total)}이에요. 아래 시작을 누르면 시간을 재고, 지금쯤 읽고 있을 장에 빨간 테두리가 생겨요.</p>
{"".join(body)}
</main>
<div class="timer"><output id="time">0:00</output><span>/ 예상 {mm(total)}</span><button id="reset" type="button">처음부터</button><button id="go" type="button">시작</button></div>
<script>
{{
  const $ = id => document.getElementById(id), secs = [...document.querySelectorAll('section')];
  let used = 0, from = 0, timer = 0, lock = null;
  const now = () => used + (from ? Date.now() - from : 0);
  const draw = () => {{
    const s = Math.floor(now() / 1000);
    $('time').textContent = `${{Math.floor(s / 60)}}:${{String(s % 60).padStart(2, '0')}}`;
    const at = now() ? secs.filter(x => +x.dataset.start <= s).pop() : null;
    secs.forEach(x => x.classList.toggle('now', x === at));
  }};
  const stop = () => {{ used = now(); from = 0; clearInterval(timer); lock?.release(); lock = null; $('go').textContent = used ? '이어서' : '시작'; draw(); }};
  $('go').onclick = async () => {{
    if (from) return stop();
    from = Date.now(); timer = setInterval(draw, 200); $('go').textContent = '멈춤'; draw();
    // 재는 동안 휴대폰 화면이 꺼지지 않게 (지원하는 브라우저만)
    try {{ const l = await navigator.wakeLock.request('screen'); if (from) lock = l; else l.release(); }} catch (e) {{}}
  }};
  $('reset').onclick = () => {{ stop(); used = 0; $('go').textContent = '시작'; draw(); scrollTo({{top: 0, behavior: 'smooth'}}); }};
}}
</script>
</body>
</html>
'''
(ROOT / '발표대본.html').write_text(page, encoding='utf-8')
print('ok', len(rows), 'lines', len(slides), 'slides')
