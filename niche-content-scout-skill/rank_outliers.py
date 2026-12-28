#!/usr/bin/env python3
"""Rank top outlier posts per creator from a scraped JSON array."""
import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path


def score_post(post: dict, median_views: float) -> float:
    views = float(post.get("views") or post.get("playCount") or 0)
    likes = float(post.get("likes") or post.get("likesCount") or 0)
    comments = float(post.get("comments") or post.get("commentsCount") or 0)
    base = max(median_views, 1.0)
    outlier_ratio = views / base
    engagement_bonus = (likes + comments * 3.0) / max(views, 1.0)
    return round(outlier_ratio * (1.0 + engagement_bonus), 3)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input_json")
    ap.add_argument("output_json")
    ap.add_argument("--top-k", type=int, default=3)
    args = ap.parse_args()

    posts = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    by_creator = defaultdict(list)
    for p in posts:
        creator = p.get("ownerUsername") or p.get("creator") or "unknown"
        by_creator[creator].append(p)

    winners = []
    for creator, items in by_creator.items():
        views_list = [float(x.get("views") or x.get("playCount") or 0) for x in items]
        med = statistics.median(views_list) if views_list else 1.0
        for it in items:
            it["outlier_score"] = score_post(it, med)
        ranked = sorted(items, key=lambda x: x["outlier_score"], reverse=True)[: args.top_k]
        winners.extend(ranked)

    winners.sort(key=lambda x: x["outlier_score"], reverse=True)
    Path(args.output_json).write_text(json.dumps(winners, indent=2) + "\n", encoding="utf-8")
    print(f"Selected {len(winners)} top outlier posts across {len(by_creator)} creators.")


if __name__ == "__main__":
    main()
