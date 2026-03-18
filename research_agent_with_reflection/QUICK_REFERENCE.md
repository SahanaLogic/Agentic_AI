# Research Agent with Reflection - Quick Reference

## Architecture

```
Input: Research Topic
   ↓
Fetch Papers (arXiv)
   ↓
Generate Essay (LLM)
   ↓
Critique Essay (LLM)
   ↓
Rewrite Essay (LLM)
   ↓
Save Reports (Multiple formats)
```

## Functions Overview

### 1. `research_agent(topic, model)` - Initial Essay Generation
```python
report = research_agent("machine learning", "openai/gpt-4o-mini")

# Returns:
{
    "topic": "machine learning",
    "model": "openai/gpt-4o-mini",
    "essay": "...",  # Initial essay
    "papers": [...]  # List of 5 papers from arXiv
}
```

### 2. `reflect_and_rewrite(report, model)` - Self-Reflection & Improvement
```python
improved_report = reflect_and_rewrite(report, "openai/gpt-4o-mini")

# Returns:
{
    "topic": "machine learning",
    "model": "openai/gpt-4o-mini",
    "original_essay": "...",  # Before reflection
    "critique": "...",         # Critique & suggestions
    "essay": "...",           # Improved essay
    "papers": [...]           # Same papers
}
```

### 3. `save_report(report)` - Save All Outputs
Saves 4 files:
- `<topic>_essay.txt` - Final improved essay
- `<topic>_original_essay.txt` - Original version
- `<topic>_critique.txt` - Critique & improvements
- `<topic>_report.json` - Complete data

## Workflow

### Complete Workflow (with Reflection)
```python
# 1. Generate initial essay
report = research_agent("quantum computing", "openai/gpt-4o-mini")

# 2. Reflect and improve
improved = reflect_and_rewrite(report, "openai/gpt-4o-mini")

# 3. Save all versions
save_report(improved)
```

### Without Reflection (Skip reflection)
```python
# Just generate and save
report = research_agent("AI", "openai/gpt-4o-mini")
save_report(report)
```

## Command Line Usage

### With Reflection (Default)
```bash
python agent.py "machine learning"
python agent.py "deep learning" "meta-llama/llama-2-70b-chat"
```

### Parameters
- `topic` - Research topic (required)
- `model` - LLM model (optional, default: "openai/gpt-4o-mini")

## Output Structure

### Original Essay (Before Reflection)
- Generated from papers
- Initial synthesis
- May have gaps or redundancies

### Critique (What was improved)
- Specific issues identified
- Suggestions for improvement
- Areas of weakness

### Final Essay (After Reflection)
- Addresses all critiques
- Improved coherence
- Deeper analysis
- Better structure

### JSON Report
Contains all data for programmatic use:
```json
{
  "topic": "...",
  "model": "...",
  "original_essay": "...",
  "critique": "...",
  "essay": "...",
  "papers": [
    {
      "title": "...",
      "authors": "...",
      "published": "...",
      "summary": "...",
      "url": "...",
      "link_pdf": "..."
    }
  ]
}
```

## Key Features

✅ **Two-Stage Writing** - Initial draft + reflection-based improvement  
✅ **Automatic Critique** - LLM identifies weaknesses  
✅ **Quality Enhancement** - Rewritten for better coherence  
✅ **Transparency** - Compare original vs. improved  
✅ **Multiple Outputs** - Text, JSON, and detailed files  
✅ **No Citations** - Pure academic prose  
✅ **Full Integration** - Papers context in each stage  

## Performance Tips

1. **Faster execution**: Skip reflection by modifying `__main__`
2. **Better results**: Use advanced models (claude, gpt-4)
3. **Longer essays**: Increase `max_tokens` parameter
4. **Custom topic**: Provide specific research area for better results

## Example Session

```
$ python agent.py "transformer neural networks"

📝 Generating initial essay on: transformer neural networks

Found 5 papers
Generating essay using openai/gpt-4o-mini

════════════════════════════════════════════
INITIAL ESSAY: TRANSFORMER NEURAL NETWORKS
════════════════════════════════════════════

[Initial essay displayed...]

🔍 Reflecting on essay and identifying improvements...
✓ Critique completed
✏️ Rewriting essay with improvements...
✓ Essay improved through reflection

════════════════════════════════════════════
FINAL ESSAY (After Reflection): TRANSFORMER NEURAL NETWORKS
════════════════════════════════════════════

[Improved essay displayed...]

════════════════════════════════════════════

Essay saved to: transformer_neural_networks_essay.txt
Critique saved to: transformer_neural_networks_critique.txt
Original essay saved to: transformer_neural_networks_original_essay.txt
Full report saved to: transformer_neural_networks_report.json
```
