"""Checks for Demo 1: collecting from the simulated API reproduces the case data exactly.

    pytest demos/01_collect_data
"""
import csv
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_smiley import dedupe, dollars  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).resolve().parent / "fetch_smiley.py"


def rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_cents_to_dollars():
    assert dollars({"amount": "175000"}) == 1750.0
    assert dollars({"amount": "0"}) == 0.0


def test_dedupe_keeps_first():
    out = dedupe([{"id": 1, "v": "a"}, {"id": 2, "v": "b"}, {"id": 1, "v": "c"}], "id")
    assert [r["v"] for r in out] == ["a", "b"]


def test_offline_collection_matches_case_data(tmp_path):
    subprocess.run([sys.executable, str(SCRIPT), "--offline", "--out", str(tmp_path)],
                   check=True, capture_output=True)
    for name in ("campaign_posts.csv", "campaign_comments.csv", "budget_plan.csv", "ab_test.csv"):
        assert rows(tmp_path / name) == rows(ROOT / "data" / name), name


def test_through_week_stops_early(tmp_path):
    subprocess.run([sys.executable, str(SCRIPT), "--offline", "--through-week", "4", "--out", str(tmp_path)],
                   check=True, capture_output=True)
    weeks = {int(r["week"]) for r in rows(tmp_path / "campaign_posts.csv")}
    assert weeks == {1, 2, 3, 4}
