# Demo 2: from a prompt to working code

**Case:** Smiley, a fictional AI-tutoring startup, is halfway through a $60,000 back-to-school campaign.
The CMO asks: *"Which channel is actually paying off?"* A graduate student turns that question into a
precise specification. The AI writes the code. The student checks it.

## The complete prompt the student typed (Cursor / Claude Code / Gemini in Colab)

This is the whole prompt, word for word, as shown on the seminar slide.

> I have data/campaign_posts.csv, one row per post, with columns platform, paid, spend_usd, impressions, clicks, trials, paid_conversions, revenue_usd, pipeline_usd.
> Write campaign_kpis.py with pandas. Keep only paid posts (paid == 1). For each platform, compute:
> - CTR = clicks / impressions
> - CPA = spend / trials (cost per free trial)
> - CAC = spend / paid_conversions (cost per paying customer)
> - ROAS = revenue_usd / spend
> - pipeline per $ = pipeline_usd / spend
>
> Print a table sorted by CAC: spend in whole dollars, CTR as a %. If a division is by zero, show "n/a", never 0.
> Add pytest tests, including a 2-row example I can check by hand.

## Why this prompt works (rubric: Clarity of Intent)

| Element | In the prompt |
|---|---|
| Input specified | file path and exact columns |
| **Business definitions** | the student defines every KPI. *CPA ≠ CAC* is a business decision, not a coding one |
| Scope decision | paid posts only (organic posts have zero spend) |
| Edge cases | division by zero shows "n/a" on purpose, because `0` would make a channel look free |
| Verification | tests requested, including a case small enough to check by hand |

## The weak version (for class discussion)

> "Analyze my campaign data and tell me which channel is best."

What would the AI have to guess? *Best by what?* Engagement, cheapest trials, cheapest customers, or B2B pipeline?
In this dataset those four answers **pick different channels**. That is the lesson.

## Files

- `campaign_kpis.py`: the code the assistant produced (reviewed by the instructor)
- `test_campaign_kpis.py`: the tests

```bash
python demos/02_prompt_to_code/campaign_kpis.py
pytest demos/02_prompt_to_code
```
