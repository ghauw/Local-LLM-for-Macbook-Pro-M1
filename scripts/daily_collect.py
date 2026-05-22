#!/usr/bin/env python3
import json, statistics, time
from pathlib import Path
from collections import Counter, defaultdict

BASE = Path.home() / ".local-ai"
CACHE = BASE / "cache"
REPORTS = BASE / "reports" / "daily"
STRUCT = CACHE / "structured"
SESSION = BASE / "sessions" / "current.md"

REPORTS.mkdir(parents=True, exist_ok=True)
STRUCT.mkdir(parents=True, exist_ok=True)

runs_path = CACHE / "macai_runs.jsonl"
today = time.strftime("%Y-%m-%d")

rows = []
if runs_path.exists():
    for line in runs_path.read_text().splitlines():
        try:
            rows.append(json.loads(line))
        except Exception:
            pass

by_model = defaultdict(list)
for r in rows:
    by_model[r.get("model", "unknown")].append(r)

summary = {
    "date": today,
    "total_runs": len(rows),
    "models": {},
    "session_chars": len(SESSION.read_text()) if SESSION.exists() else 0,
}

for model, xs in by_model.items():
    total_s = [float(x.get("total_s", 0) or 0) for x in xs]
    tok_s = [float(x.get("tok_s", 0) or 0) for x in xs]
    prompt = [int(x.get("prompt_tokens", 0) or 0) for x in xs]
    output = [int(x.get("output_tokens", 0) or 0) for x in xs]
    summary["models"][model] = {
        "runs": len(xs),
        "avg_total_s": round(statistics.mean(total_s), 3) if total_s else 0,
        "avg_tok_s": round(statistics.mean(tok_s), 3) if tok_s else 0,
        "avg_prompt_tokens": round(statistics.mean(prompt), 1) if prompt else 0,
        "avg_output_tokens": round(statistics.mean(output), 1) if output else 0,
    }

STRUCT.joinpath(f"daily_{today}.json").write_text(json.dumps(summary, indent=2))

md = [f"# macai daily report: {today}", "", f"- total_runs: {summary['total_runs']}", f"- session_chars: {summary['session_chars']}", "", "## by model"]
for model, m in summary["models"].items():
    md += [
        f"### {model}",
        f"- runs: {m['runs']}",
        f"- avg_total_s: {m['avg_total_s']}",
        f"- avg_tok_s: {m['avg_tok_s']}",
        f"- avg_prompt_tokens: {m['avg_prompt_tokens']}",
        f"- avg_output_tokens: {m['avg_output_tokens']}",
        "",
    ]

REPORTS.joinpath(f"{today}.md").write_text("\n".join(md))
print(REPORTS / f"{today}.md")
