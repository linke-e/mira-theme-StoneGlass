# -*- coding: utf-8 -*-
"""生成银灰玻璃主题（一暗一亮）。

设计语言（参考 dsh-liuli-ui-enhance 的 Fluent 亚克力思路，落在 Mira 主题体系内）：
- 玻璃透明 = surfaceOpacity（面板半透明）+ rgba 窗口底 token
- 玻璃磨砂 = 背景纹理 blur（Mira 主题体系内磨砂的唯一载体）
- 默认配色 = 银 #EBEBEB + 灰 #888888 色系（亮）；石墨灰暗端（暗）
"""
import json
from pathlib import Path

OUT = Path(r"E:\ZcodeWorkspace2\mira-theme-plugin\pro.mira\themes")
OUT.mkdir(parents=True, exist_ok=True)

MOTION = {"run": "beam", "pointer": "light", "select": "liquid", "message": "rise"}

# 银灰玻璃（亮）：bg 银 #EBEBEB，面板近白玻璃，正文深灰（#888 亮度不够 4.5 只作次级），
# accent 用深灰 #555555（on 银 5.3:1，#EBEBEB on 它 5.3:1）
LIGHT = {
    "file": "light-glass.json",
    "label": "银灰·玻璃",
    "family": "light",
    "colors": {"bg": "#ebebeb", "chrome": "#e2e2e3", "fg": "#3f3f3f", "accent": "#555555"},
    "tokens": {
        "--accent-text": "#4d4d4d",
        "--accent-fg": "#ebebeb",
        "--th-action": "#555555",
        "--th-action-fg": "#ebebeb",
        "--th-menu-on": "#dcdcdc",
        "--th-bubble": "#f7f7f7",
        "--th-bubble-own": "#dedee0",
        "--th-window": "rgba(226, 226, 227, 0.20)",
        "--edge-subtle": "rgba(136, 136, 136, 0.28)",
        "--th-dropdown": "rgba(245, 245, 245, 0.82)",
        "--th-modal-bg": "rgba(245, 245, 245, 0.78)",
        "--th-row-on": "rgba(85, 85, 85, 0.22)",
        "--th-selected-bg": "rgba(85, 85, 85, 0.18)",
        "--th-row-hover": "rgba(85, 85, 85, 0.10)",
        # 表面系显式声明（surfaceOpacity 只乘显式声明的表面 token）
        "--surface-0": "#ebebeb",
        "--surface-1": "#e2e2e3",
        "--surface-2": "#e0e0e0",
        "--surface-3": "#d9d9d9",
        "--surface-elev": "rgba(245, 245, 245, 0.82)",
        "--pane-bg": "rgba(242, 242, 242, 0.68)",
        "--th-surface": "var(--surface-0)",
        "--th-sidebar": "var(--surface-1)",
        "--th-panel": "var(--surface-2)",
        "--th-panel-alt": "#e3e3e3",
        "--th-inset": "#e8e8e8",
        "--th-control-bg": "#e8e8e8",
        "--th-control-bg-h": "#e2e2e2",
        "--term-bg": "var(--surface-0)",
    },
    "style": {"corners": "round"},
    "surfaceOpacity": 0.5,
    "image": {"source": "assets/silver.webp", "opacity": 0.5, "blur": 36, "brightness": 1.0},
    "mobile_position": [60, 50],
}

# 石墨玻璃（暗）：#888 灰系的暗端做底，银 #EBEBEB 做文字，玻璃面板深灰半透
DARK = {
    "file": "dark-glass.json",
    "label": "石墨·玻璃",
    "family": "dark",
    "colors": {"bg": "#1b1b1e", "chrome": "#141416", "fg": "#ebebeb", "accent": "#9a9aa0"},
    "tokens": {
        "--accent-text": "#a8a8ae",
        "--accent-fg": "#141416",
        "--th-action": "#a8a8ae",
        "--th-action-fg": "#141416",
        "--th-menu-on": "#333338",
        "--th-bubble": "#28282c",
        "--th-bubble-own": "#33333a",
        "--th-window": "rgba(20, 20, 22, 0.20)",
        "--edge-subtle": "rgba(136, 136, 136, 0.24)",
        "--th-dropdown": "rgba(34, 34, 38, 0.82)",
        "--th-modal-bg": "rgba(34, 34, 38, 0.78)",
        "--th-row-on": "rgba(235, 235, 235, 0.14)",
        "--th-selected-bg": "rgba(235, 235, 235, 0.12)",
        "--th-row-hover": "rgba(235, 235, 235, 0.08)",
        # 表面系显式声明（surfaceOpacity 只乘显式声明的表面 token）
        "--surface-0": "#1b1b1e",
        "--surface-1": "#141416",
        "--surface-2": "#29292c",
        "--surface-3": "#313134",
        "--surface-elev": "rgba(34, 34, 38, 0.82)",
        "--pane-bg": "rgba(27, 27, 30, 0.68)",
        "--th-surface": "var(--surface-0)",
        "--th-sidebar": "var(--surface-1)",
        "--th-panel": "var(--surface-2)",
        "--th-panel-alt": "#242427",
        "--th-inset": "#1e1e21",
        "--th-control-bg": "#1e1e21",
        "--th-control-bg-h": "#252528",
        "--term-bg": "var(--surface-0)",
    },
    "style": {"corners": "round"},
    "surfaceOpacity": 0.5,
    "image": {"source": "assets/graphite.webp", "opacity": 0.55, "blur": 36, "brightness": 1.0},
    "mobile_position": [70, 50],
}


def build(spec):
    img = {
        "area": "window",
        "source": spec["image"]["source"],
        "size": "cover",
        "position": [50, 50],
        "opacity": spec["image"]["opacity"],
        "blur": spec["image"]["blur"],
        "brightness": spec["image"]["brightness"],
        "mobile": {"position": spec["mobile_position"], "size": "cover"},
    }
    return {
        "label": spec["label"],
        "family": spec["family"],
        "colors": spec["colors"],
        "tokens": spec["tokens"],
        "style": spec["style"],
        "motion": MOTION,
        "surfaceOpacity": spec["surfaceOpacity"],
        "images": [img],
    }


for spec in (LIGHT, DARK):
    path = OUT / spec["file"]
    path.write_text(json.dumps(build(spec), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path.name)
