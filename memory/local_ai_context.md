# Local AI Context

User machine:
- MacBookPro18,3
- Apple M1 Pro, 8 cores, 16 GB RAM
- macOS 15.7.3
- Shell: zsh 5.9
- Homebrew: /opt/homebrew/bin/brew
- Ollama 0.24.0

User preferences:
- Terminal-first workflow.
- One copy-paste command at a time.
- No essays.
- For shell tasks: one safe command first, then one terse reason.
- P0 macOS zsh/bash, P1 Python, P2 JS/Node.

Models:
- mac-tiny = qwen2.5-coder:1.5b
- mac-small = qwen2.5-coder:3b
- mac-medium = qwen2.5-coder:7b
- reasoner target = qwen3:4b-thinking

macOS command rules:
- Prefer lsof, ps, launchctl, brew, xattr, chmod, codesign, spctl, open, pbcopy, pbpaste.
- Avoid Linux-only commands unless explicitly asked: apt, systemctl, ss, netstat -tuln, service, yum.
- Known correction: for port 4002 listener check on macOS, use:
  sudo lsof -nP -iTCP:4002 -sTCP:LISTEN

Python env rules:
- Before Python execution/install commands, check cwd for .venv, venv, env, .env.
- If local env exists, prefer its interpreter.
- If no local env exists, ask user to point to interpreter.
- Use system Python only if user says --system-python, --system, or asks for fallback.
- Prefer python -m pip over pip.
- Never assume active venv belongs to target project unless cwd confirms it.

JS/Node env rules:
- Before npm/node commands, check cwd for package.json.
- If node_modules exists, inspect before reinstalling.
- If node/npm missing, ask before installing Node.
- Avoid global npm installs unless explicitly needed.

Current known issue pattern:
- Port 4002 local Phoenix app.
- macOS quarantine/provenance may block binaries after tar extraction.
- Some copied app paths reference /Users/kirandev and need /Users/sayan replacement.

Session memory rules:
- Use ~/.local-ai/sessions/current.md as short-term task memory.
- Keep only compact summaries, command outputs, decisions, corrections.
- Do not inject raw huge logs unless user asks.
- For long tasks: reason -> command -> observe -> summarize -> next step.
- Storage-backed memory must be explicitly read/injected by macai.
