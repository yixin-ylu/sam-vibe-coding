"""Claude Code hook: append every prompt you send to prompt_journal_log.md.

Claude Code runs this script each time you press Enter on a prompt
(the "UserPromptSubmit" hook in .claude/settings.json). It receives the
prompt as JSON on standard input and appends it, with a timestamp, to
prompt_journal_log.md in your project folder.

The script prints nothing: anything printed by this hook would be added to
Claude's context. It also never blocks your prompt, even if logging fails.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path

LOG_NAME = "prompt_journal_log.md"


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except Exception:
        return
    prompt = (event.get("prompt") or "").strip()
    if not prompt:
        return

    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or ".")
    log = project / LOG_NAME
    is_new = not log.exists()
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    session = (event.get("session_id") or "")[:8]

    with log.open("a", encoding="utf-8") as f:
        if is_new:
            f.write("# Prompt log (written automatically by Claude Code)\n\n"
                    "Raw prompts only. Copy the important ones into prompt_journal.md "
                    "and add how you checked the result.\n\n")
        f.write(f"### {stamp} · session {session}\n\n```text\n{prompt}\n```\n\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # logging must never get in the way of the student's work
    sys.exit(0)
