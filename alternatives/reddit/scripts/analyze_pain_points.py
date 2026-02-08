#!/usr/bin/env python3
"""
Reddit Pain Point Analyzer

Uses Claude to:
1. Extract clean problem statements from Reddit posts
2. Cluster similar problems together
3. Generate AI startup ideas backed by frequency data

Usage:
    export ANTHROPIC_API_KEY=your_key
    python scripts/analyze_pain_points.py

Input: data/raw_posts.json
Output: output/startup_ideas.md
"""

import os
import json
from pathlib import Path
from anthropic import Anthropic

def load_raw_data():
    """Load scraped Reddit data."""
    data_file = Path(__file__).parent.parent / 'data' / 'raw_posts.json'
    with open(data_file) as f:
        return json.load(f)

def analyze_with_claude(pain_points):
    """Use Claude to analyze pain points and generate startup ideas."""
    client = Anthropic(api_key=os.environ.get('ANTHROPIC_API_KEY'))

    # Prepare sample data for Claude (first 50 pain points to stay within context)
    sample_data = pain_points[:50]

    prompt = f"""I have scraped {len(pain_points)} Reddit posts/comments where people express pain points and frustrations.

Here's a sample of {len(sample_data)} pain points:

{json.dumps(sample_data, indent=2)}

Your task:

1. **Extract Clean Problem Statements**: For each pain point, extract the core problem in one sentence.

2. **Cluster Similar Problems**: Group similar problems together. For example, "I waste 5 hours doing invoices" and "Invoice management is a nightmare" are the same problem.

3. **Count Frequency**: How many people mentioned each clustered problem?

4. **Identify AI Opportunities**: Which problems could be solved with AI/automation?

5. **Generate Startup Ideas**: For problems mentioned by 5+ people, suggest a specific AI product.

Output as JSON:
{{
  "clusters": [
    {{
      "problem": "Clean one-sentence description",
      "frequency": 7,
      "examples": ["original text 1", "original text 2"],
      "subreddits": ["freelance", "smallbusiness"],
      "aiOpportunity": "How AI could solve this",
      "startupIdea": {{
        "name": "Product name",
        "tagline": "One-line pitch",
        "solution": "What it does",
        "pricing": "$X/month",
        "targetMarket": "Who needs this"
      }}
    }}
  ]
}}

Focus on problems that:
- Are mentioned by 5+ people
- Cost people time or money
- Can be solved with AI
- Have a clear target market
"""

    print("🤖 Analyzing with Claude...")

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=8000,
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )

    response_text = message.content[0].text

    # Extract JSON
    try:
        if '```json' in response_text:
            json_start = response_text.find('```json') + 7
            json_end = response_text.find('```', json_start)
            json_text = response_text[json_start:json_end].strip()
        elif '```' in response_text:
            json_start = response_text.find('```') + 3
            json_end = response_text.find('```', json_start)
            json_text = response_text[json_start:json_end].strip()
        else:
            json_text = response_text

        return json.loads(json_text)
    except json.JSONDecodeError:
        return {
            "raw_analysis": response_text,
            "error": "Failed to parse JSON"
        }

def format_markdown_report(analysis):
    """Generate markdown report from analysis."""
    md = "# Reddit Pain Point Analysis\n\n"
    md += "*AI-powered analysis of real problems from Reddit*\n\n"
    md += "---\n\n"

    if 'clusters' in analysis:
        md += f"## Found {len(analysis['clusters'])} Problem Clusters\n\n"

        # Sort by frequency
        clusters = sorted(analysis['clusters'], key=lambda x: x.get('frequency', 0), reverse=True)

        for i, cluster in enumerate(clusters, 1):
            md += f"### {i}. {cluster['problem']}\n\n"
            md += f"**Frequency:** {cluster['frequency']} people mentioned this\n\n"
            md += f"**Subreddits:** {', '.join(['r/' + s for s in cluster.get('subreddits', [])])}\n\n"

            if cluster.get('examples'):
                md += "**Examples:**\n"
                for example in cluster['examples'][:3]:
                    md += f"- \"{example}\"\n"
                md += "\n"

            if cluster.get('aiOpportunity'):
                md += f"**AI Opportunity:** {cluster['aiOpportunity']}\n\n"

            if cluster.get('startupIdea'):
                idea = cluster['startupIdea']
                md += "**💡 Startup Idea:**\n\n"
                md += f"**{idea['name']}** - *{idea['tagline']}*\n\n"
                md += f"- **Solution:** {idea['solution']}\n"
                md += f"- **Target Market:** {idea['targetMarket']}\n"
                md += f"- **Pricing:** {idea['pricing']}\n"

            md += "\n---\n\n"

    return md

def main():
    print("📊 Reddit Pain Point Analyzer")
    print("=" * 70)

    # Load data
    print("\n1. Loading scraped Reddit data...")
    data = load_raw_data()
    pain_points = data['pain_points']
    print(f"   ✓ Loaded {len(pain_points)} pain points")

    # Analyze with Claude
    print("\n2. Analyzing with Claude AI...")
    analysis = analyze_with_claude(pain_points)

    # Save structured output
    output_dir = Path(__file__).parent.parent / 'output'
    output_dir.mkdir(exist_ok=True)

    insights_file = output_dir / 'insights.json'
    with open(insights_file, 'w') as f:
        json.dump(analysis, f, indent=2)
    print(f"   ✓ Saved to: {insights_file}")

    # Generate markdown report
    print("\n3. Generating markdown report...")
    markdown = format_markdown_report(analysis)
    report_file = output_dir / 'startup_ideas.md'
    with open(report_file, 'w') as f:
        f.write(markdown)
    print(f"   ✓ Saved to: {report_file}")

    print(f"\n{'=' * 70}")
    print("✅ Analysis complete!")

    if 'clusters' in analysis:
        print(f"\n🎯 Found {len(analysis['clusters'])} problem clusters")
        print(f"📊 Top 3 by frequency:")
        for i, cluster in enumerate(sorted(analysis['clusters'], key=lambda x: x.get('frequency', 0), reverse=True)[:3], 1):
            print(f"   {i}. {cluster['problem']} ({cluster['frequency']} mentions)")

if __name__ == '__main__':
    main()
