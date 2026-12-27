# CLI Tool Integration Agent: LLM Tool Calling in Python

A small Python playground for LLM tool calling. The model picks between a mock weather lookup and a calculator, your code runs the function, and the result goes back for the final answer.

Full write-up: https://muhammadrauf.com/llm-tool-calling-python-function-calling/

## Scope, read first

Weather data is hardcoded mock data for Tokyo, New York, and London only, with no date, source, or units in the result. The calculator checks characters against an allowlist, then evaluates the expression. The asterisk is allowed, so exponent expressions pass, and a chained exponent tower hung the 2026-12-27 check process until it was killed. Do not expose this calculator to untrusted prompts. The agent runs one round of tool calls, arguments are not validated against the schema, and missing package, missing key, and model errors all exit zero. Live tool selection was not verified in the check because the model package was unavailable.

## Features

- Two local tools described with JSON schema for the model
- Dispatch by function name, tool results returned with call id
- Direct answer path when no tool is requested
- Command line interface with a required prompt flag

## Installation

```bash
git clone https://github.com/muhammadrauf786/CLI-Tool-Integration-Agent.git
cd CLI-Tool-Integration-Agent
pip install -r requirements.txt
python src/tool_agent.py --prompt "What is the weather in Tokyo and what is 250 times 4?"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. Probes that day found case sensitive three city weather, correct basic arithmetic, error sentences for division by zero and bad syntax, a chained exponent expression hanging the process, and exit zero without the model package.

## Limitations

- Mock weather for three cities, no timestamp, source, or mock label in result
- Calculator evaluates model supplied text, exponent blowup can hang the process
- One tool round only, second model call has no tools
- No argument validation, malformed JSON ends the run
- Missing package, key, or model error exits zero
- Hardcoded dated model, unpinned dependency, no timeout or retry
- One test only, no dispatch tests with fake model replies

## Contributing

See CONTRIBUTING.md. Calculator and dispatch changes need hostile input tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
