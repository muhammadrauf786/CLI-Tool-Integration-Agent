# Tool-Use Playground Agent (CLI Tool Integration Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project demonstrates how to give an LLM access to external tools (Function Calling). The agent is provided with local Python functions (e.g., getting mock weather data or calculating math). When the user asks a question, the agent determines if it needs a tool, tells the script which tool to run, receives the result, and formulates a final natural language answer.

## Features
- **Function Calling Schema:** Integrates OpenAI's native tool-calling JSON schema.
- **Local Execution:** Safely executes local Python functions on behalf of the LLM.
- **State Management:** Handles the multi-turn conversational loop required to return tool outputs back to the model.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the agent and ask a question that requires a tool:
```bash
python src/tool_agent.py --prompt "What is the weather in Tokyo and what is 250 times 4?"
```
