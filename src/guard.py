import math

VALID_TASKS = ("debug", "review", "generate")


def check_input(task: str, text: str, max_chars: int = 8000) -> dict:
    """Validate task type, non-empty input, and max length/token estimate (Step 1 - S1)."""
    norm_task = task.strip().lower() if isinstance(task, str) else ""
    norm_text = text.strip() if isinstance(text, str) else ""
    char_count = len(norm_text)
    est_tokens = math.ceil(char_count / 4) if char_count > 0 else 0

    if norm_task not in VALID_TASKS:
        return {
            "ok": False,
            "task": norm_task,
            "char_count": char_count,
            "est_tokens": est_tokens,
            "reason": f"Invalid task '{task}'. Allowed: {', '.join(VALID_TASKS)}.",
        }

    if not isinstance(text, str) or char_count == 0:
        return {
            "ok": False,
            "task": norm_task,
            "char_count": 0,
            "est_tokens": 0,
            "reason": "Input text is empty.",
        }

    if char_count > max_chars:
        return {
            "ok": False,
            "task": norm_task,
            "char_count": char_count,
            "est_tokens": est_tokens,
            "reason": f"Input exceeds max_chars limit ({char_count} > {max_chars}).",
        }

    return {
        "ok": True,
        "task": norm_task,
        "char_count": char_count,
        "est_tokens": est_tokens,
        "reason": "OK",
    }