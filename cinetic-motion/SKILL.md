---
name: cinetic-motion
description: "用代码做动效发布片、产品更新片、讲解片时调用：不吃AI视频额度，改一个字不用整条重生成，成片和源码一起交付。Use when making launch films, product update videos, explainers or kinetic typography from code instead of AI video generation."
---

# 代码动效片（Cinetic 方法，咱自己的话）

来源：Leonxlnx/cinetic v3（MIT，2026-12-20 实测）。本体装在硬盘 `~/workspace/tools/cinetic/`，技能原文在 `skills/cinetic-studio/SKILL.md`，特效脚本在同目录 `scripts/`。这份是我们验过之后留下的打法，不照抄原文。

## 为什么用它
AI 生视频改一个字要整条重来、吃额度、画面容易糊。代码动效是逐帧画出来的：文字永远锐利，改文案改配色改一行代码重导出就行，成片和源码都在自己手里。适合发布片、产品更新、讲解、字效；不适合真人出镜，那个走陪伴视频那条线。

## 实测结论（2026-12-20）
- 依赖：Python 3.10+、FFmpeg；特效脚本要 numpy + opencv。skia-python 在咱机器缺 libEGL 装不上，但不用它也能跑——PIL 画帧 + numpy + FFmpeg 编码就够。
- 自带特效预览 `fx_preview.py` 实测能跑：12.8 秒 640×360@60 特效样片，约 10 秒出片。
- 咱自己做了一条 12 秒 1280×720@30 的仓库发布片（渲染脚本 `~/workspace/video-projects/cinetic-test/render.py`），7 秒渲染完，410KB，带合成配乐。画面干净、字锐利。
- 自带节奏检查 `tempo.py` 能跑，会标出画面太静的段落，静音看一遍再决定改不改。

## 打法
1. 先写一句话：观众看完能跟朋友复述的那句。拆成几拍，每拍一个短语，画面替文字把话说完。
2. 一个阅读位置：同一时间只给一句短话占舞台，基线稳住，周围的东西动得比字多。切镜时保留共同词不动，只换后半句，观众眼睛不用重新找。
3. 前两秒就要有看得见的变化，而且是这个产品独有的变化，不放通用开场。
4. 每拍内部有节奏：一句可读的话里塞两三下视觉变化，冲完给一个干净的落点。
5. 声音先行：配乐的拍点定切镜点，动作落点对齐重音。没现成曲子就合成简单和弦垫加低频脉冲，先把节奏立住。
6. 导出后检查：静音看一遍意思通不通，抽帧拼接触表看构图，跑 tempo.py 看有没有死段。
7. 交付成片加渲染脚本，改字改色只改脚本重跑。

## 时长参考
单个功能 16–22 秒，产品更新 20–28 秒，发布片 22–32 秒。宁可短而密，不要把同一演示拉长。

## 和咱其他技能的分工
动效叫什么名字查 motion-prompt-library；选哪个开源工具查 motion-tools；真人陪伴视频查 waner_companion_video；网页玻璃质感查 liquid-glass-ui。这一份管「代码出片怎么导」。
