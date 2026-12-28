import pytest

from src.prompt_builder import build_prompt, load_prompt_library


def test_step4_library_has_three_versioned_templates():
    library = load_prompt_library()
    for task in ("debug", "review", "generate"):
        assert task in library
        assert "v1" in library[task]
        entry = library[task]["v1"]
        for key in ("role", "context", "task", "before"):
            assert key in entry and entry[key].strip()


def test_step3_build_prompt_after_contract():
    res = build_prompt("debug", "IndexError on line 4", version="v1", use_before=False)
    assert set(res.keys()) == {"prompt_id", "version", "prompt_text"}
    assert res["prompt_id"] == "debug_v1"
    assert res["version"] == "v1"
    assert "Role:" in res["prompt_text"]
    assert "raw JSON" in res["prompt_text"]
    assert "IndexError on line 4" in res["prompt_text"]


def test_step3_build_prompt_before_comparison():
    res = build_prompt("review", "def f(): pass", version="v1", use_before=True)
    assert res["version"] == "v1-before"
    assert "def f(): pass" in res["prompt_text"]
    assert "Role:" not in res["prompt_text"]


def test_step3_build_prompt_invalid_task_raises():
    with pytest.raises(ValueError):
        build_prompt("unknown", "hello")
import pytest

from src.prompt_builder import build_prompt, load_prompt_library


def test_step4_library_has_three_versioned_templates():
    library = load_prompt_library()
    for task in ("debug", "review", "generate"):
        assert task in library
        assert "v1" in library[task]
        entry = library[task]["v1"]
        for key in ("role", "context", "task", "before"):
            assert key in entry and entry[key].strip()


def test_step3_build_prompt_after_contract():
    res = build_prompt("debug", "IndexError on line 4", version="v1", use_before=False)
    assert set(res.keys()) == {"prompt_id", "version", "prompt_text"}
    assert res["prompt_id"] == "debug_v1"
    assert res["version"] == "v1"
    assert "Role:" in res["prompt_text"]
    assert "raw JSON" in res["prompt_text"]
    assert "IndexError on line 4" in res["prompt_text"]


def test_step3_build_prompt_before_comparison():
    res = build_prompt("review", "def f(): pass", version="v1", use_before=True)
    assert res["version"] == "v1-before"
    assert "def f(): pass" in res["prompt_text"]
    assert "Role:" not in res["prompt_text"]


def test_step3_build_prompt_invalid_task_raises():
    with pytest.raises(ValueError):
        build_prompt("unknown", "hello")
