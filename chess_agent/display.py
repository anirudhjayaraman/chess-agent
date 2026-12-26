"""Formats each step as Markdown, for the terminal (Rich) and for a web page.

Tables leave out a few fields to fit the screen. The .md and .json logs keep everything.
"""

import json
from html import escape

from markdown_it import MarkdownIt
from rich.console import Console
from rich.markdown import Markdown

HIDDEN = {"avg_opponent", "change"}
STYLE = """body{font:16px/1.55 system-ui,sans-serif;max-width:1000px;margin:2rem auto;padding:0 1rem;
color:#1f2328;background:#fff}h2{margin-top:2.5rem;padding-bottom:.3rem;border-bottom:1px solid #d1d9e0}
table{border-collapse:collapse;display:block;overflow-x:auto;font-size:13px;margin:1rem 0;white-space:nowrap}h1{line-height:1.25}
th,td{border:1px solid #d1d9e0;padding:.35rem .6rem;text-align:left}th{background:#f6f8fa}
code{background:#eff1f3;padding:.15rem .35rem;border-radius:4px;overflow-wrap:anywhere}
@media(prefers-color-scheme:dark){body{color:#e6edf3;background:#0d1117}th,code{background:#1c2128}
h2,th,td{border-color:#3d444d}}"""


def show(text):
    """Print Markdown in the terminal."""
    Console().print(Markdown(text), "")


def query(number, messages):
    return f"## LLM query {number} (sending {messages} message{'s' if messages > 1 else ''})"


def step(name, args, result):
    """One tool call: what was called, why, and what came back."""
    args = args if isinstance(args, dict) else {"invalid": args}
    call = ", ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in args.items() if k != "why")
    parts = [f"**CALL** `{name}({call})`", f"**WHY** {args.get('why', '')}", "**RESULT**"]
    if "error" in result:
        return "\n\n".join([*parts, f"**Error:** {result['error']}"])
    single = {k: v for k, v in result.items() if not isinstance(v, (dict, list))}
    if "games" in single:
        parts.append(_table([single]))
    elif single:
        parts.append(_counts(single))
    for key, value in result.items():
        title = key.replace("_", " ").capitalize()
        if isinstance(value, list):
            parts.append(f"*{title}*\n\n{_table(value)}" if value else f"*{title}:* none")
        elif isinstance(value, dict):
            parts.append(f"*{title}*\n\n{_table([value])}" if "games" in value else f"*{title}:* {_counts(value)}")
    return "\n\n".join(parts)


def page(result):
    """The whole run as one web page."""
    parts, last = [f"# {result['question']}"], None
    for item in result["steps"]:
        if item["query"] != last:
            last = item["query"]
            parts.append(query(last, 2 * last - 1))
        parts.append(step(item["tool"], item["args"], item["result"]))
    parts += ["## Answer", result["answer"] or "No answer: step limit reached.",
              f"*{result['model']}, {result['llm_queries']} LLM queries, {result['seconds']} seconds*"]
    # This preset turns raw HTML in the text into plain text, and supports tables.
    body = MarkdownIt("js-default").render("\n\n".join(parts))
    return (f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{escape(result["question"])}</title>'
            f'<meta name="viewport" content="width=device-width"><style>{STYLE}</style><body>{body}</body></html>')


def _counts(values):
    if "from" in values:
        rest = {k: v for k, v in values.items() if k not in ("from", "to")}
        values = {"dates": f"{values['from']} to {values['to']}", **rest}
    return " · ".join(f"{k.replace('_', ' ')} {v}" for k, v in values.items()) or "none"


def _table(rows):
    rows = [_compact(row) for row in rows]
    lines = [list(rows[0]), ["---"] * len(rows[0]), *(row.values() for row in rows)]
    return "\n".join("| " + " | ".join(str(c).replace("|", "/") for c in line) + " |" for line in lines)


def _compact(row):
    """Join related fields, so that a row fits on the screen."""
    row, out = {k: v for k, v in row.items() if k not in HIDDEN}, {}
    if "from" in row:
        out["Dates"] = f"{row.pop('from')} to {row.pop('to')}"
    if "rating_start" in row:
        out["Rating"] = f"{row.pop('rating_start')} → {row.pop('rating_end')}"
        out["Range"] = f"{row.pop('lowest')}–{row.pop('highest')}"
    if "wins" in row:
        row["W/D/L"] = f"{row.pop('wins')}/{row.pop('draws')}/{row.pop('losses')}"
        row["Score"] = f"{row.pop('score_pct')}%"
        row["Expected"] = f"{row.pop('expected_pct')}%"
        row["Gap (needed)"] = f"{row.pop('gap'):+} (±{row.pop('gap_needed')})"
        row["Reading"] = row.pop("reading")
    return {**out, **{k if k[0].isupper() else k.replace("_", " ").capitalize(): v for k, v in row.items()}}
