# Prompt Engineering Journal

Copy this block for every significant prompt, both the ones that worked **and** the ones that failed.

To record prompts automatically (Claude Code hook, `/journal` command, Cursor export, Python logger),
see the [prompt journal kit](prompt_journal_kit/). The kit fills in the facts; the reflection fields are yours.

---

### Entry #__ · Date: ____ · Module: ____

**Goal (business language):**
_What should the code do, and for whom?_

**Prompt (verbatim):**
```
paste the exact prompt
```

**Tool / model used:** Gemini in Colab / Cursor / Claude Code / other: ____

**Exact model ID and settings:** ____ (e.g. a dated model version, temperature)  ·  **Commit:** ____

**What came back (summary):**

**Did it work?** ☐ first try ☐ after revisions (how many: __) ☐ abandoned

**How I verified it:** (tests, hand calculation, edge cases tried)

**Would it replicate?** ☐ code committed and tests pass ☐ re-ran the prompt: same / different result (what changed?)

**What the AI got wrong or assumed:**

**Revised prompt (if any) and why it is better:**

**Ethics / privacy check:** ☐ no personal data ☐ follows the platform's terms of service ☐ no secrets in code

---

## Grading rubric (each criterion 0–4)

| Criterion | Excellent (4) | Satisfactory (2–3) | Needs work (0–1) |
|---|---|---|---|
| Clarity of intent | Input, output, constraints precise | Minor ambiguities | Vague |
| Modularity | Task split into logical sub-prompts | Some decomposition | One giant prompt |
| Iteration | 3+ revisions with reasoning | 1–2 revisions | Single attempt |
| Verification | Tested incl. edge cases | Basic test | None |
| Ethics | Privacy, ToS, bias considered | Partial | None |
