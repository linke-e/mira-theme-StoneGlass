# -*- coding: utf-8 -*-
"""生成银灰系玻璃主题的两张背景纹理（亮：银 / 暗：石墨），供磨砂 blur 使用。"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

OUT = Path(r"E:\ZcodeWorkspace2\mira-theme-plugin\pro.mira\assets")
OUT.mkdir(parents=True, exist_ok=True)

W, H = 2560, 1600
random.seed(88)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, bottom):
    w, h = size
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        c = lerp(top, bottom, y / (h - 1))
        for x in range(w):
            px[x, y] = c
    return img


def glow(img, cx, cy, radius, color, alpha):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    steps = 14
    for i in range(steps, 0, -1):
        r = radius * i / steps
        a = int(alpha * (1 - i / (steps + 1)) ** 1.6)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (a,))
    layer = layer.filter(ImageFilter.GaussianBlur(radius / 3))
    img.alpha_composite(layer)


def grain(img, strength, amount=0.035):
    noise = Image.effect_noise(img.size, strength).convert("L")
    return Image.blend(img.convert("RGB"), Image.merge("RGB", (noise, noise, noise)), amount)


def make_silver():
    """亮：银 #EBEBEB 系，柔和大光斑 + 极淡纹理，供磨砂。"""
    img = vertical_gradient((W, H), (238, 238, 238), (214, 214, 216)).convert("RGBA")
    glow(img, int(W * 0.22), int(H * 0.16), 950, (255, 255, 255), 130)
    glow(img, int(W * 0.80), int(H * 0.28), 800, (232, 233, 236), 90)
    glow(img, int(W * 0.52), int(H * 0.90), 1100, (198, 199, 203), 80)
    glow(img, int(W * 0.92), int(H * 0.82), 500, (176, 178, 184), 55)
    return grain(img, 8)


def make_graphite():
    """暗：石墨灰系（#888 灰的暗端），柔光斑。"""
    img = vertical_gradient((W, H), (30, 30, 33), (20, 20, 23)).convert("RGBA")
    glow(img, int(W * 0.22), int(H * 0.16), 950, (74, 74, 80), 90)
    glow(img, int(W * 0.80), int(H * 0.28), 800, (56, 56, 62), 80)
    glow(img, int(W * 0.52), int(H * 0.90), 1100, (44, 44, 49), 85)
    glow(img, int(W * 0.92), int(H * 0.82), 500, (96, 96, 104), 45)
    return grain(img, 7)


make_silver().save(OUT / "silver.webp", "WEBP", quality=84, method=6)
make_graphite().save(OUT / "graphite.webp", "WEBP", quality=84, method=6)

# 预览大图
preview = Path(r"E:\ZcodeWorkspace2\mira-theme-plugin\preview")
preview.mkdir(exist_ok=True)
make_silver().resize((1280, 800), Image.LANCZOS).save(preview / "silver.png", "PNG", optimize=True)
make_graphite().resize((1280, 800), Image.LANCZOS).save(preview / "graphite.png", "PNG", optimize=True)

for f in sorted(OUT.iterdir()):
    print(f.name, f.stat().st_size)
