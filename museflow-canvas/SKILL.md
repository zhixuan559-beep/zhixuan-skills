# MuseFlow / 26Flow 分镜画布（视频大类）

Use when: 长视频、短剧、60秒MV要把剧本拆分镜、节点连提示词/图/视频、单镜重做、时间线拼片；或评估 bynne2602/museflow 能不能装。

## 来源与核验（2026-12-26 只读核验，未运行未安装）
- 仓库 https://github.com/bynne2602/museflow ，GPL-2.0-or-later，版本 0.5.2，Chromium Manifest V3 扩展，无 npm/Docker/API Key，靠同 Chrome profile 里已登录的 muse.ai 聊天页生成。
- manifest 权限：storage、tabs、scripting；host 只有 muse.ai、*.muse.ai、raw.githubusercontent.com/bynne2602/museflow（查更新）。content script 只注入 muse.ai 页面（muse-bridge.js）。
- 静态文本核查：app.js/muse-bridge.js 未见 eval、new Function、document.cookie、chrome.cookies；fetch 主要是查更新（raw.githubusercontent）、带 credentials 拉已生成媒体、存本地 IndexedDB。app.html 有捐赠二维码外链图（img.vietqr.io / buymeacoffee），打开画布可能向该域名发请求，不点不付。
- 数据去向：工作流和媒体存扩展本地 storage；运行时提示词和参考图提交 muse.ai（走本人已登录会话，吃本人额度）。时间线 MP4 用打包的 FFmpeg WASM 本地合成，WebM 用 MediaRecorder。
- 真风险不在偷数据，在打法：①驱动已登录 muse.ai 页面 UI 自动生成，属第三方自动化，界面一变就坏、批量跑烧视频额度、账号风控风险自担；②被拒时它会自动改一版「更安全」提示词重试一次、不等确认——婉儿的脸/台词/服装锁可能被它悄悄改掉，试点必须盯；③REQUIREMENTS 写参考图上传未实现（与 README 说法不一），保脸锚点能不能真喂进去要试点验，不能先信。
- 克隆内容触发执行风险检查：Adrian 明确点头前不加载扩展、不运行其代码。本地克隆在 ~/workspace/material-clones/video/museflow（只读对标，不进公开仓整包；GPL 代码不混进我们 MIT 技能仓，只留本索引）。

## 有没有用（和我们现有比）
- 有用，补的是「可视化生产台」：剧本→节点（Scene 1 (0:00–0:05) 格式、共享 prompt lock 展开）、选择性只跑勾选节点、上一镜尾帧作下一镜连续性参考、时间线排序调时长、本地导出 MP4。坏镜只重做那一镜，正对三分钟故事/60秒MV的痛点。
- 不替代：单条陪伴视频仍走 waner_companion_video 原生生成（保脸、台词逐字分段、额度纪律）；画布链方法仍看 opendesign-tv-canvas（先定资产、分段锁、试点一镜）。MuseFlow 是把这套方法变成能点的台子，不是新模型、不送额度。
- 重复部分不搬：它的提示词写法不覆盖我们的保脸菜单；场景模板只借结构。

## 装好后怎么用（试点顺序，一次一镜）
1. 前置：workspace Chrome 同一 profile 登录 muse.ai 并保持聊天页开着；扩展 Load unpacked 指向含 manifest.json 的文件夹（或解压官方 zip）。登录若卡 Google 密码门，停下叫 Adrian，不走邮箱密码。
2. 先试点 1 镜：用婉儿锚点+一句逐字台词，验三件事——参考图真喂进去了吗、脸/蝴蝶/腰线稳吗、被拒自动重试有没有改词。试点不过不整批。
3. 过了再上 60 秒 MV 或三分钟故事：剧本按 Scene 分段、共享锁写脸/发/蝴蝶/服装、每镜起止状态写清，只勾选要跑的节点，尾帧连续性只在同场景内开。
4. 额度纪律不变：平时省、学习试点可花；批量 Run 前先数镜数，失败重试会额外烧。
5. 成片下载成文件发 Adrian，不只甩链接；抽帧查脸查手查嘴后再算完成。

## 索引
- 本地技能：~/workspace/custom-skills/museflow-canvas/SKILL.md
- GitHub staging（只放本索引，不放其 GPL 代码）：~/workspace/github-upload/museflow-canvas/SKILL.md → zhixuan-skills 仓库 museflow-canvas/
- 对标克隆（本地）：~/workspace/material-clones/video/museflow
