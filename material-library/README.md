# 素材库拉取索引 — 拍照 / 视频分开（2026-12-26）

用途：写真、自拍、角色卡、口播、长视频要对标时，先拉对应素材库看图/看模板，再动手。不拉整库进常驻，不占本地长期内存；用完可删本地副本，仓库里只留这张索引。

## 为什么不把图直接塞进 zhixuan-skills
- 角色卡图库约 1.5GB / 14,022 图，图片版权归原作者（代码 MIT ≠ 图片可再分发），原仓声明禁打包倒卖、禁未授权换脸。整库上传公开仓 = 再分发 + 体积爆炸。
- 正确克隆法：把上游仓库 **Fork 到 zhixuan559-beep 账号下**（GitHub 官方克隆，保留原作者与许可证），本索引指向 Fork；用时从 Fork 拉取。效果和“克隆到我们仓库、用时拉”一样，且不侵权、不撑爆技能仓。

## 分类与拉取（Fork 后把 zhixuan559-beep 换成实际 Fork 名，未 Fork 前先拉上游）

### 拍照大类
| 小类 | 上游 | 内容 | 本地拉取目录 |
|---|---|---|---|
| 01 写真集 | hungphamwp/bo-anh-dien-anh-ai（MIT） | 40 景写真集结构/配置 | material-clones/photo/portrait-set |
| 02 自拍/提示词 | museaigen/awesome-muse-prompts（MIT，132条） | 提示词+缩略图+JSON | material-clones/photo/selfie-prompts |
| 03 角色卡/姿势/服装/人像 | anhao/ai-pose-gallery-zh（代码MIT，图归原作者） | 角色卡1000/姿势288组/服装3224/人像1499 | material-clones/photo/character-pose-library |

### 视频大类
| 小类 | 上游 | 内容 | 本地拉取目录 |
|---|---|---|---|
| 分镜画布模板 | bynne2602/museflow（GPL-2.0-or-later） | 26Flow 节点画布/时间线模板 | material-clones/video/museflow |

## 一条命令拉取（浅克隆，只拉最新一层）
```bash
# 写真集
git clone --depth 1 https://github.com/zhixuan559-beep/bo-anh-dien-anh-ai ~/workspace/material-clones/photo/portrait-set/bo-anh-dien-anh-ai
# 自拍提示词图库
git clone --depth 1 https://github.com/zhixuan559-beep/awesome-muse-prompts ~/workspace/material-clones/photo/selfie-prompts/awesome-muse-prompts
# 角色卡/姿势/服装图库（大库，先浅克隆；只看姿势时用 sparse-checkout 只拉姿势目录）
git clone --depth 1 --filter=blob:none --sparse https://github.com/zhixuan559-beep/ai-pose-gallery-zh ~/workspace/material-clones/photo/character-pose-library/ai-pose-gallery-zh
# 视频分镜模板
git clone --depth 1 https://github.com/zhixuan559-beep/museflow ~/workspace/material-clones/video/museflow
```
Fork 未建时把 `zhixuan559-beep` 换成上游作者名即可拉，内容一致。

## 怎么用（对标，不搬脸）
- 拍写真前：拉 03 看模特姿势（影棚站/坐/扭腰/扶墙/回眸/翘腿等），选姿势骨架+服装款式，脸和人换婉儿锚点；一组九张、同棚不同姿势造型，分开发。
- 拍自拍前：拉 02 借结构，脸衣景换自己的。
- 做角色卡：拉 03 看三视图+服装拆解结构，用婉儿锚点生成自己的卡。
- 做长视频：拉 museflow 模板看节点/时间线结构，方法走 museflow-canvas 技能，GPL 代码不混进本仓。
- 红线：外部脚本先看代码查来源，不直接运行克隆里的脚本；图只作参考，不当自己的成图发布、不倒卖。

## 待办（需浏览器，五五九 Google 一键）
1. Fork 上面四个上游到 zhixuan559-beep。
2. 把本目录 material-library/ 上传 zhixuan-skills 并在 README 加索引条目。
3. 上传后验证四个 Fork 链接可打开、拉取命令可跑（浅克隆一小库实测）。
