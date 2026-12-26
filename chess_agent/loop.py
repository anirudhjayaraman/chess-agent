"""The agent: ask the LLM, run the tools it picks, send everything back, repeat."""

import json
import time
from datetime import datetime, timezone

from .tools import SCHEMAS, Tools

MAX_QUERIES = 12

SYSTEM = """You investigate a chess player's results on Lichess and answer their question.

Decide each step from what the last result showed. If you find a slump or a climb, look at
the openings and conditions in those dates before you explain it.

How to read the numbers:
- score_pct is what the player scored. expected_pct is what the ratings predict against those
  opponents. Judge results by the gap, never by the win rate alone.
- "could be luck" and "too few games to judge" mean you have no evidence of a real strength or
  weakness. Say so plainly and do not build advice on it.
- How games ended has no luck check, so report it as a count, not as a proven weakness.
- Several breakdowns of the same games are not separate evidence. A result that stands out in
  only one of many is weak.
- If you chose dates because the rating rose or fell then, the gap for those dates is bound to
  look large. Do not call it close to proof.
- These numbers show where results differ, not why. You have not seen any moves.

Use only numbers returned by the tools. Before saying a rating was steady, check the highest
and lowest values too. The reader may not be the player, so name the player unless the
question says "I" or "my". Use "they", never "he" or "she". The reader cannot call your tools, so never tell them to. When you have enough, answer without calling a tool:
under 200 words, plain language, starting with the direct answer, and ending with one thing
to work on or to check next. If the evidence does not support a cause, say that."""


class AgentError(Exception):
    pass


def run(client, model, question, tools=None, show=print):
    tools = tools or Tools()
    history = [{"role": "user", "content": question}]
    tokens = {"input": 0, "output": 0}
    steps, answer, started = [], None, time.time()
    show(f"\nQUESTION  {question}")

    for number in range(1, MAX_QUERIES + 1):
        show(f"\n--- LLM query {number} (sending {len(history)} messages) ---")
        reply = client.messages.create(
            model=model, max_tokens=16000, system=SYSTEM, tools=SCHEMAS, messages=history,
        )
        tokens["input"] += reply.usage.input_tokens
        tokens["output"] += reply.usage.output_tokens
        # The whole reply goes back unchanged, so the LLM sees every past step.
        history.append({"role": "assistant", "content": reply.content})

        if reply.stop_reason == "end_turn":
            answer = "".join(b.text for b in reply.content if b.type == "text").strip()
            break
        if reply.stop_reason != "tool_use":
            raise AgentError(f"The LLM stopped early: {reply.stop_reason}")

        results = []
        for block in reply.content:
            if block.type != "tool_use":
                continue
            result = tools.call(block.name, block.input)
            steps.append({"query": number, "tool": block.name, "args": block.input, "result": result})
            show_step(show, block, result)
            results.append({
                "type": "tool_result", "tool_use_id": block.id,
                "content": json.dumps(result), "is_error": "error" in result,
            })
        history.append({"role": "user", "content": results})

    show(f"\nANSWER\n{answer or f'No answer: stopped after {MAX_QUERIES} queries.'}")
    return {
        "question": question, "model": model,
        "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "answer": answer, "llm_queries": number, "tokens": tokens,
        "seconds": round(time.time() - started, 1),
        "steps": steps, "system": SYSTEM, "history": [_plain(m) for m in history],
    }


def show_step(show, block, result):
    args = block.input if isinstance(block.input, dict) else {}
    show(f"WHY     {args.get('why', '')}")
    show(f"CALL    {block.name}({', '.join(f'{k}={v!r}' for k, v in args.items() if k != 'why')})")
    lists = {k: v for k, v in result.items() if isinstance(v, list)}
    rest = {k: v for k, v in result.items() if k not in lists}
    show(f"RESULT  {json.dumps(rest) if rest else ''}")
    for rows in lists.values():
        for row in rows:
            show(f"        {json.dumps(row)}")


def _plain(message):
    content = message["content"]
    if isinstance(content, list):
        content = [b if isinstance(b, dict) else b.model_dump(mode="json", exclude_none=True) for b in content]
    return {**message, "content": content}
