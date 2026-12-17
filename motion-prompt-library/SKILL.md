---
name: motion-prompt-library
description: "制作动效/运镜/转场/摄影光线/画风/UI组件/落地页效果/图表时调用：Motion Prompt全库264个编号名称，视频运镜camera、动效motion、摄影photo、画风artstyle、UI、落地页lp、图表diagram。Use when naming a camera move, transition, motion-graphic effect, photo look, art style, UI component, landing-page effect or chart type for production prompts."
---

# Motion Prompt 动效名称库（制作全库，去重版）

来源：showheyohtaki/motion-prompt（MIT），画廊 https://showheyohtaki.github.io/motion-prompt/ ，仓库 https://github.com/showheyohtaki/motion-prompt 。制作方面都用得到全放；与已有重叠只留最优一个，不重复放细节。

## 怎么调用
- 知道编号直接说编号+名称，如「#027 Dolly in，慢推向脸，移动镜头不缩放，3秒」。提示词公式：名称/编号 + 对象 + 时长 + 强度/速度 + 什么保持不动/在框内 + 起止构图。
- 不知道叫什么：按下面分类翻名字，或开画廊看动态样例挑，Pick后Copy picks粘回。
- 单条精确规格（时长/缓动/参考代码）：仓库 `api/v1/en/e/<编号>.txt`；粘贴版提示词 `api/v1/en/p/<编号>.txt`。
- 一镜只用一个主运镜；转场单独算一拍，别和运镜叠满。

## 去重规则（重叠只留最优）
- 露脸视频：保脸小菜单是最优版，覆盖慢推/小弧线/跟走/焦点转移等；本库camera全表用于非露脸、短剧、产品、风景和讲解视频。整圈环绕、甩镜、急推、鱼眼、俯冲露脸不用（必漂脸），非露脸可用。
- Liquid glass #257、滚动入场/视差/粘性顶栏/自绘线（#004/#016/#073/#074/#075）：液态玻璃技能已有更细的数值与验收，是最优版，本库只留编号指路，不重复细节。
- Hover类（#081/#082/#086/#153-157）：遵守液态玻璃技能触屏不粘hover规则，只给hover-capable指针。
- 库内近义：Parallax #016（图层）与Parallax scrolling #073（页面滚动）按场景二选一；Timeline #234（静态图）与Timeline on scroll #145（滚动生长）二选一；Zoom in #028（镜头不动变焦）与Dolly in #027（镜头真移动）别混写。

## camera 运镜与转场 #025-048
- #025 Pan 摇镜：机位不动左右转。例：Slow pan left to right, camera fixed, 5s。
- #026 Tilt 俯仰摇：机位不动上下转，从脚摇到塔顶。
- #027 Dolly in 推近：镜头真向主体移动，不缩放。
- #028 Zoom in 变焦推：机位不动，镜头放大，3s。
- #029 Tracking shot 跟拍：侧面与行走主体同速移动。
- #030 Orbit/Arc 环绕：绕主体半圈，主体居中。露脸慎用。
- #031 Crane up 升镜：从平视升起露出全景。
- #032 Dolly zoom/Vertigo 希区柯克变焦：主体大小不变，背景拉伸。
- #033 Rack focus 焦点转移：近景物切到后景人，1s。保脸版：蝴蝶发饰转到脸。
- #034 Handheld 手持：轻微晃动跟在身后。
- #035 FPV drone 穿越机：快速穿树出河面，沉浸飞越。露脸不用。
- #036 Dutch angle 荷兰角：画面斜15°表不安。
- #037 Slow motion 慢动作：水花瞬间放慢。
- #038 Speed ramp 变速：正常→顶点放慢→恢复。
- #039 Time-lapse 延时：黄昏到夜灯亮压缩。
- #040 Freeze frame 定格：转身瞬间停1s出名字。
- #041 Jump cut 跳切：同机位跳时间，快过准备过程。
- #042 Match cut 匹配剪辑：圆杯切同位置满月。
- #043 Whip pan 甩镜转场：快速横甩模糊落到下一地点。露脸不用。
- #044 Cross dissolve 叠化：晨房间溶到夜房间，1s。
- #045 Wipe 划像：边缘移动替换画面，左到右。
- #046 Smash cut 硬切反差：安静卧室切嘈杂路口。
- #047 J-cut 声先行：下场海浪声先起再切画面。
- #048 L-cut 声延续：她声音继续，画面切听者脸。

## camera2 运镜与转场2 #169-192
- #169 Pedestal 升降机位：整机直上直下，镜头方向不变，升到3米。
- #170 Barrel roll 桶滚：无人机绕轴滚一整圈，3s。
- #171 Hyperlapse 移动延时：边走边延时，云流人快进。
- #172 Long take 长镜头：一镜到底不切，跟完准备到出发。
- #173 Steadicam 斯坦尼康：平滑漂浮无抖跟走廊。
- #174 Follow shot 背后跟拍：稍落后跟走进树林。
- #175 Locked-off 固定机位：三脚架不动，只有主体动。
- #176 Fly-through 穿越飞行：穿窗进屋飞到桌边。
- #177 Low angle 低角度仰拍：近地面仰拍登场。
- #178 High angle 高角度俯拍：俯拍显小显无助。
- #179 POV 主观镜头：透过角色眼睛开门进屋。
- #180 Over-the-shoulder 过肩镜头：前景肩虚化拍对话。
- #181 Bird's-eye 鸟瞰：正上方直下看路口。
- #182 Deep focus 深焦：前景杯与后景人都清晰。
- #183 Establishing shot 交代镜头：开场大全景交代地点。
- #184 Extreme close-up 大特写：泪落瞬间只拍眼睛。
- #185 Insert shot 插入镜头：切手拧钥匙细节再回场景。
- #186 Morph cut 变形剪辑：两条素材融合藏接缝。
- #187 Fade to black 淡出黑：1s黑场再淡入。
- #188 Iris out 虹膜收尾：圆圈收拢到主角黑场，老电影感。
- #189 Cutaway 切出反应：讲话中切观众反应再回。
- #190 Cross-cutting 平行剪辑：两地交替切，越切越短。
- #191 Bullet time 子弹时间：跳跃顶点时间停，镜头环绕。
- #192 Montage 蒙太奇：七个短镜压缩一个月训练。

## motion 动效图形 #001-024
- #001 Pop-in 弹入：小弹跳入场，0.4s微过冲。
- #002 Stagger 错峰入场：五卡依次入，间隔0.08s左到右。
- #003 Burst 爆开线：出现瞬间8条短线外爆，0.3s淡出。
- #004 Line draw 描线：线从左画出揭示图表，1.2s。滚动版见液态玻璃技能自绘SVG线（最优）。
- #005 Mask reveal 遮罩升字：标题从隐形边缘下升起，0.6s逐行。
- #006 Typewriter 打字机：逐字出，0.05s/字带光标。
- #007 Count-up 数字滚动：0滚到1280，1.5s末尾减速。
- #008 Kinetic typography 动态排版：词随旁白动，重读词放大卡点。
- #009 Easing 缓动：ease-out停时减速，不匀速。
- #010 Overshoot 过冲回弹：指针过目标10%再回。
- #011 Squash & stretch 挤压拉伸：落地弹性压扁，克制。
- #012 Shape morph 形状变形：圆变星0.8s，颜色同变。
- #013 Liquid motion 液体动效：液滴聚成logo形状。
- #014 Motion trail 运动残影：五份渐淡拷贝拖尾。
- #015 Particles 粒子：成功瞬间四色粒子喷起，1.5s落完。
- #016 Parallax 视差图层：三层不同速滚动显深度。页面版#073/liquid-glass-ui。
- #017 Mask transition 遮罩转场：圆从中心长大进下场，0.7s。
- #018 Shape transition 形状转场：四条斜色带扫入换场。
- #019 Liquid transition 液体转场：蓝墨滴下填满换场。
- #020 Zoom through 穿字转场：穿过logo的O洞进下场，0.6s加速。
- #021 Flip 翻卡：卡片翻面看背面，0.5s。
- #022 Light sweep 扫光：logo定住后一道光斜扫，克制。
- #023 Glitch 故障风：标题0.3s轻微色散，不闪烁。
- #024 Impact shake 落地震屏：标题落地整框震，0.4s停稳。

## motion2 动效图形2 #121-144
- #121 Anticipation 预备动作：先回拉0.3s压扁再冲出。
- #122 Follow-through 跟随摆动：停下后头发旗子续摆0.5s。
- #123 Bounce 弹跳：落下三跳逐次变低。
- #124 Wiggle 抖动：铃铛小幅随机抖，约10°。
- #125 Pulse 脉冲：爱心放大10%回落，1.2s一拍。
- #126 Motion path 路径运动：纸飞机沿曲线飞4s，朝向行进方向。
- #127 Ping-pong loop 往返循环：点来回移，1s一程。
- #128 Stop-motion 定格动画感：8fps跳帧加轻抖。
- #129 Text scramble 文字乱码归位：随机字符1s左到右定住。
- #130 Wave text 波浪字：字母依次起伏，错峰约20px。
- #131 Text on a path 路径文字：标语沿波浪线滚动，5s一遍。
- #132 Variable font 可变字体：字重100到900平滑变，1s。
- #133 Text mask 文字遮罩：OCEAN字内放海景，末秒全显。
- #134 Repeater 重复器：花瓣复制12份成圈，4s转一圈。
- #135 Kaleidoscope 万花筒：8向镜像对称慢转展开。
- #136 Line boil 线条沸腾：手绘线10fps每帧移2-3px。
- #137 Push transition 推入转场：下场从右推走上场，0.8s。
- #138 Blinds transition 百叶转场：七横条打开换场，1s。
- #139 Cube transition 立方体转场：转90°换产品图，0.8s。
- #140 Page curl 翻页卷角：右下角卷起进下章，1.2s。
- #141 Pixelate 像素化转场：马赛克变粗0.6s，最粗处换场。
- #142 Shatter 碎裂：玻璃裂开碎片落，约1s后出标题。
- #143 Exploded view 爆炸图：产品四部件分开1s带标签。
- #144 Split screen 分屏：一格变两格变三格，各0.5s。

## photo 摄影光线与质感 #097-120
- #097 Backlighting 逆光：光源在主体后，头发轮廓发光带雾。
- #098 Rim light 轮廓光：黑底双后侧光，只亮头肩边缘。
- #099 Silhouette 剪影：对天空曝光，主体纯黑。
- #100 Split lighting 分割光：90°侧光，脸半明半暗。
- #101 Rembrandt 伦勃朗光：45°高侧光，暗颊留光三角。
- #102 Butterfly lighting 蝴蝶光：正前45°高光，鼻下蝶形影，美妆人像。
- #103 Golden hour 黄金时刻：日出后/日落前低暖光长影。
- #104 Blue hour 蓝调时刻：日落后深蓝天加暖灯倒影。
- #105 Bokeh 散景：夜街灯大圆光斑，f/1.4对焦人。
- #106 Tilt-shift 移轴：上下虚中间锐，真实场景像微缩模型。
- #107 Long exposure 长曝光：8s快门车流成光轨。
- #108 Panning shot 追随摇拍：1/15s主体锐背景横 streak。
- #109 Lens flare 镜头光晕：太阳入画，彩色鬼影成线。
- #110 Fisheye 鱼眼：180°中心鼓边弯。露脸不用。
- #111 Chromatic aberration 色差：高对比边缘红蓝紫边，角部更强。
- #112 Vignette 暗角：四角渐暗引眼到中心。
- #113 High-key 高调：白底亮调，影子极淡。
- #114 Low-key 低调：黑底单侧光，只亮边缘。
- #115 Black and white 黑白：去色只留明暗，微提对比。
- #116 Duotone 双色调：暗部藏青亮部粉，无其他色。
- #117 Teal and orange 青橙调：阴影偏青，皮肤高光偏橙，电影感。
- #118 Film grain 胶片颗粒：全图细颗粒，黑位微抬偏暖。
- #119 Light leak 漏光：右边缘红橙光渗入，夏日回忆感。
- #120 Double exposure 双重曝光：侧脸剪影内叠山林，白底。

## artstyle 画风 #193-216
- #193 Watercolor 水彩：淡彩渗边留白纸。
- #194 Impasto 油画厚涂：厚颜料笔触刀痕可见。
- #195 Ink wash 水墨：只用黑墨浓淡，无彩。
- #196 Ukiyo-e 浮世绘：细黑线平涂，天空渐变。
- #197 Pointillism 点彩：彩点并置无轮廓线。
- #198 Colored pencil 彩铅：细笔触叠层露纸纹。
- #199 Linocut 版画：纯黑白无灰，刻痕粗粝。
- #200 Stained glass 彩色玻璃：黑铅条分割，透光发亮。
- #201 Pop art 波普：原色平涂粗黑线加半调点。
- #202 Neon sign 霓虹灯牌：暗墙上发光管线，微光晕。
- #203 Art Deco 装饰艺术：金黑放射直线对称，无字海报。
- #204 Art Nouveau 新艺术：藤蔓花卉流动曲线框，赭石橄榄。
- #205 Risograph 孔版印刷：双色油墨错版加墨粒。
- #206 Layered paper 层叠剪纸：彩纸多层叠，影子给深度。
- #207 Flat illustration 扁平插画：无线无影无渐变纯平涂。
- #208 Line art 线稿：单色细线无填充无阴影。
- #209 Pixel art 像素画：方块像素低分辨率正视。
- #210 Voxel 体素：小立方块堆3D，微俯视。
- #211 Low poly 低多边形：三角面拼，无缝每面异色。
- #212 Papercraft 纸模：彩卡折叠粘合，折痕胶边可见。
- #213 Clay 粘土动画：粘土模型留指纹质感。
- #214 Embroidery 刺绣：彩线绣布，针脚布纹可见。
- #215 Synthwave 合成波：紫青霓虹网格加条纹落日。
- #216 Blueprint 蓝图：蓝底白线技术图带尺寸线。

## ui 组件名称 #049-072
- #049 Modal dialog 模态框：居中开窗背景暗40%，0.3s淡入微放大。
- #050 Drawer 抽屉：左侧滑入占40%宽，0.4s背景微暗。
- #051 Bottom sheet 底部面板：上滑占40%高，0.4s可下拉关。
- #052 Accordion 手风琴：点标题展开0.35s箭头转180°。
- #053 Dropdown 下拉选择：选项下展开0.25s，选中回填关闭。
- #054 Tooltip 提示气泡：悬停0.2s后上方出短标签。
- #055 Popover 弹出面板：点按钮侧边开小面板0.3s。
- #056 Toast 轻提示：右下滑入0.35s，2s自动消失。
- #057 Tabs 标签页：下划线滑0.25s内容淡切0.2s。
- #058 Carousel 轮播：横移一张0.4s带位置点。
- #059 Toggle switch 开关：钮滑0.2s开时轨道变蓝。
- #060 Segmented control 分段控件：选中底滑0.25s图表同变。
- #061 Filter chips 筛选标签：点选打勾变蓝，列表0.15s过滤。
- #062 Range slider 双滑杆：两手柄选区间，拖时气泡显值。
- #063 Stepper 步进器：加减一，数字0.25s微弹。
- #064 Pagination 分页：当前页蓝圆0.2s移动换列表。
- #065 Hamburger menu 汉堡菜单：三线0.3s变叉，菜单下拉。
- #066 Breadcrumbs 面包屑：首页›课程›当前页加粗不链。
- #067 Mega menu 大菜单：悬停全宽面板0.25s三列加图。
- #068 Step indicator 步骤指示：四步， 完成打勾。
- #069 Skeleton screen 骨架屏：灰块占位，光泽0.9s横扫。
- #070 Spinner 加载圈：每秒多转一点，完换蓝勾。
- #071 Badge 角标：铃铛未读数，增长时0.3s弹，打开消失。
- #072 Empty state 空状态：线图标加文案加添加钮，0.35s淡入。

## lp 落地页效果 #073-096
- #073 Parallax scrolling 视差滚动：背景0.3倍速。数值验收见液态玻璃技能（最优）。
- #074 Fade-in on scroll 滚动淡入：下30px升起0.6s。轻入场见液态玻璃技能。
- #075 Sticky header 粘性顶栏：吸顶加软影。配scroll-padding-top见液态玻璃技能。
- #076 Pinning 固定段落：段落钉住，滚动逐步换图换号。长pin慎用（液态玻璃技能）。
- #077 Horizontal scroll 横向滚动：竖滚转横移卡片。
- #078 Scroll snap 滚动吸附：每段吸附到顶。
- #079 Scroll progress bar 阅读进度条：顶部4px品牌色。
- #080 Highlighter 高亮划线：关键词入视口黄线0.8s左到右画。
- #081 Hover lift 悬停上浮：上8px影加深0.3s。触屏撤（液态玻璃技能）。
- #082 Image zoom on hover 悬停图放大：框不动图到1.1倍0.5s。
- #083 Cursor follower 光标跟随：30px圆圈延迟跟指针。
- #084 Magnetic button 磁吸按钮：向光标移0.3倍，离开弹回。
- #085 Ripple 水波纹：点击点白圆扩散0.6s淡出。
- #086 Underline animation 下划线动画：悬停左生长0.3s，离开右退出。
- #087 Before/after slider 前后对比滑杆：拖中线比左右。
- #088 Exit-intent popup 离开意图弹窗：光标出顶弹券，只一次。
- #089 Preloader 预加载：logo加百分比，100%幕升。
- #090 Lazy loading 懒加载：图入视口才载，灰占位淡入0.3s。
- #091 Infinite scroll 无限滚动：到底自动加十条带spinner。
- #092 Page transition 页面转场：橙面板横扫换页。
- #093 Smooth scroll 平滑锚点：页内链接滑到目标，停在顶栏下。
- #094 Marquee 跑马灯：服务名无缝横滚约80px/s。
- #095 Animated gradient 动态渐变：橙蓝慢融，10s一循环。
- #096 Floating animation 漂浮：上下8px，2.4s一 bob。

## lp2 落地页效果2 #145-168
- #145 Timeline on scroll 滚动时间线：竖线随滚生长，到年揭示。
- #146 Scroll text reveal 滚动文字揭示：浅灰逐字变深随滚。
- #147 Stacking cards 堆叠卡：滚动卡上滑叠，错12px。
- #148 Background color change 滚动变底色：晨奶油融到夜藏青。
- #149 Hide-on-scroll header 滚动藏顶栏：下滚0.3s藏，上滚回。
- #150 Scrollspy 滚动间谍：目录高亮当前段0.25s切换。
- #151 Back-to-top 回顶钮：滚下后右下出现，0.6s回顶。
- #152 Zoom on scroll 滚动放大：小图长满屏，标题淡入。
- #153 3D tilt on hover 悬停3D倾斜：卡随光标倾至18°带光泽。
- #154 Spotlight hover 聚光悬停：暗卡只亮光标120px圈，边发光。
- #155 Image swap on hover 悬停换图：0.3s淡切背面图。
- #156 Text roll on hover 文字滚动悬停：字母逐个上滚0.035s错峰换色。
- #157 Hover image reveal 悬停出图：列表行悬停旁出图跟光标0.25s。
- #158 Floating label 浮动标签：聚焦标签缩到上边框0.24s。
- #159 Inline validation 即时校验：输入中红提示，有效变绿勾。
- #160 Loading button 加载按钮：点击缩成圈转，完绿勾Done。
- #161 View transition 共享元素转场：列表图长成详情头图0.6s。
- #162 Lightbox 灯箱：点击暗底放大图带箭头。
- #163 Hotspots 热点：产品图脉冲点，点开tooltip0.25s。
- #164 Countdown timer 倒计时：时分秒，变位数字下滚0.3s。
- #165 Animated shape divider 动态波浪分隔：双白波反向慢漂。
- #166 Like button animation 点赞动画：心填红弹到1.45倍散粒子加一。
- #167 Scroll-down cue 下滚提示：鼠标轮廓内点下滑淡出1.5s循环。
- #168 Background video 背景视频：hero静音循环，左暗渐变保字可读。

## lp3 落地页效果3 #241-264
- #241 Scrollytelling 滚动叙事：左文三步，右钉图晨午夜切换。
- #242 Image sequence on scroll 滚动序列帧：36帧随滚换，产品转一圈。
- #243 Velocity skew 速度倾斜：快滚图倾至9°，停回正。
- #244 Multi-scroll 双列反滚：左标题右图反向滚对齐。
- #245 Shrinking header 收缩顶栏：滚70px内白条变黑浮丸。
- #246 Reveal footer 揭示页脚：页脚固定底，滚到底页面抬开露出。
- #247 Cover Flow 封面流：中正侧62°重叠，步进旋入，带倒影。
- #248 Infinite canvas 无限画布：任意拖无边，图块重复。
- #249 Dock magnification 程序坞放大：近光标图标长至1.85倍挤邻。
- #250 Holographic card 全息卡：倾至24°彩虹箔加白光跟光标。
- #251 Image trail 图片拖尾：光标路径每0.12s落图0.85s缩没。
- #252 Fluid simulation 流体模拟：五色烟随光标搅动1.4s散。
- #253 Scratch to reveal 刮刮卡：拖擦露出，够了全清显优惠。
- #254 Swipe cards 滑动卡：左右甩盖LIKE/NOPE章，卡倾出。
- #255 Split-flap 翻牌显示：字母牌翻3-5次落定，0.045s错峰。
- #256 FLIP animation 过滤滑动：卡退出缩没，余卡0.65s滑到新位。
- #257 Liquid glass 液态玻璃：只指路，细节用液态玻璃技能（最优，不重复）。
- #258 Fluted glass 条纹玻璃：16px竖棱挤压切片，左亮边。
- #259 Liquid metal 液态金属：银白蓝反光流动标题。
- #260 Caustics 焦散光纹：水底白网光持续闪动。
- #261 Dappled light 斑驳光影：叶影阳光墙上4.7s摇。
- #262 Topographic 等高线背景：十一蓝线慢移。
- #263 Halftone 半调网点：8px点阵按亮度变大小，双蓝网角。
- #264 CRT effect CRT效果：3px扫描线加红蓝错位亮带暗角。

## diagram 图表 #217-240
- #217 Venn 韦恩图：双圆重叠显共同点。
- #218 2x2 matrix 四象限：市场横易交付纵，右上高亮。
- #219 Logic tree 逻辑树：问题三层分支左到右拆。
- #220 Pyramid 金字塔：五层底到顶，顶层深色。
- #221 Mind map 思维导图：中心六支每支两想法。
- #222 Flowchart 流程图：五步内，菱形决策。
- #223 Cycle diagram 循环图：PDCA四段环箭头。
- #224 Fishbone 鱼骨图：头是问题，四骨人机料法。
- #225 Scatter plot 散点图：月点加虚趋势线。
- #226 Bubble chart 气泡图：横价纵满意，泡大小销量。
- #227 Heatmap 热力图：7行12列按值深浅蓝。
- #228 Radar chart 雷达图：六项蛛网，我方蓝在上。
- #229 Gauge chart 仪表盘：半圆针指72%进度。
- #230 Combo chart 组合图：柱加线双轴。
- #231 Pictogram 象形图：十人图标蓝三显占比。
- #232 100% stacked bar 百分堆叠柱：四柱等长虚线分界。
- #233 Gantt 甘特图：八周五任务横条。
- #234 Timeline 时间线图：五事件一线标签上下交替。滚动版#145。
- #235 Funnel 漏斗：落地到购买逐级收窄。
- #236 Customer journey 用户旅程：五阶段行为情绪起伏线。
- #237 Treemap 矩形树图：面积显占比，最大深蓝。
- #238 Swimlane 泳道图：三泳道分人分步箭头。
- #239 Chevron process 箭头流程：五箭头一排每带两行。
- #240 Concentric circles 同心圆市场：TAM/SAM/SOM外到内带金额。
