"""[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업 · 발표 자막 만들기

dos/발표대본.md(12/21 확정 대본)를 넷플릭스 한국어 자막 규격에 맞게 나눈 자막.
  - 한 줄 16자 이하 (한글 1자, 영문·숫자·공백·문장부호 0.5자), 최대 2줄
  - 16자를 넘을 때만 2줄, 여러 방법이 있으면 아랫줄이 긴 피라미드 모양
  - 줄 끝에 마침표·쉼표 없음, 작품·캠페인 이름은 작은따옴표 ‘ ’
  - 한 자막 5/6초 이상 7초 이하, 읽기 속도 초당 12자 이하
  - 흰 글자, 가운데 정렬, 화면 아래 (슬라이드 글자와 겹치지 않게 아래 띠에)

만드는 것
  subtitles/nulgup-presentation.ko.srt  발표 시간 순서대로 이어 붙인 자막 파일 (녹화 영상용)
  subtitles/cues.json                   발표자료(presentation-short.html)가 쓰는 자막 (움직임 번호별)

다시 만들기: python tools/make_subtitles.py  →  python tools/make_short_deck.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (슬라이드 번호, 움직임 순서, 번호, [자막, ...])  자막 안의 ' / '는 줄바꿈
CUES = [
    (1, 0, '▶ 1장', ['제주를 기억하고 / 다시 찾게 만드는 곳', '제주 구옥 / 복합 문화 팝업 눌굽입니다']),
    (2, 0, '▶ 2장', ['팝업 행사와 박람회에 다녀왔을 때 / 어떤 기억이 남았나요?', '혹시 산 물건만 남지 않았나요?']),
    (2, 1, '2-1', ['대부분의 박람회는 / 보고 사는 곳입니다', '사지 않으면 남는 게 없었습니다']),
    (2, 2, '2-2', ['그래서 겪고, 만들고 / 약속하는 곳을 기획했습니다']),
    (2, 3, '2-3', ['요즘 팝업은 / 나를 넣어 가져가는 곳입니다']),
    (3, 0, '▶ 3장', ['제주 이야기를 담을 곳으로 / 제주 구옥의 구조를 골랐습니다']),
    (3, 1, '3-2', ['제주만의 독특한 / 가옥 구조인 올레에서 정낭까지', '번호를 따라 걷습니다']),
    (3, 2, '3-3', ['또한 여기에 / 제주에 다시 올 마음을 넣었습니다']),
    (4, 0, '▶ 4장', ['제주는 다시 오는 여행지입니다']),
    (4, 1, '4-1', ['방문객의 90.1%가 / 다시 찾은 사람입니다']),
    (4, 2, '4-2', ['95.2%는 / 다시 오고 싶다고 답했습니다']),
    (4, 3, '4-3', ['제주도도 ‘제주와의 약속’ / 캠페인을 했습니다', '눌굽은 그 약속을 / 정낭에 직접 겁니다']),
    (5, 0, '▶ 5장', ['브랜드 이름은 눌굽입니다', '눌굽은 집에서 곡식을 / 쌓아 두던 자리를 말합니다',
                    '여기에 제주의 기억이 / 쌓이는 집이라는 뜻을 담았습니다']),
    (6, 0, '▶ 6장', ['구성한 팝업 공간의 요소들입니다']),
    (6, 1, '6-2', ['구옥의 공간마다 / 다른 체험을 넣었습니다']),
    (6, 2, '6-3', []),  # 그냥 넘기기
    (7, 0, '▶ 7장', ['정낭을 이용하여 / 다시 오는 약속을 만듭니다']),
    (7, 1, '7-1', ['정낭에 걸린 막대 하나는 / 곧 돌아온다는 뜻입니다']),
    (7, 2, '7-3', ['엽서에 / 다음 여행 약속을 적어 겁니다', '걸어 둔 약속은 / 다음 회차에 전시되고', '다시 와서 찾을 수 있습니다']),
    (8, 0, '▶ 8장', ['체험 강사로 일할 때, 접수와 / 손님 응대가 가장 힘들었습니다', '그 일을 / AI 에이전트에게 맡겼습니다']),
    (8, 1, '8-2', ['조건을 되묻고 / 접수 번호까지 줍니다']),
    # 시연: 채팅 접수 GIF가 접수 번호까지 갈 때까지 말없이 보여 주는 시간
    (9, 0, '▶ 9장', ['눌굽을 알리는 홍보물입니다']),
    (9, 1, '9-3', ['엽서와 키링, 방향제 상자 / 공간 사인까지', '함께 디자인했습니다']),
    (9, 2, '9-4', ['홈페이지에서 구옥을 둘러보고 / 바로 신청합니다']),
    (10, 0, '▶ 10장', ['이 팝업 행사의 기대효과입니다']),
    (10, 1, '10-1', ['방문객은 약속을, 가게는 무대를 / 제주도는 재방문을 얻습니다']),
    (10, 2, '10-2', ['운영 수익은 체험비, 판매 / 수수료 세 가지입니다']),
    (11, 0, '▶ 11장', ['정낭에 막대 하나가 걸려 있으면 / 곧 돌아온다는 뜻입니다']),
    (11, 1, '11-2', ['눌굽에서 / 곧 돌아올 약속을 걸어 주세요', '감사합니다']),
]
DEMO_AFTER = (8, 1)   # 이 움직임 뒤에 시연을 보여 주는 시간
DEMO_SEC = 7

MAX_LINE, MAX_CPS, MIN_DUR, MAX_DUR = 16, 12, 5 / 6, 7.0
SPEAK_CPS = 4.6       # 말하는 속도(한글 글자/초): 자막이 떠 있는 시간
GAP = 2 / 24          # 자막 사이 2프레임


def width(t):
    return sum(1 if '\uac00' <= c <= '\ud7a3' else 0.5 for c in t)


def speak_sec(text):
    hangul = sum(1 for c in text if '\uac00' <= c <= '\ud7a3')
    return hangul / SPEAK_CPS + 0.3


def check(text):
    lines = text.split(' / ')
    errs = []
    if len(lines) > 2:
        errs.append('3줄 이상')
    for ln in lines:
        if width(ln) > MAX_LINE:
            errs.append(f'{width(ln)}자 넘침: {ln}')
        if re.search(r'[.,]$', ln):
            errs.append(f'줄 끝 마침표·쉼표: {ln}')
    if len(lines) == 2 and width(''.join(lines)) + 0.5 <= MAX_LINE:
        errs.append('한 줄에 들어가는데 두 줄로 나눔')
    return errs


cues, problems, t = [], [], 0.0
for slide, step, no, texts in CUES:
    for text in texts:
        dur = min(MAX_DUR, max(MIN_DUR, speak_sec(text)))
        chars = width(text.replace(' / ', ' '))
        if chars / dur > MAX_CPS:
            dur = min(MAX_DUR, chars / MAX_CPS)
        problems += [f'{no} {e}' for e in check(text)]
        if chars / dur > MAX_CPS:
            problems.append(f'{no} 읽기 속도 넘침: {text}')
        cues.append({'slide': slide, 'step': step, 'no': no, 'lines': text.split(' / '), 'dur': round(dur, 2),
                     'start': round(t, 3), 'end': round(t + dur, 3)})
        t += dur + GAP
    if (slide, step) == DEMO_AFTER:
        t += DEMO_SEC

if problems:
    raise SystemExit('규격 어긋남:\n' + '\n'.join(problems))


def ts(sec):
    ms = round(sec * 1000)
    return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'


out = ROOT / 'subtitles'
out.mkdir(exist_ok=True)
srt = '\n'.join(f'{i}\n{ts(c["start"])} --> {ts(c["end"])}\n' + '\n'.join(c['lines']) + '\n' for i, c in enumerate(cues, 1))
(out / 'nulgup-presentation.ko.srt').write_text(srt, encoding='utf-8')
(out / 'cues.json').write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding='utf-8')
print(f'ok {len(cues)} cues, 끝 {ts(t)} (시연 {DEMO_SEC}초 포함), 최대 한 줄 {max(width(l) for c in cues for l in c["lines"])}자')
