# Prompt journal kit

Tools that record prompts automatically, so students spend their journal time on
the part that matters: **how they checked the AI's work and what it got wrong.**

| You work in… | What is saved automatically | Use from this kit |
|---|---|---|
| **Claude Code** | Every session is saved as a transcript on your laptop (`~/.claude/projects/`), but deleted after about 30 days by default | `claude_code/`: a hook that appends each prompt to `prompt_journal_log.md`, and a `/journal` command that drafts an entry |
| **Cursor** | Chat history, inside Cursor (not as files in your project) | Export the chat to Markdown from the chat menu, or install a chat-saving extension (e.g. SpecStory). Then copy key prompts into `prompt_journal.md` |
| **Colab / Python code** that calls an AI model | Nothing | `ai_logger.py`: one line per AI call to `ai_calls.jsonl`, plus a draft journal generator |
| **GitHub** | Every commit: what changed and when | Commit after each working step; put the commit hash in the journal entry |

The journal format itself is in [`../prompt_journal.md`](../prompt_journal.md).

---

## 1. Claude Code: log every prompt automatically

Copy the `.claude` folder from `claude_code/` into the **root of your project**:

```
your-project/
  .claude/
    settings.json          <- turns the hook on
    hooks/log_prompt.py    <- appends each prompt to prompt_journal_log.md
    commands/journal.md    <- adds the /journal command
```

- From then on, every prompt you send is added to `prompt_journal_log.md` with a timestamp.
  Nothing is sent anywhere; it is a file in your project, committed with your code.
- The first time, Claude Code asks you to approve the project settings. Check them with `/hooks`.
- Requires `python` on your PATH (if your computer uses `python3`, change it in `settings.json`).
- Type **`/journal`** after finishing a task: Claude drafts an entry in `prompt_journal.md`
  with the goal, prompt, model and files changed. It leaves *How I verified it* and
  *What the AI got wrong* for you to write.
- `/export` saves the whole conversation to a file if you want the full record.

Don't want it in the repo? Add `prompt_journal_log.md` to `.gitignore` and submit only `prompt_journal.md`.

## 2. Cursor

Cursor keeps your chats but does not write them into the project. After a work session:

1. Open the chat, use the menu to **export** it as Markdown, and save it in a `chats/` folder; or
2. Install a chat-history extension (for example SpecStory) that saves each chat to the project automatically.

Then copy the 2–3 prompts that mattered into `prompt_journal.md` and add your verification notes.

## 3. Python and Colab: log every AI call

Put `ai_logger.py` next to your notebook or script (in Colab, upload it or `wget` it from this repo).

```python
from ai_logger import log_ai_call, journal_from_log, stability_check

# after any AI call in your code
log_ai_call(prompt, answer_text, model=MODEL, tool="Gemini API",
            settings={"temperature": 0}, note="Demo 6: classify comments")

journal_from_log()            # writes prompt_journal_draft.md, reflection left as TODO
```

Each record keeps the exact model ID, settings, time, prompt, response and git commit.

---

## Replicability: the same prompt can give a different answer

AI models are not deterministic: asking twice can produce different code or different
labels, even with the randomness setting (temperature) at its lowest. So the course makes
the **result** reproducible, not the generation:

1. **Freeze the code, not the prompt.** Once AI-written code passes the checks, it is committed
   to GitHub. That code gives the same output every time it runs.
2. **Tests define "correct".** Two students may get different code from the same prompt; both
   are fine if they pass the agreed tests and the hand calculation.
3. **Record the setup.** Exact model ID (a dated version, not "latest"), date, settings, prompt,
   response and commit, all done by the tools above.
4. **Make AI features in the app stable.** For tasks like tagging comments: give a fixed list of
   labels, ask for a structured (JSON) answer, and **save the results** instead of re-running the
   model each time the dashboard loads.
5. **Measure the variation instead of hiding it.** Run the same prompt 3–5 times and report how often
   the answers agree (`stability_check(prompt_hash)`), and compare AI labels with 30 comments
   labeled by hand.
6. **Fix the data.** The sample data is generated with a fixed random seed, so everyone starts from
   the same numbers.

In grading terms: we don't grade the prompt or the exact code; we grade whether the result passes
the tests and how the student verified it.

## Privacy

Logs contain whatever you typed. Never paste API keys, passwords or personal data into a
prompt; if you do, delete it from the log before committing.
