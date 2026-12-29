import pytest

from ai_outfit_prompt_kit import build_prompt


def test_default_prompt_has_four_outfits_and_quality_rules():
    prompt = build_prompt()
    assert "中国网红" in prompt
    assert "杂志" in prompt
    assert "墨镜" in prompt
    assert "1080x1920" in prompt
    for i in range(1, 5):
        assert f"{i}. " in prompt


def test_korean_daily_outfits():
    prompt = build_prompt(face="korean-sweet", outfit_set="korean-daily",
                          transitions=("fan",))
    assert "韩国甜妹" in prompt
    assert "风扇" in prompt


def test_unknown_face_rejected():
    with pytest.raises(ValueError):
        build_prompt(face="nope")


def test_unknown_transition_rejected():
    with pytest.raises(ValueError):
        build_prompt(transitions=("nope",))
