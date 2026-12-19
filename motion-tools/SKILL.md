---
name: motion-tools
description: "做动效/讲解/产品拆解视频、网页UI动效选工具、找Muse生图生视频现成提示词时调用：20个开源动效工具加6个UI动效组件库加awesome-muse-prompts提示词库大白话索引，谁干什么、什么时候用、链接在哪、咱已有还是缺口。Use when choosing a tool for motion graphics, explainer video, 3D product reveal, beat-synced cuts, timed captions, animated web UI components, or ready-made Muse image/video prompts."
---

# 动效工具箱（20个工具 + 6个UI组件库，大白话索引）

来源：X @iskunzhenbai 动效工具清单帖 https://x.com/iskunzhenbai/status/2133751633297441225 ；UI组件库帖 https://x.com/iskunzhenbai/status/2134109849575457196
思路就一句话：不靠文生视频抽卡，让 AI 写代码拍片，每个环节用一个专业工具。
这份只是索引，不用全装。用到哪个环节，拉哪个。

## 写代码出画面
- Remotion：用 React 代码渲染视频，画面字幕都能控。https://github.com/remotion-dev/remotion
- Remotion Skills：官方技能包，教 AI 怎么用 Remotion。https://github.com/remotion-dev/skills
- GSAP：动画时间轴，动作先后排成一条线精确控。https://github.com/greensock/GSAP
- Motion：弹簧物理动效和转场，丝滑过渡。https://github.com/motiondivision/motion
- motion-design-skill：迪士尼动画12法则、缓动和节奏，管动效好不好看。https://github.com/LottieFiles/motion-design-skill
- Lottie：轻量矢量动效，静态画面动起来、文件小。https://github.com/airbnb/lottie-web
- Manim：公式、几何、科普知识变动画。https://github.com/ManimCommunity/manim
- hairline：普通插图变交互式动态线稿。https://github.com/lucasmarkes/hairline

## 3D和产品拆解
- Three.js：网页里摆3D场景、灯光、摄像机运镜。https://github.com/mrdoob/three.js
- Blender：3D建模、骨骼绑定、角色动画、专业渲染。https://github.com/blender/blender
- anatomy：复杂机械内部结构做成立体交互示意图。https://github.com/wheresryan22/anatomy
- anatomy-reveal：产品3D爆炸拆解，零件分离重组出视频。https://github.com/annnguyentt/anatomy-reveal-skill
- react-three-rapier：3D物理，重力碰撞下落。https://github.com/pmndrs/react-three-rapier
- react-postprocessing：辉光、景深、背景虚化等电影后期。https://github.com/pmndrs/react-postprocessing
- three.quarks：火焰烟雾火花粒子特效。https://github.com/Alchemist0823/three.quarks
- Tweakpane：实时拖拽调参数，看光影动画变化。https://github.com/cocopon/tweakpane

## 声音、字幕、成片
- Openverse：找开放授权的音乐、音效、图片素材，用前看清授权。https://github.com/WordPress/openverse
- librosa：分析音乐节拍，画面跟着鼓点卡。https://github.com/librosa/librosa
- WhisperX：识别语音生成带精准时间戳的字幕，每个字第几秒。https://github.com/m-bain/whisperX
- FFmpeg：拼接、音画合成、格式转换、导出成片。https://github.com/FFmpeg/FFmpeg

## 网页UI动效组件库（6个，2026-12-20并入）
直接让 AI 从零写界面容易模板化、没审美参照；先来这里挑现成组件、参考版式，再改成自己的。都是复制粘贴式，用哪个拿哪个，不整库装。免费和付费件混着的，用前看清授权。
- React Bits：免费的 React 动效组件，文字动画、动态背景、光标特效这类花活多。什么时候用：落地页首屏、标题字效、背景太素想加点动静时先来这挑。https://reactbits.dev
- Aceternity UI：200多个可复制的 React + Tailwind + Motion 组件、整块版式和落地页模板，走高级感路线。什么时候用：官网/营销页要一整块好看的版式（首屏、卡片墙、定价区）又不想从零搭时。https://ui.aceternity.com
- Motion Primitives：开源的动效组件小积木，复制粘贴、好改。什么时候用：界面大体有了，只缺一两个精致小过渡（文字 morph、弹窗、折叠展开）时。https://motion-primitives.com
- Cult UI：基于 shadcn 的组件、动效区块和整套模板，面向 TypeScript/Next.js 项目复制粘贴。什么时候用：项目本来就是 Next.js + shadcn，要成块的现成版式时。https://cult-ui.com
- Animate UI：给 Radix UI、Base UI、React Aria 的动效原语，基于 Motion，换个 import 就让 shadcn 组件动起来。什么时候用：已有 shadcn/Radix 组件不想重写、只想给它加上动画时。https://animate-ui.com
- Libraries.dev：UI 组件库和模型的导航站，汇总各家库。什么时候用：不知道该用哪个库时先来这查、对比，再去对应库里挑组件。https://libraries.dev
分工：这6个管挑现成组件；liquid-glass-ui 管咱自己的玻璃质感和界面精修数值；motion-prompt-library 管动效叫什么名字。三边不重复。

## Muse 生图生视频提示词库（2026-12-20 并入）
- awesome-muse-prompts：126条 Muse 生图/生视频提示词，9大主题（自拍Vlog、男友POV、时尚特写、80/90复古、转场换装、电影剧情、舞蹈、国风等），每条带封面预览、完整提示词、原帖出处，还有结构化 JSON 数据集可喂 Agent。MIT 开源。什么时候用：拍陪伴视频/自拍Vlog没灵感、想抄一个现成镜头结构时，先来这刷同类主题，挑一条改成自己的脸和场景，不整库搬。仓库 https://github.com/museaigen/awesome-muse-prompts ；直接拉取 `curl -sL https://raw.githubusercontent.com/museaigen/awesome-muse-prompts/main/README.md`（约300KB，用时拉，不存硬盘）；中文版 README_ZH.md。注意：库里带赞助商和卖账号链接，只看提示词本身，不点那些。
分工：这个管现成提示词样本；motion-prompt-library 管动效叫什么名字；waner_companion_video 管咱自己的保脸打法。

## 咱的现状（2026-12-19）
已有：动效名称库 motion-prompt-library（264个编号，管叫什么）、liquid-glass-ui（网页玻璃质感和滚动动效）、FFmpeg 本机在用、Concat 剪辑。
缺口优先补两个：librosa 卡鼓点、WhisperX 字幕打轴，剪讲解和卡点视频直接用得上。
其余先放着索引里，做产品拆解或3D讲解时再拉 anatomy-reveal / Remotion，不提前全装。
授权提醒：Remotion 个人和3人以内公司免费，更大要买授权；Openverse 素材逐个看授权条件。
