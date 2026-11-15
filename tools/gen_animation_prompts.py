#!/usr/bin/env python3
"""生成《心声都已变历史》的动画提示词包。

输出：
  docs/pugc-preproduction/xinsheng/13-动画提示词.md
  prompts/animation/animation_prompts.json

提示词默认面向 AI 视频/图像工具（Runway / Kling / Pika / Veo / 即梦 / 可灵），
也适用于 Aseprite / Pixelorama 的序列帧重绘。
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_MD = ROOT / "docs" / "pugc-preproduction" / "xinsheng" / "13-动画提示词.md"
OUT_FULL = ROOT / "prompts" / "animation" / "full_prompts.md"
OUT_JSON = ROOT / "prompts" / "animation" / "animation_prompts.json"

# ------------------------------------------------------------------ 风格圣经
STYLE_A_EN = (
    "16-bit pixel art, 2D side view, single-screen stage, 1280x720, "
    "muted rainy temperate-forest palette: deep teal #0E1412, moss green #16211E, "
    "wet bark #A9835B, butter yellow #F2C14E, dusty magpie pink #E58A9C, "
    "river cyan #6FA8DC, mint magic #6FD3A8; crisp 1px dark outline, "
    "limited 32-color palette, soft ambient rim light, clean readable silhouettes, "
    "stable pixel grid, no anti-aliasing, no blur, no 3D, no photorealism, "
    "no text, no watermark"
)
STYLE_A_ZH = (
    "16-bit 像素风，2D 侧视，单屏舞台，1280×720，雨林暗青绿配色："
    "深林底 #0E1412、苔绿 #16211E、湿木棕 #A9835B、主角黄 #F2C14E、"
    "喜鹊粉 #E58A9C、河水蓝 #6FA8DC、机关绿 #6FD3A8；1px 深色描边，"
    "32 色以内，柔和环境光，轮廓清晰，像素网格稳定，无抗锯齿、无模糊、"
    "无 3D、无写实、无文字、无水印"
)
STYLE_B_EN = (
    "hand-painted 2D flat illustration, thin dark ink outline, flat color fills, "
    "subtle paper grain, muted rainy forest palette (deep teal, moss green, wet bark brown, "
    "butter yellow, dusty pink, river cyan, mint green), soft ambient light, "
    "clean readable silhouette, 1280x720, no 3D, no photorealism, no text, no watermark"
)
STYLE_B_ZH = (
    "手绘 2D 扁平插画，细深色墨线，平涂色块，轻微纸纹，雨林暗色调"
    "（深青、苔绿、湿木棕、主角黄、喜鹊粉、河水蓝、机关绿），柔和环境光，"
    "轮廓清晰，1280×720，无 3D、无写实、无文字、无水印"
)
STYLE_CUT_EN = STYLE_A_EN + ", cinematic 16:9 composition, layered foreground/midground/background silhouettes"
STYLE_CUT_ZH = STYLE_A_ZH + "，电影感 16:9 构图，前中后景分层剪影"

NEG_EN = (
    "redesign, different character, extra limbs, extra wings, human hands, clothing, "
    "3D render, photorealistic, CGI, anime face, huge eyes, text, subtitles, logo, watermark, "
    "UI, HUD, camera shake, motion blur, morphing, flicker, duplicated frames, "
    "inconsistent scale, slow motion, speed ramp, cuts, scene change, "
    "background music, speech, lip-sync, cartoon sound effects, oversaturated colors, "
    "neon, gore, blood, horror, photorealistic feathers"
)
NEG_ZH = (
    "重新设计角色、不同角色、多余肢体、多余翅膀、人手、衣服、3D 渲染、写实、CGI、"
    "动漫脸、巨大眼睛、文字、字幕、logo、水印、UI、HUD、镜头抖动、运动模糊、"
    "形变、闪烁、重复帧、比例不一致、慢动作、变速、切镜、换场、"
    "背景音乐、人声、口型同步、卡通音效、过饱和、霓虹、血腥、恐怖、写实羽毛"
)
NEG_PIXEL_EN = NEG_EN + ", anti-aliasing, blurry pixels, pixel crawl, mixed resolution, smooth vector edges"
NEG_PIXEL_ZH = NEG_ZH + "、抗锯齿、模糊像素、像素爬行、混合分辨率、平滑矢量边缘"

CHARACTERS = {
    "jiu": {
        "en": (
            "Jiu, a tiny round great-tit chick, butter-yellow body with cream belly, "
            "black bead eye, small triangular rose-pink beak, one left wing permanently drooping "
            "lower than the right (injured), tiny dark feet, side view facing right, "
            "simple readable silhouette, no extra limbs, no clothing"
        ),
        "zh": (
            "啾，一只圆滚滚的小山雀，奶油黄身体、浅色肚皮、黑色豆眼、"
            "粉玫瑰色三角喙，左翅因受伤永久比右翅低垂，深色小脚，右侧视，"
            "轮廓简单可读，无多余肢体、无衣服"
        ),
    },
    "ling": {
        "en": (
            "Ling, an elegant Eurasian magpie, deep blue-black head and back, clean white chest "
            "and belly, three long tail feathers with faint pink iridescence, small silver "
            "bell-like eye highlight, side view, no extra limbs, no clothing"
        ),
        "zh": (
            "铃，一只优雅的喜鹊，深蓝黑头背、干净白胸白腹、三根带淡粉虹彩的长尾羽、"
            "眼部一点银色铃铛般高光，侧视，无多余肢体、无衣服"
        ),
    },
    "ironbeak": {
        "en": (
            "Ironbeak, a heavy slate-gray crow boss, scarred pale beak, glowing red eye, "
            "thick brow, ragged neck feathers, much larger than the sentry, side view, "
            "no extra limbs, no clothing"
        ),
        "zh": (
            "铁喙，一只沉重的石板灰乌鸦头目，苍白带疤的喙、发红光的眼睛、"
            "粗重眉骨、凌乱颈羽，体型明显大于哨鸦，侧视，无多余肢体、无衣服"
        ),
    },
    "sentry": {
        "en": (
            "a small hunched slate-gray crow sentry, tiny red eye dot, nervous posture, "
            "side view, no extra limbs, no clothing"
        ),
        "zh": "一只缩着肩的小型石板灰哨鸦，红色小眼点，紧张姿态，侧视，无多余肢体、无衣服",
    },
    "hatchling": {
        "en": (
            "three tiny fluffy magpie chicks, pale pink-gray, round bodies, short tails, "
            "small dark eyes (not anime), side view, no extra limbs, no clothing"
        ),
        "zh": "三只毛茸茸的小喜鹊幼鸟，淡粉灰、圆身体、短尾，小黑眼（不要动漫大眼），侧视，无多余肢体、无衣服",
    },
    "megaphone": {
        "en": (
            "a small retro red plastic megaphone, bent antenna, silver speaker cone, one red LED, "
            "worn edges, side view, no text, no brand logo"
        ),
        "zh": "一只小型复古红色塑料电喇叭，天线弯折、银色喇叭口、一颗红色 LED、边缘磨损，侧视，无文字、无品牌 logo",
    },
}

SCENES = {
    "z1": {
        "en": "rain-soaked fern slope, wet dark soil, fallen logs, dripping ferns, distant mist, no flowers, empty overcast sky",
        "zh": "雨水浸湿的蕨丛斜坡，潮湿深色泥土，倒木，滴水的蕨叶，远处薄雾，没有花，阴天",
    },
    "z2": {
        "en": "moss valley, mossy boulders, tiny mushrooms, shallow puddles, three echo flowers in butter yellow, bark brown and river cyan, soft green light",
        "zh": "苔藓谷，长满苔藓的巨石，小蘑菇，浅水洼，三朵回声花（黄、棕、蓝），柔和绿光",
    },
    "z3": {
        "en": "inside a hollow tree, curved dark wood walls, hanging roots, water dripping, one soft shaft of light from above, dust motes",
        "zh": "空心树洞内部，弯曲深色木壁，垂下的树根，滴水，顶部一束柔光，浮尘",
    },
    "z4": {
        "en": "dead ridge, bare broken branches, gray-green fog, cold desaturated light, no green leaves, distant crow silhouettes",
        "zh": "枯木岭，光秃断裂的枝干，灰绿雾，冷灰去饱和光，没有绿叶，远处乌鸦剪影",
    },
    "z5": {
        "en": "wide dark river ford at dusk, reeds, wet stones, a stone with three carved marks, a vine bridge growing across, cyan reflections",
        "zh": "黄昏的宽阔深色渡口，芦苇、湿石、刻着三道痕的渡口石、正在生长的藤桥，青色倒影",
    },
    "z6": {
        "en": "magpie grove across the river, high canopy platform, soft dawn light, drifting pink petals, river far below",
        "zh": "河对岸的鹊林，高高的树冠平台，柔和晨光，飘落的粉色花瓣，下方远处是河",
    },
    "black": {
        "en": "near-black frame with faint diagonal rain streaks, wet fern silhouette at the bottom edge, no character",
        "zh": "近黑画面，淡淡的斜向雨丝，底边一片湿蕨剪影，没有角色",
    },
}

CAMERAS = {
    "locked": {
        "en": "locked-off camera, no pan, no zoom, no shake, character centered in frame",
        "zh": "固定机位，不摇镜、不推拉、不抖，角色保持在画面中心",
    },
    "slow_push": {
        "en": "very slow 5% push-in, no shake, no zoom snap",
        "zh": "极慢 5% 推近，不抖，不突然变焦",
    },
    "slow_pull": {
        "en": "slow 10% pull-back, no shake, reveal more of the environment",
        "zh": "缓慢 10% 拉远，不抖，逐渐露出更多环境",
    },
    "tilt_fall": {
        "en": "camera tilts 15 degrees as the bird falls, subtle motion, no spin",
        "zh": "鸟坠落时镜头轻微倾斜 15 度，运动克制，不旋转",
    },
    "macro": {
        "en": "static macro close-up, shallow depth of field, background soft but readable",
        "zh": "固定微距特写，浅景深，背景柔和但仍可读",
    },
    "track_bridge": {
        "en": "side tracking shot following the growing bridge, smooth constant speed, no shake",
        "zh": "侧向跟拍藤桥生长，匀速平滑，不抖",
    },
    "follow_fly": {
        "en": "smooth side tracking shot following the flying birds, constant height, no shake",
        "zh": "平滑侧向跟拍飞行的鸟，高度恒定，不抖",
    },
    "handheld": {
        "en": "subtle handheld shake, 3px maximum, impact only, no chaotic camera",
        "zh": "轻微手持抖动，最多 3px，只在冲击时出现，不混乱",
    },
}

# ------------------------------------------------------------------ 序列帧
SPRITE_SPEC_EN = (
    "sprite sheet strip, {frames} frames left to right, each frame {size} pixels, "
    "transparent background, bottom-center anchor, consistent scale between frames, "
    "no shadow, no text, no UI, no frame border"
)
SPRITE_SPEC_ZH = (
    "精灵表横条，{frames} 帧从左到右，每帧 {size} 像素，透明背景，"
    "底部中心锚点，帧间比例一致，无阴影、无文字、无 UI、无边框"
)

SPRITES = [
    {
        "id": "actor_jiu_idle", "frames": 2, "size": "32x32", "fps": 4, "loop": True,
        "subject_en": CHARACTERS["jiu"]["en"], "subject_zh": CHARACTERS["jiu"]["zh"],
        "action_en": "idle breathing loop: frame 0 neutral, frame 1 chest rises 1px and both eyes blink; injured left wing droops and trembles slightly",
        "action_zh": "待机呼吸循环：第 0 帧中立，第 1 帧胸口抬 1px、双眼眨一下；受伤左翅低垂并轻微颤动",
        "note": "最常用；优先做",
    },
    {
        "id": "actor_jiu_walk", "frames": 4, "size": "32x32", "fps": 8, "loop": True,
        "subject_en": CHARACTERS["jiu"]["en"], "subject_zh": CHARACTERS["jiu"]["zh"],
        "action_en": "tiny hop-walk cycle facing right: contact, down, passing, up; feet barely leave the ground; injured left wing bobs; no dust",
        "action_zh": "朝右的小跳步循环：触地、下沉、经过、抬起；脚几乎不离地；受伤左翅随步伐轻晃；不画尘土",
        "note": "4 帧足够，不要做 8 帧写实走",
    },
    {
        "id": "actor_jiu_chirp", "frames": 3, "size": "32x32", "fps": 12, "loop": False,
        "subject_en": CHARACTERS["jiu"]["en"], "subject_zh": CHARACTERS["jiu"]["zh"],
        "action_en": "one-shot chirp: beak closed, beak opens wide, throat pulses and chest puffs; sound rings are added in code, not in the sprite",
        "action_zh": "一次性鸣叫：喙闭合、喙张大、喉部脉冲并挺胸；声波环由代码画，不要画进贴图",
        "note": "声波不进贴图",
    },
    {
        "id": "actor_jiu_peck", "frames": 2, "size": "32x32", "fps": 12, "loop": False,
        "subject_en": CHARACTERS["jiu"]["en"], "subject_zh": CHARACTERS["jiu"]["zh"],
        "action_en": "one-shot peck: frame 0 small wind-up, frame 1 body lunges forward and beak strikes; quick recoil; no impact effect",
        "action_zh": "一次性啄击：第 0 帧小幅蓄力，第 1 帧身体前冲、喙击出；快速回弹；不画冲击特效",
        "note": "配合敲击音效",
    },
    {
        "id": "actor_jiu_carry_idle", "frames": 2, "size": "32x32", "fps": 4, "loop": True,
        "subject_en": CHARACTERS["jiu"]["en"] + ", holding the red megaphone in its beak",
        "subject_zh": CHARACTERS["jiu"]["zh"] + "，嘴里叼着红色电喇叭",
        "action_en": "idle while carrying: megaphone hangs from beak, body tilts toward the weight, antenna sways, injured wing droops",
        "action_zh": "口衔待机：电喇叭挂在喙上，身体因重量倾斜，天线轻晃，受伤翅膀低垂",
        "note": "口衔状态整体缩到 80% 由代码处理",
    },
    {
        "id": "actor_jiu_carry_walk", "frames": 4, "size": "32x32", "fps": 8, "loop": True,
        "subject_en": CHARACTERS["jiu"]["en"] + ", holding the red megaphone in its beak",
        "subject_zh": CHARACTERS["jiu"]["zh"] + "，嘴里叼着红色电喇叭",
        "action_en": "short waddle while carrying: 4-frame hop-walk, head steady to balance the megaphone, antenna swings, no dust",
        "action_zh": "口衔小碎步：4 帧跳步，头部保持稳定以平衡喇叭，天线摆动，不画尘土",
        "note": "口衔时不能啄击，动画不要出现啄击",
    },
    {
        "id": "actor_jiu_record", "frames": 2, "size": "32x32", "fps": 6, "loop": True,
        "subject_en": CHARACTERS["jiu"]["en"] + ", holding the megaphone",
        "subject_zh": CHARACTERS["jiu"]["zh"] + "，叼着电喇叭",
        "action_en": "recording pose loop: head tilts toward the megaphone, red LED blinks once per loop, body very still, antenna trembles",
        "action_zh": "录音姿态循环：头偏向喇叭，红色 LED 每循环闪一次，身体几乎不动，天线轻颤",
        "note": "LED 可用代码叠加；贴图只做姿态",
    },
    {
        "id": "actor_jiu_play", "frames": 2, "size": "32x32", "fps": 8, "loop": False,
        "subject_en": CHARACTERS["jiu"]["en"] + ", holding the megaphone",
        "subject_zh": CHARACTERS["jiu"]["zh"] + "，叼着电喇叭",
        "action_en": "playback one-shot: body puffs up, chest pushes forward, megaphone cone pulses, then a small recoil; no sound rings in the sprite",
        "action_zh": "回放一次性：身体鼓起、胸口前顶、喇叭口脉冲，然后小幅后坐；贴图里不画声波",
        "note": "回放声走 Voice 总线",
    },
    {
        "id": "actor_jiu_hurt", "frames": 1, "size": "32x32", "fps": 0, "loop": False,
        "subject_en": CHARACTERS["jiu"]["en"], "subject_zh": CHARACTERS["jiu"]["zh"],
        "action_en": "single hurt frame: body flinches backward, eyes squeeze shut, injured left wing tucked, feathers slightly ruffled; no blood, no gore",
        "action_zh": "单帧受击：身体后缩、闭眼、受伤左翅收紧、羽毛微乱；无血、无伤口特写",
        "note": "不要做血腥",
    },
    {
        "id": "actor_jiu_fly", "frames": 4, "size": "32x32", "fps": 10, "loop": True,
        "subject_en": CHARACTERS["jiu"]["en"] + ", both wings healthy and spread",
        "subject_zh": CHARACTERS["jiu"]["zh"] + "，双翅痊愈并展开",
        "action_en": "flight loop: downstroke, upstroke, glide, downstroke; wings fully healed, faint mint-green glow along the left wing; body tilts forward; no background",
        "action_zh": "飞行循环：下拍、上拍、滑翔、下拍；双翅痊愈，左翅边缘有淡淡机关绿微光；身体前倾；无背景",
        "note": "仅好结局使用",
    },
    {
        "id": "actor_ling_idle", "frames": 2, "size": "48x72", "fps": 4, "loop": True,
        "subject_en": CHARACTERS["ling"]["en"], "subject_zh": CHARACTERS["ling"]["zh"],
        "action_en": "idle loop: tail sways once, head turns 2px, blink; three long tail feathers keep their shape; no extra flutter",
        "action_zh": "待机循环：尾羽摆一次，头转 2px，眨眼；三根长尾保持形状；不要乱飘",
        "note": "尾羽是识别关键",
    },
    {
        "id": "actor_ling_sing", "frames": 3, "size": "48x72", "fps": 8, "loop": True,
        "subject_en": CHARACTERS["ling"]["en"], "subject_zh": CHARACTERS["ling"]["zh"],
        "action_en": "singing loop: beak closed, beak opens, throat pulses and tail lifts; silver bell-like highlight on the eye; no sound rings in the sprite",
        "action_zh": "歌唱循环：喙闭合、张开、喉部脉冲并抬尾；眼部银色铃铛高光；贴图不画声波",
        "note": "对唱时循环",
    },
    {
        "id": "actor_ling_fly", "frames": 4, "size": "48x72", "fps": 10, "loop": True,
        "subject_en": CHARACTERS["ling"]["en"], "subject_zh": CHARACTERS["ling"]["zh"],
        "action_en": "flight loop: graceful downstroke and upstroke, long tail trailing behind, body level; no background",
        "action_zh": "飞行循环：优雅地下拍、上拍，长尾拖在身后，身体水平；无背景",
        "note": "好/坏结局飞走",
    },
    {
        "id": "actor_hatchling_idle", "frames": 2, "size": "24x24", "fps": 4, "loop": True,
        "subject_en": CHARACTERS["hatchling"]["en"], "subject_zh": CHARACTERS["hatchling"]["zh"],
        "action_en": "three-chick idle: tiny bob, blink, one chick loses balance for 1px and recovers",
        "action_zh": "三只幼鸟待机：轻微上下、眨眼，其中一只歪 1px 又站稳",
        "note": "三只共用同一套帧",
    },
    {
        "id": "actor_hatchling_sing", "frames": 2, "size": "24x24", "fps": 8, "loop": True,
        "subject_en": CHARACTERS["hatchling"]["en"], "subject_zh": CHARACTERS["hatchling"]["zh"],
        "action_en": "three-chick sing loop: beaks open, bodies bob half a beat late, one chick looks at the others",
        "action_zh": "三只幼鸟歌唱循环：张嘴、身体慢半拍起伏，其中一只看同伴",
        "note": "跑调感靠声音，不靠画面",
    },
    {
        "id": "actor_crow_sentry_idle", "frames": 2, "size": "36x36", "fps": 4, "loop": True,
        "subject_en": CHARACTERS["sentry"]["en"], "subject_zh": CHARACTERS["sentry"]["zh"],
        "action_en": "sentry idle: hunched shoulders, head snaps left then right, red eye blinks; nervous, no cartoon sweat drop",
        "action_zh": "哨鸦待机：缩肩，头先左后右急转，红眼眨动；紧张，不加卡通汗滴",
        "note": "蹲守",
    },
    {
        "id": "actor_crow_sentry_flee", "frames": 3, "size": "36x36", "fps": 12, "loop": False,
        "subject_en": CHARACTERS["sentry"]["en"], "subject_zh": CHARACTERS["sentry"]["zh"],
        "action_en": "flee one-shot: crouch, burst upward with wings spread, then a small flapping frame; feathers scatter but no gore",
        "action_zh": "惊飞一次性：下蹲、展翅向上弹起、再拍一下；羽毛散开但无血腥",
        "note": "配合 crow_flap/screech",
    },
    {
        "id": "actor_ironbeak_watch", "frames": 2, "size": "64x64", "fps": 4, "loop": True,
        "subject_en": CHARACTERS["ironbeak"]["en"], "subject_zh": CHARACTERS["ironbeak"]["zh"],
        "action_en": "watch loop: heavy breathing, chest rises, red eye slowly blinks, neck feathers ruffle; no movement of feet",
        "action_zh": "守望循环：沉重呼吸、胸口起伏、红眼缓慢眨动、颈羽微动；脚不动",
        "note": "体型压迫感",
    },
    {
        "id": "actor_ironbeak_alert", "frames": 2, "size": "64x64", "fps": 8, "loop": False,
        "subject_en": CHARACTERS["ironbeak"]["en"], "subject_zh": CHARACTERS["ironbeak"]["zh"],
        "action_en": "alert one-shot: head snaps toward the player, neck feathers flare, red eye brightens, body lowers",
        "action_zh": "警觉一次性：头猛转向玩家，颈羽炸开，红眼变亮，身体压低",
        "note": "配合 roar",
    },
    {
        "id": "actor_ironbeak_dive", "frames": 3, "size": "64x64", "fps": 12, "loop": False,
        "subject_en": CHARACTERS["ironbeak"]["en"], "subject_zh": CHARACTERS["ironbeak"]["zh"],
        "action_en": "dive one-shot: wings fold, body leans forward, then a fast swoop with tail feathers trailing; no background",
        "action_zh": "俯冲一次性：收翅、身体前倾、快速下扑，尾羽拖后；无背景",
        "note": "不要血腥",
    },
    {
        "id": "fx_flower_bloom", "frames": 3, "size": "64x64", "fps": 12, "loop": False,
        "subject_en": "a stylized five-petal echo flower, mint-green center, simple geometric petals",
        "subject_zh": "一朵风格化五瓣回声花，机关绿花心，几何花瓣",
        "action_en": "bloom one-shot: closed bud, half-open, full bloom with a soft mint ring; no text, no particle spam",
        "action_zh": "绽放一次性：闭合、半开、全开并带一圈柔和机关绿光环；无文字、不要粒子堆砌",
        "note": "代码也会缩放；二选一",
    },
    {
        "id": "fx_duet_note", "frames": 3, "size": "48x48", "fps": 10, "loop": True,
        "subject_en": "a five-petal flower-shaped sound note, cyan and pink, geometric",
        "subject_zh": "五瓣花形音波，青与粉，几何造型",
        "action_en": "sound-note loop: petals pulse outward, center glows, edges fade; transparent background; no text",
        "action_zh": "音波循环：花瓣向外脉冲，中心发亮，边缘淡出；透明背景；无文字",
        "note": "对唱 11 格",
    },
    {
        "id": "fx_dust", "frames": 2, "size": "16x16", "fps": 8, "loop": False,
        "subject_en": "a tiny two-frame dust puff, muted brown-gray, geometric",
        "subject_zh": "两帧小尘土，暗棕灰，几何形",
        "action_en": "dust one-shot: small puff expands and fades; no smoke, no sparkle",
        "action_zh": "尘土一次性：小团扩散并淡出；不要烟、不要闪光",
        "note": "脚步/落地",
    },
]

# ------------------------------------------------------------------ 环境/机关循环
LOOPS = [
    {
        "id": "ui_menu_bg_loop", "kind": "video", "size": "1280x720", "seconds": 8, "loop": True,
        "subject_en": "near-black river surface at night, faint cyan ripple lines, slow mist, no character",
        "subject_zh": "夜晚近黑的河面，淡淡青色涟漪线，缓慢薄雾，无角色",
        "action_en": "seamless 8-second loop: ripples drift slowly, mist crawls, one faint reflection pulses; locked camera; no text, no logo",
        "action_zh": "8 秒无缝循环：涟漪缓慢漂移，薄雾爬行，一道淡淡倒影脉冲；固定机位；无文字、无 logo",
        "note": "主菜单背景；极慢，不能抢标题",
    },
    {
        "id": "env_river_loop", "kind": "video", "size": "200x800", "seconds": 4, "loop": True,
        "subject_en": "vertical river band, dark cyan water, slow surface highlights drifting downward, no character",
        "subject_zh": "竖向河水带，深青色水面，缓慢向下漂移的高光，无角色",
        "action_en": "seamless 4-second loop: highlights drift down, small ripples cross the band, no splash, no text",
        "action_zh": "4 秒无缝循环：高光向下漂移，小涟漪横穿水带，无溅水、无文字",
        "note": "Z5 右侧河面；可平铺",
    },
    {
        "id": "env_rain_loop", "kind": "video", "size": "1280x720", "seconds": 4, "loop": True,
        "subject_en": "transparent overlay of thin diagonal rain streaks, occasional tiny droplet splash, no character",
        "subject_zh": "透明叠加层，细斜雨丝，偶尔有小水滴溅开，无角色",
        "action_en": "seamless 4-second loop: rain falls steadily, one droplet splashes on a leaf, no thunder, no text",
        "action_zh": "4 秒无缝循环：雨稳定落下，一滴水打在叶上溅开，无雷、无文字",
        "note": "Z1/过场雨层；透明背景",
    },
    {
        "id": "prop_ferry_stone_glow", "kind": "sprite", "frames": 3, "size": "80x80", "fps": 6, "loop": False,
        "subject_en": "a square ferry stone with three carved marks, slate gray, simple geometric",
        "subject_zh": "方形渡口石，三道刻痕，石板灰，几何造型",
        "action_en": "three-frame activation: marks light one by one in cyan and mint, soft glow spreads, stone stays still; transparent background, no text",
        "action_zh": "三帧激活：三道刻痕依次亮起青与机关绿，柔光扩散，石头不动；透明背景、无文字",
        "note": "P7 渡口石；也可代码叠加发光",
    },
    {
        "id": "prop_vine_retract", "kind": "sprite", "frames": 3, "size": "60x640", "fps": 10, "loop": False,
        "subject_en": "a thick vertical vine gate, bark brown and moss green, three hanging strands",
        "subject_zh": "厚重的竖向藤蔓门，湿木棕与苔绿，三股垂下的藤条",
        "action_en": "three-frame retract: strands pull upward in sequence, leaves tremble, small dust falls; transparent background, no text",
        "action_zh": "三帧收缩：藤条依次向上收，叶子颤动，落下少量尘土；透明背景、无文字",
        "note": "Z1 藤蔓门；代码也有 tween",
    },
    {
        "id": "prop_bridge_grow", "kind": "sprite", "frames": 3, "size": "700x48", "fps": 10, "loop": False,
        "subject_en": "a horizontal vine bridge made of planks and fibers, bark brown, left-to-right growth",
        "subject_zh": "木板与纤维组成的横向藤桥，湿木棕，从左向右生长",
        "action_en": "three-frame growth: planks extend left to right, fibers tighten, leaves shake; transparent background, no text",
        "action_zh": "三帧生长：木板从左向右延伸，纤维绷紧，叶子抖动；透明背景、无文字",
        "note": "Z5 藤桥；代码用 scale.x，可用可不用",
    },
]

# ------------------------------------------------------------------ 过场分镜
def shot(id, title, dur, scene, chars, first_en, first_zh, action_en, action_zh,
         camera="locked", dialogue="", note="", skip=False, gen_s=None):
    return {
        "id": id, "title": title, "dur": dur, "gen_s": float(gen_s or 5.0),
        "scene": scene, "chars": chars,
        "first_en": first_en, "first_zh": first_zh,
        "action_en": action_en, "action_zh": action_zh,
        "camera": camera, "dialogue": dialogue, "note": note, "skip": skip,
    }

CUTSCENES = [
    {
        "id": "CUT_01", "title": "断羽", "scene": "z1", "time": "约 30–40 秒",
        "summary": "雨后枝头，啾练唱，被铁喙啄伤左翅坠落；对岸传来三音。全片不给喜鹊正脸。",
        "shots": [
            shot("CUT_01_01", "黑场·雨", 1.0, "black", [], "near-black frame with faint diagonal rain, bottom edge a wet fern silhouette", "近黑画面，淡淡斜雨，底边湿蕨剪影", "rain drifts slowly, one droplet trembles on a fern tip; no character", "雨丝缓慢飘动，蕨尖一滴水颤动；无角色", "locked", note="可直接用代码黑场；若生成，做 3s 裁 1s", skip=True),
            shot("CUT_01_02", "枝头练唱", 6.0, "z1", ["jiu"], "Jiu alone on a wet branch, beak open mid-note, three crow silhouettes on branches behind", "啾独自站在湿枝上，喙张开正在唱，身后三只乌鸦剪影", "Jiu puffs its chest and chirps one note; the three crows lean in, one tilts its head; rain drips; nobody moves quickly", "啾挺胸唱出一个音；三只乌鸦前倾，其中一只歪头；雨滴落下；无人快速移动", "locked", "啾：这次一定——"),
            shot("CUT_01_03", "铁喙啄翅", 4.0, "z1", ["jiu", "ironbeak"], "Ironbeak's scarred beak fills the left foreground, Jiu small on the branch, left wing exposed", "铁喙带疤的喙占据左侧前景，啾在枝上显得很小，左翅暴露", "Ironbeak lunges once and pecks Jiu's left wing; Jiu flinches, a few feathers scatter; camera jolts 2px; no blood", "铁喙猛扑一次，啄中啾的左翅；啾缩身，几根羽毛散开；镜头 2px 冲击；无血", "handheld", "铁喙：跑调。", note="冲击只给 2px，不做血腥"),
            shot("CUT_01_04", "坠落", 4.0, "z1", ["jiu"], "Jiu falling through wet ferns, body tilted, left wing bent, a branch above", "啾穿过湿蕨坠落，身体倾斜，左翅弯折，上方是树枝", "Jiu falls vertically; fern leaves whip past; background tilts 15 degrees; no blood, no slow motion", "啾竖直坠落；蕨叶掠过；背景倾斜 15 度；无血、不要慢动作", "tilt_fall"),
            shot("CUT_01_05", "蕨丛落地", 5.0, "z1", ["jiu"], "Jiu lying on wet dark soil among ferns, left wing bent, rain falling", "啾躺在湿黑泥土和蕨丛间，左翅弯折，雨落", "Jiu breathes shallowly, blinks once, tries to move the left wing and stops; 2 seconds of stillness; rain drips", "啾浅呼吸，眨一次眼，试图动左翅又停下；静止 2 秒；雨滴", "macro", "啾：……疼。", note="静默 2s 是情绪点"),
            shot("CUT_01_06", "拉远·三音", 6.0, "z1", ["jiu"], "wide shot, Jiu tiny in the ferns, dark river far behind, mist", "远景，啾在蕨丛中很小，远处深色河流，薄雾", "slow pull-back; mist drifts; three faint cyan note-rings pulse over the river; Jiu lifts its head", "缓慢拉远；薄雾流动；河面远处三圈淡青色音波脉冲；啾抬头", "slow_pull", note="声音用 magpie_3notes"),
            shot("CUT_01_07", "瞳孔反光", 4.0, "z1", ["jiu"], "extreme close-up of Jiu's black eye, tiny river reflection in it", "啾黑色眼睛的极特写，眼里有小小河面倒影", "Jiu blinks; three cyan ripples appear in the pupil reflection; no camera move", "啾眨眼；瞳孔倒影里出现三圈青色涟漪；镜头不动", "macro", "啾：……那是什么。"),
        ],
    },
    {
        "id": "CUT_02", "title": "借声", "scene": "z3", "time": "约 40–50 秒",
        "summary": "空树洞里发现电喇叭，啾第一次听见被放大的自己，被吓退。",
        "shots": [
            shot("CUT_02_01", "半埋的喇叭", 5.0, "z3", [], "red megaphone half-buried in dark leaf litter, bent antenna, silver cone, red LED off", "红色电喇叭半埋在深色落叶里，天线弯折，银色喇叭口，红灯熄灭", "dust motes drift; one water drip; the red LED flickers once; no character", "浮尘飘动；一滴水落下；红灯闪一下；无角色", "slow_push"),
            shot("CUT_02_02", "啄出来", 4.0, "z3", ["jiu"], "Jiu beside the half-buried megaphone, beak raised", "啾在半埋的喇叭旁，喙抬起", "Jiu pecks once; the megaphone rolls toward the camera and stops; Jiu hops back", "啾啄一下；喇叭朝镜头滚来停住；啾向后跳一步", "locked"),
            shot("CUT_02_03", "叼起", 4.0, "z3", ["jiu", "megaphone"], "Jiu with the red megaphone in its beak, body tilted by the weight", "啾嘴里叼着红喇叭，身体被重量带歪", "Jiu lifts the megaphone, wobbles, settles; the antenna sways; no extra wings", "啾抬起喇叭，晃了晃站稳；天线摆动；不要多画翅膀", "locked"),
            shot("CUT_02_04", "扩音回声", 6.0, "z3", ["jiu", "megaphone"], "Jiu standing with the megaphone, beak open", "啾叼着喇叭站立，喙张开", "Jiu chirps; three cyan sound rings bounce off the hollow walls with distortion; Jiu recoils two steps, feathers puff", "啾叫一声；三圈青色声波在树洞壁上反弹并失真；啾后退两步，羽毛炸开", "locked", "啾：——！", note="音效用 sfx_chirp_amp"),
            shot("CUT_02_05", "看翅膀", 5.0, "z3", ["jiu", "megaphone"], "Jiu holding the megaphone, looking at its drooping left wing, silence", "啾叼着喇叭，看着自己低垂的左翅，静默", "Jiu looks from the megaphone to the wing and back; the wing trembles; the LED dims", "啾从喇叭看到翅膀又看回去；翅膀轻颤；红灯变暗", "macro", "啾：这也太像它了。"),
            shot("CUT_02_06", "录音键特写", 4.0, "z3", ["jiu", "megaphone"], "macro of the red record button, Jiu's beak tip near it, dark background", "红色录音键特写，啾的喙尖靠近，深色背景", "the beak presses the button; the red LED lights; a small click ripple; no text", "喙按下按键；红灯亮起；一圈小咔哒涟漪；无文字", "macro", "啾：按下去……就会记住？"),
        ],
    },
    {
        "id": "CUT_03", "title": "渡河", "scene": "z5", "time": "约 40–45 秒",
        "summary": "藤桥生长，啾走到中段；对岸铃唱完整 11 音，三只幼鸟跟着跑调。",
        "shots": [
            shot("CUT_03_01", "藤桥生长", 6.0, "z5", ["jiu"], "vine bridge growing from the near bank over the dark river, Jiu at the edge", "藤桥从近岸向深色河面生长，啾站在岸边", "planks sprout and extend, fibers tighten, cyan reflections break; Jiu steps forward", "木板抽出延伸，纤维绷紧，青色倒影破碎；啾向前迈步", "track_bridge", note="配合 sfx_bridge_grow"),
            shot("CUT_03_02", "桥中段", 5.0, "z5", ["jiu"], "Jiu mid-bridge, river below, far bank ahead", "啾在桥中段，下方是河，前方是对岸", "Jiu runs three hops and stops; the bridge sways slightly; ambient sound fades; Jiu looks across", "啾小跑三步停住；桥轻晃；环境声淡出；啾望向对岸", "locked"),
            shot("CUT_03_03", "铃唱 11 音", 3.86, "z6", ["ling", "hatchling"], "far bank canopy, Ling silhouetted on a branch, beak open, three hatchlings peeking out", "对岸树冠，铃在枝上成剪影，喙张开，三只幼鸟探头", "Ling sings the full 11-note phrase at a fast, light tempo; throat pulses quickly; long tail lifts; cyan and pink note petals drift; hatchlings peek; no slow motion", "铃以快速、轻巧的节奏唱完整 11 音；喉部快速脉冲；长尾抬起；青粉音波花瓣飘动；幼鸟探头；不要慢动作", "slow_push", note="声音用 magpie_loop11；252 BPM，一循环约 3.81s；生成 5s 剪到 3.86s；不要慢动作", gen_s=5.0),
            shot("CUT_03_04", "11 格节拍条", 0.0, "z5", [], "UI bar with 11 beat blocks", "11 格节拍条 UI", "do not generate; add in engine", "不生成；引擎内叠加", "locked", note="代码 UI，不要用 AI 生成", skip=True),
            shot("CUT_03_05", "幼鸟跑调", 5.0, "z6", ["ling", "hatchling"], "three fluffy hatchlings beside Ling, beaks open, one off balance", "三只毛茸幼鸟在铃旁边，张嘴，一只站不稳", "hatchlings bob and sing half a beat late; one loses balance and Ling nudges it; soft, no slapstick", "幼鸟慢半拍起伏唱歌；一只站不稳，铃轻推它一下；温柔，不要闹剧", "locked"),
            shot("CUT_03_06", "啾试着接", 5.0, "z5", ["jiu"], "Jiu on the bridge, beak open, one small note", "啾在桥上，喙张开，发出一个小音", "Jiu chirps one note half a beat late; a small cyan ring drifts; Jiu looks down at its feet; the bridge sways", "啾慢半拍叫出一个音；一圈小青音波飘走；啾低头看脚；桥轻晃", "locked", "啾：……我想接上。"),
        ],
    },
    {
        "id": "CUT_04A", "title": "好结局·心声不必都变历史", "scene": "z6", "time": "约 55–60 秒",
        "summary": "铃落在对面枝头，啾用自己的声音接上；铃碰左翅，翅膀痊愈，两鸟飞过河。",
        "shots": [
            shot("CUT_04A_01", "铃落下", 5.0, "z6", ["jiu", "ling"], "dawn canopy, Ling landing on the branch opposite Jiu, wings settling", "晨光树冠，铃落在啾对面的枝上，翅膀收拢", "Ling folds her wings, tail sways, both birds still; pink petals drift; no camera move", "铃收翅，尾羽摆动，两只鸟静止；粉色花瓣飘落；镜头不动", "locked"),
            shot("CUT_04A_02", "啾点头", 4.0, "z6", ["jiu", "ling"], "Jiu facing Ling, left wing low, head down", "啾面对铃，左翅低垂，头低着", "Jiu nods once; the left wing trembles; chest rises with a heartbeat; Ling watches", "啾点一次头；左翅轻颤；胸口随心跳起伏；铃看着", "macro", "啾：我……学了很久。"),
            shot("CUT_04A_03", "铃侧头", 3.0, "z6", ["ling", "jiu"], "Ling tilts her head, beak slightly open", "铃歪头，喙微张", "Ling chirps a soft short note; tail flicks; eyes soften; Jiu looks up", "铃轻声短鸣；尾羽一弹；眼神变柔；啾抬头", "locked", "铃：那就唱吧。"),
            shot("CUT_04A_04", "三轮对唱", 0.0, "z6", [], "duet gameplay", "对唱玩法", "do not generate; player input", "不生成；玩家操作", "locked", note="玩法段，不用动画", skip=True),
            shot("CUT_04A_05", "最后一音", 5.0, "z6", ["jiu", "ling"], "both birds, fading sound petals, forest still", "两只鸟，音波花瓣正在消散，森林静止", "the last petal dissolves; 2 seconds of complete stillness; Ling leans closer; Jiu holds", "最后一片音波消散；完全静止 2 秒；铃靠近；啾保持", "slow_push", "铃：我等这一句，等了一整个雨季。", note="静默 2s"),
            shot("CUT_04A_06", "碰翅·痊愈", 5.0, "z6", ["jiu", "ling"], "Ling's beak gently touches Jiu's left wing; Jiu surprised", "铃的喙轻轻碰到啾的左翅；啾惊讶", "mint-green glow spreads along the wing feathers; tiny embers rise; the wing straightens; no blood, no gore", "机关绿微光沿翅羽扩散；细小光点上升；翅膀伸直；无血、无伤口", "macro", "铃：你的声音，就是你的翅膀。"),
            shot("CUT_04A_07", "起飞", 6.0, "z6", ["jiu", "ling"], "Jiu on the branch, wings spread, mint glow on the healed left wing", "啾在枝上展开双翅，痊愈的左翅有机关绿微光", "Jiu flaps once, lifts off, wobbles, then steadies; Ling watches; petals swirl; camera tilts up slightly", "啾拍一下翅，离枝，晃了晃后稳住；铃看着；花瓣旋起；镜头轻微上抬", "follow_fly", gen_s=6.0),
            shot("CUT_04A_08", "并肩过河", 8.0, "z6", ["jiu", "ling", "hatchling"], "wide shot, Jiu and Ling flying side by side over the river, three hatchlings behind", "远景，啾和铃并肩飞过河面，三只幼鸟跟在后面", "the flock crosses the river; reflections below; dawn light; one continuous tracking shot; no cuts", "鸟群过河；下方倒影；晨光；一镜到底跟拍；不切镜", "follow_fly", note="主题曲进入", gen_s=8.0),
            shot("CUT_04A_09", "黑场·标题", 0.0, "black", [], "black frame with title", "黑场标题", "do not generate; add title in engine", "不生成；引擎内加标题", "locked", skip=True),
        ],
    },
    {
        "id": "CUT_04B1", "title": "坏结局·沉默", "scene": "z6", "time": "约 35–40 秒",
        "summary": "啾没接上，铃带幼鸟飞走；啾按下回放，只有失真的三音，没有人回答。",
        "shots": [
            shot("CUT_04B1_01", "唱错", 5.0, "z6", ["jiu", "ling"], "Jiu beak open, wrong note; Ling on the opposite branch", "啾张嘴唱错；铃在对面枝上", "Jiu's note cracks; the cyan sound ring wobbles and breaks; Ling waits, tail still; silence", "啾的音裂开；青色声波摇晃破碎；铃等着，尾羽不动；静默", "locked"),
            shot("CUT_04B1_02", "铃唱半句", 4.0, "z6", ["ling"], "Ling beak open, singing half a phrase", "铃张嘴，唱半句", "Ling sings two notes and stops mid-breath; beak closes; she looks down", "铃唱两个音，半途停住；喙合上；低头", "macro", "铃：……没关系。"),
            shot("CUT_04B1_03", "飞走·树冠合拢", 6.0, "z6", ["ling", "hatchling", "jiu"], "Ling spreading wings, three hatchlings behind", "铃展开双翅，三只幼鸟在身后", "they lift off; petals fall; branches close across the frame; Jiu left alone", "它们起飞；花瓣落下；树枝在画面前合拢；只剩啾", "slow_pull"),
            shot("CUT_04B1_04", "独自站着", 4.0, "z6", ["jiu", "megaphone"], "Jiu alone, megaphone hanging from its neck, red LED", "啾独自站着，喇叭挂在脖子上，红灯亮", "Jiu stands still; wind moves feathers; LED flickers; no music", "啾静止；风吹羽毛；红灯闪烁；无音乐", "locked"),
            shot("CUT_04B1_05", "按下播放", 5.0, "z6", ["jiu", "megaphone"], "Jiu's beak presses play, red LED on", "啾的喙按下播放，红灯亮", "distorted three notes play; cyan rings crackle and fade; Jiu closes its eyes", "失真的三音播放；青色声波噼啪淡出；啾闭眼", "macro", "啾：我录下来了。"),
            shot("CUT_04B1_06", "拉远·河面", 5.0, "z6", ["jiu", "megaphone"], "wide river, Jiu tiny on the branch, megaphone glow", "宽阔河面，啾在枝上很小，喇叭微光", "slow pull-back; river calm; leaves drift; the LED fades", "缓慢拉远；河面平静；叶子漂过；红灯熄灭", "slow_pull", "啾：……可是没有人回答。"),
            shot("CUT_04B1_07", "黑场·标题", 0.0, "black", [], "black frame with title", "黑场标题", "do not generate", "不生成", "locked", skip=True),
        ],
    },
    {
        "id": "CUT_04B2", "title": "坏结局·惊飞", "scene": "z6", "time": "约 40–45 秒",
        "summary": "啾用喇叭回放喜鹊的歌，铃发现那不是啾的声音；啸叫惊飞鸟群，铁喙在远处旁观。",
        "shots": [
            shot("CUT_04B2_01", "按下播放", 5.0, "z6", ["jiu", "megaphone"], "Jiu's beak on the megaphone keys, red LED bright", "啾的喙按在喇叭按键上，红灯刺眼", "distorted magpie song blasts; cyan rings glitch; feathers blow; Jiu leans back", "失真的喜鹊歌爆出；青色声波故障闪烁；羽毛被吹动；啾后仰", "locked", note="音效失真、啸叫"),
            shot("CUT_04B2_02", "铃惊喜", 4.0, "z6", ["ling", "hatchling", "jiu"], "Ling's head tilts, eyes bright, three hatchlings look up", "铃歪头，眼睛发亮，三只幼鸟抬头", "Ling steps closer, tail lifts, hopeful; Jiu keeps playing", "铃靠近，尾羽抬起，满怀希望；啾继续播放", "locked", "铃：你也会——"),
            shot("CUT_04B2_03", "发现不对", 3.0, "z6", ["ling"], "Ling frozen, eyes narrowing", "铃僵住，眼睛眯起", "the music cuts; Ling steps back; crest lowers; hatchlings stop", "音乐骤停；铃后退半步；冠羽落下；幼鸟停住", "macro", "铃：……这不是你的声音。"),
            shot("CUT_04B2_04", "推到最大", 4.0, "z6", ["jiu", "megaphone"], "Jiu turning the volume dial to max, LED blinding", "啾把音量旋钮推到最大，红灯刺眼", "feedback screech; screen shakes; cyan rings shatter; leaves blast; no gore", "啸叫；画面抖动；青色声波碎裂；叶子被吹飞；无血腥", "handheld"),
            shot("CUT_04B2_05", "幼鸟惊飞", 5.0, "z6", ["hatchling", "ling", "jiu"], "hatchlings burst into flight, Ling pushed back by the air", "幼鸟猛地起飞，铃被气浪推得后退", "feathers and leaves scatter; Ling struggles and flies away; Jiu small in the foreground", "羽毛和叶子散开；铃挣扎着飞走；啾在前景显得很小", "handheld", "铃：——走。"),
            shot("CUT_04B2_06", "空枝", 5.0, "z6", ["jiu"], "empty branch, falling leaves, megaphone static glow", "空枝，落叶，喇叭的静电微光", "leaves settle; the LED flickers; silence; Jiu alone", "叶子落定；红灯闪烁；静默；只剩啾", "slow_pull"),
            shot("CUT_04B2_07", "铁喙旁观", 4.0, "z6", ["ironbeak"], "Ironbeak silhouette on a distant branch at the edge of the grove, red eye", "铁喙在鹊林边缘远处枝上的剪影，红眼", "Ironbeak watches, does not move, one slow blink; the red eye reflects static", "铁喙看着，不动，缓慢眨一次眼；红眼映出静电光", "macro", note="远处旁观，不是嘲讽"),
            shot("CUT_04B2_08", "断电", 5.0, "z6", ["jiu", "megaphone"], "Jiu on the branch, megaphone still blaring, feathers blown", "啾在枝上，喇叭还在响，羽毛被吹乱", "static continues for 3 seconds; the LED dies; Jiu's shoulders drop; no music", "静电持续 3 秒；红灯熄灭；啾的肩膀垮下；无音乐", "locked"),
            shot("CUT_04B2_09", "黑场·标题", 0.0, "black", [], "black frame with title", "黑场标题", "do not generate", "不生成", "locked", skip=True),
        ],
    },
]

# ------------------------------------------------------------------ 构建
def join_parts(*parts: str) -> str:
    return ", ".join(p.strip().strip(",") for p in parts if p and p.strip())


def sprite_prompt(s: dict, lang: str) -> str:
    style = STYLE_A_EN if lang == "en" else STYLE_A_ZH
    spec = (SPRITE_SPEC_EN if lang == "en" else SPRITE_SPEC_ZH).format(
        frames=s["frames"], size=s["size"])
    subject = s["subject_en"] if lang == "en" else s["subject_zh"]
    action = s["action_en"] if lang == "en" else s["action_zh"]
    loop = ("seamless loop, first and last frame match" if s["loop"]
            else "one-shot, no loop") if lang == "en" else (
        "无缝循环，首尾帧衔接" if s["loop"] else "一次性，不循环")
    return join_parts(style, spec, subject, action, loop)


def loop_prompt(l: dict, lang: str) -> str:
    style = STYLE_A_EN if lang == "en" else STYLE_A_ZH
    subject = l["subject_en"] if lang == "en" else l["subject_zh"]
    action = l["action_en"] if lang == "en" else l["action_zh"]
    if l["kind"] == "video":
        if lang == "en":
            spec = (f"seamless {l['seconds']}-second video loop, {l['size']}, 24fps, "
                    "locked camera, no cuts, no text, no logo")
            loop = "seamless loop, first and last frame match"
        else:
            spec = (f"{l['seconds']} 秒无缝视频循环，{l['size']}，24fps，"
                    "固定机位，不切镜，无文字、无 logo")
            loop = "无缝循环，首尾帧衔接"
    else:
        spec = (SPRITE_SPEC_EN if lang == "en" else SPRITE_SPEC_ZH).format(
            frames=l["frames"], size=l["size"])
        loop = ("one-shot, no loop" if lang == "en" else "一次性，不循环") if not l["loop"] else (
            "seamless loop, first and last frame match" if lang == "en" else "无缝循环，首尾帧衔接")
    return join_parts(style, spec, subject, action, loop)


def cut_style(lang: str) -> str:
    return STYLE_CUT_EN if lang == "en" else STYLE_CUT_ZH


def cut_scene(shot_data: dict, lang: str) -> str:
    return SCENES[shot_data["scene"]][lang]


def cut_chars(shot_data: dict, lang: str) -> str:
    return ", ".join(CHARACTERS[c][lang] for c in shot_data.get("chars", []))


def cut_prompt(s: dict, lang: str) -> str:
    gs = s.get("gen_s", 5.0)
    gs_txt = f"{gs:g}"
    ending = (f"one continuous shot, 24fps, {gs_txt} seconds, no cuts, no camera shake unless specified, "
              "no text, no subtitles, no logo" if lang == "en" else
              f"一镜到底，24fps，{gs_txt} 秒，不切镜，除注明外不抖，无文字、无字幕、无 logo")
    return join_parts(cut_style(lang), cut_scene(s, lang), cut_chars(s, lang),
                      s["action_en"] if lang == "en" else s["action_zh"],
                      CAMERAS[s["camera"]][lang], ending)


def first_prompt(s: dict, lang: str) -> str:
    ending = ("static first frame, no motion, no text, no subtitles" if lang == "en"
              else "静态首帧，无运动、无文字、无字幕")
    return join_parts(cut_style(lang), cut_scene(s, lang), cut_chars(s, lang),
                      s["first_en"] if lang == "en" else s["first_zh"], ending)


def build_json() -> dict:
    sprite_out = []
    for s in SPRITES:
        sprite_out.append({
            **s,
            "prompt_en": sprite_prompt(s, "en"),
            "prompt_zh": sprite_prompt(s, "zh"),
        })
    loop_out = []
    for l in LOOPS:
        loop_out.append({
            **l,
            "prompt_en": loop_prompt(l, "en"),
            "prompt_zh": loop_prompt(l, "zh"),
        })
    cuts_out = []
    for c in CUTSCENES:
        shots = []
        for s in c["shots"]:
            if s["skip"]:
                shots.append({**s, "prompt_en": "", "prompt_zh": "",
                              "first_prompt_en": "", "first_prompt_zh": ""})
                continue
            shots.append({
                **s,
                "prompt_en": cut_prompt(s, "en"),
                "prompt_zh": cut_prompt(s, "zh"),
                "first_prompt_en": first_prompt(s, "en"),
                "first_prompt_zh": first_prompt(s, "zh"),
            })
        cuts_out.append({**c, "shots": shots})
    return {
        "version": 1,
        "project": "心声都已变历史",
        "purpose": "AI animation prompt pack for cutscenes and in-game sprite loops",
        "style": {
            "A_pixel": {"en": STYLE_A_EN, "zh": STYLE_A_ZH},
            "B_flat": {"en": STYLE_B_EN, "zh": STYLE_B_ZH},
            "C_cutscene": {"en": STYLE_CUT_EN, "zh": STYLE_CUT_ZH},
        },
        "characters": CHARACTERS,
        "scenes": SCENES,
        "cameras": CAMERAS,
        "negative": {"pixel_en": NEG_PIXEL_EN, "pixel_zh": NEG_PIXEL_ZH,
                     "video_en": NEG_EN, "video_zh": NEG_ZH},
        "sprite_spec": {"en": SPRITE_SPEC_EN, "zh": SPRITE_SPEC_ZH},
        "sprite_animations": sprite_out,
        "environment_loops": loop_out,
        "cutscenes": cuts_out,
    }


def build_full_md(data: dict) -> str:
    L: list[str] = []
    add = L.append
    add("# 13 动画提示词 · 完整版（可直接复制）")
    add("")
    add("> 这是完整展开版：每个镜头都带完整的中英 prompt，可直接复制到工具里。")
    add("> 阅读版/工作流见 `docs/pugc-preproduction/xinsheng/13-动画提示词.md`。")
    add("")
    add("> 用途：给 AI 视频/图像工具生成《心声都已变历史》的过场动画与游戏内角色循环；")
    add("> 也可作为 Aseprite / Pixelorama 的序列帧重绘说明。")
    add("> 机器可读版：`prompts/animation/animation_prompts.json`（含每个镜头的完整中英 prompt）。")
    add("")
    add("## 0. 快速开始")
    add("")
    add("1. **先做角色参考图**：用 §1.3 的角色块 + `STYLE_A`，生成 1 张侧视全身设定图；之后所有镜头都用它做 image-to-video / 参考图，不要纯文生视频。")
    add("2. **过场**：先用 §2.2/§2.3 的 `首帧 prompt` 生成首帧，再用 `视频 prompt` 做 5s image-to-video，最后按镜头时长剪辑。")
    add("3. **游戏内**：用 §2.1 的序列帧模板 + 动作表，逐帧生成后在对齐工具里拼成横条；透明背景、脚底中心锚点。")
    add("4. **后期**：像素化/调色板量化、去背景、补 4px 透明边、对齐脚底、导出 PNG/WebM；文字与 UI 一律后期加，不要让模型生成。")
    add("")
    add("> 默认风格是 **A 16-bit 像素风**（与 10 §14 的推荐一致）。")
    add("> 如果美术决定沿用当前线稿/扁平风，把 prompt 里的 `STYLE_A` 整段替换成 §1.1 的 `STYLE_B`。")
    add("")
    add("## 1. 视觉圣经")
    add("")
    add("### 1.1 风格块")
    add("")
    add("**STYLE_A · 16-bit 像素风（默认）**")
    add("")
    add("```text")
    add(STYLE_A_EN)
    add("```")
    add("")
    add("```text")
    add(STYLE_A_ZH)
    add("```")
    add("")
    add("**STYLE_B · 手绘扁平（备选）**")
    add("")
    add("```text")
    add(STYLE_B_EN)
    add("```")
    add("")
    add("```text")
    add(STYLE_B_ZH)
    add("```")
    add("")
    add("### 1.2 角色块")
    add("")
    add("| key | 角色 | English block | 中文块 |")
    add("|---|---|---|---|")
    for key, c in CHARACTERS.items():
        add(f"| `{key}` | {key} | {c['en']} | {c['zh']} |")
    add("")
    add("### 1.3 场景块")
    add("")
    add("| key | English block | 中文块 |")
    add("|---|---|---|")
    for key, c in SCENES.items():
        add(f"| `{key}` | {c['en']} | {c['zh']} |")
    add("")
    add("### 1.4 镜头块")
    add("")
    add("| key | English | 中文 |")
    add("|---|---|---|")
    for key, c in CAMERAS.items():
        add(f"| `{key}` | {c['en']} | {c['zh']} |")
    add("")
    add("### 1.5 负面提示词")
    add("")
    add("**像素/图像（Negative）**")
    add("")
    add("```text")
    add(NEG_PIXEL_EN)
    add("```")
    add("")
    add("```text")
    add(NEG_PIXEL_ZH)
    add("```")
    add("")
    add("**视频（Negative）**")
    add("")
    add("```text")
    add(NEG_EN)
    add("```")
    add("")
    add("```text")
    add(NEG_ZH)
    add("```")
    add("")
    add("## 2. 生成规格")
    add("")
    add("| 项 | 过场/结局 | 游戏内序列帧 |")
    add("|---|---|---|")
    add("| 画幅 | 16:9，1280×720 或 1920×1080 | 单帧 32×32 / 48×72 / 64×64 |")
    add("| 帧率 | 24 fps | 4–12 fps，按动作表 |")
    add("| 单段长度 | 生成 5–10 s，按分镜裁到 1–8 s | 2–4 帧循环 / 3 帧一次性 |")
    add("| 背景 | 场景内生成，保持镜头锁定 | 透明背景（RGBA） |")
    add("| 锚点 | 角色在画面内 | 脚底中心 / 中心 |")
    add("| 文字 | 不生成，后期加 | 不生成 |")
    add("| 声音 | 不生成，后期用 06/11 的音频 | 不生成 |")
    add("")
    add("## 3. 游戏内序列帧")
    add("")
    add("### 3.1 通用模板")
    add("")
    add("```text")
    add("STYLE_A + SPRITE_SPEC + CHARACTER + ACTION + LOOP + NEG_PIXEL")
    add("```")
    add("")
    add("其中 `SPRITE_SPEC`：")
    add("")
    add("```text")
    add(SPRITE_SPEC_EN)
    add("```")
    add("")
    add("```text")
    add(SPRITE_SPEC_ZH)
    add("```")
    add("")
    add("> 如果工具画不准横条网格：把 `sprite sheet strip` 改成 `single full-body key pose, transparent background`，固定 seed / 参考图逐帧生成，再在 Aseprite 里拼条。")
    add("")
    add("### 3.2 动作表")
    add("")
    add("| id | 帧数 | 尺寸 | fps | 循环 | 动作（中文） | 备注 |")
    add("|---|---:|---|---:|---|---|---|")
    for s in SPRITES:
        add(f"| `{s['id']}` | {s['frames']} | {s['size']} | {s['fps']} | {'是' if s['loop'] else '否'} | {s['action_zh']} | {s['note']} |")
    add("")
    add("### 3.3 关键动画完整提示词")
    add("")
    add("以下 6 个是最常用的；其余动画的完整中英 prompt 见 JSON（字段 `sprite_animations[].prompt_en/zh`）。")
    add("")
    for key in ["actor_jiu_idle", "actor_jiu_walk", "actor_jiu_chirp", "actor_ling_sing", "actor_ironbeak_dive", "fx_flower_bloom"]:
        s = next(x for x in SPRITES if x["id"] == key)
        add(f"#### `{s['id']}`（{s['frames']} 帧 · {s['size']} · {s['fps']} fps）")
        add("")
        add("**EN**")
        add("")
        add("```text")
        add(sprite_prompt(s, "en"))
        add("```")
        add("")
        add("**中文**")
        add("")
        add("```text")
        add(sprite_prompt(s, "zh"))
        add("```")
        add("")
    add("### 3.4 环境/机关循环（可选）")
    add("")
    add("| id | 类型 | 尺寸 | 帧/秒 | 循环 | 用途 |")
    add("|---|---|---|---:|---|---|")
    for l in LOOPS:
        add(f"| `{l['id']}` | {l['kind']} | {l['size']} | {l.get('frames', l.get('seconds'))} | {'是' if l['loop'] else '否'} | {l['note']} |")
    add("")
    for l in LOOPS:
        add(f"#### `{l['id']}`")
        add("")
        add("**EN**")
        add("")
        add("```text")
        add(loop_prompt(l, "en"))
        add("```")
        add("")
        add("**中文**")
        add("")
        add("```text")
        add(loop_prompt(l, "zh"))
        add("```")
        add("")
    add("## 4. 过场与结局")
    add("")
    add("> 每个镜头先出 `首帧`，再做 image-to-video。")
    add("> 声音、台词、字幕全部后期；生成时保持角色设计与镜头锁定。")
    add("")
    for c in CUTSCENES:
        add(f"### {c['id']} · {c['title']}（{c['time']}）")
        add("")
        add(c["summary"])
        add("")
        for s in c["shots"]:
            if s["skip"]:
                add(f"#### {s['id']} · {s['title']}")
                add("")
                add(f"> **不生成**：{s['note'] or '引擎内处理'}")
                add("")
                continue
            add(f"#### {s['id']} · {s['title']}（{s['dur']:.1f}s）")
            add("")
            add(f"- 场景：`{s['scene']}` · 角色：{', '.join(s['chars']) or '无'} · 镜头：`{s['camera']}`")
            if s["dialogue"]:
                add(f"- 台词：{s['dialogue']}")
            if s["note"]:
                add(f"- 备注：{s['note']}")
            add("")
            add("**首帧 EN**")
            add("")
            add("```text")
            add(first_prompt(s, "en"))
            add("```")
            add("")
            add("**首帧 中文**")
            add("")
            add("```text")
            add(first_prompt(s, "zh"))
            add("```")
            add("")
            add("**视频 EN**")
            add("")
            add("```text")
            add(cut_prompt(s, "en"))
            add("```")
            add("")
            add("**视频 中文**")
            add("")
            add("```text")
            add(cut_prompt(s, "zh"))
            add("```")
            add("")
            add(f"**Negative**：`{NEG_EN}`")
            add("")
    add("## 5. 一致性与后期")
    add("")
    add("| 问题 | 做法 |")
    add("|---|---|")
    add("| 角色变样 | 固定同一张角色参考图；所有镜头用 image-to-video 或 reference 功能；不要重新描述角色 |")
    add("| 像素抖动 | 生成后降到 1280×720，最近邻缩放；用固定 32 色调色板量化；不要用 bicubic |")
    add("| 多手多翅 | 负面词 + 首帧检查；出现多余肢体直接重生成，不要后期修 |")
    add("| 镜头乱动 | prompt 写 `locked-off camera`；视频工具里关闭 camera motion / zoom |")
    add("| 画面出现文字 | 负面词 + 后期加台词；不要让模型写中文 |")
    add("| 循环接缝 | 首尾帧对齐；只保留中间 2–4 帧；接缝处 1px 对齐 |")
    add("| 透明背景 | 纯色绿幕/深色底生成后抠图；或直接在透明画布上画序列帧 |")
    add("")
    add("## 6. 与游戏接入")
    add("")
    add("- 当前 `Art.sprite()` 只加载单张 PNG；序列帧需要新增 `AnimatedSprite2D` 或 `Art.frames()` 辅助函数，按 `id_00.png` / `id_01.png` 读取。")
    add("- 过场视频建议导出 `WebM`（VP9，带 alpha 可选）或 `MP4`；当前 `play_cutscene()` 还是占位，需要新增 `CutscenePlayer` 与跳过逻辑。")
    add("- 音频不要混进视频；对唱/过场的音效仍走 `AudioDirector` 的 World/Music 总线。")
    add("- 所有生成素材入库前确认：无文字、无水印、无第三方角色、尺寸与锚点符合 10 号清单。")
    add("")
    add("## 7. 文件索引")
    add("")
    add("- `prompts/animation/animation_prompts.json`：机器可读的完整 prompt 包")
    add("- `tools/gen_animation_prompts.py`：本文件与 JSON 的生成脚本")
    add("- `docs/pugc-preproduction/xinsheng/04-剧情与叙事脚本.md`：分镜与台词来源")
    add("- `docs/pugc-preproduction/xinsheng/07-美术占位与界面规范.md`：色板与动效时长")
    add("- `docs/pugc-preproduction/xinsheng/10-美术资源需求清单.md`：尺寸、帧数、锚点")
    add("")
    return "\n".join(L) + "\n"


def main() -> None:
    data = build_json()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    guide = build_guide_md(data)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text(guide, encoding="utf-8")
    full = build_full_md(data)
    OUT_FULL.parent.mkdir(parents=True, exist_ok=True)
    OUT_FULL.write_text(full, encoding="utf-8")
    print(f"wrote {OUT_MD.relative_to(ROOT)} ({len(guide)} chars)")
    print(f"wrote {OUT_FULL.relative_to(ROOT)} ({len(full)} chars)")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} bytes)")



def build_guide_md(data: dict) -> str:
    L: list[str] = []
    add = L.append
    add("# 13 动画提示词")
    add("")
    add("> 目标：用 AI 视频/图像工具生成《心声都已变历史》的过场动画与游戏内角色循环。")
    add("> 本页是**阅读版 + 工作流**；每个镜头的完整中英 prompt 见")
    add("> [`prompts/animation/full_prompts.md`](../../../prompts/animation/full_prompts.md)，")
    add("> 机器可读版见 [`prompts/animation/animation_prompts.json`](../../../prompts/animation/animation_prompts.json)。")
    add(">")
    add("> 内容：**23 个游戏内序列帧 + 44 个分镜（38 个生成 + 6 个黑场/UI 代码处理）+ 6 个环境/机关循环**；默认 16-bit 像素风。")
    add("")
    add("## 0. 快速开始")
    add("")
    add("1. **先定角色**：用 §1.2 的角色块 + `STYLE_A` 生成一张侧视全身设定图；之后所有镜头都用它做参考图 / image-to-video，不要纯文生视频。")
    add("2. **过场**：先出首帧（首帧 prompt），再做 5–10s image-to-video；按 §4 的时长剪辑，长镜头用循环或分段补足。")
    add("3. **游戏内**：按 §3 的动作表逐帧生成，透明背景、脚底中心锚点，拼成横条。")
    add("4. **后期**：像素化/32 色量化、去背景、补 4px 透明边、对齐脚底；文字、UI、台词一律后期加。")
    add("")
    add("> 默认风格是 **A 16-bit 像素风**（与 [10 号清单](10-美术资源需求清单.md) §14 的推荐一致）。")
    add("> 如果沿用当前线稿/扁平风，把 `STYLE_A` 整段替换成 §1.1 的 `STYLE_B`。")
    add("")
    add("## 1. 视觉圣经")
    add("")
    add("### 1.1 风格块")
    add("")
    add("**STYLE_A · 16-bit 像素风（默认）**")
    add("")
    add("```text")
    add(STYLE_A_EN)
    add("```")
    add("")
    add("```text")
    add(STYLE_A_ZH)
    add("```")
    add("")
    add("**STYLE_B · 手绘扁平（备选）**")
    add("")
    add("```text")
    add(STYLE_B_EN)
    add("```")
    add("")
    add("```text")
    add(STYLE_B_ZH)
    add("```")
    add("")
    add("### 1.2 角色块")
    add("")
    add("| key | 角色 | English | 中文 |")
    add("|---|---|---|---|")
    for key, c in CHARACTERS.items():
        add(f"| `{key}` | {key} | {c['en']} | {c['zh']} |")
    add("")
    add("### 1.3 场景块")
    add("")
    add("| key | English | 中文 |")
    add("|---|---|---|")
    for key, c in SCENES.items():
        add(f"| `{key}` | {c['en']} | {c['zh']} |")
    add("")
    add("### 1.4 镜头块")
    add("")
    add("| key | English | 中文 |")
    add("|---|---|---|")
    for key, c in CAMERAS.items():
        add(f"| `{key}` | {c['en']} | {c['zh']} |")
    add("")
    add("### 1.5 负面提示词")
    add("")
    add("```text")
    add(NEG_PIXEL_EN)
    add("```")
    add("")
    add("```text")
    add(NEG_PIXEL_ZH)
    add("```")
    add("")
    add("视频镜头把结尾的像素词去掉即可；负面词始终单独填，不要混进正向 prompt。")
    add("")
    add("## 2. 生成规格")
    add("")
    add("| 项 | 过场/结局 | 游戏内序列帧 |")
    add("|---|---|---|")
    add("| 画幅 | 16:9，1280×720 或 1920×1080 | 单帧 32×32 / 48×72 / 64×64 |")
    add("| 帧率 | 24 fps | 4–12 fps，按动作表 |")
    add("| 单段长度 | 5–10 s，按分镜裁到 1–8 s | 2–4 帧循环 / 3 帧一次性 |")
    add("| 背景 | 场景内生成，镜头锁定 | 透明背景 RGBA |")
    add("| 锚点 | 角色在画面内 | 脚底中心 / 中心 |")
    add("| 文字/声音 | 不生成，后期加 | 不生成 |")
    add("")
    add("## 3. 游戏内序列帧")
    add("")
    add("### 3.1 模板")
    add("")
    add("```text")
    add("STYLE_A + SPRITE_SPEC + CHARACTER + ACTION + LOOP + NEG_PIXEL")
    add("```")
    add("")
    add("```text")
    add(SPRITE_SPEC_EN)
    add("```")
    add("")
    add("```text")
    add(SPRITE_SPEC_ZH)
    add("```")
    add("")
    add("> 如果工具画不准横条网格：把 `sprite sheet strip` 改成 `single full-body key pose, transparent background`，固定 seed / 参考图逐帧生成，再在 Aseprite 里拼条。")
    add("")
    add("### 3.2 动作表")
    add("")
    add("| id | 帧 | 尺寸 | fps | 循环 | 动作 | 备注 |")
    add("|---|---:|---|---:|---|---|---|")
    for s in SPRITES:
        add(f"| `{s['id']}` | {s['frames']} | {s['size']} | {s['fps']} | {'是' if s['loop'] else '否'} | {s['action_zh']} | {s['note']} |")
    add("")
    add("### 3.3 三个关键动画的完整 prompt")
    add("")
    for key in ["actor_jiu_idle", "actor_jiu_walk", "actor_ling_sing"]:
        s = next(x for x in SPRITES if x["id"] == key)
        add(f"#### `{s['id']}`")
        add("")
        add("**EN**")
        add("")
        add("```text")
        add(sprite_prompt(s, "en"))
        add("```")
        add("")
        add("**中文**")
        add("")
        add("```text")
        add(sprite_prompt(s, "zh"))
        add("```")
        add("")
    add("其余 20 个序列帧的完整 prompt 在 [`full_prompts.md`](../../../prompts/animation/full_prompts.md) 的 §3.3。")
    add("")
    add("### 3.4 环境/机关循环（可选）")
    add("")
    add("| id | 类型 | 尺寸 | 帧/秒 | 循环 | 用途 |")
    add("|---|---|---|---:|---|---|")
    for l in LOOPS:
        add(f"| `{l['id']}` | {l['kind']} | {l['size']} | {l.get('frames', l.get('seconds'))} | {'是' if l['loop'] else '否'} | {l['note']} |")
    add("")
    add("两个完整示例；其余 4 个完整 prompt 在 [`full_prompts.md`](../../../prompts/animation/full_prompts.md) 的 §3.4。")
    add("")
    for key in ["ui_menu_bg_loop", "prop_ferry_stone_glow"]:
        l = next(x for x in LOOPS if x["id"] == key)
        add(f"#### `{l['id']}`")
        add("")
        add("**EN**")
        add("")
        add("```text")
        add(loop_prompt(l, "en"))
        add("```")
        add("")
        add("**中文**")
        add("")
        add("```text")
        add(loop_prompt(l, "zh"))
        add("```")
        add("")
    add("## 4. 过场与结局分镜")
    add("")
    add("> 表格里的“首帧/动作”是中文摘要；完整中英 prompt 在 `full_prompts.md` 对应镜头下。")
    add("> 时长 >5s 的镜头，优先生成 5s 循环或分段，再在剪辑里补足；不要硬拉慢动作。")
    add("")
    for c in CUTSCENES:
        add(f"### {c['id']} · {c['title']}（{c['time']}）")
        add("")
        add(c["summary"])
        add("")
        add("| 镜头 | 时长 | 首帧 | 动作 | 台词/备注 |")
        add("|---|---:|---|---|---|")
        for s in c["shots"]:
            if s["skip"]:
                add(f"| `{s['id']}` | — | 不生成 | 不生成 | {s['note'] or '引擎内处理'} |")
                continue
            dur = f"{s['dur']:g}s"
            if abs(s.get("gen_s", 5.0) - s["dur"]) > 0.01:
                dur += f"（生成 {s['gen_s']:g}s）"
            tail = s["dialogue"] or ""
            if s["note"]:
                tail = (tail + "<br>" if tail else "") + s["note"]
            add(f"| `{s['id']}` | {dur} | {s['first_zh']} | {s['action_zh']} | {tail} |")
        add("")
    add("## 5. 五个关键镜头的完整 prompt")
    add("")
    add("选这五个是因为它们最影响情绪与一致性：啄翅、扩音回声、铃唱 11 音、碰翅痊愈、啸叫惊飞。")
    add("")
    for sid in ["CUT_01_03", "CUT_02_04", "CUT_03_03", "CUT_04A_06", "CUT_04B2_04"]:
        c = next(c for c in CUTSCENES for s in c["shots"] if s["id"] == sid)
        s = next(x for x in c["shots"] if x["id"] == sid)
        add(f"### {s['id']} · {s['title']}（{s['dur']:g}s）")
        add("")
        add("**首帧 EN**")
        add("")
        add("```text")
        add(first_prompt(s, "en"))
        add("```")
        add("")
        add("**首帧 中文**")
        add("")
        add("```text")
        add(first_prompt(s, "zh"))
        add("```")
        add("")
        add("**视频 EN**")
        add("")
        add("```text")
        add(cut_prompt(s, "en"))
        add("```")
        add("")
        add("**视频 中文**")
        add("")
        add("```text")
        add(cut_prompt(s, "zh"))
        add("```")
        add("")
    add("## 6. 一致性与后期")
    add("")
    add("| 问题 | 做法 |")
    add("|---|---|")
    add("| 角色变样 | 固定同一张角色参考图；所有镜头用 image-to-video / reference；不要重新描述角色 |")
    add("| 像素抖动 | 生成后降到 1280×720，最近邻缩放；固定 32 色调色板量化 |")
    add("| 多手多翅 | 负面词 + 首帧检查；出现多余肢体直接重生成 |")
    add("| 镜头乱动 | prompt 写 `locked-off camera`；工具里关闭 camera motion / zoom |")
    add("| 出现文字 | 负面词 + 后期加台词；不要让模型写中文 |")
    add("| 循环接缝 | 首尾帧对齐；只保留中间 2–4 帧；接缝 1px 对齐 |")
    add("| 透明背景 | 纯色绿幕/深色底生成后抠图；或直接在透明画布上画序列帧 |")
    add("")
    add("## 7. 与游戏接入")
    add("")
    add("- 当前 `Art.sprite()` 只加载单张 PNG；序列帧要新增 `AnimatedSprite2D` 或 `Art.frames()`，按 `id_00.png` / `id_01.png` 读取。")
    add("- 过场视频建议导出 `WebM`（VP9，带 alpha 可选）或 `MP4`；当前 `play_cutscene()` 还是占位，需要新增 `CutscenePlayer` 与跳过逻辑。")
    add("- 音频不要混进视频；对唱/过场仍走 `AudioDirector` 的 World/Music 总线。")
    add("- 入库前确认：无文字、无水印、无第三方角色、尺寸与锚点符合 [10 号清单](10-美术资源需求清单.md)。")
    add("")
    add("## 8. 文件索引")
    add("")
    add("- [`prompts/animation/full_prompts.md`](../../../prompts/animation/full_prompts.md)：每个镜头的完整中英 prompt")
    add("- [`prompts/animation/animation_prompts.json`](../../../prompts/animation/animation_prompts.json)：机器可读的 prompt 包")
    add("- [`tools/gen_animation_prompts.py`](../../../tools/gen_animation_prompts.py)：生成脚本")
    add("- [04 剧情与叙事脚本](04-剧情与叙事脚本.md)：分镜与台词来源")
    add("- [07 美术占位与界面规范](07-美术占位与界面规范.md)：色板与动效时长")
    add("- [10 美术资源需求清单](10-美术资源需求清单.md)：尺寸、帧数、锚点")
    add("")
    return "\n".join(L) + "\n"
if __name__ == "__main__":
    main()
