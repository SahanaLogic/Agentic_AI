"""Research Agent - Generates well-structured essays from academic research papers."""

import json
import os
import sys
from typing import Dict, Any
from openai import OpenAI
from research_tool import get_top_research_papers


def research_agent(topic: str, model: str = "openai/gpt-4o-mini") -> Dict[str, Any]:
    """Generate a comprehensive research essay from academic papers."""
    #api_key = os.getenv("OPENROUTER_API_KEY")
    api_key = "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"
    if not api_key:
        print("ERROR: OPENROUTER_API_KEY not set!")
        return {"error": "OPENROUTER_API_KEY environment variable not set"}
    
    print(f"Fetching research papers on: {topic}...")
    papers = get_top_research_papers(topic, max_results=5)
    
    if not papers:
        return {"error": "No papers found for topic", "topic": topic}
    
    print(f"Found {len(papers)} papers")
    
    papers_context = "\n\n".join([
        f"Paper {i+1}: {p['title']}\nAuthors: {p['authors']}\nPublished: {p['published']}\nSummary: {p['summary']}"
        for i, p in enumerate(papers)
    ])
    
    print(f"Generating essay using {model}...")
    
    client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": ("You are an expert academic writer. Write a single, "
                    "well-structured essay synthesizing all research paper information"
                    " into a unified narrative. Do NOT include citations, URLs, links, or"
                    " references. Write only pure academic prose.")
                },
                {
                    "role": "user",
                    "content": f"""Based on these research papers, write a 
                    comprehensive essay on {topic}:\n\n{papers_context}"""
                }
            ],
            temperature=0.7,
            max_tokens=3000
        )
    except Exception as e:
        return {"error": str(e)}
    
    essay = response.choices[0].message.content.strip()
    
    return {"topic": topic, "model": model, "essay": essay, "papers": papers}


def reflect_and_rewrite(report: Dict[str, Any], model: str = "openai/gpt-4o-mini") -> Dict[str, Any]:
    """
    Reflect on the essay, identify improvements, and rewrite it with enhancements.
    
    Args:
        report (Dict[str, Any]): Report dict containing essay, topic, and papers
        model (str): OpenRouter model name for reflection
    
    Returns:
        Dict[str, Any]: Updated report with improved essay
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        api_key = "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"
    
    original_essay = report.get("essay", "")
    topic = report.get("topic", "")
    papers_context = "\n\n".join([
        f"Paper {i+1}: {p['title']}\nAuthors: {p['authors']}\nPublished: {p['published']}\nSummary: {p['summary']}"
        for i, p in enumerate(report.get("papers", []))
    ])
    
    print("\n🔍 Reflecting on essay and identifying improvements...")
    
    client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")
    
    try:
        # First, get critique and suggestions
        critique_response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert academic editor and critical reviewer. Your task is to:
1. Analyze the essay for strengths and weaknesses
2. Identify areas that lack depth, clarity, or coherence
3. Suggest specific improvements
4. Point out any missing connections or gaps in logic
5. Note opportunities to better integrate findings from the papers

Be constructive but thorough in your critique."""
                },
                {
                    "role": "user",
                    "content": f"""Please review this essay on "{topic}" and provide constructive criticism:

{original_essay}

Focus on:
- Clarity and flow
- Depth of analysis
- Integration of research findings
- Logical structure and coherence
- Academic rigor
- Missing perspectives or connections"""
                }
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        critique = critique_response.choices[0].message.content.strip()
        print("✓ Critique completed")
        
        # Now rewrite with improvements
        print("✏️  Rewriting essay with improvements...")
        
        rewrite_response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert academic writer tasked with improving a research essay.
Given the original essay and a critique with suggestions for improvement, rewrite the essay to:
- Address all critiques and concerns
- Deepen analysis and insights
- Improve flow and coherence
- Better integrate research findings
- Maintain academic rigor
- Remove any redundancies

Keep it as a single, unified essay without citations, URLs, or references. Focus on pure academic prose."""
                },
                {
                    "role": "user",
                    "content": f"""Original Essay:
{original_essay}

Critique and Suggestions for Improvement:
{critique}

Research Papers for Reference:
{papers_context}

Please rewrite the essay incorporating these improvements while maintaining all key information and enhancing clarity, depth, and coherence."""
                }
            ],
            temperature=0.7,
            max_tokens=3500
        )
        
        improved_essay = rewrite_response.choices[0].message.content.strip()
        
        return {
            "topic": report.get("topic"),
            "model": model,
            "original_essay": original_essay,
            "critique": critique,
            "essay": improved_essay,
            "papers": report.get("papers", [])
        }
        
    except Exception as e:
        print(f"Error during reflection: {e}")
        return {
            "topic": report.get("topic"),
            "model": model,
            "essay": original_essay,
            "error": str(e),
            "papers": report.get("papers", [])
        }


def save_report(report: Dict[str, Any]) -> None:
    """Save essay, critique, and metadata to files."""
    topic_slug = report.get('topic', 'report').replace(' ', '_').lower()
    
    essay_filename = f"{topic_slug}_essay.txt"
    with open(essay_filename, "w", encoding="utf-8") as f:
        f.write(f"RESEARCH ESSAY: {report.get('topic', 'Research').upper()}\n")
        f.write("=" * 80 + "\n\n")
        f.write(report.get("essay", "No essay content"))
    
    # Save critique if available
    if "critique" in report:
        critique_filename = f"{topic_slug}_critique.txt"
        with open(critique_filename, "w", encoding="utf-8") as f:
            f.write(f"CRITIQUE & IMPROVEMENT SUGGESTIONS: {report.get('topic', 'Research').upper()}\n")
            f.write("=" * 80 + "\n\n")
            f.write(report.get("critique", "No critique available"))
        print(f"Critique saved to: {critique_filename}")
    
    # Save original essay if available
    if "original_essay" in report:
        original_filename = f"{topic_slug}_original_essay.txt"
        with open(original_filename, "w", encoding="utf-8") as f:
            f.write(f"ORIGINAL ESSAY (Before Reflection): {report.get('topic', 'Research').upper()}\n")
            f.write("=" * 80 + "\n\n")
            f.write(report.get("original_essay", "No original essay available"))
        print(f"Original essay saved to: {original_filename}")
    
    json_filename = f"{topic_slug}_report.json"
    with open(json_filename, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"Essay saved to: {essay_filename}")
    print(f"Full report saved to: {json_filename}")


if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "artificial intelligence"
    model = sys.argv[2] if len(sys.argv) > 2 else "openai/gpt-4o-mini"
    
    # Generate initial essay
    print(f"📝 Generating initial essay on: {topic}\n")
    report = research_agent(topic, model)
    
    if "error" in report:
        print(f"Error: {report['error']}")
        sys.exit(1)
    
    print("\n" + "=" * 80)
    print(f"INITIAL ESSAY: {report['topic'].upper()}")
    print("=" * 80 + "\n")
    print(report["essay"])
    
    # Reflect and improve
    print("\n" + "=" * 80)
    improved_report = reflect_and_rewrite(report, model)
    
    if "error" in improved_report:
        print(f"Warning: Reflection encountered error, using original essay")
        final_report = report
    else:
        final_report = improved_report
        print("✓ Essay improved through reflection\n")
    
    # Display final essay
    print("\n" + "=" * 80)
    print(f"FINAL ESSAY (After Reflection): {final_report['topic'].upper()}")
    print("=" * 80 + "\n")
    print(final_report["essay"])
    print("\n" + "=" * 80)
    
    # Save all versions
    save_report(final_report)
