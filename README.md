# SAM: Vibe Coding in the Business Classroom

**S**ocial Medi**a** **M**anagement Toolkit: demo programs, Colab notebooks, exercises and templates for a
project-based course in which business students build a real marketing-analytics product by guiding AI coding
assistants in plain English.

🌐 **Course site:** <https://yixin-ylu.github.io/sam-vibe-coding/>

![SAM campaign dashboard](assets/dashboard.png)

## The case

**Smiley** (fictional) is an AI-tutoring startup running **"Learn Smarter"**, a 12-week, **$60,000** back-to-school
campaign on TikTok, Instagram, YouTube and LinkedIn aimed at **students** (users), **parents** (payers) and
**educators** (B2B school licenses). The synthetic data hides graduate-level questions to uncover: CPA vs. CAC vs.
B2B pipeline, a student-data privacy incident in week 7, diminishing returns from overspending, and an A/B test with
a compliance catch. → [`data/README.md`](data/README.md)

The demos form **one end-to-end pipeline**: students collect Smiley's data from a simulated ad-platform API
(published on this site), clean it, analyze it, build a dashboard, automate a weekly report, and add AI features.

## Run everything in Google Colab (no installation)

| # | Demo | Business question | AI API | Open |
|---|---|---|---|---|
| 1 | Collect the data from an API | What happened in our campaign? Get the data. | none | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/01_collect_data.ipynb) |
| 2 | Prompt → tested code | Which channel is really paying off? | none | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/02_prompt_to_code.ipynb) |
| 3 | Campaign dashboard | Where is the budget going, and is it working? | none | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/03_dashboard.ipynb) |
| 4 | Weekly report + alerts | Are we on budget? What broke this week? | none | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/04_automation.ipynb) |
| 5 | Sentiment & issue warning | Did the privacy rumor hurt us? | none | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/05_sentiment.ipynb) |
| 6 | Comment classification (+ optional ad-copy writer) | Which comments need a reply, and about what? | **Gemini (free)** | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/06_gemini_basics.ipynb) |
| 7 | Campaign-strategy agent | How should we spend the next $20k? | **Claude** | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yixin-ylu/sam-vibe-coding/blob/main/notebooks/07_claude_agent.ipynb) |

Demos 1–5 need no account and no key. Demo 6 needs a free Gemini key; Demo 7 needs a Claude key
(about $0.15–$0.60 per run). Keys go in Colab's 🔑 **Secrets** panel, never in code.

**One demo at a time.** Colab limits how many sessions you can run at once, and closing the tab does not end one. Each notebook ends with a cell that shuts its session down; run it when you finish a demo. If Colab still says you have too many sessions, use **Runtime → Manage sessions → Terminate**.

## Or run locally

```bash
git clone https://github.com/yixin-ylu/sam-vibe-coding.git
cd sam-vibe-coding
pip install -r requirements.txt          # Python 3.10+
python demos/01_collect_data/fetch_smiley.py      # collect (add --offline without internet)
python demos/02_prompt_to_code/campaign_kpis.py
streamlit run demos/03_dashboard/app.py
```

## What's inside

```
data/              the Smiley case: synthetic posts, comments, budget plan, A/B test (+ generator)
api/v1/            the same data served as a simulated ad-platform API (built by data/build_api.py)
demos/01..07/      demo programs, each with a README and the prompts used to build it
notebooks/         one Colab notebook per demo
exercises/         exercises for each building block, with acceptance criteria
course-modules/    plug-in modules for other courses + "same recipe, other domains"
templates/         prompt journal (+ auto-logging kit), peer-review rubric, user stories, portfolio README
.github/workflows/ GitHub Actions example that runs the weekly report in the cloud
```

## Data & responsible use
All data in `data/` is **synthetic**, and Smiley is a fictional company. Demo 1 collects it from a simulated API; its optional
extension reads public posts from organizational accounts via Bluesky's public API. Do not collect personal data, and read each platform's developer terms before using its API.

## License
Code: MIT. Teaching materials: CC BY 4.0. Please adapt them for your own courses.
