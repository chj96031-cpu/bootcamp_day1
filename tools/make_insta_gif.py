"""[눌굽, 제주가 쌓이는 집]-제주 구옥 복합 문화 팝업 · 인스타그램 미리보기 GIF 만들기

images/insta/ 의 t1~t6.png(피드), s1~s2.png(스토리)를 휴대폰 화면에 넣어
- feed.gif  : 피드 게시물을 한 장씩 넘기는 모습
- story.gif : 스토리 두 장이 번갈아 나오는 모습
을 만듭니다. (화면은 일반적인 SNS 모양으로 그렸고, 실제 앱 로고는 넣지 않았어요)

다시 만들기: python tools/make_insta_gif.py
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'images', 'insta')
S = 2                      # 2배로 그린 뒤 줄여서 선을 매끄럽게
SW = 512                   # 화면 너비(1배 기준)
BZ = 14                    # 휴대폰 테두리
SH = 1002                  # 화면 높이
PW, PH = SW + BZ * 2, SH + BZ * 2
BG = (255, 255, 255)
INK = (38, 38, 38)
GREY = (142, 142, 142)
HANDLE = 'nulgup_jeju'

F = lambda size, bold=False: ImageFont.truetype(
    'C:/Windows/Fonts/malgunbd.ttf' if bold else 'C:/Windows/Fonts/malgun.ttf', int(size * S))
s = lambda v: int(round(v * S))


def load(name):
    return Image.open(os.path.join(SRC, name + '.png')).convert('RGB')


FEED = [load(f't{i}') for i in range(1, 7)]
STORY = [load('s1'), load('s2')]

# 프로필 사진: 1번 장의 로고 부분을 잘라 동그랗게
_logo = FEED[0].crop((250, 250, 830, 830))


def avatar(d, img, cx, cy, r, ring=None):
    if ring:
        d.ellipse([s(cx - r - 3), s(cy - r - 3), s(cx + r + 3), s(cy + r + 3)], outline=ring, width=s(2))
    a = _logo.resize((s(r * 2), s(r * 2)), Image.LANCZOS)
    m = Image.new('L', a.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, a.width - 1, a.height - 1], fill=255)
    img.paste(a, (s(cx - r), s(cy - r)), m)


def heart(d, x, y, w, col, width=2.2):
    pts = []
    for i in range(61):
        t = i / 60 * 2 * math.pi
        hx = 16 * math.sin(t) ** 3
        hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((s(x + w / 2 + hx * w / 34), s(y + w / 2 - hy * w / 34)))
    d.line(pts, fill=col, width=s(width), joint='curve')


def comment(d, x, y, w, col):
    d.ellipse([s(x), s(y), s(x + w), s(y + w)], outline=col, width=s(2.2))
    d.line([(s(x + w * .12), s(y + w * .78)), (s(x + w * .02), s(y + w * 1.02)), (s(x + w * .3), s(y + w * .94))], fill=col, width=s(2.2), joint='curve')


def plane(d, x, y, w, col):
    p = [(x, y + w * .08), (x + w, y), (x + w * .62, y + w), (x + w * .45, y + w * .52), (x, y + w * .08)]
    d.line([(s(a), s(b)) for a, b in p], fill=col, width=s(2.2), joint='curve')
    d.line([(s(x + w * .45), s(y + w * .52)), (s(x + w), s(y))], fill=col, width=s(2))


def bookmark(d, x, y, w, col):
    p = [(x, y), (x + w * .8, y), (x + w * .8, y + w), (x + w * .4, y + w * .7), (x, y + w), (x, y)]
    d.line([(s(a), s(b)) for a, b in p], fill=col, width=s(2.2), joint='curve')


def status(d, dark=False):
    col = (255, 255, 255) if dark else INK
    d.text((s(30), s(11)), '9:41', font=F(15, True), fill=col)
    bx = SW - 60
    for i in range(4):
        h = 4 + i * 2.5
        d.rectangle([s(bx + i * 5), s(26 - h), s(bx + i * 5 + 3), s(26)], fill=col)
    d.rounded_rectangle([s(SW - 36), s(14), s(SW - 12), s(27)], radius=s(3), outline=col, width=s(1.4))
    d.rectangle([s(SW - 33), s(17), s(SW - 17), s(24)], fill=col)


def phone(screen):
    """화면 이미지를 휴대폰 테두리에 넣고 1배 크기로 줄임"""
    ph = Image.new('RGB', (s(PW), s(PH)), BG)
    d = ImageDraw.Draw(ph)
    d.rounded_rectangle([0, 0, s(PW) - 1, s(PH) - 1], radius=s(58), fill=(28, 29, 31))
    m = Image.new('L', screen.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, screen.width - 1, screen.height - 1], radius=s(46), fill=255)
    ph.paste(screen, (s(BZ), s(BZ)), m)
    d.rounded_rectangle([s(PW / 2 - 52), s(BZ + 8), s(PW / 2 + 52), s(BZ + 34)], radius=s(13), fill=(0, 0, 0))
    return ph.resize((PW, PH), Image.LANCZOS)


# ───────── 피드 ─────────
IMG_Y = 40 + 50 + 56          # 상태줄 + 위 막대 + 게시물 머리
IW, IH = SW, int(SW * 1350 / 1080)
FEED_S = [im.resize((s(IW), s(IH)), Image.LANCZOS) for im in FEED]


def feed_base():
    sc = Image.new('RGB', (s(SW), s(SH)), BG)
    d = ImageDraw.Draw(sc)
    status(d)
    # 위 막대: 계정 이름
    d.text((s(18), s(48)), HANDLE, font=F(21, True), fill=INK)
    heart(d, SW - 86, 52, 24, INK)
    plane(d, SW - 44, 54, 22, INK)
    d.line([(0, s(90)), (s(SW), s(90))], fill=(235, 235, 235), width=s(1))
    # 게시물 머리
    avatar(d, sc, 34, 118, 17, ring=(168, 52, 60))
    d.text((s(60), s(101)), HANDLE, font=F(14.5, True), fill=INK)
    d.text((s(60), s(120)), '제주시 원도심', font=F(12.5), fill=INK)
    for i in range(3):
        d.ellipse([s(SW - 30 + i * 7), s(117), s(SW - 27 + i * 7), s(120)], fill=INK)
    # 아래 글
    y = IMG_Y + IH
    heart(d, 14, y + 12, 26, INK)
    comment(d, 56, y + 13, 24, INK)
    plane(d, 96, y + 14, 23, INK)
    bookmark(d, SW - 36, y + 13, 25, INK)
    d.text((s(16), s(y + 50)), '좋아요 128개', font=F(14.5, True), fill=INK)
    d.text((s(16), s(y + 72)), HANDLE, font=F(14.5, True), fill=INK)
    tw = d.textlength(HANDLE + ' ', font=F(14.5, True)) / S
    d.text((s(16 + tw), s(y + 72)), '제주 구옥 한 채가 3월에 문을 엽니다.', font=F(14.5), fill=INK)
    d.text((s(16), s(y + 94)), "곡식을 쌓던 자리 '눌굽'에, 이번엔 당신의 제주가…", font=F(14.5), fill=INK)
    d.text((s(16), s(y + 118)), '댓글 12개 모두 보기 · 2시간 전', font=F(13), fill=GREY)
    # 아래 탭 막대
    ny = SH - 58
    d.line([(0, s(ny)), (s(SW), s(ny))], fill=(235, 235, 235), width=s(1))
    xs = [SW * (i + .5) / 5 for i in range(5)]
    c = xs[0]; d.line([(s(c - 11), s(ny + 26)), (s(c), s(ny + 15)), (s(c + 11), s(ny + 26)), (s(c + 11), s(ny + 38)), (s(c - 11), s(ny + 38)), (s(c - 11), s(ny + 26))], fill=INK, width=s(2.4), joint='curve')
    c = xs[1]; d.ellipse([s(c - 10), s(ny + 15), s(c + 7), s(ny + 32)], outline=INK, width=s(2.2)); d.line([(s(c + 5), s(ny + 30)), (s(c + 11), s(ny + 37))], fill=INK, width=s(2.4))
    c = xs[2]; d.rounded_rectangle([s(c - 11), s(ny + 15), s(c + 11), s(ny + 37)], radius=s(6), outline=INK, width=s(2.2)); d.line([(s(c), s(ny + 20)), (s(c), s(ny + 32))], fill=INK, width=s(2.2)); d.line([(s(c - 6), s(ny + 26)), (s(c + 6), s(ny + 26))], fill=INK, width=s(2.2))
    c = xs[3]; d.rounded_rectangle([s(c - 11), s(ny + 15), s(c + 11), s(ny + 37)], radius=s(6), outline=INK, width=s(2.2)); d.polygon([(s(c - 3), s(ny + 21)), (s(c - 3), s(ny + 31)), (s(c + 5), s(ny + 26))], fill=INK)
    avatar(d, sc, xs[4], ny + 26, 12)
    return sc


FEED_BASE = feed_base()


def feed_frame(offset, idx_dot, finger=None):
    """offset: 넘긴 정도(0=1번 장, 1=2번 장 …)"""
    sc = FEED_BASE.copy()
    d = ImageDraw.Draw(sc)
    i0 = int(math.floor(offset)); fr = offset - i0
    x0 = -fr * IW
    for k in (i0, i0 + 1):
        if 0 <= k < len(FEED_S):
            sc.paste(FEED_S[k], (s(x0 + (k - i0) * IW), s(IMG_Y)))
    # 몇 번째 장인지
    lab = f'{idx_dot + 1}/{len(FEED)}'
    d.rounded_rectangle([s(SW - 56), s(IMG_Y + 14), s(SW - 12), s(IMG_Y + 40)], radius=s(13), fill=(30, 30, 30))
    d.text((s(SW - 34), s(IMG_Y + 27)), lab, font=F(12.5, True), fill=(255, 255, 255), anchor='mm')
    # 점 표시
    y = IMG_Y + IH + 24; n = len(FEED)
    for k in range(n):
        cx = SW / 2 + (k - (n - 1) / 2) * 11
        col = (0, 149, 246) if k == idx_dot else (200, 200, 200)
        d.ellipse([s(cx - 3), s(y - 3), s(cx + 3), s(y + 3)], fill=col)
    if finger:
        fx, fy = finger
        ov = Image.new('RGBA', sc.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse([s(fx - 22), s(fy - 22), s(fx + 22), s(fy + 22)], fill=(255, 255, 255, 120), outline=(60, 60, 60, 110), width=s(2))
        sc = Image.alpha_composite(sc.convert('RGBA'), ov).convert('RGB')
    return phone(sc)


def ease(t):
    return t * t * (3 - 2 * t)


def build_feed():
    frames, durs = [], []
    n = len(FEED)
    for k in range(n):
        frames.append(feed_frame(k, k)); durs.append(1600 if k else 2000)
        if k == n - 1:
            break
        steps = 7
        for j in range(1, steps + 1):
            t = ease(j / steps)
            fx = 400 - 300 * (j / steps)
            frames.append(feed_frame(k + t, k + 1 if t > .5 else k, finger=(fx, IMG_Y + IH * .55)))
            durs.append(40)
    # 마지막 장 → 첫 장으로 빠르게 되감기
    steps = 12
    for j in range(1, steps + 1):
        t = ease(j / steps)
        off = (n - 1) * (1 - t)
        frames.append(feed_frame(off, round(off))); durs.append(35)
    return frames, durs


# ───────── 스토리 ─────────
ST_Y, ST_H = 40, int(SW * 1920 / 1080)
STORY_S = [im.resize((s(SW), s(ST_H)), Image.LANCZOS) for im in STORY]


def story_screen(img_index, progress, slide=None):
    sc = Image.new('RGB', (s(SW), s(SH)), (0, 0, 0))
    d = ImageDraw.Draw(sc)
    status(d, dark=True)
    m = Image.new('L', (s(SW), s(ST_H)), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s(SW) - 1, s(ST_H) - 1], radius=s(12), fill=255)
    if slide is None:
        sc.paste(STORY_S[img_index], (0, s(ST_Y)), m)
    else:
        a, b, t = slide        # a에서 b로 t만큼 (왼쪽으로 밀기)
        x = -t * SW
        sc.paste(STORY_S[a], (s(x), s(ST_Y)), m)
        sc.paste(STORY_S[b], (s(x + SW), s(ST_Y)), m)
    if slide is None:
        # 위쪽을 살짝 어둡게 해서 흰 글자가 읽히게
        sh = Image.new('L', (1, s(90)))
        for yy in range(s(90)):
            sh.putpixel((0, yy), int(185 * (1 - yy / s(90)) ** 1.3))
        dark = Image.new('RGB', (s(SW), s(90)), (0, 0, 0))
        region = sc.crop((0, s(ST_Y), s(SW), s(ST_Y + 90)))
        sc.paste(Image.composite(dark, region, sh.resize((s(SW), s(90)))), (0, s(ST_Y)))
        d = ImageDraw.Draw(sc)
        # 진행 막대 2칸
        gap, pad = 4, 8
        w = (SW - pad * 2 - gap) / 2
        for k in range(2):
            x = pad + k * (w + gap)
            d.rounded_rectangle([s(x), s(ST_Y + 8), s(x + w), s(ST_Y + 11)], radius=s(1.5), fill=(150, 150, 150))
            fill = 1 if k < img_index else (progress if k == img_index else 0)
            if fill > 0:
                d.rounded_rectangle([s(x), s(ST_Y + 8), s(x + w * fill), s(ST_Y + 11)], radius=s(1.5), fill=(255, 255, 255))
        avatar(d, sc, 26, ST_Y + 34, 15)
        d.text((s(48), s(ST_Y + 25)), HANDLE, font=F(14, True), fill=(255, 255, 255))
        tw = d.textlength(HANDLE, font=F(14, True)) / S
        d.text((s(56 + tw), s(ST_Y + 25)), '3시간', font=F(13), fill=(225, 225, 225))
        d.line([(s(SW - 30), s(ST_Y + 26)), (s(SW - 16), s(ST_Y + 40))], fill=(255, 255, 255), width=s(2.2))
        d.line([(s(SW - 30), s(ST_Y + 40)), (s(SW - 16), s(ST_Y + 26))], fill=(255, 255, 255), width=s(2.2))
    # 아래 답장 칸
    by = ST_Y + ST_H + 8
    d.rounded_rectangle([s(14), s(by), s(SW - 96), s(by + 38)], radius=s(19), outline=(170, 170, 170), width=s(1.4))
    d.text((s(30), s(by + 19)), '메시지 보내기', font=F(13.5), fill=(230, 230, 230), anchor='lm')
    heart(d, SW - 82, by + 6, 25, (255, 255, 255))
    plane(d, SW - 42, by + 8, 23, (255, 255, 255))
    return phone(sc)


def build_story():
    frames, durs = [], []
    for k in range(2):
        steps = 16
        for j in range(steps + 1):
            frames.append(story_screen(k, j / steps)); durs.append(170)
        durs[-1] = 500
        for j in range(1, 9):
            frames.append(story_screen(k, 1, slide=(k, 1 - k, ease(j / 8)))); durs.append(40)
    return frames, durs


def save(frames, durs, name):
    # 모든 장면이 색표 하나를 함께 쓰게 해서, 바뀐 부분만 저장되도록(용량 줄이기)
    keys = [f for f, dur in zip(frames, durs) if dur >= 400]   # 멈춰 있는 장면들
    hw, hh = frames[0].width // 2, frames[0].height // 2
    sample = Image.new('RGB', (hw * len(keys), hh))
    for i, f in enumerate(keys):
        sample.paste(f.resize((hw, hh)), (i * hw, 0))
    table = sample.quantize(colors=255, method=Image.MEDIANCUT)
    pal = [f.quantize(palette=table, dither=Image.FLOYDSTEINBERG if dur >= 150 else Image.NONE)
           for f, dur in zip(frames, durs)]
    out = os.path.join(SRC, name)
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=durs, loop=0, optimize=True, disposal=1)
    print(name, len(frames), 'frames', round(os.path.getsize(out) / 1e6, 2), 'MB', frames[0].size)


if __name__ == '__main__':
    save(*build_feed(), 'feed.gif')
    save(*build_story(), 'story.gif')
