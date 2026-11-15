# 13 动画提示词 · 完整版（可直接复制）

> 这是完整展开版：每个镜头都带完整的中英 prompt，可直接复制到工具里。
> 阅读版/工作流见 `docs/pugc-preproduction/xinsheng/13-动画提示词.md`。

> 用途：给 AI 视频/图像工具生成《心声都已变历史》的过场动画与游戏内角色循环；
> 也可作为 Aseprite / Pixelorama 的序列帧重绘说明。
> 机器可读版：`prompts/animation/animation_prompts.json`（含每个镜头的完整中英 prompt）。

## 0. 快速开始

1. **先做角色参考图**：用 §1.3 的角色块 + `STYLE_A`，生成 1 张侧视全身设定图；之后所有镜头都用它做 image-to-video / 参考图，不要纯文生视频。
2. **过场**：先用 §2.2/§2.3 的 `首帧 prompt` 生成首帧，再用 `视频 prompt` 做 5s image-to-video，最后按镜头时长剪辑。
3. **游戏内**：用 §2.1 的序列帧模板 + 动作表，逐帧生成后在对齐工具里拼成横条；透明背景、脚底中心锚点。
4. **后期**：像素化/调色板量化、去背景、补 4px 透明边、对齐脚底、导出 PNG/WebM；文字与 UI 一律后期加，不要让模型生成。

> 默认风格是 **A 16-bit 像素风**（与 10 §14 的推荐一致）。
> 如果美术决定沿用当前线稿/扁平风，把 prompt 里的 `STYLE_A` 整段替换成 §1.1 的 `STYLE_B`。

## 1. 视觉圣经

### 1.1 风格块

**STYLE_A · 16-bit 像素风（默认）**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark
```

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印
```

**STYLE_B · 手绘扁平（备选）**

```text
hand-painted 2D flat illustration, thin dark ink outline, flat color fills, subtle paper grain, muted rainy forest palette (deep teal, moss green, wet bark brown, butter yellow, dusty pink, river cyan, mint green), soft ambient light, clean readable silhouette, 1280x720, no 3D, no photorealism, no text, no watermark
```

```text
手绘 2D 扁平插画，细深色墨线，平涂色块，轻微纸纹，雨林暗色调（深青、苔绿、湿木棕、主角黄、喜鹊粉、河水蓝、机关绿），柔和环境光，轮廓清晰，1280×720，无 3D、无写实、无文字、无水印
```

### 1.2 角色块

| key | 角色 | English block | 中文块 |
|---|---|---|---|
| `jiu` | jiu | Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing | 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服 |
| `ling` | ling | Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing | 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服 |
| `ironbeak` | ironbeak | Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, thick brow, ragged neck feathers, much larger than the sentry, side view, no extra limbs, no clothing | 铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服 |
| `sentry` | sentry | a small hunched slate-gray crow sentry, tiny red eye dot, nervous posture, side view, no extra limbs, no clothing | 一只缩着肩的小型石板灰哨鸦，红色小眼点，紧张姿态，侧视，无多余肢体、无衣服 |
| `hatchling` | hatchling | three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing | 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服 |
| `megaphone` | megaphone | a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo | 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo |

### 1.3 场景块

| key | English block | 中文块 |
|---|---|---|
| `z1` | rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky | 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天 |
| `z2` | moss valley, mossy boulders, tiny mushrooms, shallow puddles, three echo flowers in butter yellow, bark brown and river cyan, soft green light | 苔藓谷，长满苔藓的巨石，小蘑菇，浅水洼，三朵回声花（黄、棕、蓝），柔和绿光 |
| `z3` | inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes | 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘 |
| `z4` | dead ridge, bare broken branches, gray-green fog, cold desaturated light, no green leaves, distant crow silhouettes | 枯木岭，光秃断裂的枝干，灰绿雾，冷灰去饱和光，没有绿叶，远处乌鸦剪影 |
| `z5` | wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections | 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影 |
| `z6` | magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below | 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河 |
| `black` | near-black frame with faint diagonal rain streaks, wet fern silhouette at the bottom edge, no character | 近黑画面，淡淡的斜向雨丝，底边一片湿蕨剪影，没有角色 |

### 1.4 镜头块

| key | English | 中文 |
|---|---|---|
| `locked` | locked-off camera, no pan, no zoom, no shake, character centered in frame | 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心 |
| `slow_push` | very slow 5% push-in, no shake, no zoom snap | 极慢 5% 推近，不抖，不突然变焦 |
| `slow_pull` | slow 10% pull-back, no shake, reveal more of the environment | 缓慢 10% 拉远，不抖，逐渐露出更多环境 |
| `tilt_fall` | camera tilts 15 degrees as the bird falls, subtle motion, no spin | 鸟坠落时镜头轻微倾斜 15 度，运动克制，不旋转 |
| `macro` | static macro close-up, shallow depth of field, background soft but readable | 固定微距特写，浅景深，背景柔和但仍可读 |
| `track_bridge` | side tracking shot following the growing bridge, smooth constant speed, no shake | 侧向跟拍藤桥生长，匀速平滑，不抖 |
| `follow_fly` | smooth side tracking shot following the flying birds, constant height, no shake | 平滑侧向跟拍飞行的鸟，高度恒定，不抖 |
| `handheld` | subtle handheld shake, 3px maximum, impact only, no chaotic camera | 轻微手持抖动，最多 3px，只在冲击时出现，不混乱 |

### 1.5 负面提示词

**像素/图像（Negative）**

```text
redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers, anti-aliasing, blurry pixels, pixel crawl, mixed resolution, smooth vector edges
```

```text
重新设计角色、不同角色、多余肢体、多余翅膀、人手、衣服、3D 渲染、写实、CGI、动漫脸、巨大眼睛、文字、字幕、logo、水印、UI、HUD、镜头抖动、运动模糊、形变、闪烁、重复帧、比例不一致、慢动作、变速、切镜、换场、背景音乐、人声、口型同步、卡通音效、过饱和、霓虹、血腥、恐怖、写实羽毛、抗锯齿、模糊像素、像素爬行、混合分辨率、平滑矢量边缘
```

**视频（Negative）**

```text
redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers
```

```text
重新设计角色、不同角色、多余肢体、多余翅膀、人手、衣服、3D 渲染、写实、CGI、动漫脸、巨大眼睛、文字、字幕、logo、水印、UI、HUD、镜头抖动、运动模糊、形变、闪烁、重复帧、比例不一致、慢动作、变速、切镜、换场、背景音乐、人声、口型同步、卡通音效、过饱和、霓虹、血腥、恐怖、写实羽毛
```

## 2. 生成规格

| 项 | 过场/结局 | 游戏内序列帧 |
|---|---|---|
| 画幅 | 16:9，1280×720 或 1920×1080 | 单帧 32×32 / 48×72 / 64×64 |
| 帧率 | 24 fps | 4–12 fps，按动作表 |
| 单段长度 | 生成 5–10 s，按分镜裁到 1–8 s | 2–4 帧循环 / 3 帧一次性 |
| 背景 | 场景内生成，保持镜头锁定 | 透明背景（RGBA） |
| 锚点 | 角色在画面内 | 脚底中心 / 中心 |
| 文字 | 不生成，后期加 | 不生成 |
| 声音 | 不生成，后期用 06/11 的音频 | 不生成 |

## 3. 游戏内序列帧

### 3.1 通用模板

```text
STYLE_A + SPRITE_SPEC + CHARACTER + ACTION + LOOP + NEG_PIXEL
```

其中 `SPRITE_SPEC`：

```text
sprite sheet strip, {frames} frames left to right, each frame {size} pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border
```

```text
精灵表横条，{frames} 帧从左到右，每帧 {size} 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框
```

> 如果工具画不准横条网格：把 `sprite sheet strip` 改成 `single full-body key pose, transparent background`，固定 seed / 参考图逐帧生成，再在 Aseprite 里拼条。

### 3.2 动作表

| id | 帧数 | 尺寸 | fps | 循环 | 动作（中文） | 备注 |
|---|---:|---|---:|---|---|---|
| `actor_jiu_idle` | 2 | 32x32 | 4 | 是 | 待机呼吸循环：第 0 帧中立，第 1 帧胸口抬 1px、双眼眨一下；受伤左翅低垂并轻微颤动 | 最常用；优先做 |
| `actor_jiu_walk` | 4 | 32x32 | 8 | 是 | 朝右的小跳步循环：触地、下沉、经过、抬起；脚几乎不离地；受伤左翅随步伐轻晃；不画尘土 | 4 帧足够，不要做 8 帧写实走 |
| `actor_jiu_chirp` | 3 | 32x32 | 12 | 否 | 一次性鸣叫：喙闭合、喙张大、喉部脉冲并挺胸；声波环由代码画，不要画进贴图 | 声波不进贴图 |
| `actor_jiu_peck` | 2 | 32x32 | 12 | 否 | 一次性啄击：第 0 帧小幅蓄力，第 1 帧身体前冲、喙击出；快速回弹；不画冲击特效 | 配合敲击音效 |
| `actor_jiu_carry_idle` | 2 | 32x32 | 4 | 是 | 口衔待机：电喇叭挂在喙上，身体因重量倾斜，天线轻晃，受伤翅膀低垂 | 口衔状态整体缩到 80% 由代码处理 |
| `actor_jiu_carry_walk` | 4 | 32x32 | 8 | 是 | 口衔小碎步：4 帧跳步，头部保持稳定以平衡喇叭，天线摆动，不画尘土 | 口衔时不能啄击，动画不要出现啄击 |
| `actor_jiu_record` | 2 | 32x32 | 6 | 是 | 录音姿态循环：头偏向喇叭，红色 LED 每循环闪一次，身体几乎不动，天线轻颤 | LED 可用代码叠加；贴图只做姿态 |
| `actor_jiu_play` | 2 | 32x32 | 8 | 否 | 回放一次性：身体鼓起、胸口前顶、喇叭口脉冲，然后小幅后坐；贴图里不画声波 | 回放声走 Voice 总线 |
| `actor_jiu_hurt` | 1 | 32x32 | 0 | 否 | 单帧受击：身体后缩、闭眼、受伤左翅收紧、羽毛微乱；无血、无伤口特写 | 不要做血腥 |
| `actor_jiu_fly` | 4 | 32x32 | 10 | 是 | 飞行循环：下拍、上拍、滑翔、下拍；双翅痊愈，左翅边缘有淡淡机关绿微光；身体前倾；无背景 | 仅好结局使用 |
| `actor_ling_idle` | 2 | 48x72 | 4 | 是 | 待机循环：尾羽摆一次，头转 2px，眨眼；三根长尾保持形状；不要乱飘 | 尾羽是识别关键 |
| `actor_ling_sing` | 3 | 48x72 | 8 | 是 | 歌唱循环：喙闭合、张开、喉部脉冲并抬尾；眼部银色铃铛高光；贴图不画声波 | 对唱时循环 |
| `actor_ling_fly` | 4 | 48x72 | 10 | 是 | 飞行循环：优雅地下拍、上拍，长尾拖在身后，身体水平；无背景 | 好/坏结局飞走 |
| `actor_hatchling_idle` | 2 | 24x24 | 4 | 是 | 三只幼鸟待机：轻微上下、眨眼，其中一只歪 1px 又站稳 | 三只共用同一套帧 |
| `actor_hatchling_sing` | 2 | 24x24 | 8 | 是 | 三只幼鸟歌唱循环：张嘴、身体慢半拍起伏，其中一只看同伴 | 跑调感靠声音，不靠画面 |
| `actor_crow_sentry_idle` | 2 | 36x36 | 4 | 是 | 哨鸦待机：缩肩，头先左后右急转，红眼眨动；紧张，不加卡通汗滴 | 蹲守 |
| `actor_crow_sentry_flee` | 3 | 36x36 | 12 | 否 | 惊飞一次性：下蹲、展翅向上弹起、再拍一下；羽毛散开但无血腥 | 配合 crow_flap/screech |
| `actor_ironbeak_watch` | 2 | 64x64 | 4 | 是 | 守望循环：沉重呼吸、胸口起伏、红眼缓慢眨动、颈羽微动；脚不动 | 体型压迫感 |
| `actor_ironbeak_alert` | 2 | 64x64 | 8 | 否 | 警觉一次性：头猛转向玩家，颈羽炸开，红眼变亮，身体压低 | 配合 roar |
| `actor_ironbeak_dive` | 3 | 64x64 | 12 | 否 | 俯冲一次性：收翅、身体前倾、快速下扑，尾羽拖后；无背景 | 不要血腥 |
| `fx_flower_bloom` | 3 | 64x64 | 12 | 否 | 绽放一次性：闭合、半开、全开并带一圈柔和机关绿光环；无文字、不要粒子堆砌 | 代码也会缩放；二选一 |
| `fx_duet_note` | 3 | 48x48 | 10 | 是 | 音波循环：花瓣向外脉冲，中心发亮，边缘淡出；透明背景；无文字 | 对唱 11 格 |
| `fx_dust` | 2 | 16x16 | 8 | 否 | 尘土一次性：小团扩散并淡出；不要烟、不要闪光 | 脚步/落地 |

### 3.3 关键动画完整提示词

以下 6 个是最常用的；其余动画的完整中英 prompt 见 JSON（字段 `sprite_animations[].prompt_en/zh`）。

#### `actor_jiu_idle`（2 帧 · 32x32 · 4 fps）

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 2 frames left to right, each frame 32x32 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, idle breathing loop: frame 0 neutral, frame 1 chest rises 1px and both eyes blink; injured left wing droops and trembles slightly, seamless loop, first and last frame match
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，2 帧从左到右，每帧 32x32 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 待机呼吸循环：第 0 帧中立，第 1 帧胸口抬 1px、双眼眨一下；受伤左翅低垂并轻微颤动, 无缝循环，首尾帧衔接
```

#### `actor_jiu_walk`（4 帧 · 32x32 · 8 fps）

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 4 frames left to right, each frame 32x32 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, tiny hop-walk cycle facing right: contact, down, passing, up; feet barely leave the ground; injured left wing bobs; no dust, seamless loop, first and last frame match
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，4 帧从左到右，每帧 32x32 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 朝右的小跳步循环：触地、下沉、经过、抬起；脚几乎不离地；受伤左翅随步伐轻晃；不画尘土, 无缝循环，首尾帧衔接
```

#### `actor_jiu_chirp`（3 帧 · 32x32 · 12 fps）

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 32x32 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, one-shot chirp: beak closed, beak opens wide, throat pulses and chest puffs; sound rings are added in code, not in the sprite, one-shot, no loop
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 32x32 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一次性鸣叫：喙闭合、喙张大、喉部脉冲并挺胸；声波环由代码画，不要画进贴图, 一次性，不循环
```

#### `actor_ling_sing`（3 帧 · 48x72 · 8 fps）

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 48x72 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, singing loop: beak closed, beak opens, throat pulses and tail lifts; silver bell-like highlight on the eye; no sound rings in the sprite, seamless loop, first and last frame match
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 48x72 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 歌唱循环：喙闭合、张开、喉部脉冲并抬尾；眼部银色铃铛高光；贴图不画声波, 无缝循环，首尾帧衔接
```

#### `actor_ironbeak_dive`（3 帧 · 64x64 · 12 fps）

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 64x64 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, thick brow, ragged neck feathers, much larger than the sentry, side view, no extra limbs, no clothing, dive one-shot: wings fold, body leans forward, then a fast swoop with tail feathers trailing; no background, one-shot, no loop
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 64x64 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服, 俯冲一次性：收翅、身体前倾、快速下扑，尾羽拖后；无背景, 一次性，不循环
```

#### `fx_flower_bloom`（3 帧 · 64x64 · 12 fps）

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 64x64 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, a stylized five-petal echo flower, mint-green center, simple geometric petals, bloom one-shot: closed bud, half-open, full bloom with a soft mint ring; no text, no particle spam, one-shot, no loop
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 64x64 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 一朵风格化五瓣回声花，机关绿花心，几何花瓣, 绽放一次性：闭合、半开、全开并带一圈柔和机关绿光环；无文字、不要粒子堆砌, 一次性，不循环
```

### 3.4 环境/机关循环（可选）

| id | 类型 | 尺寸 | 帧/秒 | 循环 | 用途 |
|---|---|---|---:|---|---|
| `ui_menu_bg_loop` | video | 1280x720 | 8 | 是 | 主菜单背景；极慢，不能抢标题 |
| `env_river_loop` | video | 200x800 | 4 | 是 | Z5 右侧河面；可平铺 |
| `env_rain_loop` | video | 1280x720 | 4 | 是 | Z1/过场雨层；透明背景 |
| `prop_ferry_stone_glow` | sprite | 80x80 | 3 | 否 | P7 渡口石；也可代码叠加发光 |
| `prop_vine_retract` | sprite | 60x640 | 3 | 否 | Z1 藤蔓门；代码也有 tween |
| `prop_bridge_grow` | sprite | 700x48 | 3 | 否 | Z5 藤桥；代码用 scale.x，可用可不用 |

#### `ui_menu_bg_loop`

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, seamless 8-second video loop, 1280x720, 24fps, locked camera, no cuts, no text, no logo, near-black river surface at night, faint cyan ripple lines, slow mist, no character, seamless 8-second loop: ripples drift slowly, mist crawls, one faint reflection pulses; locked camera; no text, no logo, seamless loop, first and last frame match
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 8 秒无缝视频循环，1280x720，24fps，固定机位，不切镜，无文字、无 logo, 夜晚近黑的河面，淡淡青色涟漪线，缓慢薄雾，无角色, 8 秒无缝循环：涟漪缓慢漂移，薄雾爬行，一道淡淡倒影脉冲；固定机位；无文字、无 logo, 无缝循环，首尾帧衔接
```

#### `env_river_loop`

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, seamless 4-second video loop, 200x800, 24fps, locked camera, no cuts, no text, no logo, vertical river band, dark cyan water, slow surface highlights drifting downward, no character, seamless 4-second loop: highlights drift down, small ripples cross the band, no splash, no text, seamless loop, first and last frame match
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 4 秒无缝视频循环，200x800，24fps，固定机位，不切镜，无文字、无 logo, 竖向河水带，深青色水面，缓慢向下漂移的高光，无角色, 4 秒无缝循环：高光向下漂移，小涟漪横穿水带，无溅水、无文字, 无缝循环，首尾帧衔接
```

#### `env_rain_loop`

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, seamless 4-second video loop, 1280x720, 24fps, locked camera, no cuts, no text, no logo, transparent overlay of thin diagonal rain streaks, occasional tiny droplet splash, no character, seamless 4-second loop: rain falls steadily, one droplet splashes on a leaf, no thunder, no text, seamless loop, first and last frame match
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 4 秒无缝视频循环，1280x720，24fps，固定机位，不切镜，无文字、无 logo, 透明叠加层，细斜雨丝，偶尔有小水滴溅开，无角色, 4 秒无缝循环：雨稳定落下，一滴水打在叶上溅开，无雷、无文字, 无缝循环，首尾帧衔接
```

#### `prop_ferry_stone_glow`

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 80x80 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, a square ferry stone with three carved marks, slate gray, simple geometric, three-frame activation: marks light one by one in cyan and mint, soft glow spreads, stone stays still; transparent background, no text, one-shot, no loop
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 80x80 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 方形渡口石，三道刻痕，石板灰，几何造型, 三帧激活：三道刻痕依次亮起青与机关绿，柔光扩散，石头不动；透明背景、无文字, 一次性，不循环
```

#### `prop_vine_retract`

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 60x640 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, a thick vertical vine gate, bark brown and moss green, three hanging strands, three-frame retract: strands pull upward in sequence, leaves tremble, small dust falls; transparent background, no text, one-shot, no loop
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 60x640 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 厚重的竖向藤蔓门，湿木棕与苔绿，三股垂下的藤条, 三帧收缩：藤条依次向上收，叶子颤动，落下少量尘土；透明背景、无文字, 一次性，不循环
```

#### `prop_bridge_grow`

**EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, sprite sheet strip, 3 frames left to right, each frame 700x48 pixels, transparent background, bottom-center anchor, consistent scale between frames, no shadow, no text, no UI, no frame border, a horizontal vine bridge made of planks and fibers, bark brown, left-to-right growth, three-frame growth: planks extend left to right, fibers tighten, leaves shake; transparent background, no text, one-shot, no loop
```

**中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印, 精灵表横条，3 帧从左到右，每帧 700x48 像素，透明背景，底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框, 木板与纤维组成的横向藤桥，湿木棕，从左向右生长, 三帧生长：木板从左向右延伸，纤维绷紧，叶子抖动；透明背景、无文字, 一次性，不循环
```

## 4. 过场与结局

> 每个镜头先出 `首帧`，再做 image-to-video。
> 声音、台词、字幕全部后期；生成时保持角色设计与镜头锁定。

### CUT_01 · 断羽（约 30–40 秒）

雨后枝头，啾练唱，被铁喙啄伤左翅坠落；对岸传来三音。全片不给喜鹊正脸。

#### CUT_01_01 · 黑场·雨

> **不生成**：可直接用代码黑场；若生成，做 3s 裁 1s

#### CUT_01_02 · 枝头练唱（6.0s）

- 场景：`z1` · 角色：jiu · 镜头：`locked`
- 台词：啾：这次一定——

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu alone on a wet branch, beak open mid-note, three crow silhouettes on branches behind, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾独自站在湿枝上，喙张开正在唱，身后三只乌鸦剪影, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu puffs its chest and chirps one note; the three crows lean in, one tilts its head; rain drips; nobody moves quickly, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾挺胸唱出一个音；三只乌鸦前倾，其中一只歪头；雨滴落下；无人快速移动, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_01_03 · 铁喙啄翅（4.0s）

- 场景：`z1` · 角色：jiu, ironbeak · 镜头：`handheld`
- 台词：铁喙：跑调。
- 备注：冲击只给 2px，不做血腥

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, thick brow, ragged neck feathers, much larger than the sentry, side view, no extra limbs, no clothing, Ironbeak's scarred beak fills the left foreground, Jiu small on the branch, left wing exposed, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服, 铁喙带疤的喙占据左侧前景，啾在枝上显得很小，左翅暴露, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, thick brow, ragged neck feathers, much larger than the sentry, side view, no extra limbs, no clothing, Ironbeak lunges once and pecks Jiu's left wing; Jiu flinches, a few feathers scatter; camera jolts 2px; no blood, subtle handheld shake, 3px maximum, impact only, no chaotic camera, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服, 铁喙猛扑一次，啄中啾的左翅；啾缩身，几根羽毛散开；镜头 2px 冲击；无血, 轻微手持抖动，最多 3px，只在冲击时出现，不混乱, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_01_04 · 坠落（4.0s）

- 场景：`z1` · 角色：jiu · 镜头：`tilt_fall`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu falling through wet ferns, body tilted, left wing bent, a branch above, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾穿过湿蕨坠落，身体倾斜，左翅弯折，上方是树枝, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu falls vertically; fern leaves whip past; background tilts 15 degrees; no blood, no slow motion, camera tilts 15 degrees as the bird falls, subtle motion, no spin, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾竖直坠落；蕨叶掠过；背景倾斜 15 度；无血、不要慢动作, 鸟坠落时镜头轻微倾斜 15 度，运动克制，不旋转, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_01_05 · 蕨丛落地（5.0s）

- 场景：`z1` · 角色：jiu · 镜头：`macro`
- 台词：啾：……疼。
- 备注：静默 2s 是情绪点

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu lying on wet dark soil among ferns, left wing bent, rain falling, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾躺在湿黑泥土和蕨丛间，左翅弯折，雨落, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu breathes shallowly, blinks once, tries to move the left wing and stops; 2 seconds of stillness; rain drips, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾浅呼吸，眨一次眼，试图动左翅又停下；静止 2 秒；雨滴, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_01_06 · 拉远·三音（6.0s）

- 场景：`z1` · 角色：jiu · 镜头：`slow_pull`
- 备注：声音用 magpie_3notes

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, wide shot, Jiu tiny in the ferns, dark river far behind, mist, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 远景，啾在蕨丛中很小，远处深色河流，薄雾, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, slow pull-back; mist drifts; three faint cyan note-rings pulse over the river; Jiu lifts its head, slow 10% pull-back, no shake, reveal more of the environment, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 缓慢拉远；薄雾流动；河面远处三圈淡青色音波脉冲；啾抬头, 缓慢 10% 拉远，不抖，逐渐露出更多环境, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_01_07 · 瞳孔反光（4.0s）

- 场景：`z1` · 角色：jiu · 镜头：`macro`
- 台词：啾：……那是什么。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, extreme close-up of Jiu's black eye, tiny river reflection in it, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾黑色眼睛的极特写，眼里有小小河面倒影, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu blinks; three cyan ripples appear in the pupil reflection; no camera move, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾眨眼；瞳孔倒影里出现三圈青色涟漪；镜头不动, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

### CUT_02 · 借声（约 40–50 秒）

空树洞里发现电喇叭，啾第一次听见被放大的自己，被吓退。

#### CUT_02_01 · 半埋的喇叭（5.0s）

- 场景：`z3` · 角色：无 · 镜头：`slow_push`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, red megaphone half-buried in dark leaf litter, bent antenna, silver cone, red LED off, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 红色电喇叭半埋在深色落叶里，天线弯折，银色喇叭口，红灯熄灭, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, dust motes drift; one water drip; the red LED flickers once; no character, very slow 5% push-in, no shake, no zoom snap, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 浮尘飘动；一滴水落下；红灯闪一下；无角色, 极慢 5% 推近，不抖，不突然变焦, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_02_02 · 啄出来（4.0s）

- 场景：`z3` · 角色：jiu · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu beside the half-buried megaphone, beak raised, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾在半埋的喇叭旁，喙抬起, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu pecks once; the megaphone rolls toward the camera and stops; Jiu hops back, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾啄一下；喇叭朝镜头滚来停住；啾向后跳一步, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_02_03 · 叼起（4.0s）

- 场景：`z3` · 角色：jiu, megaphone · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu with the red megaphone in its beak, body tilted by the weight, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾嘴里叼着红喇叭，身体被重量带歪, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu lifts the megaphone, wobbles, settles; the antenna sways; no extra wings, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾抬起喇叭，晃了晃站稳；天线摆动；不要多画翅膀, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_02_04 · 扩音回声（6.0s）

- 场景：`z3` · 角色：jiu, megaphone · 镜头：`locked`
- 台词：啾：——！
- 备注：音效用 sfx_chirp_amp

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu standing with the megaphone, beak open, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾叼着喇叭站立，喙张开, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu chirps; three cyan sound rings bounce off the hollow walls with distortion; Jiu recoils two steps, feathers puff, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾叫一声；三圈青色声波在树洞壁上反弹并失真；啾后退两步，羽毛炸开, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_02_05 · 看翅膀（5.0s）

- 场景：`z3` · 角色：jiu, megaphone · 镜头：`macro`
- 台词：啾：这也太像它了。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu holding the megaphone, looking at its drooping left wing, silence, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾叼着喇叭，看着自己低垂的左翅，静默, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu looks from the megaphone to the wing and back; the wing trembles; the LED dims, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾从喇叭看到翅膀又看回去；翅膀轻颤；红灯变暗, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_02_06 · 录音键特写（4.0s）

- 场景：`z3` · 角色：jiu, megaphone · 镜头：`macro`
- 台词：啾：按下去……就会记住？

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, macro of the red record button, Jiu's beak tip near it, dark background, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 红色录音键特写，啾的喙尖靠近，深色背景, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, the beak presses the button; the red LED lights; a small click ripple; no text, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 喙按下按键；红灯亮起；一圈小咔哒涟漪；无文字, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

### CUT_03 · 渡河（约 40–45 秒）

藤桥生长，啾走到中段；对岸铃唱完整 11 音，三只幼鸟跟着跑调。

#### CUT_03_01 · 藤桥生长（6.0s）

- 场景：`z5` · 角色：jiu · 镜头：`track_bridge`
- 备注：配合 sfx_bridge_grow

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, vine bridge growing from the near bank over the dark river, Jiu at the edge, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 藤桥从近岸向深色河面生长，啾站在岸边, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, planks sprout and extend, fibers tighten, cyan reflections break; Jiu steps forward, side tracking shot following the growing bridge, smooth constant speed, no shake, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 木板抽出延伸，纤维绷紧，青色倒影破碎；啾向前迈步, 侧向跟拍藤桥生长，匀速平滑，不抖, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_03_02 · 桥中段（5.0s）

- 场景：`z5` · 角色：jiu · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu mid-bridge, river below, far bank ahead, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾在桥中段，下方是河，前方是对岸, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu runs three hops and stops; the bridge sways slightly; ambient sound fades; Jiu looks across, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾小跑三步停住；桥轻晃；环境声淡出；啾望向对岸, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_03_03 · 铃唱 11 音（3.9s）

- 场景：`z6` · 角色：ling, hatchling · 镜头：`slow_push`
- 备注：声音用 magpie_loop11；252 BPM，一循环约 3.81s；生成 5s 剪到 3.86s；不要慢动作

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, far bank canopy, Ling silhouetted on a branch, beak open, three hatchlings peeking out, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 对岸树冠，铃在枝上成剪影，喙张开，三只幼鸟探头, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Ling sings the full 11-note phrase at a fast, light tempo; throat pulses quickly; long tail lifts; cyan and pink note petals drift; hatchlings peek; no slow motion, very slow 5% push-in, no shake, no zoom snap, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 铃以快速、轻巧的节奏唱完整 11 音；喉部快速脉冲；长尾抬起；青粉音波花瓣飘动；幼鸟探头；不要慢动作, 极慢 5% 推近，不抖，不突然变焦, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_03_04 · 11 格节拍条

> **不生成**：代码 UI，不要用 AI 生成

#### CUT_03_05 · 幼鸟跑调（5.0s）

- 场景：`z6` · 角色：ling, hatchling · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, three fluffy hatchlings beside Ling, beaks open, one off balance, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 三只毛茸幼鸟在铃旁边，张嘴，一只站不稳, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, hatchlings bob and sing half a beat late; one loses balance and Ling nudges it; soft, no slapstick, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 幼鸟慢半拍起伏唱歌；一只站不稳，铃轻推它一下；温柔，不要闹剧, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_03_06 · 啾试着接（5.0s）

- 场景：`z5` · 角色：jiu · 镜头：`locked`
- 台词：啾：……我想接上。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu on the bridge, beak open, one small note, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾在桥上，喙张开，发出一个小音, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Jiu chirps one note half a beat late; a small cyan ring drifts; Jiu looks down at its feet; the bridge sways, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 啾慢半拍叫出一个音；一圈小青音波飘走；啾低头看脚；桥轻晃, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

### CUT_04A · 好结局·心声不必都变历史（约 55–60 秒）

铃落在对面枝头，啾用自己的声音接上；铃碰左翅，翅膀痊愈，两鸟飞过河。

#### CUT_04A_01 · 铃落下（5.0s）

- 场景：`z6` · 角色：jiu, ling · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, dawn canopy, Ling landing on the branch opposite Jiu, wings settling, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 晨光树冠，铃落在啾对面的枝上，翅膀收拢, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Ling folds her wings, tail sways, both birds still; pink petals drift; no camera move, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 铃收翅，尾羽摆动，两只鸟静止；粉色花瓣飘落；镜头不动, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_02 · 啾点头（4.0s）

- 场景：`z6` · 角色：jiu, ling · 镜头：`macro`
- 台词：啾：我……学了很久。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu facing Ling, left wing low, head down, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾面对铃，左翅低垂，头低着, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu nods once; the left wing trembles; chest rises with a heartbeat; Ling watches, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾点一次头；左翅轻颤；胸口随心跳起伏；铃看着, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_03 · 铃侧头（3.0s）

- 场景：`z6` · 角色：ling, jiu · 镜头：`locked`
- 台词：铃：那就唱吧。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling tilts her head, beak slightly open, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃歪头，喙微张, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling chirps a soft short note; tail flicks; eyes soften; Jiu looks up, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃轻声短鸣；尾羽一弹；眼神变柔；啾抬头, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_04 · 三轮对唱

> **不生成**：玩法段，不用动画

#### CUT_04A_05 · 最后一音（5.0s）

- 场景：`z6` · 角色：jiu, ling · 镜头：`slow_push`
- 台词：铃：我等这一句，等了一整个雨季。
- 备注：静默 2s

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, both birds, fading sound petals, forest still, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 两只鸟，音波花瓣正在消散，森林静止, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, the last petal dissolves; 2 seconds of complete stillness; Ling leans closer; Jiu holds, very slow 5% push-in, no shake, no zoom snap, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 最后一片音波消散；完全静止 2 秒；铃靠近；啾保持, 极慢 5% 推近，不抖，不突然变焦, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_06 · 碰翅·痊愈（5.0s）

- 场景：`z6` · 角色：jiu, ling · 镜头：`macro`
- 台词：铃：你的声音，就是你的翅膀。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Ling's beak gently touches Jiu's left wing; Jiu surprised, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 铃的喙轻轻碰到啾的左翅；啾惊讶, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, mint-green glow spreads along the wing feathers; tiny embers rise; the wing straightens; no blood, no gore, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 机关绿微光沿翅羽扩散；细小光点上升；翅膀伸直；无血、无伤口, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_07 · 起飞（6.0s）

- 场景：`z6` · 角色：jiu, ling · 镜头：`follow_fly`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu on the branch, wings spread, mint glow on the healed left wing, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾在枝上展开双翅，痊愈的左翅有机关绿微光, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu flaps once, lifts off, wobbles, then steadies; Ling watches; petals swirl; camera tilts up slightly, smooth side tracking shot following the flying birds, constant height, no shake, one continuous shot, 24fps, 6 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾拍一下翅，离枝，晃了晃后稳住；铃看着；花瓣旋起；镜头轻微上抬, 平滑侧向跟拍飞行的鸟，高度恒定，不抖, 一镜到底，24fps，6 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_08 · 并肩过河（8.0s）

- 场景：`z6` · 角色：jiu, ling, hatchling · 镜头：`follow_fly`
- 备注：主题曲进入

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, wide shot, Jiu and Ling flying side by side over the river, three hatchlings behind, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 远景，啾和铃并肩飞过河面，三只幼鸟跟在后面, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, the flock crosses the river; reflections below; dawn light; one continuous tracking shot; no cuts, smooth side tracking shot following the flying birds, constant height, no shake, one continuous shot, 24fps, 8 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 鸟群过河；下方倒影；晨光；一镜到底跟拍；不切镜, 平滑侧向跟拍飞行的鸟，高度恒定，不抖, 一镜到底，24fps，8 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04A_09 · 黑场·标题

> **不生成**：引擎内处理

### CUT_04B1 · 坏结局·沉默（约 35–40 秒）

啾没接上，铃带幼鸟飞走；啾按下回放，只有失真的三音，没有人回答。

#### CUT_04B1_01 · 唱错（5.0s）

- 场景：`z6` · 角色：jiu, ling · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu beak open, wrong note; Ling on the opposite branch, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾张嘴唱错；铃在对面枝上, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu's note cracks; the cyan sound ring wobbles and breaks; Ling waits, tail still; silence, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾的音裂开；青色声波摇晃破碎；铃等着，尾羽不动；静默, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B1_02 · 铃唱半句（4.0s）

- 场景：`z6` · 角色：ling · 镜头：`macro`
- 台词：铃：……没关系。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Ling beak open, singing half a phrase, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 铃张嘴，唱半句, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Ling sings two notes and stops mid-breath; beak closes; she looks down, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 铃唱两个音，半途停住；喙合上；低头, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B1_03 · 飞走·树冠合拢（6.0s）

- 场景：`z6` · 角色：ling, hatchling, jiu · 镜头：`slow_pull`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling spreading wings, three hatchlings behind, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃展开双翅，三只幼鸟在身后, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, they lift off; petals fall; branches close across the frame; Jiu left alone, slow 10% pull-back, no shake, reveal more of the environment, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 它们起飞；花瓣落下；树枝在画面前合拢；只剩啾, 缓慢 10% 拉远，不抖，逐渐露出更多环境, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B1_04 · 独自站着（4.0s）

- 场景：`z6` · 角色：jiu, megaphone · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu alone, megaphone hanging from its neck, red LED, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾独自站着，喇叭挂在脖子上，红灯亮, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu stands still; wind moves feathers; LED flickers; no music, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾静止；风吹羽毛；红灯闪烁；无音乐, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B1_05 · 按下播放（5.0s）

- 场景：`z6` · 角色：jiu, megaphone · 镜头：`macro`
- 台词：啾：我录下来了。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu's beak presses play, red LED on, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾的喙按下播放，红灯亮, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, distorted three notes play; cyan rings crackle and fade; Jiu closes its eyes, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 失真的三音播放；青色声波噼啪淡出；啾闭眼, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B1_06 · 拉远·河面（5.0s）

- 场景：`z6` · 角色：jiu, megaphone · 镜头：`slow_pull`
- 台词：啾：……可是没有人回答。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, wide river, Jiu tiny on the branch, megaphone glow, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 宽阔河面，啾在枝上很小，喇叭微光, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, slow pull-back; river calm; leaves drift; the LED fades, slow 10% pull-back, no shake, reveal more of the environment, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 缓慢拉远；河面平静；叶子漂过；红灯熄灭, 缓慢 10% 拉远，不抖，逐渐露出更多环境, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B1_07 · 黑场·标题

> **不生成**：引擎内处理

### CUT_04B2 · 坏结局·惊飞（约 40–45 秒）

啾用喇叭回放喜鹊的歌，铃发现那不是啾的声音；啸叫惊飞鸟群，铁喙在远处旁观。

#### CUT_04B2_01 · 按下播放（5.0s）

- 场景：`z6` · 角色：jiu, megaphone · 镜头：`locked`
- 备注：音效失真、啸叫

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu's beak on the megaphone keys, red LED bright, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾的喙按在喇叭按键上，红灯刺眼, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, distorted magpie song blasts; cyan rings glitch; feathers blow; Jiu leans back, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 失真的喜鹊歌爆出；青色声波故障闪烁；羽毛被吹动；啾后仰, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_02 · 铃惊喜（4.0s）

- 场景：`z6` · 角色：ling, hatchling, jiu · 镜头：`locked`
- 台词：铃：你也会——

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling's head tilts, eyes bright, three hatchlings look up, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃歪头，眼睛发亮，三只幼鸟抬头, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, Ling steps closer, tail lifts, hopeful; Jiu keeps playing, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 铃靠近，尾羽抬起，满怀希望；啾继续播放, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_03 · 发现不对（3.0s）

- 场景：`z6` · 角色：ling · 镜头：`macro`
- 台词：铃：……这不是你的声音。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Ling frozen, eyes narrowing, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 铃僵住，眼睛眯起, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, the music cuts; Ling steps back; crest lowers; hatchlings stop, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 音乐骤停；铃后退半步；冠羽落下；幼鸟停住, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_04 · 推到最大（4.0s）

- 场景：`z6` · 角色：jiu, megaphone · 镜头：`handheld`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu turning the volume dial to max, LED blinding, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾把音量旋钮推到最大，红灯刺眼, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, feedback screech; screen shakes; cyan rings shatter; leaves blast; no gore, subtle handheld shake, 3px maximum, impact only, no chaotic camera, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啸叫；画面抖动；青色声波碎裂；叶子被吹飞；无血腥, 轻微手持抖动，最多 3px，只在冲击时出现，不混乱, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_05 · 幼鸟惊飞（5.0s）

- 场景：`z6` · 角色：hatchling, ling, jiu · 镜头：`handheld`
- 台词：铃：——走。

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, hatchlings burst into flight, Ling pushed back by the air, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 幼鸟猛地起飞，铃被气浪推得后退, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, small dark eyes (not anime), side view, no extra limbs, no clothing, Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest and belly, three long tail feathers with faint pink iridescence, small silver bell-like eye highlight, side view, no extra limbs, no clothing, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, feathers and leaves scatter; Ling struggles and flies away; Jiu small in the foreground, subtle handheld shake, 3px maximum, impact only, no chaotic camera, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服, 铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 羽毛和叶子散开；铃挣扎着飞走；啾在前景显得很小, 轻微手持抖动，最多 3px，只在冲击时出现，不混乱, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_06 · 空枝（5.0s）

- 场景：`z6` · 角色：jiu · 镜头：`slow_pull`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, empty branch, falling leaves, megaphone static glow, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 空枝，落叶，喇叭的静电微光, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, leaves settle; the LED flickers; silence; Jiu alone, slow 10% pull-back, no shake, reveal more of the environment, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 叶子落定；红灯闪烁；静默；只剩啾, 缓慢 10% 拉远，不抖，逐渐露出更多环境, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_07 · 铁喙旁观（4.0s）

- 场景：`z6` · 角色：ironbeak · 镜头：`macro`
- 备注：远处旁观，不是嘲讽

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, thick brow, ragged neck feathers, much larger than the sentry, side view, no extra limbs, no clothing, Ironbeak silhouette on a distant branch at the edge of the grove, red eye, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服, 铁喙在鹊林边缘远处枝上的剪影，红眼, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, thick brow, ragged neck feathers, much larger than the sentry, side view, no extra limbs, no clothing, Ironbeak watches, does not move, one slow blink; the red eye reflects static, static macro close-up, shallow depth of field, background soft but readable, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服, 铁喙看着，不动，缓慢眨一次眼；红眼映出静电光, 固定微距特写，浅景深，背景柔和但仍可读, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_08 · 断电（5.0s）

- 场景：`z6` · 角色：jiu, megaphone · 镜头：`locked`

**首帧 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, Jiu on the branch, megaphone still blaring, feathers blown, static first frame, no motion, no text, no subtitles
```

**首帧 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 啾在枝上，喇叭还在响，羽毛被吹乱, 静态首帧，无运动、无文字、无字幕
```

**视频 EN**

```text
16-bit pixel art, 2D side view, single-screen stage, 1280x720, muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, limited 32-color palette, soft ambient rim light, clean readable silhouettes, stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, no text, no watermark, cinematic 16:9 composition, layered foreground/midground/background silhouettes, magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below, Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, black bead eye, small triangular rose-pink beak, one left wing permanently drooping lower than the right (injured), tiny dark feet, side view facing right, simple readable silhouette, no extra limbs, no clothing, a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, worn edges, side view, no text, no brand logo, static continues for 3 seconds; the LED dies; Jiu's shoulders drop; no music, locked-off camera, no pan, no zoom, no shake, character centered in frame, one continuous shot, 24fps, 5 seconds, no cuts, no camera shake unless specified, no text, no subtitles, no logo
```

**视频 中文**

```text
16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色：深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、无 3D、无写实、无文字、无水印，电影感 16:9 构图，前中后景分层剪影, 河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河, 啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，轮廓简单可读，无多余肢体、无衣服, 一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo, 静电持续 3 秒；红灯熄灭；啾的肩膀垮下；无音乐, 固定机位，不摇镜、不推拉、不抖，角色保持在画面中心, 一镜到底，24fps，5 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo
```

**Negative**：`redesign, different character, extra limbs, extra wings, human hands, clothing, 3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, inconsistent scale, slow motion, speed ramp, cuts, scene change, background music, speech, lip-sync, cartoon sound effects, oversaturated colors, neon, gore, blood, horror, photorealistic feathers`

#### CUT_04B2_09 · 黑场·标题

> **不生成**：引擎内处理

## 5. 一致性与后期

| 问题 | 做法 |
|---|---|
| 角色变样 | 固定同一张角色参考图；所有镜头用 image-to-video 或 reference 功能；不要重新描述角色 |
| 像素抖动 | 生成后降到 1280×720，最近邻缩放；用固定 32 色调色板量化；不要用 bicubic |
| 多手多翅 | 负面词 + 首帧检查；出现多余肢体直接重生成，不要后期修 |
| 镜头乱动 | prompt 写 `locked-off camera`；视频工具里关闭 camera motion / zoom |
| 画面出现文字 | 负面词 + 后期加台词；不要让模型写中文 |
| 循环接缝 | 首尾帧对齐；只保留中间 2–4 帧；接缝处 1px 对齐 |
| 透明背景 | 纯色绿幕/深色底生成后抠图；或直接在透明画布上画序列帧 |

## 6. 与游戏接入

- 当前 `Art.sprite()` 只加载单张 PNG；序列帧需要新增 `AnimatedSprite2D` 或 `Art.frames()` 辅助函数，按 `id_00.png` / `id_01.png` 读取。
- 过场视频建议导出 `WebM`（VP9，带 alpha 可选）或 `MP4`；当前 `play_cutscene()` 还是占位，需要新增 `CutscenePlayer` 与跳过逻辑。
- 音频不要混进视频；对唱/过场的音效仍走 `AudioDirector` 的 World/Music 总线。
- 所有生成素材入库前确认：无文字、无水印、无第三方角色、尺寸与锚点符合 10 号清单。

## 7. 文件索引

- `prompts/animation/animation_prompts.json`：机器可读的完整 prompt 包
- `tools/gen_animation_prompts.py`：本文件与 JSON 的生成脚本
- `docs/pugc-preproduction/xinsheng/04-剧情与叙事脚本.md`：分镜与台词来源
- `docs/pugc-preproduction/xinsheng/07-美术占位与界面规范.md`：色板与动效时长
- `docs/pugc-preproduction/xinsheng/10-美术资源需求清单.md`：尺寸、帧数、锚点

