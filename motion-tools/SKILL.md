---
name: motion-tools
description: "做动效/讲解/产品拆解视频、网页UI动效选工具时调用：20个开源动效工具加6个UI动效组件库，每个写清干什么、什么时候用、怎么装怎么调用、授权和实测状态，内容主体在本文件。Use when choosing a tool for motion graphics, explainer video, 3D product reveal, beat-synced cuts, timed captions, animated web UI components."
---

# 动效工具箱（20个工具 + 6个UI组件库，内容在本文件）

思路就一句话：不靠文生视频抽卡，让 AI 写代码拍片，每个环节用一个专业工具。
这份不用全装。用到哪个环节，照下面那一节的最小命令装哪个、上手哪个；链接只是出处。
来源：X @iskunzhenbai 动效工具清单帖 https://x.com/iskunzhenbai/status/2133751633297441225 ；UI组件库帖 https://x.com/iskunzhenbai/status/2134109849575457196 （2026-12-20 并入）。
实测状态说明：「已实测」= 我们真跑过；「未实测」= 只做了索引和授权核对（2026-12-20 查 GitHub 仓库授权），装之前先小样验证，别直接上正片。

## 先按活选工具（30秒版）
- 产品发布片/字效/改字不用重生成 → 先看 cinetic-motion 文件夹（代码逐帧画），或 Remotion。
- 网页界面动画、落地页动效 → GSAP / Motion + 下面6个UI组件库挑现成件。
- 产品3D展示/拆解 → Three.js 打底，拆解看 anatomy-reveal，物理看 react-three-rapier。
- 讲解科普（公式几何）→ Manim。
- 卡鼓点剪辑 → librosa 找拍点 + FFmpeg 切。
- 字幕打轴（每个字第几秒）→ WhisperX。
- 找免费音乐音效图片 → Openverse（逐个看授权）。

## 写代码出画面

### Remotion — 用 React 代码渲染视频
- 干什么：把 React 组件当视频帧渲染，画面、字幕、数据图表都能用代码精确控，改文案不用重生成。
- 什么时候用：产品发布片、数据视频、批量套模板出片（同一版式换文案换图出很多条）。
- 最小上手：`npx create-video@latest` 建项目 → 改 `src/` 里的组件 → `npx remotion render` 导出 mp4。需要 Node.js。
- 授权：特殊授权（非 MIT）——个人和3人以内小公司免费，更大团队/公司要买授权，商用前看官网条款。
- 实测状态：未实测（我们发布片走的是 PIL+FFmpeg 逐帧路线，见 cinetic-motion）。出处：https://github.com/remotion-dev/remotion

### Remotion Skills — 官方给 AI 的技能包
- 干什么：教 AI 助手怎么正确写 Remotion 代码的官方技能文件集合。
- 什么时候用：让 AI 帮你写 Remotion 时先装它，少踩 API 过时/写法错的坑。
- 最小上手：按仓库说明把技能文件夹放进你的 AI 助手 skills 目录，再让它写 Remotion。
- 授权：仓库未标注标准开源授权，用前看仓库内说明。
- 实测状态：未实测。出处：https://github.com/remotion-dev/skills

### GSAP — 动画时间轴
- 干什么：把一串动作排成一条时间线精确控先后、缓动、循环，网页动画的老牌引擎。
- 什么时候用：落地页滚动动画、复杂编排的入场/转场、需要「第0.3秒这个动、第0.6秒那个动」时。
- 最小上手：`npm install gsap`，然后 `gsap.timeline().to(".box",{x:100,duration:.6}).to(".title",{opacity:1})`。
- 授权：免费使用有自己的条款（非 MIT），商用插件有付费档，用前看官网。
- 实测状态：未实测。出处：https://github.com/greensock/GSAP

### Motion — 弹簧物理动效和转场
- 干什么：React/JS 动效库，弹簧物理、布局动画、页面转场做得丝滑（原 Framer Motion 团队）。
- 什么时候用：React 界面里元素进出、列表重排、弹窗展开要「有弹性不生硬」时。
- 最小上手：`npm install motion`，React 里 `import { motion } from "motion/react"`，给元素加 `animate`/`transition={{type:"spring"}}`。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/motiondivision/motion

### motion-design-skill — 动效好不好看的章法
- 干什么：给 AI 的动效设计技能：迪士尼动画12法则、缓动曲线、节奏与编排原则。
- 什么时候用：动效能动但看着廉价/生硬时，让 AI 先读它再改缓动和节奏。
- 最小上手：把仓库技能文件放进 AI 助手 skills 目录，改动效前喊它调用。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/LottieFiles/motion-design-skill

### Lottie — 轻量矢量动效
- 干什么：把 After Effects 导出的动画 JSON 在网页/App 里播放，文件小、缩放不糊。
- 什么时候用：图标动效、加载动画、空状态插画动起来，不想放视频文件时。
- 最小上手：`npm install lottie-web`，`lottie.loadAnimation({container, renderer:"svg", loop:true, path:"anim.json"})`。动画 JSON 从设计师导出或现成库拿。
- 授权：MIT（播放器）；动画素材本身看各自授权。
- 实测状态：未实测。出处：https://github.com/airbnb/lottie-web

### Manim — 公式几何变动画
- 干什么：Python 框架，把数学公式、几何图形、图表做成讲解动画（3Blue1Brown 那种）。
- 什么时候用：科普讲解、公式推导、数据/几何概念可视化。
- 最小上手：`pip install manim`，写一个 Scene 类，`manim -pqh scene.py MyScene` 渲染。依赖较重（LaTeX 等），先小样。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/ManimCommunity/manim

### hairline — 插图变交互线稿
- 干什么：把普通插图变成能响应鼠标的等距动态线稿（React 友好）。
- 什么时候用：落地页想有个「活」的线稿插画、鼠标划过有反馈时。
- 最小上手：按仓库说明装包、把插图喂给组件；先看仓库示例再套自己的图。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/lucasmarkes/hairline

## 3D和产品拆解

### Three.js — 网页3D场景
- 干什么：网页里摆3D模型、灯光、材质、摄像机运镜，3D 产品展示的地基。
- 什么时候用：产品能转能缩放的展示页、3D 讲解、粒子/空间感画面。
- 最小上手：`npm install three`，建 Scene/Camera/Renderer，加载模型（GLTFLoader），渲染循环里转模型或移相机。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/mrdoob/three.js

### Blender — 专业3D全家桶
- 干什么：3D建模、骨骼绑定、角色动画、专业渲染，桌面软件不是库。
- 什么时候用：要从零建模型、做角色动画、渲高质量3D片时；只展示已有模型用 Three.js 更轻。
- 最小上手：官网下载安装，建模/导入模型 → 打光 → 动画关键帧 → 渲染输出序列帧或视频。也能命令行批量渲染：`blender -b file.blend -a`。
- 授权：GPL（免费商用，改源码分发要遵守 GPL）。
- 实测状态：未实测。出处：https://github.com/blender/blender

### anatomy — 机械内部结构示意图
- 干什么：给 AI 的技能：把复杂机械/产品内部结构做成等距交互示意图。
- 什么时候用：讲清「这东西里面长什么样」、结构拆解图时。
- 最小上手：技能文件放进 AI 助手 skills 目录，描述要拆解的对象让它生成。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/wheresryan22/anatomy

### anatomy-reveal — 产品3D爆炸拆解视频
- 干什么：给 AI 的技能：产品零件分离、展开、再组装的爆炸图式拆解视频。
- 什么时候用：产品发布要秀内部结构、零件逐个飞出再合体那种镜头。
- 最小上手：技能文件放进 AI 助手 skills 目录，按它流程备产品图/模型再生成。
- 授权：MIT。
- 实测状态：未实测（我们列为做产品拆解时优先拉的）。出处：https://github.com/annnguyentt/anatomy-reveal-skill

### react-three-rapier — 3D物理
- 干什么：给 React Three Fiber 加 Rapier 物理引擎：重力、碰撞、掉落、堆叠。
- 什么时候用：3D 场景里东西要真实地掉、撞、滚时。
- 最小上手：`npm install @react-three/rapier`，场景外包 `<Physics>`，物体包 `<RigidBody>`。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/pmndrs/react-three-rapier

### react-postprocessing — 电影后期效果
- 干什么：给 React Three Fiber 加后期：辉光、景深、背景虚化、噪点等。
- 什么时候用：3D 画面太平、想要电影感光晕/虚化时。
- 最小上手：`npm install @react-three/postprocessing`，场景里加 `<EffectComposer><Bloom/></EffectComposer>` 这类组合。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/pmndrs/react-postprocessing

### three.quarks — 粒子特效
- 干什么：Three.js 粒子系统：火焰、烟雾、火花、雪花这类 VFX。
- 什么时候用：3D/网页画面要加粒子氛围时。
- 最小上手：`npm install three.quarks`，按仓库示例建 ParticleSystem 加进场景。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/Alchemist0823/three.quarks

### Tweakpane — 实时调参数面板
- 干什么：给画面加一个拖拽调参小面板，实时看光影/动画参数变化。
- 什么时候用：调动效/3D 参数靠猜太慢，想边拖边看时；交付前把面板摘掉。
- 最小上手：`npm install tweakpane`，`new Pane()` 后 `pane.addBinding(params,"speed",{min:0,max:2})`。
- 授权：MIT。
- 实测状态：未实测。出处：https://github.com/cocopon/tweakpane

## 声音、字幕、成片

### Openverse — 开放授权素材搜索
- 干什么：搜开放授权的音乐、音效、图片素材（WordPress 维护）。
- 什么时候用：缺配乐/音效/配图又怕版权时先来这搜。
- 最小上手：直接用 openverse.org 网页搜，或调它的 API；**每个素材单独看授权条件**（有的要署名、有的禁商用），下载时把授权页存档。
- 授权：平台代码 MIT；素材逐个不同。
- 实测状态：未实测。出处：https://github.com/WordPress/openverse

### librosa — 分析音乐节拍
- 干什么：Python 音频分析库：找鼓点/拍点、节奏、音高，画面跟着音乐卡。
- 什么时候用：卡点剪辑、字效/切镜对齐重音、自动找副歌高潮段。
- 最小上手：`pip install librosa`，然后：
  ```python
  import librosa
  y, sr = librosa.load("music.mp3")
  tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
  print(librosa.frames_to_time(beats, sr=sr))  # 每个拍点在第几秒
  ```
  拿拍点时间去定切镜/字效落点。
- 授权：ISC（宽松，类似 MIT）。
- 实测状态：未实测（我们缺口清单第一位，卡点视频直接用得上）。出处：https://github.com/librosa/librosa

### WhisperX — 带时间戳的字幕
- 干什么：语音识别 + 强制对齐，生成每个词第几秒的字幕（词级时间戳），还能分说话人。
- 什么时候用：讲解/口播视频字幕打轴、逐字高亮字幕、按字幕切片段。
- 最小上手：`pip install whisperx`，`whisperx audio.mp3 --model small --language zh --output_format srt`（模型大小按机器选，首次会下载模型）。
- 授权：BSD-2-Clause。
- 实测状态：未实测（我们缺口清单第二位）。出处：https://github.com/m-bain/whisperX

### FFmpeg — 拼接合成导出
- 干什么：音视频瑞士军刀：拼接、音画合成、转格式、抽帧、压缩、加字幕。
- 什么时候用：几乎每条片的最后一步；代码逐帧画的帧序列也靠它编码成片。
- 最小上手：系统包管理器装 `ffmpeg`。常用：
  - 帧序列合成：`ffmpeg -framerate 30 -i frame%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`
  - 给视频配音：`ffmpeg -i video.mp4 -i audio.wav -c:v copy -c:a aac -shortest out.mp4`
  - 抽一帧检查：`ffmpeg -i out.mp4 -ss 3 -frames:v 1 check.png`
- 授权：LGPL/GPL（看编译选项），正常使用和商用出片没问题，分发改版源码才要注意。
- 实测状态：**已实测**——我们代码动效片的编码、合成配乐都靠它（见 cinetic-motion）。出处：https://github.com/FFmpeg/FFmpeg

## 网页UI动效组件库（6个）
直接让 AI 从零写界面容易模板化、没审美参照；先来这里挑现成组件、参考版式，再改成自己的。都是复制粘贴式，用哪个拿哪个，不整库装。免费和付费件混着的，用前看清授权。以下6个我们均未逐个实测，挑件时先看它标注的授权和依赖（多为 React + Tailwind + Motion）。

- React Bits：免费 React 动效组件，文字动画、动态背景、光标特效这类花活多。什么时候用：落地页首屏、标题字效、背景太素想加点动静时先来这挑。怎么拿：官网选组件 → 复制代码进项目 → 改文案配色。https://reactbits.dev
- Aceternity UI：200多个可复制的 React + Tailwind + Motion 组件、整块版式和落地页模板，走高级感路线。什么时候用：官网/营销页要一整块好看的版式（首屏、卡片墙、定价区）又不想从零搭时。注意有付费模板区。https://ui.aceternity.com
- Motion Primitives：开源动效组件小积木，复制粘贴、好改。什么时候用：界面大体有了，只缺一两个精致小过渡（文字 morph、弹窗、折叠展开）时。https://motion-primitives.com
- Cult UI：基于 shadcn 的组件、动效区块和整套模板，面向 TypeScript/Next.js 项目复制粘贴。什么时候用：项目本来就是 Next.js + shadcn，要成块的现成版式时。https://cult-ui.com
- Animate UI：给 Radix UI、Base UI、React Aria 的动效原语，基于 Motion，换个 import 就让 shadcn 组件动起来。什么时候用：已有 shadcn/Radix 组件不想重写、只想给它加上动画时。https://animate-ui.com
- Libraries.dev：UI 组件库和模型的导航站，汇总各家库。什么时候用：不知道该用哪个库时先来这查、对比，再去对应库里挑组件。https://libraries.dev

分工：这6个管挑现成组件；liquid-glass-ui（我们自己的界面质感技能，未公开）管玻璃质感和精修数值；motion-prompt-library 管动效叫什么名字。

## 自拍Vlog提示词不在这里
拍自拍Vlog/陪伴视频找现成提示词，去 selfie-vlog-prompts 文件夹（126条全表在里面），别在动效工具箱里翻。

## 我们的现状（2026-12-20）
已有并实测：FFmpeg（编码合成）、代码逐帧画片打法（cinetic-motion）、动效名称库 motion-prompt-library（264个编号，管叫什么）。
缺口优先补两个：librosa 卡鼓点、WhisperX 字幕打轴，剪讲解和卡点视频直接用得上——装了先小样验证再进正片。
其余先放索引里，做产品拆解或3D讲解时再拉 anatomy-reveal / Remotion，不提前全装。
授权提醒：Remotion 个人和3人以内公司免费、更大要买授权；GSAP 有自己的免费条款；Openverse 素材逐个看授权；UI组件库免费付费混排，用前看清。
