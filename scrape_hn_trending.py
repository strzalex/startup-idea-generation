#!/usr/bin/env python3
"""
Hacker News Trending Pain Point Detector

Automatically detects trending pain points on HN without pre-defining niches.

Usage:
    python scrape_hn_trending.py

Output:
    data/hn_trending_pain_points.json
"""

import json
import time
import requests
from pathlib import Path
from datetime import datetime, timedelta

# HN Algolia API endpoint
HN_API_BASE = "https://hn.algolia.com/api/v1"

# Pain point signals (same as before)
PAIN_SIGNALS = [
    "i wish",
    "why isn't there",
    "is there a tool",
    "struggling with",
    "frustrated",
    "annoying",
    "pain point",
    "problem with",
    "difficult to",
    "hard to",
    "there has to be a better way",
    "looking for a solution",
    "does anyone have",
    "how do you handle",
    "waste so much time",
]

def search_recent_pain_points(days_back=30, max_results=500):
    """
    Search for recent HN comments containing pain point signals.

    Instead of searching for specific topics, we search for pain signals
    and let Claude identify the trending topics.
    """
    print(f"\n🔍 Searching for pain points in last {days_back} days...")

    # Calculate timestamp for X days ago (HN uses Unix timestamps)
    cutoff_time = int((datetime.now() - timedelta(days=days_back)).timestamp())

    all_pain_points = []

    # Search for each pain signal
    for signal in PAIN_SIGNALS:
        print(f"\n   Searching: '{signal}'")

        for page in range(3):  # Get 3 pages per signal
            url = f"{HN_API_BASE}/search"
            params = {
                "query": signal,
                "tags": "comment",
                "numericFilters": f"created_at_i>{cutoff_time}",  # Recent only
                "hitsPerPage": 50,
                "page": page,
            }

            try:
                response = requests.get(url, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()

                hits = data.get("hits", [])
                if not hits:
                    break

                for hit in hits:
                    text = hit.get("comment_text", "")
                    if not text or len(text) < 50:  # Skip very short comments
                        continue

                    all_pain_points.append({
                        "text": text,
                        "author": hit.get("author"),
                        "created_at": hit.get("created_at"),
                        "story_title": hit.get("story_title", ""),
                        "story_url": hit.get("story_url", ""),
                        "comment_url": f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                        "points": hit.get("points", 0),
                    })

                print(f"      Page {page + 1}: {len(hits)} results")
                time.sleep(0.5)

            except Exception as e:
                print(f"      Error on page {page}: {e}")
                break

            if len(all_pain_points) >= max_results:
                break

        if len(all_pain_points) >= max_results:
            break

    return all_pain_points

def deduplicate_pain_points(pain_points):
    """Remove duplicate comments."""
    seen_texts = set()
    unique = []

    for pp in pain_points:
        # Use first 100 chars as deduplication key
        key = pp["text"][:100]
        if key not in seen_texts:
            seen_texts.add(key)
            unique.append(pp)

    return unique

def main():
    print("=" * 70)
    print("🔥 Hacker News Trending Pain Point Detector")
    print("=" * 70)
    print("\nThis scraper finds ALL recent pain points without targeting")
    print("specific topics. Claude will identify trending themes.\n")

    # Ask for time window
    print("Time window options:")
    print("  1. Last 7 days (trending now)")
    print("  2. Last 30 days (recent trends)")
    print("  3. Last 90 days (broader analysis)")

    choice = input("\nSelect time window (1-3, default=2): ").strip() or "2"

    days_map = {"1": 7, "2": 30, "3": 90}
    days_back = days_map.get(choice, 30)

    # Scrape recent pain points
    pain_points = search_recent_pain_points(days_back=days_back)

    # Deduplicate
    unique_pain_points = deduplicate_pain_points(pain_points)

    print(f"\n{'=' * 70}")
    print(f"✅ Found {len(unique_pain_points)} unique pain points")
    print(f"   Time window: Last {days_back} days")

    # Save to file
    output_dir = Path(__file__).parent / "data"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "hn_trending_pain_points.json"
    with open(output_file, "w") as f:
        json.dump({
            "scraped_at": datetime.now().isoformat(),
            "days_back": days_back,
            "total_pain_points": len(unique_pain_points),
            "pain_signals_searched": PAIN_SIGNALS,
            "pain_points": unique_pain_points
        }, f, indent=2)

    print(f"\n📁 Saved to: {output_file}")

    # Show sample
    print(f"\n📊 Sample Pain Points:")
    for i, pp in enumerate(unique_pain_points[:3], 1):
        print(f"\n{i}. {pp['text'][:150]}...")
        print(f"   👤 {pp['author']} | 📅 {pp['created_at']}")

    print(f"\n{'=' * 70}")
    print("✅ Done! Run trend analyzer next:")
    print("   python analyze_trending.py")

if __name__ == "__main__":
    main()
