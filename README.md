# AI Outfit Prompt Kit

A tiny, dependency-free Python tool that builds ready-to-paste prompts for
AI outfit-transformation videos (magazine page-flip, sunglasses transitions,
fan transitions, mirror-door reveals), with consistent face, outfit and
quality constraints so generated results stay realistic.

写变装视频提示词时，最麻烦的是每次都要重复讲冷白皮、同一张脸、超清、
不要畸形手部。这个小工具把脸型风格、穿搭套装和转场特效做成可组合的
选项，一键生成完整提示词。

## Quick start

```bash
# default: Chinese influencer face, winter wool outfits,
# magazine-flip + sunglasses transitions
python -m ai_outfit_prompt_kit.cli

# Korean sweet style, daily outfits, fan transition
python -m ai_outfit_prompt_kit.cli --face korean-sweet --outfits korean-daily --transition fan

# list all options
python -m ai_outfit_prompt_kit.cli --list
```

## Python API

```python
from ai_outfit_prompt_kit import build_prompt

prompt = build_prompt(
    face="chinese-influencer",
    outfit_set="winter-wool",
    transitions=("magazine-flip", "sunglasses"),
)
print(prompt)
```

## Options

- Faces: `chinese-influencer`, `korean-sweet`, `korean-cool`
- Outfit sets: `winter-wool` (4 looks), `korean-daily` (4 looks)
- Transitions: `magazine-flip`, `sunglasses`, `fan`, `mirror-door`
  (combine several with repeated `--transition` flags)

## Tests

```bash
python -m pytest
```

## License

MIT
