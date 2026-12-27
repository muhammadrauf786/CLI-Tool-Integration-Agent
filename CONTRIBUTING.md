# Contributing

Thanks for your interest in CLI Tool Integration Agent.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for tool, dispatch, or calculator changes.
- Never evaluate model supplied text without a parser, operator allowlist, and size limits.
- Add tests with fake model replies and hostile expressions, including exponent towers.
- Use synthetic prompts only. Never commit API keys.
