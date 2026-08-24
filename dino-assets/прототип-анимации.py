#!/usr/bin/env python3
"""
ПРОТОТИП анимации заглатывания кейса. Рендерит кадры и склеивает в mp4.

Это НЕ рабочий код сайта. На сайте то же самое делается на JavaScript и
привязывается к прокрутке, а не ко времени. Ценность этого файла — тайминги,
раскадровка и подобранные коэффициенты: их можно перенести в JS один в один.

Что здесь показано:
  - кейс летит по дуге снизу справа в пасть и уменьшается по дороге
  - динозавр растёт на подлёте и возвращается к обычному размеру
  - замах (anticipation) перед броском
  - сплющивание (squash) в момент хруста
  - комок в горле после глотка
  - финал: обожравшийся садится на жопу

Требует: pip3 install --user Pillow numpy, плюс ffmpeg для склейки.
Запуск:
    python3 прототип-анимации.py
    ffmpeg -y -framerate 60 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4
"""
import os
import math
import shutil
from PIL import Image, ImageDraw, ImageFont

# ---------------- настройки сцены ----------------
W, H = 1280, 720
FPS = 60
DUR = 5.2
N = int(FPS * DUR)

BG = (11, 13, 10)
ACID = (204, 255, 0)
PINK = (255, 46, 159)
CREAM = (234, 255, 208)

DINO_W = 300                # базовая ширина динозавра
DINO_CENTER = (300, 245)    # центр на экране: при росте не съезжает
TILT = 14                   # наклон вперёд-вниз, градусы (вместо генерации позы)
MOUTH = (0.76, 0.40)        # где пасть внутри картинки, доли (после зеркала)
CARD_START = (1010, 650)    # откуда вылетает кейс

FRAMES_DIR = "кадры-анимации"
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FR = "/System/Library/Fonts/Supplemental/Arial.ttf"
fb = lambda s: ImageFont.truetype(FB, s)
fr = lambda s: ImageFont.truetype(FR, s)


def load(name):
    """кадр грузим и зеркалим: исходник смотрит влево, нам нужно вправо"""
    p = os.path.join(FRAMES_DIR, name)
    return Image.open(p).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)


CLOSED = load("01-пасть-закрыта.png")
HALF = load("02-пасть-приоткрыта.png")
GAPE = load("03-пасть-распахнута.png")
STUFFED = load("04-обожрался-сидит.png")


# ---------------- сглаживания ----------------
def ease_out_cubic(t): return 1 - (1 - t) ** 3
def ease_in_cubic(t): return t ** 3
def ease_in_out(t): return 3 * t * t - 2 * t * t * t


def seg(t, a, b):
    """нормализовать t внутри отрезка [a,b] в 0..1"""
    if t <= a:
        return 0.0
    if t >= b:
        return 1.0
    return (t - a) / (b - a)


def rotate_point(px, py, cx, cy, deg):
    """повернуть точку вокруг центра"""
    r = math.radians(deg)
    dx, dy = px - cx, py - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r),
            cy + dx * math.sin(r) + dy * math.cos(r))


def draw_card(size, title, sub):
    w, h = size
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 18,
                        fill=(22, 27, 16, 255), outline=ACID + (255,), width=3)
    if w > 130:
        d.text((22, 22), title, font=fb(max(12, int(w * 0.072))), fill=CREAM)
        d.text((22, 22 + int(w * 0.105)), sub,
               font=fr(max(10, int(w * 0.052))), fill=(138, 149, 128))
        d.rounded_rectangle([22, h - 32, 22 + int(w * 0.46), h - 26], 4, fill=PINK)
    return c


# ---------------- раскадровка (доли от общей длительности) ----------------
T_CARD_IN = (0.04, 0.44)    # кейс летит и читается
T_ANTICIP = (0.22, 0.36)    # замах
T_GROW = (0.22, 0.44)       # рост динозавра
T_HALF = (0.24, 0.30)       # пасть приоткрывается
T_GAPE = (0.30, 0.44)       # пасть распахнута
T_SQUASH = (0.44, 0.56)     # хруст и сплющивание
T_GULP = (0.50, 0.72)       # комок в горле
T_BACK = (0.56, 0.76)       # возврат к покою
T_SIT = (0.80, 0.95)        # финал: садится обожравшийся


def main():
    out = "frames"
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)

    for i in range(N):
        t = i / (N - 1)
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)

        # фоновые угловатые фигуры
        d.polygon([(0, 0), (320, 0), (0, 275)], fill=(18, 24, 12))
        d.polygon([(W, H), (W - 360, H), (W, H - 320)], fill=(26, 10, 20))

        sitting = t >= T_SIT[0]

        if sitting:
            # ---- финал: обожравшийся садится ----
            p = ease_out_cubic(seg(t, *T_SIT))
            src = STUFFED
            scale = 1.0 + 0.18 * p
            tilt = TILT * (1 - p)
            sx = sy = 1.0
            drop = 26 * p                     # оседает вниз
        else:
            grow = ease_out_cubic(seg(t, *T_GROW)) * 0.32
            back = ease_in_out(seg(t, *T_BACK)) * 0.32
            scale = 1.0 + grow - back
            sq = math.sin(math.pi * seg(t, *T_SQUASH))
            sx, sy = 1 + 0.17 * sq, 1 - 0.15 * sq
            tilt = TILT
            drop = 0.0
            if t >= T_GAPE[0] and t < T_SQUASH[0]:
                src = GAPE
            elif t >= T_HALF[0] and t < T_GAPE[0]:
                src = HALF
            else:
                src = CLOSED

        # замах: короткий сдвиг назад перед броском
        anticip = -20 * math.sin(math.pi * seg(t, *T_ANTICIP)) if not sitting else 0

        dw = int(DINO_W * scale * sx)
        dh = int(src.height * (DINO_W * scale / src.width) * sy)
        dino = src.resize((dw, dh), Image.LANCZOS)

        # пасть считаем ДО поворота, потом поворачиваем вместе с картинкой
        mx0, my0 = MOUTH[0] * dw, MOUTH[1] * dh
        if tilt:
            rot = dino.rotate(-tilt, expand=True, resample=Image.BICUBIC)
            ox, oy = (rot.width - dw) / 2, (rot.height - dh) / 2
            mx0, my0 = rotate_point(mx0, my0, dw / 2, dh / 2, tilt)
            mx0, my0 = mx0 + ox, my0 + oy
            dino = rot

        dx = int(DINO_CENTER[0] + anticip - dino.width / 2)
        dy = int(DINO_CENTER[1] + drop - dino.height / 2)
        mouth_x, mouth_y = dx + mx0, dy + my0

        # ---- кейс ----
        if t < T_SQUASH[0]:
            p = seg(t, *T_CARD_IN)
            pe = ease_in_out(p)
            cx = CARD_START[0] + (mouth_x - CARD_START[0]) * pe
            cy = CARD_START[1] + (mouth_y - CARD_START[1]) * pe
            cy -= 95 * math.sin(math.pi * pe)              # дуга полёта
            csz = 1.0 - 0.80 * ease_in_cubic(p)
            cw, ch = max(26, int(300 * csz)), max(17, int(190 * csz))
            card = draw_card((cw, ch), "Бот записи", "Telegram · n8n")
            card = card.rotate(-10 + 30 * pe, expand=True, resample=Image.BICUBIC)
            im.paste(card, (int(cx - card.width / 2), int(cy - card.height / 2)), card)

        im.paste(dino, (dx, dy), dino)

        # ---- комок в горле ----
        if not sitting and T_GULP[0] < t < T_GULP[1]:
            g = ease_in_out(seg(t, *T_GULP))
            gx = mouth_x - 0.26 * dino.width * g
            gy = mouth_y + 0.30 * dino.height * g
            r = 16 * (1 - 0.3 * g) * scale
            d.ellipse([gx - r, gy - r * .78, gx + r, gy + r * .78],
                      fill=(150, 200, 20), outline=(20, 26, 14), width=3)

        d.text((40, H - 50),
               "движение считает код · картинки только для фаз пасти",
               font=fr(17), fill=(110, 122, 100))
        im.save(f"{out}/f{i:04d}.png")

    print("кадров отрисовано:", N)


if __name__ == "__main__":
    main()
