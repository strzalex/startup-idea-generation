#!/usr/bin/env python3
"""
Remote Work Pain Point Analyzer

Uses Claude to cluster pain points and generate AI startup ideas.

Usage:
    export ANTHROPIC_API_KEY=your_key
    python analyze_remote_work.py

Input: data/hn_remote_work_pain_points.json
Output: output/remote_work_startup_ideas.md
"""

import os
import json
from pathlib import Path
from anthropic import Anthropic

def load_pain_points():
    """Load scraped HN pain points."""
    data_file = Path(__file__).parent / "data" / "hn_remote_work_pain_points.json"

    if not data_file.exists():
        print("❌ Error: No data file found!")
        print("   Run scraper first: python scrape_hn_remote_work.py")
        exit(1)

    with open(data_file) as f:
        return json.load(f)

def analyze_with_claude(pain_points):
    """Use Claude to cluster pain points and generate startup ideas."""
    client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    # Prepare data for Claude (limit to first 100 for context window)
    sample = pain_points[:100]

    prompt = f"""I have {len(pain_points)} comments from Hacker News where people express frustrations and pain points about REMOTE WORK.

Here's a sample of {len(sample)} pain points:

{json.dumps(sample, indent=2)}

Your task:

1. **Identify Problem Clusters**: Group similar remote work pain points together.
   - Example: "Timezone coordination is a nightmare" + "Can't find meeting times across timezones" = same problem

2. **Count Frequency**: How many people mentioned each problem?

3. **Prioritize by Impact**: Which problems cost the most time/money or cause the most frustration?

4. **Generate AI Startup Ideas**: For problems mentioned by 5+ people, create a specific AI-powered product.

Focus on problems that:
- Are mentioned by 5+ different people
- Cost remote workers significant time or create friction
- Can be solved with AI/automation
- Remote workers would actually pay for

Output as JSON:
{{
  "problemClusters": [
    {{
      "problem": "One-sentence problem description",
      "frequency": 12,
      "impact": "high/medium/low",
      "examples": ["original quote 1", "original quote 2"],
      "authors": ["user1", "user2"],
      "aiOpportunity": "How AI could solve this",
      "startupIdea": {{
        "name": "Product Name",
        "tagline": "One-line description",
        "solution": "Detailed explanation of what it does",
        "pricing": "Pricing model",
        "targetMarket": "Who would buy this",
        "technicalApproach": "How to build it (AI/ML approach)",
        "validation": "Evidence this is a real problem"
      }}
    }}
  ],
  "summary": {{
    "totalProblems": 0,
    "topCategories": ["category1", "category2"],
    "mostCommonPain": "description"
  }}
}}

Prioritize problems in these categories:
- Communication & meetings
- Timezone coordination
- Async collaboration
- Productivity & focus
- Team bonding & culture
- Management & visibility
- Tools & workflow integration
"""

    print("🤖 Analyzing with Claude Sonnet 4.5...")
    print("   This may take 30-60 seconds...")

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

def format_markdown_report(analysis):
    """Generate markdown report."""
    md = "# Remote Work Pain Points - AI Startup Ideas\n\n"
    md += "*Analysis of Hacker News comments on remote work frustrations*\n\n"
    md += "---\n\n"

    if "summary" in analysis:
        summary = analysis["summary"]
        md += "## Executive Summary\n\n"
        md += f"- **Total Problems Identified:** {summary.get('totalProblems', 'N/A')}\n"
        md += f"- **Top Categories:** {', '.join(summary.get('topCategories', []))}\n"
        md += f"- **Most Common Pain:** {summary.get('mostCommonPain', 'N/A')}\n\n"
        md += "---\n\n"

    if "problemClusters" in analysis:
        clusters = sorted(
            analysis["problemClusters"],
            key=lambda x: x.get("frequency", 0),
            reverse=True
        )

        md += f"## {len(clusters)} AI Startup Opportunities\n\n"

        for i, cluster in enumerate(clusters, 1):
            md += f"### {i}. {cluster['problem']}\n\n"
            md += f"**Frequency:** {cluster['frequency']} HN users mentioned this\n\n"
            md += f"**Impact:** {cluster.get('impact', 'Unknown').title()}\n\n"

            if cluster.get("examples"):
                md += "**What People Said:**\n"
                for example in cluster["examples"][:3]:
                    md += f'> "{example}"\n\n'

            if cluster.get("aiOpportunity"):
                md += f"**AI Opportunity:** {cluster['aiOpportunity']}\n\n"

            if cluster.get("startupIdea"):
                idea = cluster["startupIdea"]
                md += "---\n\n"
                md += f"#### 💡 Startup Idea: {idea['name']}\n\n"
                md += f"*{idea['tagline']}*\n\n"
                md += f"**Solution:** {idea['solution']}\n\n"
                md += f"**Target Market:** {idea['targetMarket']}\n\n"
                md += f"**Pricing:** {idea['pricing']}\n\n"
                md += f"**Technical Approach:** {idea.get('technicalApproach', 'N/A')}\n\n"
                md += f"**Validation:** {idea.get('validation', 'N/A')}\n\n"

            md += "---\n\n"

    return md

def main():
    print("=" * 70)
    print("📊 Remote Work Pain Point Analyzer")
    print("=" * 70)

    # Load data
    print("\n1. Loading pain points...")
    data = load_pain_points()
    pain_points = data["pain_points"]
    print(f"   ✓ Loaded {len(pain_points)} pain points")

    # Analyze with Claude
    print("\n2. Analyzing with Claude...")
    analysis = analyze_with_claude(pain_points)

    # Save structured output
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)

    insights_file = output_dir / "insights.json"
    with open(insights_file, "w") as f:
        json.dump(analysis, f, indent=2)
    print(f"   ✓ Saved insights to: {insights_file}")

    # Generate markdown report
    print("\n3. Generating report...")
    markdown = format_markdown_report(analysis)
    report_file = output_dir / "remote_work_startup_ideas.md"
    with open(report_file, "w") as f:
        f.write(markdown)
    print(f"   ✓ Saved report to: {report_file}")

    print(f"\n{'=' * 70}")
    print("✅ Analysis complete!")

    if "problemClusters" in analysis:
        clusters = analysis["problemClusters"]
        print(f"\n🎯 Found {len(clusters)} AI startup opportunities")
        print(f"\n📊 Top 3 by frequency:")
        for i, cluster in enumerate(
            sorted(clusters, key=lambda x: x.get("frequency", 0), reverse=True)[:3], 1
        ):
            print(f"   {i}. {cluster['problem']} ({cluster['frequency']} mentions)")

    print(f"\n📖 Read full report:")
    print(f"   cat output/remote_work_startup_ideas.md")

if __name__ == "__main__":
    main()
