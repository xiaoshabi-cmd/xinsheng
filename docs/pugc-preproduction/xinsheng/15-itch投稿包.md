# 15 itch.io 投稿包

> 导出命令：`bash tools/export_itch.sh`（首次需先 `bash tools/_fetch_templates.sh` 下载导出模板）
> 产物：`build/itch/xinsheng-web.zip`（浏览器版）、`build/itch/xinsheng-linux.zip`（Linux 可执行）

## 1. 页面信息（直接复制）

**Title**

```text
心声都已变历史
```

**Short description / tagline（itch 限制 ~160 字符）**

```text
一只被啄伤翅膀的山雀，捡到人类遗落的电喇叭。它录下别人的声音，穿过密林去河对岸找那只曾为它唱过歌的喜鹊——最后一刻，它必须决定：用自己的声音回答，还是用机器。
```

**English tagline（可选，给海外玩家）**

```text
A wing-broken tit picks up a human's megaphone, records other creatures' voices, and crosses a river to answer the magpie who once sang to it. At the very end, it must choose: its own voice, or the machine.
```

**Genre / Tags**

```text
Puzzle · Adventure · 2D · Pixel Art · Music · Emotional · Short · Singleplayer · Game Jam
```

**Made with**

```text
Godot
```

**Description（正文）**

```text
【一句话】
声音是这片森林唯一的钥匙。你听见什么，就能变成什么。

【玩法】
你是一只叫「啾」的山雀，左翅受伤，飞不起来。
一路上你会遇到：
· 需要「闷响」才能震落的藤蔓
· 要在 8 秒内同时绽放的三朵回声花
· 隔着一道深沟、够不到的空心木鼓
· 把守在枝桥上的乌鸦头目
· 一条必须用三种声音才能唤醒的藤桥

你的全部能力只有三个：叫、啄、录。
捡到人类丢下的电喇叭后，你还能把声音「存起来、换个地方放出来」——
于是「听见」变成了「搬得动」。

【主题】
地图里没有背景音乐，只有会随距离衰减的环境声。
安静下来的时候，你能听见自己翅膀扇不动的那个空洞。

【时长】
一周目约 20–30 分钟。三个结局。

【操作】
WASD 移动 / J 鸣叫 / K 啄击·拾取·放下 / L 录音 / 1·2·3 播放 / 空格推进 / Esc 暂停
```

## 2. 页面素材清单

| 位置 | 尺寸 | 建议内容 | 状态 |
|---|---|---|---|
| Cover image | 630×500 | 现有竖版封面裁横版（啾 + 喇叭 + 声波 + 铃） | 需裁切 |
| Screenshot 1 | 1280×720 | Z1 断羽坡：三个树桩 + 藤蔓门 | 待截 |
| Screenshot 2 | 1280×720 | Z3 空树洞：举着电喇叭、HUD 三槽有录音 | 待截 |
| Screenshot 3 | 1280×720 | Z5 声纹渡口：河面 + 藤桥 + 渡口石发光 | 待截 |
| Screenshot 4 | 1280×720 | 终章对唱：节拍条 + 「准！」反馈 | 待截 |
| GIF（可选） | 640×360 | 敲木 → 录音 → 回放 → 门滑开，8 秒 | 待录 |

> 截图请用游戏内实机，不要用概念图；itch 玩家对「图不对版」很敏感。

## 3. 上传步骤

1. 运行 `bash tools/export_itch.sh`，确认 `build/itch/*.zip` 生成。
2. itch 项目类型建议选 **HTML**（网页直接玩，转化率最高）：
   - Upload → 选 `xinsheng-web.zip`
   - 勾选 **This file will be played in the browser**
   - Embed 尺寸：1280 × 720
   - 若出现黑屏：确认 Web 导出用了 `variant/thread_support=false`（本项目已设置，无需 SharedArrayBuffer）
3. 再上传 `xinsheng-linux.zip` 作为下载版：
   - 平台勾 **Linux**
   - 勾选 **This file will be downloaded**
4. 填 §1 的文案、§2 的封面与截图、§1 的 tag。
5. Visibility 先设 **Draft**，自己用手机/另一台机器开一遍链接再转 Public。

## 4. 提交前自检（30 分钟）

- [ ] `bash tools/check.sh` 全绿（19 步）
- [ ] 浏览器版能在**无痕窗口**打开并进入主菜单
- [ ] 网页版能听到声音（浏览器需先有一次点击，游戏内任意按键即可）
- [ ] 从主菜单 → 开始 → 过场 → Z1 可走
- [ ] 三个结局都能到（可用调试：暂未提供跳关，建议至少跑通好结局）
- [ ] Cover 图不含「AI生成 / 水印」字样
- [ ] 描述里的操作键位与实际一致
- [ ] 包体大小：Web < 40 MB，Linux < 60 MB

## 5. 已知局限（诚实写进页面或 FAQ）

| 项 | 说明 |
|---|---|
| 录音不是真实采样 | 记录的是「声纹快照」（声纹 + 品质 + 音色），因此远处录到的声音不会变糊成噪声，只会品质更低 |
| 没有存档栏 | 单存档位，退出后从当前房间入口继续 |
| 只有键鼠 | 无手柄支持 |
| 中文字体是子集 | 若后续新增文案需重跑 `python3 tools/gen_font_subset.py` |

## 6. 导出参数备忘

| 项 | 值 | 原因 |
|---|---|---|
| 渲染器 | `gl_compatibility` | Web 与老显卡都能跑 |
| Web 线程 | `variant/thread_support=false` | 免 SharedArrayBuffer，itch 直接可玩 |
| 排除文件 | `docs/*,prompts/*,tools/*,tests/*,*.md,封面.png,build/*` | 减包体 |
| PCK | 不内嵌（与可执行文件同目录） | Linux 包结构更直观 |
| 窗口 | 1280×720，`canvas_items` + `keep` | 缩放不变形 |
