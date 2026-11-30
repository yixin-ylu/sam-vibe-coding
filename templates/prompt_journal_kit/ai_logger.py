"""Log every AI call your code makes, so results can be traced and re-checked.

Use this in notebooks and scripts that call an AI model from code
(e.g. Demo 6 with Gemini, Demo 7 with Claude). Each call is saved as one
line of JSON in ai_calls.jsonl: the time, tool, exact model ID, settings,
prompt and response.

    from ai_logger import log_ai_call, journal_from_log

    response = client.models.generate_content(model=MODEL, contents=prompt)
    log_ai_call(prompt, response.text, model=MODEL, tool="Gemini API",
                settings={"temperature": 0})

    journal_from_log()   # turns ai_calls.jsonl into prompt_journal_draft.md

The log records *what was asked and what came back*. How you checked the
answer is your part: add it to prompt_journal.md yourself.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("ai_calls.jsonl")


def _git_commit() -> str | None:
    """Current git commit hash, if this folder is a git repository."""
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip() or None
    except Exception:
        return None


def log_ai_call(prompt: str, response: str, *, model: str, tool: str,
                settings: dict | None = None, note: str = "",
                log_file: Path | str = LOG_FILE) -> dict:
    """Append one AI call to the log and return the saved record.

    model    : the exact model ID you passed to the API (not a nickname)
    tool     : e.g. "Gemini API", "Claude API"
    settings : anything that affects the output, e.g. temperature, max tokens
    note     : optional short label, e.g. "Demo 6: classify comments"
    """
    record = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "tool": tool,
        "model": model,
        "settings": settings or {},
        "note": note,
        "prompt": prompt,
        "response": response,
        # Same prompt -> same hash, so repeated runs of one prompt are easy to group
        "prompt_hash": hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:10],
        "commit": _git_commit(),
    }
    with Path(log_file).open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def read_log(log_file: Path | str = LOG_FILE) -> list[dict]:
    path = Path(log_file)
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def journal_from_log(log_file: Path | str = LOG_FILE,
                     out_file: Path | str = "prompt_journal_draft.md",
                     max_response_chars: int = 600) -> Path:
    """Write a draft journal: one entry per logged call, reflection left blank."""
    entries = []
    for i, r in enumerate(read_log(log_file), start=1):
        resp = r["response"]
        if len(resp) > max_response_chars:
            resp = resp[:max_response_chars] + " ..."
        entries.append(
            f"### Entry #{i} · {r['time']} · {r['note'] or 'Module: ____'}\n\n"
            f"**Prompt (verbatim):**\n```text\n{r['prompt']}\n```\n\n"
            f"**Tool / model used:** {r['tool']}, `{r['model']}` · settings: {r['settings'] or 'default'}"
            f" · commit: {r['commit'] or 'not committed'}\n\n"
            f"**What came back:**\n```text\n{resp}\n```\n\n"
            "**How I verified it:** TODO\n\n"
            "**What the AI got wrong or assumed:** TODO\n\n"
            "**Revised prompt (if any) and why it is better:** TODO\n\n---\n")
    out = Path(out_file)
    out.write_text("# Prompt journal (draft from ai_calls.jsonl)\n\n" + "\n".join(entries), encoding="utf-8")
    return out


def stability_check(prompt_hash: str, log_file: Path | str = LOG_FILE) -> dict:
    """How consistent were repeated runs of the same prompt?

    Returns the number of runs, how many distinct answers came back, and the share
    of runs that gave the most common answer. Useful for the replicability question:
    "If I ask again, do I get the same label?"
    """
    runs = [r["response"].strip() for r in read_log(log_file) if r["prompt_hash"] == prompt_hash]
    if not runs:
        return {"runs": 0}
    top = max(set(runs), key=runs.count)
    return {"runs": len(runs), "distinct_answers": len(set(runs)),
            "agreement": round(runs.count(top) / len(runs), 2), "most_common": top[:200]}
