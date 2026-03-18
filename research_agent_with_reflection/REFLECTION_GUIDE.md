# Research Agent with Self-Reflection

## New Feature: Reflection Agent

The agent now includes a self-reflection mechanism that critiques and improves the generated essay.

## How It Works

### Step 1: Initial Essay Generation
- `research_agent()` fetches papers from arXiv
- LLM generates a comprehensive essay

### Step 2: Self-Reflection & Critique
- `reflect_and_rewrite()` analyzes the essay for:
  - Clarity and flow issues
  - Depth of analysis gaps
  - Missing connections between findings
  - Logical structure problems
  - Academic rigor concerns

### Step 3: Improved Essay
- LLM rewrites the essay incorporating all critiques
- Maintains academic quality
- Improves coherence and depth
- Removes redundancies

## Usage

```bash
python agent.py "machine learning"
python agent.py "quantum computing" "meta-llama/llama-2-70b-chat"
```

## Output Files

When using reflection:

1. **`<topic>_essay.txt`** - Final improved essay
2. **`<topic>_original_essay.txt`** - Original essay before reflection
3. **`<topic>_critique.txt`** - Critique and suggestions for improvement
4. **`<topic>_report.json`** - Complete report with all data

## Console Output

```
📝 Generating initial essay on: machine learning

Found 5 papers
Generating essay using openai/gpt-4o-mini

════════════════════════════════════════════════════════════
INITIAL ESSAY: MACHINE LEARNING
════════════════════════════════════════════════════════════

[Initial essay content...]

════════════════════════════════════════════════════════════

🔍 Reflecting on essay and identifying improvements...
✓ Critique completed
✏️ Rewriting essay with improvements...
✓ Essay improved through reflection

════════════════════════════════════════════════════════════
FINAL ESSAY (After Reflection): MACHINE LEARNING
════════════════════════════════════════════════════════════

[Improved essay content...]

════════════════════════════════════════════════════════════

Essay saved to: machine_learning_essay.txt
Critique saved to: machine_learning_critique.txt
Original essay saved to: machine_learning_original_essay.txt
Full report saved to: machine_learning_report.json
```

## Key Functions

### `research_agent(topic, model)`
- Fetches research papers from arXiv
- Generates initial essay
- Returns: dict with essay, papers, topic, model

### `reflect_and_rewrite(report, model)`
- Critiques the essay
- Identifies improvements
- Rewrites with enhancements
- Returns: dict with original_essay, critique, improved essay, papers

### `save_report(report)`
- Saves all versions:
  - Improved essay (txt)
  - Original essay (txt)
  - Critique suggestions (txt)
  - Complete report (json)

## Workflow Diagram

```
┌─────────────────────────────────────────┐
│    Fetch Papers from arXiv              │
└────────────────┬────────────────────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ research_agent()   │
        │ Generate Essay     │
        └────────┬───────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ reflect_and_rewrite│
        │ Critique & Improve │
        └────────┬───────────┘
                 │
                 ▼
        ┌────────────────────┐
        │   Save Report      │
        │ (4 output files)   │
        └────────────────────┘
```

## Benefits

✅ **Self-Improvement** - Essay improves through reflection
✅ **Quality Assurance** - Critique identifies weak points
✅ **Better Coherence** - Improved flow and integration
✅ **Deeper Analysis** - More thorough research synthesis
✅ **Transparency** - See original, critique, and final versions
✅ **Academic Rigor** - Maintained throughout the process

## Example

```bash
# Generate improved essay on Transformers in NLP
python agent.py "Transformer architecture in natural language processing"
```

Creates:
- transformer_architecture_in_natural_language_processing_essay.txt
- transformer_architecture_in_natural_language_processing_original_essay.txt
- transformer_architecture_in_natural_language_processing_critique.txt
- transformer_architecture_in_natural_language_processing_report.json
