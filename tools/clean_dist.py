# -*- coding: utf-8 -*-
"""迭代删除超深嵌套的 dist 目录（\\ 路径前缀支持超长路径）。"""
import os
from pathlib import Path

target = r"E:\ZcodeWorkspace2\mira-theme-plugin\dist"
root = "\\\\?\\" + os.path.abspath(target)

files_n = dirs_n = 0
stack, dirs = [root], []
while stack:
    p = stack.pop()
    try:
        entries = os.listdir(p)
    except OSError:
        continue
    for e in entries:
        full = os.path.join(p, e)
        if os.path.isdir(full):
            stack.append(full)
        else:
            try:
                os.remove(full)
                files_n += 1
            except OSError as ex:
                print("file fail", str(ex)[:90])
    dirs.append(p)

for d in reversed(dirs):
    try:
        os.rmdir(d)
        dirs_n += 1
    except OSError as ex:
        print("dir fail", str(ex)[:90])
        break

print("deleted files:", files_n, "dirs:", dirs_n)
print("dist still exists:", Path(target).exists())
