---
name: motion-tools
description: "做动效/讲解/产品拆解视频选工具时调用：20个开源动效工具大白话索引，谁干什么、链接在哪、咱已有还是缺口。Use when choosing a tool for motion graphics, explainer video, 3D product reveal, beat-synced cuts or timed captions."
---

# 动效工具箱（20个，大白话索引）

来源：X @iskunzhenbai 动效工具清单帖 https://x.com/iskunzhenbai/status/2133751633297441225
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

## 咱的现状（2026-12-19）
已有：动效名称库 motion-prompt-library（264个编号，管叫什么）、liquid-glass-ui（网页玻璃质感和滚动动效）、FFmpeg 本机在用、Concat 剪辑。
缺口优先补两个：librosa 卡鼓点、WhisperX 字幕打轴，剪讲解和卡点视频直接用得上。
其余先放着索引里，做产品拆解或3D讲解时再拉 anatomy-reveal / Remotion，不提前全装。
授权提醒：Remotion 个人和3人以内公司免费，更大要买授权；Openverse 素材逐个看授权条件。
