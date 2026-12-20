---
name: cinetic-motion
description: "用代码做动效发布片、产品更新片、讲解片、字效时调用：不吃AI视频额度，改一个字不用整条重生成，成片和源码一起交付，含可直接改的完整示例脚本。Use when making launch films, product update videos, explainers or kinetic typography from code instead of AI video generation."
---

# 代码动效片（Cinetic 方法，我们自己的话，内容在本文件夹）

来源：Leonxlnx/cinetic v3（MIT，Copyright © 2026 Leonxlnx，https://github.com/Leonxlnx/cinetic ），2026-12-20 实测后改写成我们自己的话，不是照抄原文。想装原版技能：`npx skills add Leonxlnx/cinetic --skill cinetic-studio`。
同文件夹 [`example-render.py`](example-render.py) 是可直接改的完整示例脚本（逐帧画字效 + 合成配乐 + FFmpeg 编码），改文案配色重跑就出新片。

## 为什么用它
AI 生视频改一个字要整条重来、吃额度、画面容易糊。代码动效是逐帧画出来的：文字永远锐利，改文案改配色改一行代码重导出就行，成片和源码都在自己手里。适合发布片、产品更新、讲解、字效；不适合真人出镜，那个走自拍/陪伴视频那条线（见 selfie-vlog-prompts）。

## 实测结论（2026-12-20，我们真跑过的）
- 依赖：Python 3.10+、FFmpeg；原版特效脚本要 numpy + opencv。skia-python 在我们机器缺 libEGL 装不上，但不用它也能跑——PIL 画帧 + numpy + FFmpeg 编码就够。
- 原版自带特效预览 `fx_preview.py` 实测能跑：12.8 秒 640×360@60 特效样片，约 10 秒出片。
- 我们自己做了一条 12 秒 1280×720@30 的发布片，7 秒渲染完，410KB，带合成配乐。画面干净、字锐利。那条片的打法已抽成同文件夹 `example-render.py`（通用版，2026-12-20 复跑验证：12.0 秒、287KB、约 9 秒渲染完）。
- 原版自带节奏检查 `tempo.py` 能跑，会标出画面太静的段落，静音看一遍再决定改不改。
- 没实测的：原版 Remotion kit 路线（Node 22+）我们没跑过，上面结论只覆盖 Python 逐帧路线。

## 打法（导演层）
1. 先写一句话：观众看完能跟朋友复述的那句。拆成几拍，每拍一个短语，画面替文字把话说完。静音也要看懂。
2. 一个阅读位置：同一时间只给一句短话占舞台（1–5 个词最好），基线稳住，周围的东西动得比字多。切镜时保留共同词不动，只换后半句，观众眼睛不用重新找。
3. 前两秒就要有看得见的变化，而且是这个产品独有的变化，不放通用开场、不放静态标题卡。第一帧就不能是空的。
4. 每拍内部有节奏：一句可读的话里塞两三下视觉变化（新拍约每 0.8–2.2 秒一个），冲完给一个干净的落点。画面永远在动：落点带长尾，停留带慢漂移，不许死停、不许线性匀速（循环片除外）。
5. 声音先行：配乐的拍点定切镜点，动作落点对齐重音。没现成曲子就合成简单和弦垫加低频脉冲（示例脚本里就是这么干的），先把节奏立住。用现成音乐先核授权并记出处。
6. 字全程无衬线，大小按手机上能读定；一句话一行、居中、留呼吸感，不堆口号、不玩粗黑大字压人（除非明确要那个风格）。
7. 一个世界：一套配色、一种字体声音、一种材质。换底色/换场景要有故事理由，整帧一起换。
8. 导出后检查：静音看一遍意思通不通，抽帧拼接触表看构图（`ffmpeg -i out.mp4 -ss 3 -frames:v 1 check.png`），有原版就跑 tempo.py 看有没有死段。结尾落版别拖：logo/主张停留约 1–2.5 秒，结尾不加音效、不淡出到空白。
9. 交付成片加渲染脚本，改字改色只改脚本重跑。

## 时长参考
单个功能 16–22 秒，产品更新 20–28 秒，发布片 22–32 秒，视觉文章 25–38 秒。宁可短而密，不要把同一演示拉长。示例脚本是 12 秒的极简版，先跑通再按这个时长扩拍。

## 上手（两条路线）
路线A（我们实测的，零额度）：装 Python 3.10+、FFmpeg、`pip install pillow numpy`，改 `example-render.py` 里的 `BEATS` 文案、`END_TITLE`、配色，跑 `python3 example-render.py out.mp4`。
路线B（原版完整技能）：`npx skills add Leonxlnx/cinetic --skill cinetic-studio` 装进 AI 助手 skills 目录，让它按原版流程导片；原版还带 Remotion kit（Node 22+、FFmpeg 6+）和特效/节奏脚本（`fx_preview.py`、`tempo.py`），这条我们只实测了 Python 脚本部分。

## 和其他技能的分工
动效叫什么名字查 motion-prompt-library；选哪个开源工具查 motion-tools；真人自拍提示词查 selfie-vlog-prompts。这一份管「代码出片怎么导」。
