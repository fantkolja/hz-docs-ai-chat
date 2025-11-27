## Running locally
1. Launch an LLM (gemma3):
- install ollama
```bash
  brew install ollama
```
- launch ollama
```bash
  ollama serve
```
- download gemma3 model
```bash
  ollama pull gemma3
```
2. Launch the agent
```bash
  uv run main.py
```