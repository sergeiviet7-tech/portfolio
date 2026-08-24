#!/usr/bin/env python3
"""
Достаёт кадры из сгенерированного видео и делает из них спрайты с прозрачным
фоном: вырезает фон и перекрашивает бежевое пузо в лимонный.

Зачем нужен: редактор картинок (nano-banana-edit) не умеет менять только ноги,
он перерисовывает персонажа целиком, и в цикле ходьбы хвост с телом дёргаются.
Видеомодель держит персонажа неизменным между кадрами — это её прямая работа.
Поэтому цикл ходьбы делаем видеомоделью, а потом разбираем ролик на спрайты.
Само видео на сайт НЕ идёт, оно только источник кадров.

Цвет фона определяется по углу кадра автоматически, порог мягкий, чтобы не
рвать чёрную обводку.

Требует: pip3 install --user Pillow numpy, плюс ffmpeg.
Использование:
    python3 видео-в-спрайты.py ролик.mp4 папка_вывода [--fps 12]
"""
import os
import sys
import shutil
import subprocess
import numpy as np
from PIL import Image

# --- параметры лимонного пуза, те же, что в пузо-в-лимонный.py ---
LEMON_HUE, LEMON_SAT, LEMON_VAL = 60.0, 0.60, 1.06
KEY_LOW, KEY_SOFT = 28.0, 22.0     # порог вырезания фона и ширина растушёвки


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


def belly_to_lemon(rgb):
    a = rgb.astype(np.float32) / 255.0
    h, s, v = rgb_to_hsv(a)
    belly = (h >= 18) & (h <= 58) & (s > 0.18) & (v > 0.35)
    h2, s2, v2 = h.copy(), s.copy(), v.copy()
    h2[belly] = LEMON_HUE
    s2[belly] = np.clip(LEMON_SAT + s[belly] * 0.25, 0, 1)
    v2[belly] = np.clip(v[belly] * LEMON_VAL, 0, 1)
    return (hsv_to_rgb(h2, s2, v2) * 255).clip(0, 255).astype(np.uint8), int(belly.sum())


def main(video, outdir, fps=12):
    tmp = os.path.join(outdir, "_raw")
    shutil.rmtree(outdir, ignore_errors=True)
    os.makedirs(tmp)

    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video,
                    "-vf", f"fps={fps}", os.path.join(tmp, "f%03d.png")], check=True)
    names = sorted(os.listdir(tmp))
    print(f"кадров извлечено: {len(names)}")

    for n, name in enumerate(names, 1):
        im = Image.open(os.path.join(tmp, name)).convert("RGB")
        a = np.array(im).astype(np.float32)

        # цвет фона берём из угла каждого кадра: он может слегка плыть
        bg = a[8:48, 8:48].reshape(-1, 3).mean(0)

        rgb, _ = belly_to_lemon(np.array(im))
        dist = np.sqrt(((a - bg) ** 2).sum(2))
        alpha = np.clip((dist - KEY_LOW) / KEY_SOFT, 0, 1)

        out = Image.fromarray(np.dstack([rgb, (alpha * 255).astype(np.uint8)]))
        out.save(os.path.join(outdir, f"{n:03d}.png"))

    shutil.rmtree(tmp)
    print(f"спрайтов готово: {len(names)} в {outdir}")
    print("ВАЖНО: кадры НЕ обрезаны по персонажу — они в общем холсте и")
    print("выровнены по построению. Обрезать по отдельности нельзя.")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit("использование: python3 видео-в-спрайты.py ролик.mp4 папка [--fps 12]")
    f = 12
    if "--fps" in sys.argv:
        f = int(sys.argv[sys.argv.index("--fps") + 1])
    main(args[0], args[1], f)
