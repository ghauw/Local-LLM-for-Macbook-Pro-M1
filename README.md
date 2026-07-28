# macai

> Terminal-native AI for software engineers. Hardware-aware, context-aware, local-first.

macai is an opinionated CLI built around Ollama that automatically chooses the smallest capable local model for a task, augments it with relevant machine and project context, and produces concise, executable answers.

Unlike generic chat interfaces, macai is designed around how developers actually work in a terminal.

Current focus:

- Apple Silicon
- Ollama
- Local-first AI
- Safe shell execution
- Repository-aware development
- Context compilation

---

# Why?

Current local LLM workflows are surprisingly manual.

Developers constantly have to decide:

- Which model should I use?
- Does this project have a virtual environment?
- Is this Python or Node?
- What branch am I on?
- What files matter?
- Which command is actually safe on macOS?

macai aims to remove those decisions.

Given a task, it should automatically:

1. Understand the repository.
2. Detect the execution environment.
3. Select the cheapest model capable of solving the problem.
4. Compile only the relevant context.
5. Return a safe, minimal answer.

The long-term vision is to become a local AI operating layer rather than another chatbot.

---

# Current Features

## Intelligent routing

- Automatic model selection
- Fast vs complex task routing
- Hardware-aware execution

## Context awareness

- Current working directory
- Git branch
- Git status
- Python environment detection
- Node project detection
- Long-term markdown memory

## Task modes

- Shell
- Python
- JavaScript
- Reasoning
- Interactive chat

## Safety

- Dangerous command detection
- macOS-first command generation
- Minimal executable output

## Observability

- Runtime statistics
- Token usage
- Context usage
- Load time
- Generation speed

---

# Example

```bash
macai sh "kill process on port 4002"

macai py "why is this traceback happening"

macai js "debug this npm install"

macai reason "explain why this architecture is failing"

macai chat
```

---

# Design Principles

macai intentionally optimises for:

- local-first
- deterministic behaviour
- minimal latency
- smallest capable model
- reproducible prompts
- inspectable context
- composable architecture

Everything should remain understandable by a single engineer.

---

# Roadmap

Current development priorities are tracked in:

**PROJECT_STATUS.md**

Major milestones include:

- Repository context compiler
- Prompt pattern system
- Provider abstraction
- Knowledge Compiler
- Persistent memory
- Plugin architecture
- Multi-machine execution
- Distributed local inference

---

# Philosophy

macai is intentionally opinionated.

Instead of exposing hundreds of options, it attempts to make good decisions automatically using:

- repository state
- machine capabilities
- execution history
- task complexity
- user intent

The goal is to think less about the model and more about solving the problem.

---

# Contributing

The architecture is intentionally modular.

Contributions that improve routing, context compilation, safety, testing, performance or documentation are welcome.

---

# Status

Early development.

Interfaces may change rapidly until the first stable release.

See `PROJECT_STATUS.md` for current implementation progress.

---

# License

To be added.