# -*- coding: utf-8 -*-
"""合成银灰玻璃主题的窗口模拟预览图（磨砂纹理 + 半透明面板）。"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"E:\ZcodeWorkspace2\mira-theme-plugin")
W, H = 1600, 1000

FONTS = [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf", r"C:\Windows\Fonts\arial.ttf"]


def font(size):
    for p in FONTS:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()


def mock(texture, c, out_name, corners=28):
    # 底：bg 色与纹理按图片 opacity 混合，再整体 16px 磨砂（对齐主题 images.blur）
    img = Image.open(ROOT / "pro.mira" / "assets" / texture).convert("RGBA").resize((W, H), Image.LANCZOS)
    base = Image.new("RGBA", (W, H), c["bg"] + (255,))
    img = Image.blend(base, img, c["img_op"]).filter(ImageFilter.GaussianBlur(16))
    # 窗口底层 --th-window（alpha 0.20）
    win = Image.new("RGBA", (W, H), c["chrome"] + (int(255 * 0.20),))
    img.alpha_composite(win)

    def layer_panel(x0, y0, x1, y1, color, radius):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle([x0, y0, x1, y1], radius, fill=color + (int(255 * 0.12),))
        return layer

    img.alpha_composite(layer_panel(0, 0, 260, H, c["sidebar"], 0))
    img.alpha_composite(layer_panel(0, 0, W, 64, c["chrome"], 0))
    img.alpha_composite(layer_panel(300, 96, W - 24, H - 110, c["panel"], corners))
    img.alpha_composite(layer_panel(340, H - 90, W - 64, H - 30, c["input"], 16))

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([18, 96, 242, 152], 12, fill=c["bubble"] + (int(255 * 0.12),))
    d.ellipse([32, 114, 44, 126], fill=c["accent"] + (255,))
    f_name, f_text, f_small = font(15), font(16), font(12)
    d.text((56, 112), "设计周报", font=f_name, fill=c["fg"] + (255,))
    for i, t in enumerate(("素材整理", "会议纪要", "待办清单")):
        d.text((56, 170 + i * 44), t, font=f_small, fill=c["fg_sub"] + (220,))
    d.text((296, 22), "琉璃浮光 · 设计周报", font=f_text, fill=c["fg"] + (255,))
    d.ellipse([W - 60, 22, W - 36, 46], fill=c["accent"] + (200,))
    d.rounded_rectangle([340, 130, 900, 208], 18, fill=c["bubble"] + (int(255 * 0.12),))
    d.text((362, 148), "把这次的配色方案整理成对比表", font=f_text, fill=c["fg"] + (255,))
    d.rounded_rectangle([W - 640, 232, W - 64, 330], 18, fill=c["bubble_own"] + (int(255 * 0.12),))
    d.text((W - 616, 252), "好的，整理如下：① 银灰主色 #EBEBEB", font=f_text, fill=c["fg"] + (255,))
    d.text((W - 616, 292), "② 灰阶辅助 #888888 ③ 强调 #555555", font=f_text, fill=c["fg"] + (255,))
    d.text((364, H - 70), "输入消息…", font=f_small, fill=c["fg_sub"] + (200,))
    d.rounded_rectangle([W - 200, H - 78, W - 90, H - 42], 12, fill=c["accent"] + (255,))
    d.text((W - 174, H - 70), "发送", font=f_small, fill=c["accent_fg"] + (255,))
    img.convert("RGB").save(ROOT / "preview" / out_name, "PNG", optimize=True)
    print(out_name)


LIGHT = dict(bg=(235, 235, 235), chrome=(226, 226, 227), sidebar=(226, 226, 227), panel=(247, 247, 247),
             fg=(63, 63, 63), fg_sub=(116, 116, 116), accent=(85, 85, 85), accent_fg=(235, 235, 235),
             bubble=(247, 247, 247), bubble_own=(222, 222, 224), input=(232, 232, 232), img_op=0.5)
DARK = dict(bg=(27, 27, 30), chrome=(20, 20, 22), sidebar=(20, 20, 22), panel=(40, 40, 44),
            fg=(235, 235, 235), fg_sub=(171, 171, 171), accent=(154, 154, 160), accent_fg=(20, 20, 22),
            bubble=(40, 40, 44), bubble_own=(51, 51, 58), input=(30, 30, 33), img_op=0.55)

mock("silver.webp", LIGHT, "mock-light-glass.png")
mock("graphite.webp", DARK, "mock-dark-glass.png")
