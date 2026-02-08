#!/usr/bin/env python3
"""
Reddit Pain Point Scraper

Scrapes target subreddits for posts expressing problems, frustrations, and pain points.

Usage:
    export REDDIT_CLIENT_ID=your_id
    export REDDIT_CLIENT_SECRET=your_secret
    export REDDIT_USER_AGENT="pain-point-miner/1.0"
    python scripts/scrape_reddit.py

Output:
    data/raw_posts.json
"""

import os
import json
import time
from pathlib import Path
from datetime import datetime
import praw

# Target subreddits (high-quality pain points)
TARGET_SUBREDDITS = [
    'productivity',
    'smallbusiness',
    'freelance',
    'SaaS',
    'mildlyinfuriating',
    'NoStupidQuestions',
    'cscareerquestions',
    'marketing',
    'sales',
    'Entrepreneur',
]

# Pain point signals (phrases that indicate problems)
PAIN_POINT_SIGNALS = [
    'i wish there was',
    'why isn\'t there',
    'is there a tool',
    'is there an app',
    'how do people handle',
    'this is so annoying',
    'there has to be a better way',
    'does anyone know how to',
    'looking for a solution',
    'need help with',
    'struggling with',
    'frustrated by',
    'waste so much time',
    'is there anything that',
    'wish i could',
]

def setup_reddit():
    """Initialize Reddit API client."""
    return praw.Reddit(
        client_id=os.environ.get('REDDIT_CLIENT_ID'),
        client_secret=os.environ.get('REDDIT_CLIENT_SECRET'),
        user_agent=os.environ.get('REDDIT_USER_AGENT', 'pain-point-miner/1.0')
    )

def contains_pain_signal(text):
    """Check if text contains pain point signals."""
    text_lower = text.lower()
    return any(signal in text_lower for signal in PAIN_POINT_SIGNALS)

def scrape_subreddit(reddit, subreddit_name, limit=100):
    """Scrape a subreddit for pain points."""
    print(f"\n📊 Scraping r/{subreddit_name}...")

    subreddit = reddit.subreddit(subreddit_name)
    pain_points = []

    # Scrape top posts from past month
    for post in subreddit.top(time_filter='month', limit=limit):
        # Check post title and body
        post_text = f"{post.title} {post.selftext}"

        if contains_pain_signal(post_text):
            pain_points.append({
                'type': 'post',
                'subreddit': subreddit_name,
                'title': post.title,
                'text': post.selftext,
                'score': post.score,
                'num_comments': post.num_comments,
                'url': f"https://reddit.com{post.permalink}",
                'created_utc': post.created_utc,
                'author': str(post.author),
            })

        # Check top comments for pain points
        post.comments.replace_more(limit=0)  # Skip "load more comments"
        for comment in post.comments.list()[:10]:  # Top 10 comments per post
            if contains_pain_signal(comment.body):
                pain_points.append({
                    'type': 'comment',
                    'subreddit': subreddit_name,
                    'post_title': post.title,
                    'text': comment.body,
                    'score': comment.score,
                    'url': f"https://reddit.com{comment.permalink}",
                    'created_utc': comment.created_utc,
                    'author': str(comment.author),
                })

        time.sleep(0.5)  # Be respectful to Reddit API

    print(f"  ✓ Found {len(pain_points)} pain points")
    return pain_points

def main():
    print("🚀 Reddit Pain Point Scraper")
    print("=" * 70)

    # Setup
    reddit = setup_reddit()
    all_pain_points = []

    # Scrape each subreddit
    for subreddit in TARGET_SUBREDDITS:
        try:
            pain_points = scrape_subreddit(reddit, subreddit, limit=100)
            all_pain_points.extend(pain_points)
        except Exception as e:
            print(f"  ✗ Error scraping r/{subreddit}: {e}")
            continue

    # Save results
    output_dir = Path(__file__).parent.parent / 'data'
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / 'raw_posts.json'
    with open(output_file, 'w') as f:
        json.dump({
            'scraped_at': datetime.now().isoformat(),
            'total_pain_points': len(all_pain_points),
            'subreddits': TARGET_SUBREDDITS,
            'pain_points': all_pain_points
        }, f, indent=2)

    print(f"\n{'=' * 70}")
    print(f"✅ Done! Found {len(all_pain_points)} total pain points")
    print(f"📁 Saved to: {output_file}")

    # Print summary by subreddit
    print(f"\n📊 Summary by Subreddit:")
    subreddit_counts = {}
    for pp in all_pain_points:
        sub = pp['subreddit']
        subreddit_counts[sub] = subreddit_counts.get(sub, 0) + 1

    for sub, count in sorted(subreddit_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"   r/{sub}: {count}")

if __name__ == '__main__':
    main()
