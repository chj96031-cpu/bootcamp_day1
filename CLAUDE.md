# CLAUDE.md

## 이 프로젝트는

**[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업**

제주 콘텐츠 AI 부트캠프 3기의 DDA 기업 과제(공간 팝업 연출 + 브랜드)다. 제주 구옥 한 채를 걸으며 만들고, 맛보고, 담아 가고, 다시 오겠다는 약속을 거는 **가상 팝업 행사**를 기획하고, 브랜드·홍보물·홈페이지·발표자료를 만든다. 발표는 2026-12-23(수).

- 핵심 문장: 요즘 팝업의 흐름은 "사서 가져가기"에서 "만들어 가져가기", "나를 넣어 가져가기"로 옮겨 가고 있다.
- 공간 순서: 1 올레 → 2 정낭(들어가는 문) → 3 안거리·밖거리 → 4 정지 → 5 눌굽 → 6 고팡 → 7 정낭(나가는 문)

## 무엇을 참고할까

| 알고 싶은 것 | 파일 |
|---|---|
| 새 대화를 시작할 때 | `continue.md` |
| 날짜별로 한 일 | `개발일지.md` |
| 정한 내용과 이유 (가장 먼저 확인) | `dos/기획결정.md` |
| 기획 전체 | `dos/기획서.md`, `nulgup-proposal.html` |
| 최종 발표자료 (11장) | `presentation-final.html` |
| 자막 있는 연습본 | `presentation-short.html` |
| 발표자료 원본 (수치, 운영 계획, 출처 포함) | `presentation.html` |
| 발표 대본 | `dos/발표대본.md`, `발표대본.html` |
| 로고, 컬러 | `logo.html`, `nulgup-logo.svg`, `nulgup-logo-full.svg`, `palette.html` |
| 홍보물 | `poster.html`, `instagram.html`, `goods.html` |
| AI 에이전트를 정한 근거 | `dos/AI에이전트_조사.md` |

`logo-*`, `poster-*`, `slogan-*`, `style-options.html` 등 나머지 HTML은 비교용 시안 기록이다. 최종본으로 쓰지 않는다.

### 공개된 주소

| 무엇 | 주소 | 올라가는 곳 |
|---|---|---|
| 발표자료 | https://chj96031-cpu.github.io/bootcamp_day1/presentation-final.html | 이 저장소의 `다른-톤` 브랜치 |
| 발표 대본 | https://chj96031-cpu.github.io/bootcamp_day1/script.html | 이 저장소의 `다른-톤` 브랜치 (`발표대본.html`과 같은 내용) |
| 홈페이지 | https://nulgup-web.vercel.app | 옆 폴더 `../nulgup-web` (비공개 저장소)의 `main` |

## 만들고 고치는 방법

**자동으로 만들어지는 파일은 직접 고치지 않는다.** 원본이나 도구를 고친 뒤 이 폴더에서 다시 만든다.

| 결과물 | 고칠 곳 | 다시 만들기 |
|---|---|---|
| `presentation-final.html`, `presentation-short.html` | `tools/make_short_deck.py`, `presentation.html` | `python -I tools/make_short_deck.py` |
| `발표대본.html` | `dos/발표대본.md` | `python -I tools/make_script_view.py` |
| `subtitles/` 자막 | `tools/make_subtitles.py` | `python -I tools/make_subtitles.py` 다음 `make_short_deck.py` |
| 채팅 GIF, 홈페이지 영상, QR | `../nulgup-web`, `tools/make_demo_media.py` | `python -I tools/make_demo_media.py chat home qr` |

- 대본 문장이 바뀌면 `dos/발표대본.md`와 `tools/make_subtitles.py`를 함께 고친다.
- 로컬에서 볼 때는 `.claude/launch.json`의 `nulgup-local` 서버(http://localhost:8765)를 쓴다. 이 주소는 이 컴퓨터에서만 열린다.
- `main`에 푸시해도 공개 발표자료는 바뀌지 않는다. `다른-톤` 브랜치에도 바뀐 파일(이미지, 영상 포함)을 올리고 실제 주소에서 확인한다.
- 홈페이지는 커밋 이메일이 GitHub 계정과 연결되어 있지 않으면 Vercel이 배포를 막는다. 그 저장소에서는 GitHub 계정의 noreply 이메일로 커밋하고, 푸시한 뒤 실제 주소에 반영됐는지 확인한다.

## 지켜야 할 것

- 모든 결과물의 제목은 "[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업"으로 쓴다.
- 컬러: 현무암 먹 `#303234`, 동백잎 `#41594a`, 동백 꽃 `#a8343c`, 한지 `#f4f0e8`
- 서체: 슬로건 Diphylleia, 제목 Hahmlet, 본문 Gowun Dodum
- 실제 가게의 이름과 로고는 쓰지 않는다. 협업 가게는 모두 가상이다.
- 홍보물에 AI로 만든 사진을 쓰지 않고, 제주어 말투도 쓰지 않는다. 제목은 감성적인 문구보다 내용이 바로 보이게 쓴다.
- 체험 접수 에이전트는 이름, 전화번호, 온라인 결제를 받지 않는다. 배포된 홈페이지의 대화창은 AI가 아니라 규칙으로 답하는 체험판이므로 그렇게 설명한다.
- 확정된 발표자료, 대본, 로고는 사용자가 말하기 전에 바꾸지 않는다.

## 일하는 방식

- 답변은 쉬운 한국어로 짧게 쓴다.
- 바꾼 것은 먼저 보여 주고, 사용자가 확인하면 바꾼 내용을 제목으로 커밋하고 푸시한다.
- "브라우저에 띄워"는 Claude 앱 안의 브라우저 창을 뜻한다.

## 개발일지 규칙 (작업이 끝날 때마다)

파일을 바꾼 작업이 끝나면, 마무리 답변을 하기 전에 `개발일지.md`에 기록을 이어 적는다.

1. **맨 아래에 이어 적는다.** 지난 기록은 지우거나 고쳐 쓰지 않는다. 틀린 내용을 찾으면 새 기록에 "정정"으로 적는다.
2. **오늘 날짜 제목이 있으면 그 아래에 더하고**, 없으면 `## YYYY-MM-DD (요일) · 한 줄 요약`을 새로 만든다.
3. 아래 항목 중 해당하는 것만 짧게 적는다.
   - **한 일**: 무엇을 바꿨는지와 파일 이름
   - **결정**: 사용자가 정한 것과 이유
   - **고친 문제**: 문제, 원인, 해결
   - **남은 일**: 못 끝냈거나 확인하지 못한 것
4. 확인하지 않은 것을 확인했다고 적지 않는다.
5. 질문에 답만 했거나 파일을 바꾸지 않은 작업은 적지 않는다.
6. 이 저장소는 **공개**다. 이메일, 전화번호, 비밀번호, 키는 적지 않는다.
7. 일지는 그 작업과 같은 커밋에 넣는다. 다음 할 일이나 현재 상태가 바뀌었으면 `continue.md`도 함께 고친다.
