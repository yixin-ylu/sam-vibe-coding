# Demo 6: AI features with Google Gemini (free tier)

The main demo is the **comment sorter**; the ad-copy writer is an optional extra.

| Script | What it shows |
|---|---|
| `classify_comments.py` (main) | **Structured output**: the model returns JSON matching a schema (sentiment, issue topic, needs_reply) that goes straight into pandas, then is compared with Demo 5's VADER/keyword rules |
| `ad_copy_writer.py` (optional) | A **creative brief as a prompt template**: audience insight × platform rules × compliance rules → 3 ad variants, then a second call in which the model audits its own drafts. Discussion: why does a human still sign off? |

**About the ad-copy writer.** It is not part of the analysis pipeline and uses **no campaign data**: the brief
is written in the code, and the output is draft copy for the *next* round of ads. It is **not an A/B test**:
the 3 drafts are options to choose from, and testing them would need a new experiment (random assignment and
fresh data). The case's A/B test is `data/ab_test.csv`, a 14-day TikTok test Smiley already ran; it comes with
the API data (Demo 1) and is analyzed in Demo 7.

## Setup (free, no credit card)
1. Create a key at <https://aistudio.google.com/apikey>.
2. **Colab:** 🔑 Secrets → add `GEMINI_API_KEY` → turn on *Notebook access* → in the notebook, run the setup
   cell and then the 🔑 cell (programs started with `!python` can't read Secrets on their own).
   **Laptop:** `export GEMINI_API_KEY=...` (PowerShell: `$env:GEMINI_API_KEY="..."`).
3. Open `notebooks/06_gemini_basics.ipynb`, or run:
```bash
python demos/06_gemini_basics/ad_copy_writer.py --segment Educators --platform LinkedIn
python demos/06_gemini_basics/classify_comments.py --week 7
```

The scripts use the `gemini-flash-latest` alias, so they keep working as Google releases new Flash
models. To pin a model: `export GEMINI_MODEL=<model id>`. Free-tier rate limits are low, so
`classify_comments.py` sends all *unique* comments in **one** request. Batching and deduplicating
cut both cost and rate-limit pain, which is a point worth making to students.

## Graduate discussion points
- **Compliance:** the FTC treats unsubstantiated efficacy claims ("raise your grade") as deceptive. Ad B in
  the A/B test (`data/ab_test.csv`) makes exactly such a claim. Does its higher CTR justify the risk?
- **Model self-review:** the audit catches some problems, not all. Who is accountable?
- **Data:** free-tier prompts may be used by Google to improve its products. Use synthetic or public data only.
