#!/usr/bin/env python3
"""
Hacker News Remote Work Pain Point Scraper

Uses HN Algolia API (no rate limits, no auth required) to find remote work pain points.

Usage:
    python scrape_hn_remote_work.py

Output:
    data/hn_remote_work_pain_points.json
"""

import json
import time
import requests
from pathlib import Path
from datetime import datetime

# HN Algolia API endpoint
HN_API_BASE = "https://hn.algolia.com/api/v1"

# Remote work keywords
REMOTE_WORK_KEYWORDS = [
    "remote work",
    "working remotely",
    "distributed team",
    "work from home",
    "WFH",
    "async communication",
    "remote collaboration",
    "remote meeting",
    "timezone",
    "home office",
    "remote management",
    "virtual team",
    "remote culture",
]

# Pain point signals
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

def search_hn_comments(query, max_pages=5):
    """Search HN comments using Algolia API."""
    print(f"\n🔍 Searching: '{query}'")

    all_hits = []

    for page in range(max_pages):
        url = f"{HN_API_BASE}/search"
        params = {
            "query": query,
            "tags": "comment",  # Only search comments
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

            all_hits.extend(hits)
            print(f"   Page {page + 1}: {len(hits)} results")

            time.sleep(0.5)  # Be nice to the API

        except Exception as e:
            print(f"   Error on page {page}: {e}")
            break

    return all_hits

def contains_pain_signal(text):
    """Check if text contains pain point language."""
    if not text:
        return False
    text_lower = text.lower()
    return any(signal in text_lower for signal in PAIN_SIGNALS)

def extract_pain_points(comments):
    """Extract comments that express pain points."""
    pain_points = []

    for comment in comments:
        text = comment.get("comment_text", "")

        # Must contain pain signal
        if not contains_pain_signal(text):
            continue

        # Extract relevant fields
        pain_points.append({
            "text": text,
            "author": comment.get("author"),
            "created_at": comment.get("created_at"),
            "story_title": comment.get("story_title", ""),
            "story_url": comment.get("story_url", ""),
            "comment_url": f"https://news.ycombinator.com/item?id={comment.get('objectID')}",
            "points": comment.get("points", 0),
        })

    return pain_points

def main():
    print("=" * 70)
    print("🚀 Hacker News Remote Work Pain Point Scraper")
    print("=" * 70)

    all_pain_points = []

    # Search for each remote work keyword
    for keyword in REMOTE_WORK_KEYWORDS:
        comments = search_hn_comments(keyword, max_pages=3)
        pain_points = extract_pain_points(comments)
        all_pain_points.extend(pain_points)
        print(f"   ✓ Found {len(pain_points)} pain points")

    # Deduplicate by text
    seen_texts = set()
    unique_pain_points = []
    for pp in all_pain_points:
        text = pp["text"][:100]  # Use first 100 chars as key
        if text not in seen_texts:
            seen_texts.add(text)
            unique_pain_points.append(pp)

    print(f"\n{'=' * 70}")
    print(f"✅ Total unique pain points found: {len(unique_pain_points)}")

    # Save to file
    output_dir = Path(__file__).parent / "data"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "hn_remote_work_pain_points.json"
    with open(output_file, "w") as f:
        json.dump({
            "scraped_at": datetime.now().isoformat(),
            "total_pain_points": len(unique_pain_points),
            "keywords_searched": REMOTE_WORK_KEYWORDS,
            "pain_points": unique_pain_points
        }, f, indent=2)

    print(f"📁 Saved to: {output_file}")

    # Show sample
    print(f"\n📊 Sample Pain Points:")
    for i, pp in enumerate(unique_pain_points[:3], 1):
        print(f"\n{i}. {pp['text'][:150]}...")
        print(f"   👤 {pp['author']} | 📖 {pp['story_title'][:50]}...")

    print(f"\n{'=' * 70}")
    print("✅ Done! Run analyze script next:")
    print("   python analyze_remote_work.py")

if __name__ == "__main__":
    main()
