# Research Agent

AI-powered research report generator using OpenRouter LLM and arXiv papers.

## Setup

### 1. Install Dependencies
```bash
pip install arxiv openai
```

### 2. Set API Key
```powershell
[Environment]::SetEnvironmentVariable("OPENROUTER_API_KEY", "your-key", "User")
```

## Usage

```bash
python agent.py "machine learning"
python agent.py "quantum computing" "meta-llama/llama-2-70b-chat"
```

## Output

Returns JSON report with:
- `overview`: Topic summary
- `key_findings`: Main insights
- `papers`: 5 research papers from arXiv
- `comprehensive_report`: Detailed analysis
- `recommendations`: Actionable suggestions
- `conclusion`: Future directions

Saves to `<topic>_report.json`

## Files

- `agent.py` - Research agent with OpenRouter integration
- `research_tool.py` - arXiv paper fetcher
