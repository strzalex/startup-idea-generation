#!/usr/bin/env python3
"""
Trending Pain Point Analyzer

Identifies trending topics and generates startup ideas without pre-defined niches.

Usage:
    export ANTHROPIC_API_KEY=your_key
    python analyze_trending.py

Input: data/hn_trending_pain_points.json
Output: output/trending_startup_ideas.md
"""

import os
import json
from pathlib import Path
from anthropic import Anthropic

def load_trending_pain_points():
    """Load scraped trending pain points."""
    data_file = Path(__file__).parent / "data" / "hn_trending_pain_points.json"

    if not data_file.exists():
        print("❌ Error: No trending data found!")
        print("   Run scraper first: python scrape_hn_trending.py")
        exit(1)

    with open(data_file) as f:
        return json.load(f)

def analyze_trends_with_claude(pain_points, days_back):
    """Use Claude to identify trending topics and generate startup ideas."""
    client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    # Sample for context window (take most recent)
    sample = sorted(
        pain_points[:200],
        key=lambda x: x.get("created_at", ""),
        reverse=True
    )

    prompt = f"""I scraped {len(pain_points)} recent Hacker News comments (last {days_back} days) where people express pain points and frustrations.

Here's a sample of {len(sample)} recent pain points:

{json.dumps(sample, indent=2)}

**STEP 1: Identify 2-3 HIGH-LEVEL TRENDING CATEGORIES**

Find BROAD categories that are trending. Not everything should be AI - aim for diversity.

Examples of high-level trends:
- **AI** (tools, agents, coding assistants)
- **Remote Work** (timezone coordination, async communication, meeting fatigue)
- **Developer Tooling** (CI/CD, debugging, deployment)
- **Product Management** (roadmaps, user feedback, prioritization)
- **Content Creation** (writing, editing, SEO)
- **Personal Productivity** (focus, time management, habit tracking)
- **Data/Analytics** (dashboards, reporting, tracking)
- **Sales/Marketing** (lead gen, outreach, conversion)

For each high-level trend:
- What's hot in this category right now?
- How many mentions?
- What changed recently?

**STEP 2: Find PAINFUL PROBLEMS within each high-level trend**

For each high-level category, identify 1-2 specific, annoying problems.

Start with THE PROBLEM, not the solution:
- What exactly is the pain point?
- Why is it painful? (wastes time, costs money, causes frustration)
- How frequent is it? (daily, weekly)

**FULL EXAMPLE:**

**High-Level Trend:** Remote Work

**Specific Problem:** "I manage a distributed team across 5 timezones (SF, NYC, London, Singapore, Sydney). Every time I need to schedule a meeting, I open worldtimebuddy.com, type in all 5 cities, scan for a 1-hour window where everyone is awake and available, then manually convert that back to my timezone to create the calendar invite. This happens 3-4 times per day and wastes 10 minutes each time - that's 40 minutes per day just doing timezone math."

**Solution:** TimezoneSync - Simple web app where you save your team's timezones once, then click "Find meeting time" and it highlights the overlap. One-click copy to calendar invite.

**Week 1 MVP:** Web app with timezone dropdown, shows 5 timezones side-by-side, highlights 9am-5pm overlap in green, "Copy to calendar" button.

**STEP 3: Generate DEAD-SIMPLE solutions**

Solution must be:
- Buildable in 1 WEEK by one person
- Simple web app or tool (no complex infrastructure)
- Uses standard libraries/APIs
- Clear, immediate value

**THE "STRONG IDEA" FRAMEWORK:**

1. **Problem Quality:**
   ✅ PAINFUL - causes real frustration or costs time/money
   ✅ FREQUENT - happens daily or weekly (not once a year)
   ✅ URGENT - people want it solved NOW
   ✅ POORLY SOLVED - existing solutions suck or don't exist

2. **User Quality:**
   ✅ CLEARLY IDENTIFIABLE - you can find them easily (specific subreddit, forum, job title)
   ✅ DESPERATE EARLY ADOPTERS - willing to try rough MVPs
   ✅ TOLERATE ROUGH EDGES - need it so bad they'll use v0.1

3. **Market Quality:**
   ✅ SMALL INITIAL NICHE - can capture 100-1000 users quickly
   ✅ HUGE EXPANSION PATH - can 10x the market after proving it works
   ✅ STRUCTURAL TAILWINDS - something changed recently (new AI, new regulation, new platform)

4. **Solution Quality:**
   ✅ NOTICEABLY BETTER - 10x improvement, not 10% (faster, simpler, cheaper)
   ✅ SINGLE PURPOSE - does ONE thing extremely well
   ✅ SIMPLE MVP - can build in 1-2 weeks with AI tools

**CRITICAL FILTERS - REJECT if:**
- ❌ Complex platform or marketplace (want simple tools)
- ❌ Requires network effects to work (want immediate value)
- ❌ Needs enterprise sales (want self-serve)
- ❌ Solves infrequent problem (want daily/weekly annoyances)
- ❌ Target market is "everyone" (want specific niche)

**EXAMPLES OF GOOD vs BAD:**

❌ BAD: "AI agent orchestration platform" - too complex, unclear user
✅ GOOD: "Auto-pause Claude Code when quota hits $50" - simple, clear user, frequent problem

❌ BAD: "Universal AI integration layer" - too ambitious, requires massive integration work
✅ GOOD: "Copy-paste Claude conversation to GPT without losing context" - simple tool, clear value

❌ BAD: "Meeting productivity platform" - been tried 1000 times
✅ GOOD: "Auto-decline recurring meetings with <3 attendees" - simple, specific, annoying

Output as JSON:
{{
  "trends": [
    {{
      "trendName": "Remote work coordination",
      "trendDescription": "What's trending and why",
      "mentions": 25,
      "whyHotNow": "What changed recently",
      "problems": [
        {{
          "problemStatement": "Long, detailed description of the pain. Start with the frustration, not the solution. Example: 'I coordinate meetings across 5 timezones. Every time I schedule something, I have to open worldtimebuddy, type cities, find overlap, convert back to my timezone. This happens 4x per day, wastes 10min each time.'",
          "whyPainful": "Specific reason this hurts (wastes X minutes/day, costs $Y, causes frustration)",
          "frequency": 12,
          "frequencyLevel": "daily/weekly",
          "examples": ["quote 1", "quote 2"],

          "user": {{
            "who": "Specific user persona",
            "whereToFind": "r/remotework, Discord servers, etc.",
            "willPayBecause": "Why they'll pay"
          }},

          "solution": {{
            "name": "Simple, descriptive name",
            "oneLine": "Does X for Y",
            "howItWorks": "3 simple steps",
            "why10xBetter": "Saves X time/frustration",
            "weekOneMVP": "What you build in week 1 (be specific: 'Web app with timezone dropdown, shows 3 timezones side-by-side, highlights overlapping work hours')",
            "techStack": "Specific tech (Next.js + timezone library, etc.)",
            "pricing": "$X/month"
          }}
        }}
      ]
    }}
  ],
  "summary": {{
    "totalTrends": 0,
    "totalIdeas": 0,
    "simplestToBuild": "name"
  }}
}}

Focus on:
1. Diverse trends (not all AI)
2. Start with painful problems, not solutions
3. Dead-simple MVPs buildable in 1 week"""

    print("🤖 Analyzing with Claude Sonnet 4.5...")
    print(f"   Finding simple, annoying problems from last {days_back} days...")
    print("   Applying 'Strong Idea' framework...")
    print("   This may take 30-60 seconds...\n")

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=16000,
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = message.content[0].text

    # Parse JSON
    try:
        if "```json" in response_text:
            json_start = response_text.find("```json") + 7
            json_end = response_text.find("```", json_start)
            json_text = response_text[json_start:json_end].strip()
        elif "```" in response_text:
            json_start = response_text.find("```") + 3
            json_end = response_text.find("```", json_start)
            json_text = response_text[json_start:json_end].strip()
        else:
            json_text = response_text

        return json.loads(json_text)
    except json.JSONDecodeError as e:
        print(f"⚠️  Warning: Failed to parse JSON: {e}")
        return {
            "raw_analysis": response_text,
            "error": "Failed to parse JSON"
        }

def format_markdown_report(analysis, days_back):
    """Generate markdown report."""
    md = "# 🎯 Simple Startup Ideas from HN Trends\n\n"
    md += f"*Analysis of {days_back}-day pain points → Trends → Simple solutions*\n\n"
    md += "---\n\n"

    if "summary" in analysis:
        summary = analysis["summary"]
        md += "## Summary\n\n"
        md += f"- **Trends Identified:** {summary.get('totalTrends', 'N/A')}\n"
        md += f"- **Total Ideas:** {summary.get('totalIdeas', 'N/A')}\n"
        md += f"- **Simplest to Build:** {summary.get('simplestToBuild', 'N/A')}\n\n"
        md += "---\n\n"

    if "trends" in analysis:
        trends = analysis["trends"]

        for trend_idx, trend in enumerate(trends, 1):
            md += f"## Trend {trend_idx}: {trend.get('trendName', 'N/A')}\n\n"
            md += f"**What's Trending:** {trend.get('trendDescription', 'N/A')}\n\n"
            md += f"**Mentions:** {trend.get('mentions', 0)}\n\n"
            md += f"**Why Hot Now:** {trend.get('whyHotNow', 'N/A')}\n\n"
            md += "---\n\n"

            if "problems" in trend:
                problems = trend["problems"]

                for prob_idx, problem in enumerate(problems, 1):
                    md += f"### Problem {trend_idx}.{prob_idx}: The Pain Point\n\n"
                    md += f"**{problem.get('problemStatement', 'N/A')}**\n\n"

                    md += f"**Why Painful:** {problem.get('whyPainful', 'N/A')}\n\n"
                    md += f"**Frequency:** {problem.get('frequency', 0)} mentions ({problem.get('frequencyLevel', 'N/A')})\n\n"

                    if problem.get("examples"):
                        md += "**What People Said:**\n"
                        for example in problem["examples"][:3]:
                            md += f'> "{example}"\n\n'

                    # User section
                    if problem.get("user"):
                        user = problem["user"]
                        md += "**👤 Who Has This Problem:**\n"
                        md += f"- **Who:** {user.get('who', 'N/A')}\n"
                        md += f"- **Find them:** {user.get('whereToFind', 'N/A')}\n"
                        md += f"- **Will pay because:** {user.get('willPayBecause', 'N/A')}\n\n"

                    # Solution section
                    if problem.get("solution"):
                        solution = problem["solution"]
                        md += "---\n\n"
                        md += f"#### 💡 Solution: {solution.get('name', 'N/A')}\n\n"
                        md += f"*{solution.get('oneLine', 'N/A')}*\n\n"
                        md += f"**How it works:** {solution.get('howItWorks', 'N/A')}\n\n"
                        md += f"**Why 10x better:** {solution.get('why10xBetter', 'N/A')}\n\n"
                        md += f"**Week 1 MVP:** {solution.get('weekOneMVP', 'N/A')}\n\n"
                        md += f"**Tech Stack:** {solution.get('techStack', 'N/A')}\n\n"
                        md += f"**Pricing:** {solution.get('pricing', 'N/A')}\n\n"

                    md += "---\n\n"

    return md

def main():
    print("=" * 70)
    print("🎯 Simple Startup Idea Generator")
    print("=" * 70)
    print("\nFinding simple, single-purpose tools that solve annoying problems...")

    # Load data
    print("\n1. Loading trending pain points...")
    data = load_trending_pain_points()
    pain_points = data["pain_points"]
    days_back = data["days_back"]
    print(f"   ✓ Loaded {len(pain_points)} pain points from last {days_back} days")

    # Analyze trends with Claude
    print("\n2. Analyzing trends with Claude...")
    analysis = analyze_trends_with_claude(pain_points, days_back)

    # Save structured output
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)

    insights_file = output_dir / "trending_insights.json"
    with open(insights_file, "w") as f:
        json.dump(analysis, f, indent=2)
    print(f"   ✓ Saved insights to: {insights_file}")

    # Generate markdown report
    print("\n3. Generating report...")
    markdown = format_markdown_report(analysis, days_back)
    report_file = output_dir / "trending_startup_ideas.md"
    with open(report_file, "w") as f:
        f.write(markdown)
    print(f"   ✓ Saved report to: {report_file}")

    print(f"\n{'=' * 70}")
    print("✅ Analysis complete!")

    if "trends" in analysis:
        trends = analysis["trends"]
        total_ideas = sum(len(trend.get("problems", [])) for trend in trends)
        print(f"\n🔥 Found {len(trends)} trends with {total_ideas} startup ideas")
        print(f"\n📊 Trends:")
        for i, trend in enumerate(trends, 1):
            problems = trend.get("problems", [])
            print(f"   {i}. {trend.get('trendName', 'N/A')} ({len(problems)} ideas)")

    print(f"\n📖 Read full report:")
    print(f"   cat output/trending_startup_ideas.md")

if __name__ == "__main__":
    main()
