import json
from pathlib import Path

DEFAULT_LIBRARY_PATH = Path("prompts/library.json")


def load_prompt_library(library_path: Path = DEFAULT_LIBRARY_PATH) -> dict:
    """Đọc thư viện prompt JSON."""
    return json.loads(Path(library_path).read_text(encoding="utf-8"))


def build_prompt(
    task: str,
    safe_input: str,
    version: str = "v1",
    use_before: bool = False,
    library_path: Path = DEFAULT_LIBRARY_PATH,
) -> dict:
    """
    Ghép prompt từ prompts/library.json theo contract.
    Trả về: {"prompt_id": str, "version": str, "prompt_text": str}
    """
    library = load_prompt_library(library_path)

    if task not in library:
        raise ValueError(f"Unsupported task: {task}")

    versions = library[task]
    if version not in versions:
        raise ValueError(f"Unsupported version '{version}' for task '{task}'")

    tpl = versions[version]
    prompt_id = tpl.get("prompt_id", f"{task}_{version}")

    if use_before:
        before_tpl = tpl.get("before", "{input}")
        return {
            "prompt_id": f"{prompt_id}_before",
            "version": f"{version}-before",
            "prompt_text": before_tpl.replace("{input}", safe_input),
        }

    prompt_text = (
        f"Role: {tpl['role']}\n"
        f"Context: {tpl['context']}\n"
        f"Task: {tpl['task']}\n"
        f"Input:\n{safe_input}"
    )

    return {
        "prompt_id": prompt_id,
        "version": version,
        "prompt_text": prompt_text,
    }

