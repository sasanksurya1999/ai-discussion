# AI Discussion App

A multi-AI discussion application where three AI models (simulating Claude, ChatGPT, and Gemini) discuss a question and provide a unified final answer.

## Requirements

- Python 3.8+
- Ollama with models: llama3, mistral, phi3

## Installation

1. Install Ollama models:
```bash
ollama pull llama3
ollama pull mistral
ollama pull phi3
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python main.py
```

Then enter your question when prompted. The AIs will discuss among themselves and provide a final consensus answer.

## How It Works

1. **Initial Round**: Each AI (Claude/llama3, ChatGPT/mistral, Gemini/phi3) provides their initial response
2. **Discussion Rounds**: Each AI sees others' responses and can agree, disagree, or refine their position
3. **Consensus**: A final synthesized answer is generated from all perspectives

## Example

```
You: What is the best programming language for beginners?

[Round 1 - Initial Responses]
🤖 Claude: Python is excellent for beginners...
🤖 ChatGPT: I'd recommend Python or JavaScript...
🤖 Gemini: Consider your goals - Python for data science...

[Round 2 - Discussion]
...

[Final Consensus]
Based on our discussion, we agree that Python is the best...
```
