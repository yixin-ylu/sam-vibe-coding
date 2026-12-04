# Demo 1 — Collecting Smiley's campaign data from an API

The first step of the end-to-end pipeline that runs through the whole course:

```
 collect (Demo 1) ──► clean ──► analyze (Demo 2) ──► dashboard (Demo 3) ──► weekly report (Demo 4) ──► AI insights (Demos 5–7)
```

Real ad accounts are private, so the course publishes Smiley's campaign data as a **simulated
ad-platform API** on GitHub Pages:

```
https://yixin-ylu.github.io/sam-vibe-coding/api/v1/index.json
                                       .../posts/week-01.json      one page per week, follow "paging.next"
                                       .../comments/week-01.json
                                       .../budget.json
                                       .../ab_test.json
```

It behaves like a real marketing API: JSON pages, a `next` link, nested fields, money in cents
as strings, and overlapping pages. `fetch_smiley.py` collects it and saves the CSV files that every
later demo reads.

```bash
python demos/01_collect_data/fetch_smiley.py                    # all 12 weeks from the web
python demos/01_collect_data/fetch_smiley.py --through-week 7   # only the data available "so far"
python demos/01_collect_data/fetch_smiley.py --offline          # no internet: use the copy in api/
```

The repository already contains the collected CSVs in `data/`, so later demos still run if a class
skips this step.

## A starting prompt

> Write a Python script with only the standard library that collects campaign data from the API at
> `<base>/posts/week-01.json`. Each response has `data` (a list of posts) and `paging.next` (the next
> page, or null). Follow `next` until it is null, with a short pause between calls. Flatten each post
> into one row with these columns: post_id, posted_at, week, platform, segment, … (see the data dictionary).
> Save to `data/campaign_posts.csv`. Handle network errors with a friendly message and offer `--offline`.

## Traps built into the API (what students must check)

1. **Duplicates.** Pages overlap: 287 records for 284 posts. Collecting naively over-counts posts and spend.
   De-duplicate on the post id.
2. **Units.** Money arrives as strings in cents: `"175000"` means $1,750, not $175,000.
3. **Rate limits.** Real platforms block clients that call too fast; pause between requests.

**What we observed.** When we gave a current AI model only the plain request ("collect all pages following
`paging.next`, save to CSV, report rows and total spend"), it handled the duplicates and the cents correctly:
284 rows, $63,900.77. So the lesson is not "the AI always gets this wrong" but **"how do you know it got it
right?"** Students verify with the checks below. Older or smaller models, or less careful prompts, may miss
the traps, which makes comparing results across teams a good discussion.

## Check your collection

- 284 posts, 1,496 comments, 48 budget rows, 28 A/B-test rows
- Paid spend about $63,900 over 12 weeks, close to the $60,000 plan
- No post id appears twice

## Extension: a real public API (Bluesky)

**This is not Smiley's data.** Smiley is fictional; its data comes from the simulated API above.
`fetch_bluesky.py` applies the same fetch → parse → save pattern to **real, live** public posts on Bluesky,
whose public API needs **no key and no login**. By default it reads Bluesky's own account, `@bsky.app`;
pass `--actor` with another public organization's handle for competitor benchmarking. The data is live, so
the number of posts changes from run to run (posts the account reshared are skipped, so a page holds fewer
than 50). `--offline` reads `sample_response.json`, a saved copy of real `@bsky.app` posts.

```bash
python demos/01_collect_data/fetch_bluesky.py --actor bsky.app --pages 2
python demos/01_collect_data/fetch_bluesky.py --offline   # uses sample_response.json
```

## Moving to real ad platforms

Meta, LinkedIn and TikTok marketing APIs use **OAuth 2.0** and app review. The collect → clean → save
shape stays the same. What changes:

- tokens live in a `.env` file or Colab Secrets that is **never committed**
- you send `Authorization: Bearer <token>`
- you deal with token expiry, permissions and app review
