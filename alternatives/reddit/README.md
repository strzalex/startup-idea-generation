# Reddit Pain Point Mining
*Extract real problems from Reddit to generate AI startup ideas*

## Philosophy

**The Problem with Failed Startup Analysis:**
- Too meta (founders analyzing other founders)
- Already filtered through "startup thinking"
- Limited volume

**Why Reddit Works Better:**
- Real people expressing real frustrations
- High volume, unfiltered
- Natural language: "I wish there was...", "Why isn't there..."
- Can validate by frequency (10+ mentions = real problem)

## Workflow

```
1. Scrape Target Subreddits
   ↓
2. Filter for Pain Point Language
   ↓
3. Extract Problem Statements
   ↓
4. Cluster Similar Problems (AI)
   ↓
5. Count Frequency
   ↓
6. Generate AI Startup Ideas (for 10+ mentions)
```

## Target Subreddits

**High-Quality Pain Points:**
- r/productivity - People struggling with workflows
- r/smallbusiness - Business owners with operational problems
- r/freelance - Solo workers needing tools
- r/SaaS - People looking for software solutions
- r/mildlyinfuriating - Pure frustration (goldmine!)
- r/AskReddit - "What tool/service do you wish existed?"
- r/NoStupidQuestions - People asking how to solve problems

**Domain-Specific:**
- r/cscareerquestions - Developer pain points
- r/marketing - Marketing workflow problems
- r/sales - Sales process friction
- r/consulting - Consultant operational issues

## Pain Point Signals

Look for posts/comments containing:
- "I wish there was..."
- "Why isn't there a..."
- "Is there a tool that..."
- "How do people handle..."
- "This is so annoying..."
- "There has to be a better way..."
- "Does anyone know how to..."

## Project Structure

```
reddit-pain-points/
├── scripts/
│   ├── scrape_reddit.py       # Scrape using PRAW
│   ├── extract_pain_points.py # Find pain point language
│   ├── cluster_problems.py    # Group similar problems with AI
│   └── generate_ideas.py      # Create startup ideas
├── data/
│   ├── raw_posts.json         # Raw Reddit data
│   ├── pain_points.json       # Extracted pain points
│   └── clustered.json         # Grouped by problem type
├── output/
│   └── startup_ideas.md       # Final ideas ranked by frequency
└── README.md
```

## Setup

```bash
# Install dependencies
pip install praw anthropic

# Get Reddit API credentials
# 1. Go to https://www.reddit.com/prefs/apps
# 2. Create an app (script type)
# 3. Copy client_id and client_secret

# Set environment variables
export REDDIT_CLIENT_ID=your_client_id
export REDDIT_CLIENT_SECRET=your_secret
export REDDIT_USER_AGENT="pain-point-miner/1.0"
export ANTHROPIC_API_KEY=your_key
```

## Usage

```bash
# 1. Scrape Reddit
python scripts/scrape_reddit.py

# 2. Extract pain points
python scripts/extract_pain_points.py

# 3. Cluster similar problems
python scripts/cluster_problems.py

# 4. Generate startup ideas
python scripts/generate_ideas.py

# 5. View results
cat output/startup_ideas.md
```

## Example Output

```markdown
### Problem: Managing client invoices manually
**Frequency:** 47 mentions across r/freelance, r/smallbusiness
**Pain Points:**
- "I spend 5+ hours a month creating invoices" - u/freelancer123
- "Why isn't there an automatic invoice tool that just works?" - u/smallbiz
- "Chasing late payments is my least favorite part of freelancing" - u/designer99

**AI Startup Idea: AutoInvoice AI**
- Automatically generates invoices from time tracking
- AI predicts payment delays and sends reminders
- Integrates with bank accounts to auto-reconcile
- $29/month, backed by 47 Reddit mentions
```

## Why This Works

✅ **Real Problems:** Unfiltered complaints from real people
✅ **Volume Validation:** 10+ mentions = not a one-off
✅ **Natural Language:** No startup jargon, just "this sucks"
✅ **Diverse Sources:** Different industries, demographics, use cases
✅ **AI Opportunity:** Can identify problems that need intelligent automation

## Success Criteria

A good pain point:
- ✅ Mentioned by 10+ different people
- ✅ Costs people time or money
- ✅ Current solutions are bad/expensive/complex
- ✅ Can be solved with AI/automation
- ✅ Clear target market

## Next Steps

1. Run scraper on 5-10 subreddits
2. Extract 100+ pain points
3. Cluster into 10-20 problem categories
4. Pick top 3 by frequency + AI potential
5. Build MVP with Lovable
6. Validate on Reddit (post in relevant subreddit)
