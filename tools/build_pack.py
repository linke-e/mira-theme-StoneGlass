# -*- coding: utf-8 -*-
"""等价 plugin pack：校验过，做干净自包含复制。

输出目录放在插件目录外（E:\\ZcodeWorkspace2\\aurora-glass-dist），
避免 `plugin pack` 把输出放进源目录造成的自我递归复制（Windows 实测 bug）。
排除构建工具与预览材料，只带运行所需：plugin.json、README.md、pro.mira/**。
"""
import shutil
from pathlib import Path

SRC = Path(r"E:\ZcodeWorkspace2\mira-theme-plugin")
OUT = Path(r"E:\ZcodeWorkspace2\aurora-glass-dist")

if OUT.exists():
    # 只清空内容、保留根目录本身：整体删除会让 dev 挂载的 watcher 失效（Windows）
    for child in OUT.iterdir():
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

KEEP_FILES = ["plugin.json", "README.md"]
(OUT / "pro.mira" / "themes").mkdir(parents=True)
(OUT / "pro.mira" / "assets").mkdir(parents=True)
(OUT / "pro.mira" / "ui").mkdir(parents=True)

for name in KEEP_FILES:
    shutil.copy2(SRC / name, OUT / name)

for sub in ("themes", "assets", "ui"):
    for f in (SRC / "pro.mira" / sub).iterdir():
        shutil.copy2(f, OUT / "pro.mira" / sub / f.name)

total = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
print("packed ->", OUT)
for f in sorted(OUT.rglob("*")):
    if f.is_file():
        print(f"  {f.relative_to(OUT)}  {f.stat().st_size} B")
print(f"total: {total/1024:.1f} KB")
