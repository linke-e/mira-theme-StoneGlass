# 石墨琉璃 Stone Glass

Mira 主题插件（`contributes.themes`，数据型，无权限要求）。

![预览](preview/Preview.png)

## v1.1 — 石墨琉璃

能做到的

一套配色（银 `#EBEBEB` + 灰 `#888888` 色系），一暗一亮两个主题：

| 主题 | family | 底色 | 文字 | 强调色 |
|---|---|---|---|---|
| 银灰·玻璃 | light | #EBEBEB | #3F3F3F | #555555 |
| 石墨·玻璃 | dark | #1B1B1E | #EBEBEB | #9A9AA0 |

玻璃材质（参考 dsh-liuli-ui-enhance 的 Fluent 亚克力思路，落在 Mira 主题体系内）：

- **玻璃透明**：`surfaceOpacity: 0.58` 面板半透明 + `--th-window` rgba 半透明窗口底
- **玻璃磨砂**：窗口底层为插件自带纹理（silver.webp / graphite.webp，程序生成，~24 KB），`blur: 14` 磨砂铺底

做不到的：

- 「用户上传图片作背景 + 颜色跟随图片自动定制」：Mira 当前无此通道；默认配色为银灰系。
- 字号 / 动效总开关：Mira 自带设置（设置 › 外观与语言）。
- 字体名、字重、窗口缩放、平滑滚动：当前 Mira 版本没有这些设置项，主题文件也禁止携带字体/CSS。

## 文件结构

```
plugin.json           Agent Plugins 1.0 manifest（extensions["pro.mira"]）
pro.mira/themes/      dark-glass.json / light-glass.json
pro.mira/assets/      graphite.webp / silver.webp
pro.mira/ui/guide.html  主题指南页（自包含 HTML，contributes.settings 入口）
tools/                构建脚本（生成纹理与主题 JSON）
preview/              纹理与模拟预览 PNG
```

## 构建与预览

```sh
python tools/make_backgrounds.py   # 生成纹理
python tools/build_themes.py       # 生成主题 JSON
mirasim-publish plugin check <dir> # 校验
python tools/build_pack.py         # 等价打包到 ../aurora-glass-dist（plugin pack 在 Windows 有递归 bug）
mirasim-publish plugin dev <dist>  # 热挂载预览；--off 卸载
```
