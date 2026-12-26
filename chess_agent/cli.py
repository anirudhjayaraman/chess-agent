import argparse
import json
import os
import re
import sys
import webbrowser
from pathlib import Path

import anthropic

from .display import page
from .loop import AgentError, run


def load_env(path=".env"):
    """Read .env. A value set there wins over the shell; empty values are ignored."""
    file = Path(path)
    if file.exists():
        for line in file.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition("=")
            key, value = key.strip(), value.strip().strip("\"'")
            if value and not key.startswith("#"):
                os.environ[key] = value


def markdown(result):
    tools = ", ".join(dict.fromkeys(s["tool"] for s in result["steps"])) or "none"
    lines = [
        f"# {result['question']}", "",
        f"- Model: {result['model']}", f"- Date: {result['date']}",
        f"- LLM queries: {result['llm_queries']}", f"- Tools used: {tools}",
        f"- Tokens: {result['tokens']['input']} in, {result['tokens']['output']} out",
        f"- Time: {result['seconds']} seconds", "",
    ]
    for i, step in enumerate(result["steps"], 1):
        args = step["args"] if isinstance(step["args"], dict) else {"invalid": step["args"]}
        lines += [
            f"## Step {i}: `{step['tool']}` (LLM query {step['query']})", "",
            f"**Why:** {args.get('why', '')}", "", "**Call**", "", "```json",
            json.dumps({k: v for k, v in args.items() if k != "why"}, indent=2), "```", "",
            "**Result**", "", "```json", json.dumps(step["result"], indent=2), "```", "",
        ]
    return "\n".join([*lines, "## Answer", "", result["answer"] or "No answer: step limit reached.", ""])


def main():
    parser = argparse.ArgumentParser(description="Ask a question about a Lichess player's results.")
    parser.add_argument("question", help='for example "Why has thibault\'s blitz rating stalled?"')
    parser.add_argument("--model", help="Claude model to use (default: CHESS_MODEL in .env)")
    parser.add_argument("--open", action="store_true", help="open the finished run as a web page")
    options = parser.parse_args()
    question = options.question
    load_env()
    model = options.model or os.environ.get("CHESS_MODEL") or "claude-opus-5-6"
    try:
        result = run(anthropic.Anthropic(), model, question)
    except anthropic.AuthenticationError:
        sys.exit("\nStopped: the API key was rejected. Check ANTHROPIC_API_KEY in .env.")
    except anthropic.APIStatusError as error:
        sys.exit(f"\nStopped: Claude returned {error.status_code}: {error.message}")
    except anthropic.APIConnectionError:
        sys.exit("\nStopped: could not reach Claude. Check your connection.")
    except anthropic.AnthropicError as error:
        sys.exit(f"\nStopped: {error}")
    except AgentError as error:
        sys.exit(f"\nStopped: {error}")
    except TypeError as error:  # the SDK raises this when it finds no credentials
        if "authentication" not in str(error):
            raise
        sys.exit("\nStopped: no API key. Copy .env.example to .env and add your key.")

    folder = Path("logs")
    folder.mkdir(exist_ok=True)
    name = f"{result['date'][:19].replace(':', '')}-{re.sub(r'[^a-z0-9]+', '-', question.lower()).strip('-')[:50]}"
    (folder / f"{name}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    (folder / f"{name}.md").write_text(markdown(result), encoding="utf-8")
    web = folder / f"{name}.html"
    web.write_text(page(result), encoding="utf-8")
    print(f"Log: logs/{name}.md\nWeb page: logs/{name}.html")
    if options.open:
        webbrowser.open(web.resolve().as_uri())
