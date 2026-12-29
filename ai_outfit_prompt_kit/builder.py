"""Build structured prompts for AI outfit-transformation videos.

The goal is simple: turn a few choices (face style, outfits, transition
effect) into a ready-to-paste prompt for image/video generation tools,
with consistent quality constraints so results stay realistic.
"""

from __future__ import annotations

FACES = {
    "chinese-influencer": (
        "成年中国网红美女，精致小巧瓜子脸，冷白皮、皮肤通透细腻，"
        "大眼睛双眼皮、卧蚕和根根分明的睫毛，高挺鼻梁，粉嫩腮红，"
        "饱满水润嘟嘟唇，黑色长卷发，真人真实质感，全程同一张脸"
    ),
    "korean-sweet": (
        "韩国甜妹氛围感，冷白皮，淡腮红，水润红唇，丸子头配白色纱质发饰，"
        "细碎胎毛卷，珍珠耳环，真人真实质感，全程同一张脸"
    ),
    "korean-cool": (
        "韩国酷飒网红脸，冷白皮，清冷妆容，深棕色大波浪长发，"
        "表情自信，真人真实质感，全程同一张脸"
    ),
}

OUTFITS = {
    "winter-wool": [
        "棕咖色高领双排扣羊毛短外套腰带收腰 + 复古水洗阔腿牛仔裤",
        "黑色高领双排扣羊毛短外套 + 黑色开叉中长裙 + 黑丝 + 黑色高跟鞋，手拿咖啡",
        "黑色高领双排扣羊毛短外套 + 黑色迷你短裙 + 黑丝 + 黑色高跟鞋",
        "黑色双排扣羊毛外套 + 灰色微喇牛仔裤 + 黑色报童帽 + 铆钉大包",
    ],
    "korean-daily": [
        "奶油白韩系针织开衫 + 浅粉蕾丝吊带 + 珍珠项链",
        "浅粉韩系露肩针织上衣 + 白色蕾丝花边",
        "白色T恤 + 浅蓝阔腿牛仔裤",
        "藏青针织开衫 + 白衬衫 + 红色领结 + 灰色格纹百褶裙",
    ],
}

TRANSITIONS = {
    "magazine-flip": (
        "巨型时尚杂志页面翻过镜头遮挡画面，翻一页换一套衣服，"
        "页面上印着下一套穿搭的时尚大片，奶油白影棚背景，柔和高级光影"
    ),
    "sunglasses": (
        "切换时借助全黑潮流猫眼墨镜转场：戴上、摘下、墨镜拉下一半、"
        "推到头顶、墨镜挡镜头，表情根据每套风格自然变化"
    ),
    "fan": (
        "正上方俯拍，人物躺在米色编织地毯上，风扇扇叶带动态模糊扫过镜头，"
        "扇叶遮挡瞬间切换下一套衣服"
    ),
    "mirror-door": (
        "推开镜面衣柜门走出来，镜面碎成金色光点，每次出来换一套衣服"
    ),
}

QUALITY = (
    "9:16竖屏满幅，超清1080x1920，头发丝、面部和衣服纹理清晰，"
    "手部结构正确、五指清晰。不要文字、品牌logo、水印、卡通动漫、"
    "畸形手部、五官扭曲、模糊低画质、手机界面。"
)


def build_prompt(
    face: str = "chinese-influencer",
    outfit_set: str = "winter-wool",
    transitions: tuple[str, ...] = ("magazine-flip", "sunglasses"),
) -> str:
    """Return a ready-to-paste transformation-video prompt.

    Raises ValueError for unknown face/outfit/transition keys so callers
    get a clear error instead of a silently wrong prompt.
    """
    if face not in FACES:
        raise ValueError(f"unknown face style: {face!r}; choose from {sorted(FACES)}")
    if outfit_set not in OUTFITS:
        raise ValueError(
            f"unknown outfit set: {outfit_set!r}; choose from {sorted(OUTFITS)}"
        )
    unknown = [t for t in transitions if t not in TRANSITIONS]
    if unknown:
        raise ValueError(
            f"unknown transition(s): {unknown}; choose from {sorted(TRANSITIONS)}"
        )

    outfits = OUTFITS[outfit_set]
    lines = [
        "真人版网红脸变装穿搭视频。",
        f"人物：{FACES[face]}。",
        "变装方式：" + "；".join(TRANSITIONS[t] for t in transitions) + "。",
        f"{len(outfits)}套穿搭依次出现：",
    ]
    lines += [f"{i}. {outfit}。" for i, outfit in enumerate(outfits, start=1)]
    lines.append(QUALITY)
    return "\n".join(lines)
