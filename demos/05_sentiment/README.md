# Demo 5: comment sentiment + issue early warning

```bash
python demos/05_sentiment/sentiment.py
```

- Scores all 1,496 campaign comments with **VADER** (or, if VADER isn't installed, a transparent word list).
- Tracks weekly **net sentiment** (share positive minus share negative), overall and by segment, and flags sharp drops.
- Tags issue topics with **keyword rules** (privacy, pricing, cheating, bugs, efficacy).
- Week 7: parent and educator sentiment turns negative, and "privacy" dominates the complaints. That is the viral
  rumor that Smiley trains its AI on student homework.

**Discussion:** rules and lexicons are cheap, fast and explainable, but they miss context. VADER, for instance,
scores *"Deleting the app until you explain what you do with student data"* as neutral. Demo 6 (the comment sorter) gives the same job
to an LLM. Compare them in Exercise 6.2.

VADER is a deliberately simple baseline: a fixed word list with hand-set scores, so common comments such as
*"Too expensive for students"* or *"App keeps crashing on Android"* score 0 (neutral) because none of their words
are on the list. Trained sentiment models (for example the free `cardiffnlp/twitter-roberta-base-sentiment-latest`
on Hugging Face) handle these better. What an LLM adds beyond them is *your own* categories (topic, needs_reply)
from a prompt, with no training data.
