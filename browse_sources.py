#!/usr/bin/env python3
"""
Browse HN pain points with source links
"""

import json
from pathlib import Path

def main():
    data_file = Path(__file__).parent / "data" / "hn_remote_work_pain_points.json"

    with open(data_file) as f:
        data = json.load(f)

    pain_points = data["pain_points"]

    print(f"Found {len(pain_points)} pain points from Hacker News\n")
    print("=" * 80)

    for i, pp in enumerate(pain_points, 1):
        print(f"\n[{i}/{len(pain_points)}] {pp['author']} in '{pp['story_title'][:60]}'")
        print(f"URL: {pp['comment_url']}")
        print(f"\n{pp['text'][:300]}...")
        print("\n" + "-" * 80)

        if i % 10 == 0:
            response = input(f"\nShowing {i}/{len(pain_points)}. Press Enter to continue (or 'q' to quit): ")
            if response.lower() == 'q':
                break

if __name__ == "__main__":
    main()
