"""presentation.html에서 2분 30초용 압축 시안(presentation-short.html)을 만든다.
원본 장을 그대로 가져다 쓰고, 합친 장만 새로 쓴다. 원본 파일은 건드리지 않는다."""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
src = (root / 'presentation.html').read_text(encoding='utf-8')

head, rest = src.split('<main id="deck">', 1)
deck, tail = rest.split('</main>', 1)
secs = {m.group(1): m.group(0) for m in re.finditer(r'<section[^>]*aria-label="([^"]+)"[^>]*>.*?</section>', deck, re.S)}


def take(label, k=None, sec=None):
    s = secs[label]
    if k:
        s = re.sub(r'<span class="k">.*?</span>', f'<span class="k">{k}</span>', s, count=1)
    if sec:
        s = s.replace('<section ', f'<section data-sec="{sec}" ', 1)
    return s


background = '''<section data-sec="20" class="slide" aria-label="기획 배경">
  <span class="k">1 · 기획 배경</span>
  <h2>사지 않으면 남는 게 없던 박람회</h2>
  <div class="grow" style="justify-content:center;gap:30px">
    <div class="vs2">
      <div><svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 17h30l-2.5 25h-25z"/><path d="M17 17v-4a7 7 0 0 1 14 0v4"/><circle cx="19" cy="27" r="2"/><circle cx="29" cy="35" r="2"/><path d="M30 25 18 37"/></svg><p><small>기대하고 간 제주 박람회</small><b>보고, 비교하고, 사는 곳</b><span>사지 않으면 손에도 기억에도 남는 게 없음</span></p></div>
      <i>→</i>
      <div class="us"><svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 22 24 8l19 14"/><path d="M10 19v22h28V19"/><path d="M20 41V30h8v11"/><path d="M14 30h4M30 30h4" stroke="#a8343c"/></svg><p><small>이번 기획</small><b>겪고, 만들고, 약속하는 곳</b><span>사지 않아도 손에 하나, 기억에 하나</span></p></div>
    </div>
    <div class="flow2">
      <div><svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 17h30l-2.5 25h-25z"/><path d="M17 17v-4a7 7 0 0 1 14 0v4"/><circle cx="19" cy="27" r="2"/><circle cx="29" cy="35" r="2"/><path d="M30 25 18 37"/></svg><p><small>예전</small><b>사서 가져가기</b></p></div><i>→</i>
      <div><svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M10 38 28 20"/><path d="M24 12l12 12 5-5-12-12z"/><path d="M8 40l4 0 0-4"/></svg><p><small>지금</small><b>만들어 가져가기</b></p></div><i>→</i>
      <div class="now"><svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 10v32M42 10v32"/><path d="M6 18h36" stroke="#a8343c" stroke-width="4"/><rect x="18" y="20" width="12" height="17" rx="2"/><path d="M24 25.5c-1.5-2.5-5 0-2.5 2.5L24 30l2.5-2c2.5-2.5-1-5-2.5-2.5z" fill="currentColor" stroke="none"/></svg><p><small>앞으로</small><b>나를 넣어 가져가기</b></p></div>
    </div>
    <div class="stat2">
      <div><b>70곳</b><span>제주 로컬브랜드가 팝업으로<br><em>2026 하반기 넉 달 동안 5번</em></span></div>
    </div>
  </div>
  <p class="src">출처: 제주 로컬브랜드 팝업 보도(제민일보 외, 2026.8~10). 자세한 수치는 부록</p>
</section>'''

route = [('올레', '돌담 골목'), ('정낭', '들어가는 문'), ('두 채', '안거리·밖거리 공방'), ('정지', '맛보는 부엌'), ('눌굽', '쉬는 마당'), ('고팡', '담아 가는 곳간'), ('정낭', '약속 걸고 나감')]
spots = [(1, 29, 92), (2, 45, 84), (7, 55, 84), (3, 72, 38), (3, 26, 40), (4, 71, 53), (5, 47, 62), (6, 88, 56)]
goal = take('구옥을 고른 이유', sec='15').replace(
    '<div class="simple"><div data-house></div></div>',
    '<div class="simple" style="position:relative"><div data-house></div>'
    + ''.join(f'<span class="gb" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in spots) + '</div>'
).replace(
    '<p>올레를 걸어 정낭을 넘고, 마당을 사이에 둔 두 채를 둘러보는 단순한 구조라 집 한 채가 그대로 관람 순서가 됩니다.</p>',
    '<p style="margin-bottom:12px">집 한 채가 그대로 관람 순서. 번호를 따라 걷습니다.</p><ol class="rt">'
    + ''.join(f'<li><b>{i}</b>{n}<span>{d}</span></li>' for i, (n, d) in enumerate(route, 1)) + '</ol>'
).replace(
    '<p style="margin-bottom:12px">이름과 쓰임이 분명한 공간이 많아, 하나하나 체험과 프로그램으로 살릴 수 있습니다.</p>',
    '<p>이름과 쓰임이 분명한 공간마다 체험과 프로그램을 하나씩 둡니다.</p>'
)
goal = re.sub(r'\s*<div class="chips">.*?</div>', '', goal, count=1, flags=re.S)

revisit = take('재방문 근거', sec='10').replace(
    '<p class="lead" style="margin:28px 0 0;color:var(--ink);font-weight:700">눌굽은 그 마음에 "구옥의 기억"이라는 이유 하나를 더합니다.</p>',
    '<div class="camp"><small>제주도도 같은 방향</small><b>「제주와의 약속」</b><span>제주특별자치도 · 제주관광공사가 2024년부터 운영하는, 관광객이 제주와 약속을 맺는 캠페인</span><em>눌굽은 그 약속을 정낭에 직접 걸고,<br>"구옥의 기억"이라는 다시 올 이유를 더합니다</em></div>').replace(
    '(2026년 3월 발표) 언론 보도</p>', '(2026년 3월 발표) 언론 보도 · 「제주와의 약속」 서약 이벤트(서울신문, 2025.2)</p>')

brand = '''<section data-sec="15" class="slide nomark" aria-label="브랜드">
  <span class="k">4 · 브랜드</span>
  <h2>눌굽, 제주가 쌓이는 집</h2>
  <div class="grow" style="gap:18px;justify-content:center">
  <div class="logo-slide ls11">
    <figure><div data-logo data-full style="width:270px"></div></figure>
    <ol class="logo-parts">
      <li><b>1</b><div><h3>이름 · 눌굽</h3><p>제주 집에서 거둔 곡식(눌)을 쌓아 두던 자리. 이번엔 제주와 여행의 기억이 쌓입니다.</p></div></li>
      <li><b>2</b><div><h3>하나로 이은 ㅜ, 동백 빛 기둥</h3><p>두 글자를 한 지붕처럼 잇고, 짧은 기둥 두 개만 동백 빛으로 칠했습니다.</p></div></li>
      <li><b>3</b><div><h3>마주 보는 두 채</h3><p>밖거리와 안거리, 현무암 돌담, 그 사이 동백 한 송이를 픽토그램으로.</p></div></li>
    </ol>
  </div>
  <div class="bguide">
    <div class="bg-col"><h3>컬러 · 돌담과 동백</h3><ul class="sw">
      <li><i style="background:#303234"></i><b>현무암 먹</b><span>#303234</span></li>
      <li><i style="background:#41594a"></i><b>동백잎</b><span>#41594a</span></li>
      <li><i style="background:#a8343c"></i><b>동백 꽃</b><span>#a8343c</span></li>
      <li><i style="background:#f4f0e8;outline:2px solid var(--line)"></i><b>한지</b><span>#f4f0e8</span></li>
    </ul></div>
    <div class="bg-col"><h3>서체 · 모두 구글 폰트</h3><ul class="fs">
      <li><span style="font-family:'Diphylleia',serif">제주가 쌓이는 집</span><small>슬로건 · Diphylleia</small></li>
      <li><span style="font-family:'Hahmlet',serif;font-weight:800">정낭에 거는 약속</span><small>제목 · Hahmlet</small></li>
      <li><span style="font-family:'Gowun Dodum',sans-serif">번호를 따라 구옥 한 채를 걷습니다</span><small>본문 · Gowun Dodum</small></li>
    </ul></div>
  </div>
  </div>
</section>'''


def room(n, name, sub, lines, chip, style, img='', paid=False, cls=''):
    pic = f'<img src="{img}" alt="">' if img else ''
    body = ''.join(f'<span>{l}</span>' for l in lines)
    return (f'<div class="rm {cls}" style="{style}"><div class="rh"><b>{n}</b><h3>{name}</h3><small>{sub}</small></div>'
            f'<div class="rb">{pic}<p>{body}</p></div><em class="{"paid" if paid else ""}">{chip}</em></div>')

plan = ('''<section data-sec="20" class="slide warm" aria-label="공간 배치도">
  <span class="k">5 · 동선과 프로그램</span>
  <h2 style="margin-bottom:6px">어디서 무엇을 하나요</h2>
  <p class="takeline"><b>번호를 따라 구옥 한 채를 걸어요</b> · 위에서 내려다본 배치도, 돌담 안이 눌굽 팝업</p>
  <div class="grow" style="justify-content:center"><div class="plan">
    <div class="wall"></div><div class="gate"><i></i><i></i><s></s><s></s></div>
    <span class="tag-h a">안거리 · 정지와 고팡이 딸린 큰 채</span><span class="tag-h b">밖거리 · 마주 보는 작은 채</span>
''' + room('1', '올레', '돌담 골목', ['웰컴티', '번호 팸플릿 받기'], '무료', 'left:0;top:150px;width:205px;height:200px', cls='out')
  + room('2·7', '정낭', '들어가는 문 · 약속 걸고 나감', ['나갈 때 정낭 엽서에', '약속 적어 걸기'], '무료', 'left:0;top:372px;width:205px;height:218px', cls='out')
  + room('4', '정지', '맛보는 부엌', ['협업 가게 한정 메뉴 한 입', '과즐 · 오메기떡 · 귤주스'], '판매', 'left:258px;top:36px;width:300px;height:212px', paid=True, cls='ra')
  + room('3', '안거리 공방', '두 채 공방 · 큰 채', ['정낭 키링 만들기', '막대를 끼웠다 뺐다'], '무료', 'left:572px;top:36px;width:430px;height:212px', img='images/jeongnang-keyring.webp', cls='ra')
  + room('6', '고팡', '담아 가는 곳간', ['협업 가게 포장 디저트', '3월 제철 밭작물 꾸러미'], '판매', 'left:1016px;top:36px;width:340px;height:212px', paid=True, cls='ra')
  + room('5', '눌굽', '쉬는 마당', ['지난 회차 약속 전시 · 내 약속 찾기', 'QR로 체험 접수 · 현장 대기'], '무료', 'left:258px;top:282px;width:540px;height:290px', cls='yard')
  + room('3', '밖거리 공방', '두 채 공방 · 작은 채', ['돌담 현무암 방향제 만들기', '마블 화분 · 이끼 · 향 오일'], '2만 원', 'left:820px;top:300px;width:536px;height:272px', img='images/basalt-diffuser.webp', paid=True, cls='rb2')
  + '''
  </div></div>
</section>''')

program = take('프로그램과 판매', k='5 · 동선과 프로그램', sec='20')
pact = take('정낭에 거는 약속', k='동선과 프로그램 · 정낭에 거는 약속', sec='15').replace(
    '<b>적고</b><span>나가기 전, 정낭 엽서(종이 막대)에 다음 제주 여행의 약속을</span>',
    '<b>적고</b><span>나가기 전, 정낭 엽서(종이 막대)에 <em>나만의</em> 다음 제주 여행 약속을</span>').replace(
    '<b>쌓이고</b><span>쌓인 약속은 다음 회차 눌굽에 다시 걸어 전시, <em>제주가 쌓이는 집</em></span>',
    '<b>쌓이고, 다시 찾고</b><span>약속은 다음 회차 눌굽에 전시. 다시 와서 <em>내 약속을 찾아요</em>, 제주가 쌓이는 집</span>')
# 8장: 채팅으로 접수하는 모습만 GIF로 (tools/make_demo_media.py). 8-2에서 GIF가 처음부터 시작한다.
agent = '''<section data-sec="20" class="slide" aria-label="체험 접수 에이전트">
  <span class="k">6 · 운영 · AI 체험 접수 에이전트</span>
  <h2>체험 접수는 AI 에이전트가 맡습니다</h2>
  <div class="agent2 grow">
    <figure><img class="live" src="images/agent/chat-demo-start.webp" data-still="images/agent/chat-demo-start.webp" data-gif="images/agent/chat-demo.gif" alt="체험 접수 대화: 키링 2명을 말하면 빠진 시간을 되묻고 접수 번호를 주는 모습"><figcaption>홍보 웹페이지 체험판 화면</figcaption></figure>
    <div>
      <p class="ag-why">체험 강사로 일할 때 가장 힘들었던<br><b>접수, 재료비, 대기 안내</b>를 맡깁니다</p>
      <ol class="ag-flow">
        <li><b>1</b>빠진 조건 되묻기</li>
        <li><b>2</b>남은 자리 조회</li>
        <li><b>3</b>접수 · 대기 번호</li>
        <li><b>4</b>재료비 · 취소 안내</li>
      </ol>
    </div>
  </div>
</section>'''

promo = '''<section data-sec="15" class="slide sky" aria-label="홍보">
  <span class="k">7 · 홍보</span>
  <h2>포스터, 인스타그램, 웹페이지, 굿즈까지 한 얼굴로</h2>
  <div class="grow promo2">
    <div class="pr-row">
      <figure><img src="images/poster/poster-dark.webp" alt="먹빛 바탕 눌굽 포스터"><figcaption>포스터 · 먹빛</figcaption></figure>
      <figure><img src="images/poster/poster-light.webp" alt="한지 바탕 눌굽 포스터"><figcaption>포스터 · 한지</figcaption></figure>
      <figure><img src="images/insta/feed.gif" alt="인스타그램 피드 6장을 넘기는 휴대폰 화면"><figcaption>인스타 피드 6장</figcaption></figure>
      <figure><img src="images/insta/story.gif" alt="인스타그램 스토리 두 장이 번갈아 나오는 휴대폰 화면"><figcaption>스토리 2장 · 접수 링크</figcaption></figure>
      <figure><img src="images/web/home.webp" alt="눌굽 홍보 웹페이지 첫 화면: 공간 지도, 날짜 안내, 체험 신청"><figcaption>홍보 웹페이지 · nulgup-web.vercel.app</figcaption></figure>
    </div>
    <div class="pr-row sm">
      <figure><img src="images/goods/postcard.webp" alt="정낭 엽서 앞면과 뒷면, 떼어 가는 번호표"><figcaption>정낭 엽서 · 번호표로 내 약속 찾기</figcaption></figure>
      <figure><img src="images/goods/keyring.webp" alt="정낭 키링 포장 카드 앞면과 뒷면"><figcaption>정낭 키링 카드</figcaption></figure>
      <figure><img src="images/goods/diffuser.webp" alt="돌담 방향제 상자"><figcaption>돌담 방향제 상자</figcaption></figure>
      <figure><img src="images/goods/signs.webp" alt="나무 판에 손글씨로 쓴 공간 사인 7개"><figcaption>손글씨 공간 사인 7개</figcaption></figure>
    </div>
  </div>
  <div class="pr-home">
    <video src="video/home-tour.mp4" poster="images/web/home-tour-end.jpg" muted playsinline preload="auto" aria-label="휴대폰으로 홍보 웹페이지를 처음부터 끝까지 내려 보는 영상"></video>
    <div>
      <h3>구옥을 둘러보고,<br>바로 신청하는 홈페이지</h3>
      <div class="qr"><img src="images/web/home-qr.svg" alt="홍보 웹페이지로 가는 QR 코드"><p><b>휴대폰으로 찍어 보세요</b><span>nulgup-web.vercel.app</span></p></div>
    </div>
  </div>
</section>'''

effect = take('기대효과', k='8 · 기대효과', sec='10')
closing = take('마무리', sec='5')

divider = '''<section class="slide warm end nomark" aria-label="부록">
  <div class="grow" style="align-items:center">
    <span class="k">여기부터 부록</span>
    <h2>질문이 나오면 꺼내는 장</h2>
    <p>프로그램과 판매(사진·콜라보) · 트렌드 수치 · 제주와의 약속 협력 제안 · 공간 지도 · 운영 계획 · 출처</p>
  </div>
</section>'''

appendix = [program.replace(' data-sec="20"', '')] + [take(l, k=f'부록 · {l}') for l in
            ['트렌드 근거', '제주와의 약속', '공간과 동선', '운영 계획', '참고 자료']]

main = '\n\n'.join([take('표지', sec='5'), background, goal, revisit, brand, plan, pact, agent, promo, effect, closing, divider] + appendix)

css = '''.promo{display:flex;gap:22px;align-items:center;justify-content:center;flex-direction:row}
.promo figure{margin:0;text-align:center}
.promo img{height:470px;width:auto;display:block;box-shadow:0 10px 26px rgba(0,0,0,.16)}
.promo figcaption{font-size:20px;font-weight:700;margin-top:12px}
.promo .todo>div{height:470px;width:250px;border:3px dashed #b9b2a5;border-radius:18px;display:flex;flex-direction:column;justify-content:center;gap:12px;padding:20px;color:var(--mute);font-size:22px}
.promo .todo b{color:var(--point);font-size:24px}
.nav .t{background:var(--point)}
.promo2{gap:18px;justify-content:center}
.pr-row{display:flex;gap:22px;justify-content:center;align-items:flex-end}
.pr-row figure{margin:0;text-align:center}
.pr-row img{height:300px;width:auto;display:block;box-shadow:0 8px 22px rgba(0,0,0,.15)}
.pr-row.sm img{height:190px;border-radius:8px}
.pr-row figcaption{font-size:18px;font-weight:700;margin-top:8px}
.vs2{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:26px;align-items:center}
.vs2>div{background:var(--panel);border-radius:26px;padding:26px 34px;display:flex;flex-direction:column;gap:6px}
.vs2>div.us{background:var(--warm);outline:4px solid var(--point)}
.vs2 small{font-size:22px;color:var(--mute);font-weight:700}
.vs2 b{font:800 36px "Gothic A1",sans-serif}
.vs2 span{font-size:24px;color:var(--mute)}
.vs2 i,.flow2 i{font-style:normal;font:800 44px "Gothic A1",sans-serif;color:var(--tang)}
.flow2{display:flex;align-items:center;gap:20px}

.ic{width:64px;height:64px;flex:none;color:var(--ink)}
.vs2>div,.flow2>div{flex-direction:row!important;align-items:center;gap:22px!important}
.vs2 p,.flow2 p{margin:0;display:flex;flex-direction:column;gap:4px}
.flow2 .ic{width:46px;height:46px}
.flow2 div.now .ic{color:#fff}.flow2 div.now .ic path[stroke]{stroke:#f4c7ca}
.vs2 .us .ic{color:var(--point)}
.gb{position:absolute;transform:translate(-50%,-50%);width:38px;height:38px;border-radius:50%;background:var(--point);color:#fff;display:grid;place-items:center;font:900 19px/1 "Gothic A1",sans-serif;border:3px solid #fff;box-shadow:0 4px 10px #0003}
.rt{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.rt li{display:flex;flex-direction:column;align-items:center;text-align:center;font-size:20px;font-weight:700;line-height:1.25}
.rt li b{width:32px;height:32px;border-radius:50%;background:var(--point);color:#fff;display:grid;place-items:center;font:900 16px "Gothic A1",sans-serif;margin-bottom:4px}
.rt li span{font-size:14px;font-weight:400;color:var(--mute);margin-top:2px}
.plan{position:relative;width:1380px;height:600px;margin:0 auto}
.plan .wall{position:absolute;left:230px;top:0;right:0;bottom:0;border:12px dashed #6c6f75;border-radius:20px;background:#e8e1d2}
.plan .gate{position:absolute;left:218px;top:440px;width:36px;height:110px;background:#f4f0e8}
.plan .gate i{position:absolute;left:8px;width:20px;height:22px;border-radius:5px;background:#56595e}.plan .gate i:first-child{top:0}.plan .gate i:nth-child(2){bottom:0}
.plan .gate s{position:absolute;left:15px;top:22px;width:6px;height:66px;background:#a5743f;border-radius:3px}.plan .gate s:last-child{left:16px;background:#a8343c;transform:rotate(-12deg)}
.plan .tag-h{position:absolute;font-size:16px;font-weight:700;color:var(--mute);background:#e8e1d2;padding:0 8px}
.plan .tag-h.a{left:268px;top:10px}.plan .tag-h.b{left:830px;top:276px}
.rm{position:absolute;background:#fff;border-radius:16px;padding:14px 18px;display:flex;flex-direction:column;gap:8px;box-shadow:0 6px 16px rgba(48,50,52,.1)}
.rm.ra{border-top:12px solid #303234}.rm.rb2{border-top:12px solid #41594a}
.rm.yard{background:#ddd3bf;border-radius:120px/80px;padding:30px 70px;justify-content:center;box-shadow:none}
.rm.out{background:#fffdf8;border:2px dashed #b9b2a5;box-shadow:none}
.rh{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.rh b{min-width:38px;height:38px;padding:0 8px;border-radius:19px;background:var(--point);color:#fff;display:grid;place-items:center;font:900 18px "Gothic A1",sans-serif}
.rh h3{font-size:28px;margin:0}.rh small{font-size:16px;color:var(--mute);width:100%}
.rb{display:flex;gap:14px;align-items:center;flex:1}
.rb img{width:118px;height:88px;object-fit:cover;border-radius:10px;flex:none}
.rb p{margin:0;display:flex;flex-direction:column;gap:2px;font-size:20px;line-height:1.35}
.rm em{font-style:normal;align-self:flex-start;font-size:17px;font-weight:700;padding:3px 14px;border-radius:999px;background:#f4f0e8}
.rm.ra .rb img{width:86px;height:64px}
.rm em.paid{background:var(--ink);color:#fff}
.stat2{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
.stat2>div{display:flex;align-items:center;gap:22px;border-top:3px solid var(--line);padding-top:16px}
.stat2 b{font:900 64px/1 "Gothic A1",sans-serif;color:var(--tangink);letter-spacing:-1px}
.stat2 span{font-size:22px;line-height:1.4}
.stat2 em{font-style:normal;font-size:18px;color:var(--mute)}
.flow2 div{flex:1;display:flex;border-radius:22px;padding:20px 26px;border:3px solid var(--line)}
.flow2 div.now{background:var(--tang);border-color:var(--tang);color:#fff}
.flow2 small{display:block;font-size:20px;opacity:.75;margin-bottom:4px}
.flow2 b{font:800 32px "Gothic A1",sans-serif}
.camp{margin-top:28px;background:#fff;border-radius:22px;padding:22px 30px;display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:4px 28px;align-items:center;outline:3px solid var(--point)}
.camp small{grid-column:1/-1;font-size:19px;color:var(--tangink);font-weight:700}
.camp b{font:800 32px "Gothic A1",sans-serif}
.camp span{font-size:21px;color:var(--mute);line-height:1.45}
.camp em{font-style:normal;font-size:22px;font-weight:700;text-align:right;line-height:1.45}
</style>'''
head = head.replace('</style>', css, 1)
head = head.replace('<title>[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업</title>',
                    '<title>[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업 · 2분 30초 압축 시안</title>')

# 내비게이션에 장별 시간과 누적 시간을 보여 준다
tail = tail.replace('<span id="count">1 / 1</span>', '<span id="count">1 / 1</span><span id="time" class="t"></span>')
tail = tail.replace(
    "    count.textContent = `${cur + 1} / ${slides.length}`;",
    """    count.textContent = `${cur + 1} / ${slides.length}`;
    const secOf = s => +(s.dataset.sec || 0), total = slides.reduce((a, s) => a + secOf(s), 0);
    const upto = slides.slice(0, cur + 1).reduce((a, s) => a + secOf(s), 0);
    const mm = n => `${Math.floor(n / 60)}:${String(n % 60).padStart(2, '0')}`;
    document.getElementById('time').textContent = secOf(slides[cur]) ? `${secOf(slides[cur])}초 · 누적 ${mm(upto)} / ${mm(total)}` : '부록';""")


# 움직임: 12/21에 고른 핵심 16개. 오른쪽 화살표(또는 PageDown·스페이스)를 누를 때마다 번호 순서대로 하나씩 나타난다.
# 왼쪽 화살표는 마지막에 나타난 것부터 하나씩 숨기고, 다 숨기면 앞 장으로 간다.
STEPS_CSS = """
.stp{opacity:0;translate:0 26px;transition:opacity .55s ease var(--d,0s),translate .55s ease var(--d,0s),scale .45s ease var(--d,0s)}
.stp.shown{opacity:1;translate:0 0}
.stp.pop{translate:none;scale:.3}.stp.pop.shown{scale:1}
.stp.bar{translate:none;scale:0 1;transform-origin:left}.stp.bar.shown{scale:1 1}
.stp.fade{translate:none}
.stp.keep{opacity:1;translate:none}
.agent2{display:grid;grid-template-columns:auto minmax(0,1fr);gap:90px;align-items:center;justify-content:center}
.agent2 figure{margin:0;text-align:center}
.agent2 img{height:600px;width:400px;display:block;border-radius:24px;box-shadow:0 12px 32px rgba(0,0,0,.2)}
.agent2 figcaption{font-size:18px;color:var(--mute);margin-top:10px}
.agent2 .ag-why{font-size:32px;line-height:1.5;margin:0 0 30px;word-break:keep-all}
.agent2 .ag-why b{color:var(--point)}
.agent2 .ag-flow{list-style:none;margin:0;padding:0;display:grid;gap:16px}
.agent2 .ag-flow li{display:flex;align-items:center;gap:20px;background:var(--panel);border-radius:20px;padding:16px 24px;font-size:32px;font-weight:700;margin:0}
.agent2 .ag-flow li b{flex:none;width:48px;height:48px;border-radius:50%;background:var(--tang);color:#fff;display:grid;place-items:center;font-size:24px}
.pr-home{position:absolute;inset:0;background:var(--basalt);color:#f4f0e8;display:flex;align-items:center;justify-content:center;gap:120px;z-index:2}
.pr-home video{height:800px;width:400px;border-radius:36px;border:8px solid #111;background:#f4f0e8;object-fit:cover}
.pr-home h3{font-size:56px;line-height:1.3;font-weight:800;margin:0 0 44px;color:inherit}
.pr-home .qr{display:flex;align-items:center;gap:36px}
.pr-home .qr img{width:300px;height:300px;border-radius:18px;display:block}
.pr-home .qr p{margin:0;display:flex;flex-direction:column;gap:8px}
.pr-home .qr b{font-size:32px}.pr-home .qr span{font-size:26px;color:#d8d4cb}
.stp.drop{translate:0 -70px;transition-timing-function:cubic-bezier(.34,1.7,.6,1)}.stp.drop.shown{translate:0 0}
.jbar{width:240px;height:12px;border-radius:6px;background:#a8343c;margin:6px auto 18px}
.pr-steps li em{background:linear-gradient(#f4c7ca,#f4c7ca) no-repeat 0 92%/0% 34%;transition:background-size .7s ease 1.1s}
.pr-steps li.shown em{background-size:100% 34%}
@media(prefers-reduced-motion:reduce){.stp{transition:opacity .2s;translate:none;scale:none}}
@media print{.stp{opacity:1;translate:none;scale:none}.pr-home{display:none}}
</style>"""
head = head.replace('</style>', STEPS_CSS, 1)

STEPS_JS = r"""
<script>
{
  // [장 이름, [[번호, 선택자, 차례 간격(초), 모양], ...]]  모양: pop(톡 켜짐), bar(옆으로 그어짐), 없으면 아래에서 떠오름
  const PLAN = [
    ['기획 배경', [['2-1', '.vs2>div:first-child'], ['2-2', '.vs2>i, .vs2>.us', .25], ['2-3', '.flow2>*, .stat2>div', .2]]],
    ['구옥을 고른 이유', [['3-2', '.gb, .rt li', .12, 'pop'], ['3-3', '.goalband']]],
    ['재방문 근거', [['4-1', '.row.c2>.card:nth-child(1)'], ['4-2', '.row.c2>.card:nth-child(2)'], ['4-3', '.camp']]],
    ['공간 배치도', [['6-2', '.rm.ra', .2], ['6-3', '.rm.yard, .rm.rb2', .25]]],
    ['정낭에 거는 약속', [['7-1', '[data-scene="1"] svg g[transform^="rotate"]', .02, 'fade'], ['7-1', '.pr-cards span', .4, 'drop', 1.2], ['7-3', '.pr-steps li', .3]]],
    ['체험 접수 에이전트', [['8-2', '.ag-flow li', .2], ['8-2', '.live', 0, 'keep']]],
    ['홍보', [['9-3', '.pr-row.sm'], ['9-4', '.pr-home', 0, 'fade']]],
    ['기대효과', [['10-1', '.eff>div', .25], ['10-2', '.profit>*', .18]]],
    ['마무리', [['11-2', '.jbar, .grow>h2, .grow>p', .35]]],
  ];
  const end = document.querySelector('[aria-label="마무리"] h2');
  if (end) end.insertAdjacentHTML('beforebegin', '<div class="jbar" aria-hidden="true"></div>');
  const steps = new Map();
  for (const [label, list] of PLAN) {
    const slide = document.querySelector(`.slide[aria-label="${label}"]`);
    if (!slide) continue;
    const groups = [];
    for (const [no, sel, gap = 0, kind, base = 0] of list) {
      const els = [...slide.querySelectorAll(sel)];
      els.forEach((el, i) => {
        el.classList.add('stp');
        if (kind) el.classList.add(kind);
        if (kind !== 'bar' && el.classList.contains('jbar')) el.classList.add('bar');
        el.style.setProperty('--d', `${(base + i * gap).toFixed(2)}s`);
        el.dataset.step = no;
      });
      const g = groups.find(g => g.no === no);
      if (g) g.els.push(...els); else groups.push({no, els});
    }
    steps.set(slide, groups.map(g => g.els));
  }
  // 숫자는 0부터 올라가며 나타남
  const countUp = el => {
    const m = el.textContent.match(/^([^\d]*)([\d.]+)(.*)$/);
    if (!m) return;
    const [, pre, num, post] = m, to = parseFloat(num), dec = (num.split('.')[1] || '').length, t0 = performance.now();
    const tick = t => { const k = Math.min(1, (t - t0) / 900), v = to * (1 - Math.pow(1 - k, 3)); el.textContent = pre + v.toFixed(dec) + post; if (k < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };
  const cur = () => document.querySelector('.slide.on');
  const shownCount = s => (steps.get(s) || []).filter(g => g[0]?.classList.contains('shown')).length;
  const setShown = (s, n) => (steps.get(s) || []).forEach((g, i) => g.forEach(el => {
    const on = i < n, was = el.classList.contains('shown');
    el.classList.toggle('shown', on);
    // 움직이는 화면: 나타날 때 처음부터 재생, 숨기면 멈춤
    if (el.dataset.gif && on !== was) el.src = on ? `${el.dataset.gif}?t=${Date.now()}` : el.dataset.still;
    const v = el.querySelector('video');
    if (v && on !== was) { if (on) { v.currentTime = 0; v.play().catch(() => {}); } else v.pause(); }
    if (on && !was) el.querySelectorAll('.num, b').forEach(b => { if (/^[+]?[\d.]+(%|곳)$/.test(b.textContent.trim())) countUp(b); });
  }));
  const NEXT = ['ArrowRight', 'PageDown', ' ', 'Enter'], PREV = ['ArrowLeft', 'PageUp', 'Backspace'];
  addEventListener('keydown', e => {
    if (e.target.closest && e.target.closest('button') && [' ', 'Enter'].includes(e.key)) return;
    const s = cur(); if (!s) return;
    const total = (steps.get(s) || []).length, n = shownCount(s);
    if (NEXT.includes(e.key) && n < total) { e.preventDefault(); e.stopImmediatePropagation(); setShown(s, n + 1); }
    else if (PREV.includes(e.key) && n > 0) { e.preventDefault(); e.stopImmediatePropagation(); setShown(s, n - 1); }
    else if (NEXT.includes(e.key) || PREV.includes(e.key)) {
      const back = PREV.includes(e.key);
      setTimeout(() => { const t = cur(); if (t && t !== s) setShown(t, back ? (steps.get(t) || []).length : 0); });
    }
  }, true);
  // 처음 열 때와 주소(#번호)로 바로 갈 때는 그 장의 움직임을 처음부터
  steps.forEach((_, s) => setShown(s, 0));
  addEventListener('hashchange', () => setTimeout(() => { const t = cur(); if (t) setShown(t, 0); }));
  // ?step=숫자 로 열면 그 장의 움직임을 그만큼 보여 준 상태로 시작 (대본 검토 화면에서 사용)
  const q = new URLSearchParams(location.search).get('step');
  if (q) setTimeout(() => { const t = cur(); if (t) setShown(t, +q); }, 120);
}
</script>
</body>"""
tail = tail.replace('</body>', STEPS_JS, 1)


# 최종 제출용(자막 없음, 연습용 시간 표시 없음): presentation-final.html
final = (head + '<main id="deck">\n\n' + main + '\n\n</main>' + tail).replace(' · 2분 30초 압축 시안</title>', '</title>')
final = final.replace('</style>', '#time{display:none!important}\n</style>', 1)
(root / 'presentation-final.html').write_text(final, encoding='utf-8')

# 자막: tools/make_subtitles.py가 만든 subtitles/cues.json (넷플릭스 한국어 자막 규격, 12/21 확정 대본)
# 움직임이 나타날 때 그 번호의 자막이 차례로 뜬다. 슬라이드는 위로 줄여 아래 띠에 자막을 둔다(글자와 겹치지 않게).
# C 키로 자막 켜기/끄기.
cues_path = root / 'subtitles' / 'cues.json'
if cues_path.exists():
    SUBS_CSS = """
:root{--band:0px}
body.subs{background:#111}
body.subs .slide{top:calc((100% - var(--band)) / 2)}
#subs{position:fixed;left:0;right:0;bottom:0;height:var(--band);display:none;align-items:center;justify-content:center;pointer-events:none;z-index:6}
body.subs #subs{display:flex}
#subs p{margin:0;text-align:center;color:#fff;font:500 calc(var(--band) * .3)/1.3 "Malgun Gothic",Gulim,sans-serif;text-shadow:0 0 3px #000,0 2px 6px #000}
body.subs .nav{bottom:calc(var(--band) + 8px)}
@media print{#subs{display:none!important}}
</style>"""
    head = head.replace('</style>', SUBS_CSS, 1)
    SUBS_JS = """
<div id="subs" aria-live="polite"><p></p></div>
<script>
{
  const CUES = __CUES__;
  const box = document.querySelector('#subs p');
  const BAND = .13;
  const fit2 = () => {
    const on = document.body.classList.contains('subs');
    const band = on ? Math.round(innerHeight * BAND) : 0;
    document.documentElement.style.setProperty('--band', band + 'px');
    document.documentElement.style.setProperty('--s', Math.min(innerWidth / 1600, (innerHeight - band) / 900));
  };
  document.body.classList.add('subs');
  addEventListener('resize', fit2); fit2();
  let key = '', timers = [];
  const show = lines => { box.innerHTML = lines.map(l => l.replace(/&/g, '&amp;').replace(/</g, '&lt;')).join('<br>'); };
  const play = (slide, step) => {
    timers.forEach(clearTimeout); timers = []; show([]);
    let t = 0;
    for (const c of CUES.filter(c => c.slide === slide && c.step === step)) {
      timers.push(setTimeout(() => show(c.lines), t * 1000));
      t += c.dur;
      timers.push(setTimeout(() => show([]), t * 1000));
      t += 2 / 24;
    }
  };
  setInterval(() => {
    const s = document.querySelector('.slide.on'); if (!s) return;
    const slide = parseInt(location.hash.slice(1), 10) || 1;
    const step = new Set([...s.querySelectorAll('.stp.shown')].map(e => e.dataset.step)).size;
    const k = slide + ':' + step;
    if (k !== key) { key = k; play(slide, step); }
  }, 100);
  addEventListener('keydown', e => {
    if (e.key === 'c' || e.key === 'C' || e.key === 'ㅊ') { document.body.classList.toggle('subs'); fit2(); }
  });
}
</script>
</body>"""
    import json as _json
    cues = _json.loads(cues_path.read_text(encoding='utf-8'))
    tail = tail.replace('</body>', SUBS_JS.replace('__CUES__', _json.dumps([{k: c[k] for k in ('slide', 'step', 'lines', 'dur')} for c in cues], ensure_ascii=False)), 1)

out = head + '<main id="deck">\n\n' + main + '\n\n</main>' + tail
(root / 'presentation-short.html').write_text(out, encoding='utf-8')
print('ok', out.count('<section'), 'sections')
