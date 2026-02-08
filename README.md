# AI Startup Idea Generator

Mine real pain points from online communities and generate validated AI startup ideas.

## 🎯 The Workflow

```
1. Scrape Pain Points → 2. AI Analysis → 3. Startup Ideas → 4. Build MVP
   (This project)         (Claude)         (Validated)      (Lovable/Claude)
```

## Why This Works

✅ **Real problems** - People expressing genuine frustrations
✅ **Frequency validation** - Ideas backed by 5+ mentions
✅ **Quality audience** - Tech workers who pay for tools
✅ **Zero scraping bans** - Using official APIs

## 🔥 Two Modes

### Mode 1: Trending Topics (AUTOMATIC - NEW!)
Let HN tell you what's hot right now. No manual niche selection.

```bash
# Find trending pain points from last 7-30 days
python3 scrape_hn_trending.py

# Claude identifies trending topics automatically
python3 analyze_trending.py

# View trending opportunities
cat output/trending_startup_ideas.md
```

**What makes it "trending":**
- NEW problems (not evergreen issues)
- Related to recent changes (new AI tools, regulations, workflows)
- Growing in mentions
- Opportunities where recent AI enables new solutions

### Mode 2: Targeted Niche (MANUAL)
You pick a specific niche (e.g., "remote work") to deep dive.

```bash
# Scrape specific niche
python3 scrape_hn_remote_work.py

# Analyze that niche
python3 analyze_remote_work.py
```

## 📂 Project Structure

```
startup-idea-generation/
├── scrape_hn_trending.py       # 🔥 AUTO: Find trending pain points (NEW!)
├── analyze_trending.py         # 🔥 AUTO: Identify trending topics (NEW!)
├── scrape_hn_remote_work.py    # MANUAL: Niche-specific scraper
├── analyze_remote_work.py      # MANUAL: Niche-specific analyzer
├── browse_sources.py           # Browse pain points with URLs
├── requirements.txt            # Dependencies
├── data/
│   ├── hn_trending_pain_points.json      # Trending (last 7-30 days)
│   └── hn_remote_work_pain_points.json   # Remote work niche
├── output/
│   ├── trending_startup_ideas.md         # Trending opportunities
│   ├── trending_insights.json
│   ├── remote_work_startup_ideas.md      # Niche-specific ideas
│   └── insights.json
└── alternatives/
    └── reddit/                 # Reddit scraper (has rate limits)
```

## 🚀 Quick Start

### Recommended: Start with Trending Mode

```bash
# 1. Install dependencies
pip3 install requests anthropic

# 2. Set API key
export ANTHROPIC_API_KEY="your_key"

# 3. Scrape trending pain points (choose time window)
python3 scrape_hn_trending.py
# Options: Last 7 days (hottest), 30 days (balanced), 90 days (broader)

# 4. Analyze trends with Claude
python3 analyze_trending.py

# 5. View trending opportunities
cat output/trending_startup_ideas.md
```

### Alternative: Targeted Niche Mode

```bash
# If you already know your niche:
python3 scrape_hn_remote_work.py
python3 analyze_remote_work.py
cat output/remote_work_startup_ideas.md
```

### Browse Sources

```bash
# View pain points with HN URLs
python3 browse_sources.py
```

## 🤔 Which Mode Should I Use?

| Feature | 🔥 Trending Mode | 🎯 Targeted Mode |
|---------|------------------|------------------|
| **Best For** | Discovery, finding hot opportunities | Deep dive into known niche |
| **Input Required** | None (automated) | Manual keyword selection |
| **Time Window** | Last 7-90 days | All time (or filtered) |
| **Output** | NEW emerging problems | All problems in niche |
| **Ideal Use Case** | "Show me what's hot now" | "Analyze remote work problems" |
| **Risk** | May find saturated markets | May miss new opportunities |
| **Recommendation** | **Start here!** | Use after trending analysis |

**Workflow suggestion:**
1. Run **Trending Mode** to discover hot opportunities
2. Pick the most promising trend
3. Run **Targeted Mode** on that specific niche for deep analysis
4. Build MVP based on combined insights

## 📊 Current Results

**Found:** 118 pain points from Hacker News
**Generated:** 5 AI startup ideas backed by real data

### Top 3 Validated Ideas:

1. **TimeSyncAI** (8 mentions) - $5-10/user/month
   - AI timezone coordinator for distributed teams
   - Problem: "staying up until 3 or 4 in the morning" to sync with US

2. **MeetingModerator AI** (7 mentions) - $15-25/user/month
   - AI meeting facilitator that keeps discussions on track
   - Problem: "90% of my meetings are useless"

3. **CommRouterAI** (6 mentions) - $8-12/user/month
   - Intelligent sync vs async communication router
   - Problem: Friction choosing the right communication channel

## 🎨 Customization

### Change Target Niche

Edit `scrape_hn_remote_work.py`:

```python
# Current: Remote work keywords
REMOTE_WORK_KEYWORDS = [
    "remote work",
    "distributed team",
    # ... etc
]

# Change to your niche:
YOUR_NICHE_KEYWORDS = [
    "freelance invoice",
    "project management",
    # ... etc
]
```

### Pain Point Signals

These phrases indicate someone has a problem:

```python
PAIN_SIGNALS = [
    "i wish",
    "why isn't there",
    "is there a tool",
    "struggling with",
    "frustrated",
    "waste so much time",
    # ... etc
]
```

## 📈 Why Hacker News?

| Feature | Reddit | Hacker News |
|---------|--------|-------------|
| Rate Limits | 60/min | **None** |
| Ban Risk | Medium | **Zero** |
| Auth Required | Yes | **No** |
| Data Quality | Variable | **High** |
| Target Audience | Everyone | **Tech workers** |
| API Cost | Free | **Free** |

**Verdict:** HN is safer and better signal for B2B SaaS ideas.

## 🔧 Technical Details

### HN Algolia API
- Endpoint: `https://hn.algolia.com/api/v1/search`
- No authentication required
- No rate limits
- Official and encouraged use
- Real-time data

### Claude Analysis
- Model: `claude-sonnet-4-20250514`
- Cost: ~$0.50 per analysis (4K tokens in, 8K tokens out)
- Time: ~30-60 seconds

## 📝 Output Format

The analyzer generates:

```markdown
### 1. [Problem Name]

**Frequency:** X HN users mentioned this
**Impact:** High/Medium/Low

**What People Said:**
> "actual quote 1"
> "actual quote 2"

**AI Opportunity:** How AI could solve this

💡 **Startup Idea: [Name]**
- Solution: [What it does]
- Target Market: [Who pays]
- Pricing: [Revenue model]
- Technical Approach: [How to build]
- Validation: [Proof of demand]
```

## 🎯 Next Steps

1. ✅ **Scrape pain points** (Done - 118 from HN)
2. ✅ **Generate ideas** (Done - 5 validated ideas)
3. **Pick top idea** (Choose one based on frequency + impact)
4. **Build MVP with Lovable** (Rapid prototype)
5. **Refine with Claude** (Production-ready code)

## 💡 Alternative Sources

See `alternatives/reddit/` for Reddit scraper (requires PRAW, has rate limits)

## 📄 License

MIT - Use this to find your next startup idea!
