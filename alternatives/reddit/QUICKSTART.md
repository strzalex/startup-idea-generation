# Quick Start Guide

## 1. Get Reddit API Credentials

1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" or "Create Another App"
3. Fill in:
   - **Name:** pain-point-miner
   - **Type:** script
   - **Description:** Mining pain points for startup ideas
   - **Redirect URI:** http://localhost:8080
4. Click "Create app"
5. Copy your credentials:
   - **Client ID:** (under the app name)
   - **Client Secret:** (labeled "secret")

## 2. Setup Environment

```bash
# Install dependencies
pip install praw anthropic

# Set environment variables
export REDDIT_CLIENT_ID="your_client_id_here"
export REDDIT_CLIENT_SECRET="your_secret_here"
export REDDIT_USER_AGENT="pain-point-miner/1.0"
export ANTHROPIC_API_KEY="your_anthropic_key"
```

## 3. Run the Workflow

```bash
# Step 1: Scrape Reddit for pain points
python scripts/scrape_reddit.py

# Step 2: Analyze with Claude and generate startup ideas
python scripts/analyze_pain_points.py

# Step 3: View results
cat output/startup_ideas.md
```

## What You'll Get

```markdown
# Reddit Pain Point Analysis

## 1. Managing invoices manually
**Frequency:** 23 people
**Subreddits:** r/freelance, r/smallbusiness

**Examples:**
- "I waste 5+ hours per month creating invoices manually"
- "Why isn't there an automated invoice tool that just works?"

**Startup Idea: AutoInvoice AI**
- Automatically generates invoices from time tracking
- $29/month, backed by 23 Reddit mentions
```

## Customize

Edit `scripts/scrape_reddit.py` to target different subreddits:

```python
TARGET_SUBREDDITS = [
    'productivity',      # Your preferred subs
    'smallbusiness',
    'freelance',
    # Add more...
]
```

## Tips

- **Start small:** Run with 2-3 subreddits first to test
- **Be patient:** Reddit API has rate limits (2 requests/second)
- **Quality over quantity:** Better to deeply analyze 50 good pain points than skim 500
- **Validate manually:** Not every complaint is a business opportunity
