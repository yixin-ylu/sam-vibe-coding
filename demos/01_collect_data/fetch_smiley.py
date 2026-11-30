"""Demo 1: collect Smiley's campaign data from its (simulated) ad-platform API.

The first step of the pipeline: collect -> clean -> analyze -> dashboard -> report.
Real ad accounts are private, so the course publishes Smiley's data as a simulated
marketing API on GitHub Pages. It behaves like the real thing: JSON pages, a "next"
link to follow, nested fields, money in cents, and overlapping pages that create
duplicates if you are not careful.

Usage:
    python demos/01_collect_data/fetch_smiley.py                    # all 12 weeks from the web
    python demos/01_collect_data/fetch_smiley.py --through-week 7   # only the data "so far"
    python demos/01_collect_data/fetch_smiley.py --offline          # no internet: read api/ in the repo

Output (same files the later demos read):
    data/campaign_posts.csv, data/campaign_comments.csv, data/budget_plan.csv, data/ab_test.csv

Concepts shown: REST endpoint, JSON parsing, pagination, flattening nested fields,
unit conversion, de-duplication, polite rate limiting, saving to CSV.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BASE = "https://yixin-ylu.github.io/sam-vibe-coding/api/v1/"
LOCAL_BASE = ROOT / "api" / "v1"

POST_FIELDS = ["post_id", "posted_at", "week", "platform", "segment", "pillar", "format", "paid",
               "spend_usd", "impressions", "clicks", "likes", "comments", "shares", "video_views",
               "trials", "paid_conversions", "demo_requests", "revenue_usd", "pipeline_usd",
               "followers", "caption"]
COMMENT_FIELDS = ["comment_id", "post_id", "platform", "segment", "commented_at", "text"]


# ── 1. Fetch ────────────────────────────────────────────────────────────────
def get_json(base: str | Path, path: str, offline: bool) -> dict:
    """Return one API response as a Python dict."""
    if offline:
        return json.loads((Path(base) / path).read_text(encoding="utf-8"))
    url = str(base).rstrip("/") + "/" + path
    try:
        with urllib.request.urlopen(url, timeout=20) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        sys.exit(f"The API returned HTTP {e.code} for {url}. Check the address, or run with --offline.")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach the API ({e.reason}). Check your internet connection, or run with --offline.")


def fetch_pages(base, first: str, offline: bool, through_week: int | None) -> list[dict]:
    """Follow paging.next from the first page; return every record from every page."""
    folder, page = first.rsplit("/", 1)
    records = []
    while page:
        resp = get_json(base, f"{folder}/{page}", offline)
        if through_week and resp["paging"]["week"] > through_week:
            break
        records.extend(resp["data"])
        print(f"  {folder}/{page}: {len(resp['data'])} records")
        page = resp["paging"]["next"]
        if not offline:
            time.sleep(0.3)  # be polite: real APIs limit how fast you may call them
    return records


# ── 2. Clean: flatten, convert units, de-duplicate ─────────────────────────
def dollars(money: dict) -> float:
    """API money is a string in cents: {"amount": "175000"} -> 1750.0"""
    return int(money["amount"]) / 100


def flatten_post(p: dict) -> dict:
    return {
        "post_id": p["id"], "posted_at": p["created_time"], "week": p["campaign_week"],
        "platform": p["platform"], "segment": p["audience"],
        "pillar": p["creative"]["pillar"], "format": p["creative"]["format"],
        "paid": 1 if p["buying_type"] == "PAID" else 0,
        "spend_usd": dollars(p["spend"]),
        **{k: p["metrics"][k] for k in ("impressions", "clicks", "likes", "comments", "shares", "video_views")},
        "trials": p["conversions"]["free_trials"],
        "paid_conversions": p["conversions"]["paid_subscriptions"],
        "demo_requests": p["conversions"]["school_demo_requests"],
        "revenue_usd": dollars(p["value"]["revenue"]),
        "pipeline_usd": dollars(p["value"]["pipeline"]),
        "followers": p["account"]["followers"],
        "caption": p["creative"]["caption"],
    }


def dedupe(rows: list[dict], key: str) -> list[dict]:
    seen, out = set(), []
    for r in rows:
        if r[key] not in seen:
            seen.add(r[key])
            out.append(r)
    return out


# ── 3. Save ────────────────────────────────────────────────────────────────
def save(rows: list[dict], fields: list[str], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default=os.environ.get("SMILEY_API_BASE", DEFAULT_BASE), help="API address")
    ap.add_argument("--offline", action="store_true", help="read the copy of the API in this repository")
    ap.add_argument("--through-week", type=int, help="only collect weeks 1..N (data available so far)")
    ap.add_argument("--out", default=str(ROOT / "data"), help="folder for the CSV files")
    args = ap.parse_args()
    base = LOCAL_BASE if args.offline else args.base
    out = Path(args.out)

    index = get_json(base, "index.json", args.offline)
    print(f"Connected to: {index['name']}  ({index['weeks_available']} weeks available)")

    print("Posts:")
    raw = [flatten_post(p) for p in fetch_pages(base, "posts/week-01.json", args.offline, args.through_week)]
    posts = dedupe(raw, "post_id")
    print(f"  {len(raw)} records -> {len(posts)} posts after removing {len(raw) - len(posts)} duplicates")

    print("Comments:")
    comments = dedupe([{"comment_id": c["id"], "post_id": c["post_id"], "platform": c["platform"],
                        "segment": c["audience"], "commented_at": c["created_time"], "text": c["message"]}
                       for c in fetch_pages(base, "comments/week-01.json", args.offline, args.through_week)],
                      "comment_id")
    comments.sort(key=lambda c: int(c["comment_id"]))

    weeks = args.through_week or index["weeks_available"]
    budget = [{"week": b["campaign_week"], "platform": b["platform"],
               "planned_spend_usd": round(dollars(b["planned_spend"]))}
              for b in get_json(base, "budget.json", args.offline)["data"]]
    ab = [{"date": a["date"], "variant": a["variant"], "hook": a["hook"],
           "impressions": a["metrics"]["impressions"], "clicks": a["metrics"]["clicks"],
           "trials": a["metrics"]["free_trials"]}
          for a in get_json(base, "ab_test.json", args.offline)["data"]]

    save(posts, POST_FIELDS, out / "campaign_posts.csv")
    save(comments, COMMENT_FIELDS, out / "campaign_comments.csv")
    save(budget, ["week", "platform", "planned_spend_usd"], out / "budget_plan.csv")
    save(ab, ["date", "variant", "hook", "impressions", "clicks", "trials"], out / "ab_test.csv")
    paid_spend = sum(p["spend_usd"] for p in posts)
    print(f"\nSaved to {out}: {len(posts)} posts (weeks 1-{weeks}), {len(comments)} comments, "
          f"budget plan, A/B test. Total ad spend: ${paid_spend:,.0f}")


if __name__ == "__main__":
    main()
