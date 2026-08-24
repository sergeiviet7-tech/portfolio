#!/usr/bin/env python3
"""
Перекрашивает бежевое пузо динозавра в утверждённый лимонный цвет
и вырезает синий фон. Работает на любом кадре, сгенерированном
от base-popart-beige.png.

Зачем так, а не генерацией: одинаковый оттенок пуза на ВСЕХ кадрах.
Если каждый кадр генерить сразу лимонным, оттенок гуляет и в анимации
пузо мерцает.

Требует: pip3 install --user Pillow numpy
Использование:
    python3 пузо-в-лимонный.py вход.png выход.png            # с обрезкой по персонажу
    python3 пузо-в-лимонный.py вход.png выход.png --no-crop   # без обрезки

ВАЖНО про --no-crop: для кадров анимации обрезку делать НЕЛЬЗЯ. У распахнутой
пасти габарит больше, чем у закрытой, поэтому при независимой обрезке кадры
разъедутся и персонаж будет прыгать при подмене. Кадры анимации гоняем
с --no-crop: тогда они остаются в исходном холсте и выровнены по построению.
Обрезка нужна только для одиночных картинок вроде dino-idle.png.
"""
import sys
import numpy as np
from PIL import Image

# --- утверждённые параметры (не менять без пересогласования) ---
LEMON_HUE = 60.0     # целевой оттенок пуза
LEMON_SAT = 0.60     # насыщенность
LEMON_VAL = 1.06     # множитель яркости
BLUE_BG = (0x4F, 0xB0, 0xDE)   # цвет фона генерации
BLUE_TOL = 0.19      # порог вырезания фона


def rgb_to_hsv(a):
    mx, mn = a.max(2), a.min(2)
    d = mx - mn
    v = mx
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    h = np.zeros_like(mx)
    m = d > 1e-6
    i = m & (mx == r); h[i] = ((g - b)[i] / d[i]) % 6
    i = m & (mx == g); h[i] = ((b - r)[i] / d[i]) + 2
    i = m & (mx == b); h[i] = ((r - g)[i] / d[i]) + 4
    return h * 60.0, s, v


def hsv_to_rgb(h, s, v):
    hh = h / 60.0
    i = np.floor(hh).astype(int) % 6
    f = hh - np.floor(hh)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    out = np.zeros(h.shape + (3,), np.float32)
    for k, (rr, gg, bb) in enumerate(
            [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]):
        sel = (i == k)
        out[:, :, 0][sel] = rr[sel]
        out[:, :, 1][sel] = gg[sel]
        out[:, :, 2][sel] = bb[sel]
    return out


def main(src, dst, crop=True):
    im = Image.open(src).convert('RGB')
    a = np.array(im).astype(np.float32) / 255.0
    h, s, v = rgb_to_hsv(a)

    # бежевые/тановые области: оттенок 18..58, заметная насыщенность, не тень
    belly = (h >= 18) & (h <= 58) & (s > 0.18) & (v > 0.35)
    print(f'пикселей пуза: {int(belly.sum())}')

    h2, s2, v2 = h.copy(), s.copy(), v.copy()
    h2[belly] = LEMON_HUE
    s2[belly] = np.clip(LEMON_SAT + s[belly] * 0.25, 0, 1)
    v2[belly] = np.clip(v[belly] * LEMON_VAL, 0, 1)
    rgb = (hsv_to_rgb(h2, s2, v2) * 255).clip(0, 255).astype(np.uint8)

    # вырезаем синий фон по расстоянию до его цвета
    dist = np.sqrt(((rgb.astype(np.float32) - np.array(BLUE_BG)) ** 2).sum(2))
    alpha = np.where(dist < BLUE_TOL * 441.0, 0, 255).astype(np.uint8)

    out = Image.fromarray(np.dstack([rgb, alpha]))
    if crop:
        out = out.crop(out.split()[3].getbbox())   # обрезка по границам персонажа
    out.save(dst)
    print(f'готово: {dst}  размер {out.size}  обрезка: {"да" if crop else "нет"}')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        sys.exit('использование: python3 пузо-в-лимонный.py вход.png выход.png [--no-crop]')
    main(args[0], args[1], crop='--no-crop' not in sys.argv)
