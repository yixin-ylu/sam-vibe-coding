"""Build the Colab notebooks in notebooks/ from the cell lists below.

    python tools/build_notebooks.py

Keeping notebooks generated from one script keeps the setup cell identical everywhere.
"""
from pathlib import Path

import nbformat as nbf

REPO = "yixin-ylu/sam-vibe-coding"
OUT = Path(__file__).resolve().parents[1] / "notebooks"


def badge(name: str) -> str:
    return (f"[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]"
            f"(https://colab.research.google.com/github/{REPO}/blob/main/notebooks/{name})")


SETUP = f"""# ▶ Run this cell first: it copies the course files into this Colab session
import os
if not os.path.exists("data/campaign_posts.csv"):
    if not os.path.exists("sam-vibe-coding"):
        !git clone -q https://github.com/{REPO}.git
    %cd sam-vibe-coding
!pip -q install -r requirements.txt
print("Ready ✔  working folder:", os.getcwd())"""

CASE = ("> **Case: Smiley** (fictional) is an AI-tutoring startup running *Learn Smarter*, a 12-week, "
        "$60,000 back-to-school campaign on TikTok, Instagram, YouTube and LinkedIn, aimed at **students** "
        "(users), **parents** (payers) and **educators** (B2B school licenses). All data is synthetic.")

KEY_HELP = """**API keys: never paste them into code.** In Colab, click the 🔑 **Secrets** icon in the left
sidebar, add a secret named `{name}`, and switch on *Notebook access*. Get a key here: {url}

Then run the setup cell and the 🔑 cell below it. The demo programs run as separate programs (`!python ...`),
which cannot read Colab Secrets themselves; the 🔑 cell passes your key to them."""

# Colab Secrets can only be read inside the notebook (userdata.get asks the browser), not by a `!python` program.
# This cell copies the key into an environment variable, which every `!python` program inherits.
LOAD_KEY = """# 🔑 Run this second: passes your key from Colab Secrets to the demo programs (never prints it)
import os
try:
    from google.colab import userdata
except ImportError:
    print("{name} found ✔" if os.environ.get("{name}") else "Not in Colab: set {name} as an environment variable.")
else:
    try:
        os.environ["{name}"] = userdata.get("{name}")
        print("{name} loaded ✔")
    except userdata.SecretNotFoundError:
        print("✘ No secret named {name}. Add it in the 🔑 Secrets panel (the name must match exactly).")
    except userdata.NotebookAccessError:
        print("✘ {name} exists, but Notebook access is off for THIS notebook. Switch it on, then re-run this cell.")"""

# Appended to every notebook: Colab limits how many sessions run at once, and closing the tab does not end one.
FINISH_MD = ("## ⏹ Done with this demo? Free your Colab session\n"
             "Colab limits how many sessions you can run at once, and **closing the browser tab does not end a "
             "session**. Run the cell below when you finish, so the next demo starts without a "
             "*“too many sessions”* message.\n\n"
             "Nothing is lost: the next notebook downloads the course files again, and your 🔑 Secrets stay in your "
             "account. Only run it when you are done here, because anything you created in this session is deleted.\n\n"
             "*Still stuck?* **Runtime → Manage sessions** lists all your open sessions; click **Terminate** on the "
             "ones you no longer need.")
FINISH = """# ⏹ Run this when you are done: it ends this Colab session and frees it for the next demo
try:
    from google.colab import runtime
except ImportError:
    print("Not running in Colab: nothing to shut down.")
else:
    print("Ending this Colab session. You can close the tab.")
    runtime.unassign()"""

NOTEBOOKS = {
    "01_collect_data.ipynb": [
        ("md", "# Demo 1: collect Smiley's campaign data from an API\n{badge}\n\n" + CASE + "\n\n"
               "Step 1 of the pipeline: **collect → clean → analyze → dashboard → report**. Real ad accounts are private, "
               "so Smiley's data is published as a *simulated ad-platform API*: JSON pages, a `next` link, money in cents, "
               "and overlapping pages that create duplicates if you are not careful."),
        ("code", SETUP),
        ("md", "## Look at one raw API response first"),
        ("code", "import json, urllib.request\nBASE = 'https://yixin-ylu.github.io/sam-vibe-coding/api/v1/'\n"
                 "try:\n    page = json.load(urllib.request.urlopen(BASE + 'posts/week-01.json'))\n"
                 "except Exception:\n    page = json.load(open('api/v1/posts/week-01.json'))  # offline copy\n"
                 "print(json.dumps(page['data'][0], indent=1))\nprint('next page:', page['paging']['next'])"),
        ("md", "**Discuss:** which fields need cleaning before analysis? (Hint: `spend`, `buying_type`, nested `metrics`.)"),
        ("md", "## Collect all 12 weeks"),
        ("code", "!python demos/01_collect_data/fetch_smiley.py\n\n"
                 "# Variations: add the option to the end of the line above, or run one of these instead\n"
                 "# !python demos/01_collect_data/fetch_smiley.py --offline          # no internet: read the API copy in this repository\n"
                 "# !python demos/01_collect_data/fetch_smiley.py --through-week 7 --out data/week7   # only the data available by week 7"),
        ("md", "**Variations** (edit the command in the cell above, then run it again):\n"
               "- **No internet, or the site is down?** Add `--offline` at the end of the command: `fetch_smiley.py --offline` "
               "reads the copy of the API stored in the repository.\n"
               "- **Only the data available by week 7?** Add `--through-week 7 --out data/week7`. The `--out` folder keeps the "
               "full 12-week files in `data/` intact; without it, the check below and Demos 2–7 would see only 7 weeks."),
        ("md", "## Check the collection: never trust data you have not checked"),
        ("code", "import pandas as pd\ndf = pd.read_csv('data/campaign_posts.csv')\n"
                 "print(len(df), 'posts;', df.post_id.duplicated().sum(), 'duplicate ids')\n"
                 "print('paid spend: $%s (plan: $60,000)' % format(df.spend_usd.sum(), ',.0f'))\n"
                 "df.groupby('platform')[['spend_usd', 'impressions', 'clicks', 'trials', 'paid_conversions']].sum()"),
        ("code", "!python -m pytest -q demos/01_collect_data"),
        ("md", "## Your turn (Exercise 1.1)\nAsk an AI assistant to write the collector *without* telling it that pages overlap "
               "or that money is in cents. Run it. How many rows and how much spend does it report? Did it handle both traps, "
               "and which check proves it? Compare with other teams."),
        ("md", "## Extension: a real public API (not Smiley's data)\n"
               "Smiley is fictional, so its data comes from the simulated API above. This cell applies the same "
               "fetch → parse → save pattern to a **live** platform: it pulls real public posts from Bluesky's own "
               "account, **@bsky.app**. Bluesky's public API needs no key and no login.\n\n"
               "Because the data is live, the number of posts changes from run to run. Posts the account reshared from "
               "others are skipped, so a page holds fewer than 50. Try `--actor` with the handle of another public "
               "organization and compare engagement. No internet? Add `--offline` to read a saved copy of real "
               "@bsky.app posts."),
        ("code", "!python demos/01_collect_data/fetch_bluesky.py --actor bsky.app --pages 2"),
    ],
    "02_prompt_to_code.ipynb": [
        ("md", "# Demo 2: from a prompt to working code\n{badge}\n\n" + CASE + "\n\nThe data collected in Demo 1 is ready. "
               "The CMO asks *“which channel is actually paying off?”*. The student writes the **specification**, including KPI "
               "definitions, the AI writes the code, and the student **verifies** it with tests."),
        ("code", SETUP),
        ("code", "from IPython.display import Markdown\nMarkdown(open('demos/02_prompt_to_code/PROMPT.md', encoding='utf-8').read())"),
        ("md", "## Run the code the AI produced"),
        ("code", "!python demos/02_prompt_to_code/campaign_kpis.py"),
        ("md", "**Discuss:** rank the channels by CPA, then by CAC, then by pipeline per dollar. "
               "Why do the rankings disagree? Which one should drive the budget?"),
        ("md", "## Verify it: never trust code you have not tested"),
        ("code", "!python -m pytest -q demos/02_prompt_to_code"),
        ("md", "## Your turn (Exercise 2.2)\nClick **✨ Generate** in an empty code cell (Gemini in Colab, free) and ask for "
               "*CAC by audience segment for paid posts, as a bar chart*. Then verify one bar by hand."),
        ("code", "import pandas as pd\ndf = pd.read_csv('data/campaign_posts.csv')\ndf.head()"),
    ],
    "03_dashboard.ipynb": [
        ("md", "# Demo 3: the campaign dashboard\n{badge}\n\n" + CASE + "\n\nThe same charts as the Streamlit app, "
               "shown inline. At the end you can launch the full interactive app with a temporary public link."),
        ("code", SETUP),
        ("code", "import sys; sys.path.insert(0, 'demos/03_dashboard')\nimport charts\n"
                 "df, plan = charts.load(), charts.load_plan()\ncharts.kpis(df, plan)"),
        ("code", "charts.weekly_spend_vs_plan(df, plan).show()"),
        ("code", "charts.channel_efficiency(df).show()"),
        ("code", "charts.spend_response(df).show()"),
        ("code", "charts.funnel_by_segment(df).show()"),
        ("code", "charts.segment_week_rate(df).show()"),
        ("code", "charts.pillar_heatmap(df).show()"),
        ("md", "## Optional: run the full Streamlit app from Colab\nThis starts the app and opens a free, "
               "temporary Cloudflare tunnel. Click the printed `trycloudflare.com` link. Stop the cell to shut it down."),
        ("code", "!wget -q -nc https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -O cloudflared && chmod +x cloudflared\n"
                 "import subprocess, re\n"
                 "subprocess.Popen(['streamlit', 'run', 'demos/03_dashboard/app.py', '--server.port', '8501', '--server.headless', 'true'])\n"
                 "tunnel = subprocess.Popen(['./cloudflared', 'tunnel', '--url', 'http://localhost:8501'], stderr=subprocess.PIPE, text=True)\n"
                 "for line in tunnel.stderr:\n"
                 "    m = re.search(r'https://[-a-z0-9]+\\.trycloudflare\\.com', line)\n"
                 "    if m:\n"
                 "        print('👉 Open your dashboard:', m.group(0))\n"
                 "        break"),
    ],
    "04_automation.ipynb": [
        ("md", "# Demo 4: automated weekly campaign report\n{badge}\n\nBudget pacing, week-over-week CPA/CAC, "
               "and alert rules, generated every Monday without anyone opening a spreadsheet.\n\n"
               "**The budget plan** (`data/budget_plan.csv`) gives each channel a fixed weekly amount: TikTok $1,750, "
               "Instagram $1,500, YouTube $1,000, LinkedIn $750 ($5,000 a week, $60,000 over 12 weeks). The report's "
               "*Plan* and *vs plan* columns compare each channel's actual spend with its amount."),
        ("code", SETUP),
        ("code", "!python demos/04_automation/weekly_report.py --week 7"),
        ("md", "Week 7 is the privacy-incident week. Now week 9, the first week the team scaled TikTok spend:"),
        ("code", "!python demos/04_automation/weekly_report.py --week 9"),
        ("code", "from IPython.display import HTML\nHTML(open('reports/weekly_report_wk09.html', encoding='utf-8').read())"),
        ("md", "To run it **every Monday automatically**, see `demos/04_automation/README.md` "
               "(cron, Windows Task Scheduler, or GitHub Actions)."),
    ],
    "05_sentiment.ipynb": [
        ("md", "# Demo 5: comment sentiment + issue early warning\n{badge}\n\n"
               "VADER plus keyword topic rules. Can we see the week-7 privacy incident in the comments? "
               "Demo 6 repeats the job with an LLM."),
        ("code", SETUP),
        ("code", "!python demos/05_sentiment/sentiment.py"),
        ("code", "import pandas as pd, plotly.graph_objects as go\n"
                 "w = pd.read_csv('reports/weekly_sentiment.csv', index_col=0)\n"
                 "# Color-blind-friendly colors, plus a different line style and marker shape for each segment\n"
                 "style = {'Students': ('#2a78d6', 'solid', 'circle'), 'Parents': ('#eb6834', 'dash', 'diamond'),\n"
                 "         'Educators': ('#1baf7a', 'dot', 'square')}\n"
                 "fig = go.Figure()\n"
                 "for seg, (color, dash, symbol) in style.items():\n"
                 "    fig.add_trace(go.Scatter(x=w.index, y=w[seg], name=seg, mode='lines+markers',\n"
                 "                             line=dict(color=color, dash=dash, width=2.5),\n"
                 "                             marker=dict(color=color, symbol=symbol, size=9, line=dict(width=1, color='white'))))\n"
                 "fig.add_hline(y=0, line_color='gray', line_width=1)\n"
                 "fig.update_layout(title='Net sentiment by segment (below 0 = more negative than positive)',\n"
                 "                  xaxis_title='campaign week', yaxis_title='net sentiment', template='plotly_white')\n"
                 "fig.show()"),
    ],
    "06_gemini_basics.ipynb": [
        ("md", "# Demo 6: AI features with Google Gemini (free tier)\n{badge}\n\n" + CASE + "\n\n"
               "**Main demo:** the comment sorter. Gemini labels every comment (sentiment, topic, needs a reply) in a "
               "fixed JSON format that goes straight into pandas, and we compare its labels with Demo 5's rules.\n\n"
               "**Optional extra:** an ad-copy writer at the end of the notebook. It is not part of the analysis pipeline "
               "and does not use the campaign data."),
        ("md", KEY_HELP.format(name="GEMINI_API_KEY", url="https://aistudio.google.com/apikey")),
        ("code", SETUP),
        ("code", LOAD_KEY.replace("{name}", "GEMINI_API_KEY")),
        ("md", "## Comment sorter: classify comments into JSON (crisis week)"),
        ("code", "!python demos/06_gemini_basics/classify_comments.py --week 7"),
        ("md", "## Try your own prompt\nDraft a 3-sentence holding statement the brand could post in week 7. "
               "Then critique it: is every claim approved?"),
        ("code", "import sys, os; sys.path.insert(0, 'demos')\nfrom keys import require_key\nfrom google import genai\n"
                 "client = genai.Client(api_key=require_key('GEMINI_API_KEY', 'https://aistudio.google.com/apikey'))\n"
                 "prompt = ('Draft a 3-sentence public statement for Smiley, an AI-tutoring app, responding to a viral rumor '\n"
                 "          'that it trains its AI on student homework. Approved fact: Smiley does not use student work to train its AI. '\n"
                 "          'Tone: calm, transparent, no defensiveness. Offer a live Q&A with the Chief Privacy Officer.')\n"
                 "print(client.models.generate_content(model=os.environ.get('GEMINI_MODEL', 'gemini-flash-latest'), contents=prompt).text)"),
        ("md", "## Optional: ad-copy writer\n"
               "A separate, simpler use of generative AI, not part of the analysis pipeline. It uses **no campaign data**: "
               "it turns a creative brief written in the code (audience, platform style, compliance rules such as "
               "\"never promise better grades\") into 3 draft ads for the *next* round of the campaign, then asks Gemini to check "
               "its own drafts against the rules. A person still signs off.\n\n"
               "**This is not an A/B test.** The 3 drafts are options to choose from. Testing them would need a new experiment "
               "(random assignment and fresh data). The A/B test in the case is a different thing: `data/ab_test.csv`, a 14-day "
               "TikTok test Smiley already ran, which came with the API data in Demo 1 and is analyzed in Demo 7."),
        ("code", "!python demos/06_gemini_basics/ad_copy_writer.py --segment Parents --platform Instagram"),
        ("code", "!python demos/06_gemini_basics/ad_copy_writer.py --segment Educators --platform LinkedIn"),
    ],
    "07_claude_agent.ipynb": [
        ("md", "# Demo 7: a campaign-strategy agent with the Claude API\n{badge}\n\n" + CASE + "\n\n"
               "Claude is given **nine tools** (Python functions over the campaign data). It decides which to call, "
               "then writes a memo to the CMO: channel economics, the privacy incident, the A/B test verdict, and a "
               "$20k budget reallocation. Every tool call is printed so you can audit it. A run costs roughly "
               "$0.15–$0.60; the exact cost is printed at the end."),
        ("md", KEY_HELP.format(name="ANTHROPIC_API_KEY", url="https://platform.claude.com")),
        ("code", SETUP),
        ("code", LOAD_KEY.replace("{name}", "ANTHROPIC_API_KEY")),
        ("code", "!python demos/07_claude_agent/strategist_agent.py"),
        ("code", "from IPython.display import Markdown\nMarkdown(open('reports/strategy_memo.md', encoding='utf-8').read())"),
        ("md", "## Your turn (Exercise 7.1)\nVerify **three numbers** in the memo against the dashboard (Demo 3) or "
               "the KPI script (Demo 2). Did the agent treat CPA, CAC and pipeline correctly? Did it check significance "
               "before calling the A/B test?"),
        ("code", "!python demos/07_claude_agent/strategist_agent.py --goal \"Should we cut LinkedIn and move that budget to Instagram parents?\""),
    ],
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for name, cells in NOTEBOOKS.items():
        nb = nbf.v4.new_notebook()
        nb.metadata = {"colab": {"provenance": []},
                       "kernelspec": {"name": "python3", "display_name": "Python 3"},
                       "language_info": {"name": "python"}}
        for kind, src in [*cells, ("md", FINISH_MD), ("code", FINISH)]:
            src = src.replace("{badge}", badge(name))
            nb.cells.append(nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src))
        nbf.write(nb, OUT / name)
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
