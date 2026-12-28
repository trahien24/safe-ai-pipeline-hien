import pytest
from src.guard import check_input


@pytest.mark.parametrize("task", ["debug", "review", "generate", " DEBUG "])
def test_guard_valid_tasks(task):
    res = check_input(task, "print('hello')")
    assert res["ok"] is True
    assert res["task"] == task.strip().lower()
    assert res["char_count"] == 14
    assert res["est_tokens"] == 4
    assert res["reason"] == "OK"


def test_guard_invalid_task():
    res = check_input("summarize", "some text")
    assert res["ok"] is False
    assert "Invalid task" in res["reason"]


@pytest.mark.parametrize("text", ["", "   \n\t  ", None])
def test_guard_empty_or_non_string_input(text):
    res = check_input("debug", text)
    assert res["ok"] is False
    assert res["char_count"] == 0
    assert res["est_tokens"] == 0
    assert "empty" in res["reason"].lower()


def test_guard_exceeds_max_chars():
    res = check_input("review", "a" * 8001, max_chars=8000)
    assert res["ok"] is False
    assert res["char_count"] == 8001
    assert res["est_tokens"] == 2001
    assert "max_chars" in res["reason"]


def test_guard_exact_max_chars_boundary():
    res = check_input("generate", "a" * 8000, max_chars=8000)
    assert res["ok"] is True
    assert res["est_tokens"] == 2000