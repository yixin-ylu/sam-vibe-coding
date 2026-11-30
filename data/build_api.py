"""Publish the Smiley case as a simulated ad-platform API (static JSON files).

    python data/build_api.py

Reads the case CSVs in data/ and writes api/v1/ at the repository root. GitHub Pages
serves that folder, so students can call it like a real marketing API:

    https://yixin-ylu.github.io/sam-vibe-coding/api/v1/index.json
    https://yixin-ylu.github.io/sam-vibe-coding/api/v1/posts/week-01.json   (follow "paging.next")
    https://yixin-ylu.github.io/sam-vibe-coding/api/v1/comments/week-01.json
    https://yixin-ylu.github.io/sam-vibe-coding/api/v1/budget.json
    https://yixin-ylu.github.io/sam-vibe-coding/api/v1/ab_test.json

The responses are shaped like real ad-platform APIs (nested fields, one page per week,
a "next" link), and contain realistic quirks students must clean:

  * money arrives as strings in cents ("spend": {"amount": "175000", "currency": "USD"})
  * paid/organic arrives as "PAID"/"ORGANIC"
  * pages overlap: the last post of some weeks is repeated at the top of the next page,
    so naive collection double-counts (de-duplicate on the post id)

demos/01_collect_data/fetch_smiley.py turns the API back into exactly the CSVs in data/.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent
OUT = DATA.parent / "api" / "v1"
WEEKS_WITH_OVERLAP = {3, 6, 9}          # pages that repeat the previous page's last post


def read(name: str) -> list[dict]:
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cents(x: str) -> str:
    return str(round(float(x) * 100))


def post_record(r: dict) -> dict:
    return {
        "id": r["post_id"],
        "created_time": r["posted_at"],
        "campaign_week": int(r["week"]),
        "platform": r["platform"],
        "audience": r["segment"],
        "creative": {"pillar": r["pillar"], "format": r["format"], "caption": r["caption"]},
        "buying_type": "PAID" if r["paid"] == "1" else "ORGANIC",
        "spend": {"amount": cents(r["spend_usd"]), "currency": "USD", "unit": "cents"},
        "metrics": {k: int(r[k]) for k in ("impressions", "clicks", "likes", "comments", "shares", "video_views")},
        "conversions": {"free_trials": int(r["trials"]), "paid_subscriptions": int(r["paid_conversions"]),
                        "school_demo_requests": int(r["demo_requests"])},
        "value": {"revenue": {"amount": cents(r["revenue_usd"]), "currency": "USD", "unit": "cents"},
                  "pipeline": {"amount": cents(r["pipeline_usd"]), "currency": "USD", "unit": "cents"}},
        "account": {"followers": int(r["followers"])},
    }


def write(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    posts = read("campaign_posts.csv")
    comments = read("campaign_comments.csv")
    weeks = sorted({int(r["week"]) for r in posts})
    last = weeks[-1]

    by_week: dict[int, list[dict]] = defaultdict(list)
    for r in posts:
        by_week[int(r["week"])].append(post_record(r))
    week_of_post = {r["post_id"]: int(r["week"]) for r in posts}
    comments_by_week: dict[int, list[dict]] = defaultdict(list)
    for c in comments:
        comments_by_week[week_of_post[c["post_id"]]].append(
            {"id": c["comment_id"], "post_id": c["post_id"], "platform": c["platform"],
             "audience": c["segment"], "created_time": c["commented_at"], "message": c["text"]})

    for w in weeks:
        data = list(by_week[w])
        if w in WEEKS_WITH_OVERLAP and by_week.get(w - 1):
            data = [by_week[w - 1][-1]] + data          # realistic page overlap
        nxt = f"week-{w + 1:02d}.json" if w < last else None
        write(OUT / "posts" / f"week-{w:02d}.json",
              {"data": data, "paging": {"week": w, "count": len(data), "next": nxt}})
        cnxt = f"week-{w + 1:02d}.json" if w < last else None
        write(OUT / "comments" / f"week-{w:02d}.json",
              {"data": comments_by_week[w], "paging": {"week": w, "count": len(comments_by_week[w]), "next": cnxt}})

    write(OUT / "budget.json", {"data": [
        {"campaign_week": int(r["week"]), "platform": r["platform"],
         "planned_spend": {"amount": cents(r["planned_spend_usd"]), "currency": "USD", "unit": "cents"}}
        for r in read("budget_plan.csv")]})
    write(OUT / "ab_test.json", {"data": [
        {"date": r["date"], "variant": r["variant"], "hook": r["hook"],
         "metrics": {"impressions": int(r["impressions"]), "clicks": int(r["clicks"]), "free_trials": int(r["trials"])}}
        for r in read("ab_test.csv")]})
    write(OUT / "index.json", {
        "name": "Smiley Ads API (simulated, for teaching)",
        "company": "Smiley (fictional)", "campaign": "Learn Smarter", "weeks_available": last,
        "endpoints": {
            "posts": "posts/week-01.json  (one page per campaign week; follow paging.next)",
            "comments": "comments/week-01.json  (comments on that week's posts; follow paging.next)",
            "budget": "budget.json  (planned spend per week and platform)",
            "ab_test": "ab_test.json  (daily results of the hook A/B test)"},
        "notes": ["Money is in cents, as strings.", "buying_type is PAID or ORGANIC.",
                  "Pages can overlap: de-duplicate posts on id.", "All data is synthetic."]})
    print(f"wrote {OUT} ({len(weeks)} weeks, {len(posts)} posts, {len(comments)} comments)")


if __name__ == "__main__":
    main()
