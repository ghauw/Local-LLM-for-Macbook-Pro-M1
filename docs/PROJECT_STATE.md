# Project State

Project: Local AI Operating System
Repo: https://github.com/ghauw/Local-LLM-for-Macbook-Pro-M1
Local deployment: ~/.local-ai
Branch: review

Current architecture:
- macai CLI exists and works.
- kernel package exists.
- config/models.yaml exists.
- router returns ExecutionPlan.
- Event domain object exists.
- Daily telemetry collector exists.
- mac-tiny/mac-small/mac-medium Ollama wrappers exist.

Operating principle:
- Repo stores specs, code, tests, docs.
- ~/.local-ai stores local deployment state.
- Volatile files are ignored.
