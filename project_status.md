# PROJECT STATUS

This document tracks the implementation status of macai.

Unlike a roadmap, every item here should be independently completable and independently reviewable.

---

Legend

```
[ ] Not Started
[-] In Progress
[x] Complete
[!] Blocked
```

---

# Current Release

Target

v0.1.0

Current focus

Documentation foundation and architecture stabilisation.

---

# Documentation

## Repository

[x] Rewrite README

[ ] Requirements document

[ ] Architecture document

[ ] Design philosophy

[ ] Competitor analysis

[ ] Installation guide

[ ] Developer guide

---

# CLI

[x] Shell mode

[x] Python mode

[x] JavaScript mode

[x] Reason mode

[x] Interactive chat

[ ] Configuration system

[ ] Profiles

[ ] Shell completion

---

# Model Routing

[x] Static routing

[x] Complexity detection

[x] Fast model selection

[ ] Dynamic context budgets

[ ] Adaptive routing

[ ] Latency-aware routing

[ ] Cost-aware routing

[ ] Quality benchmarking

---

# Context Compilation

[x] Working directory

[x] Git branch

[x] Git status

[x] Python detection

[x] Node detection

[x] Markdown memory

[ ] Repository compiler

[ ] Repository map

[ ] Dependency graph

[ ] Symbol extraction

[ ] Context ranking

[ ] Context compression

---

# Prompt System

[x] Embedded prompts

[ ] External prompt files

[ ] Prompt inheritance

[ ] Prompt testing

[ ] Prompt versioning

---

# Memory

[x] Markdown memory

[ ] Retrieval

[ ] Search

[ ] Summarisation

[ ] Memory ranking

[ ] Memory expiration

---

# Safety

[x] Dangerous command detection

[ ] Dry-run mode

[ ] Command explanation

[ ] Command validation

[ ] Rollback support

---

# Observability

[x] Runtime statistics

[x] Token statistics

[x] Context usage

[x] Load time

[x] Throughput

[ ] Historical analytics

[ ] Performance dashboard

---

# Providers

[x] Ollama

[ ] OpenAI-compatible APIs

[ ] LM Studio

[ ] llama.cpp

[ ] vLLM

---

# Packaging

[ ] uv

[ ] pip

[ ] Homebrew

[ ] Standalone binary

[ ] Docker

---

# Testing

[ ] Unit tests

[ ] Integration tests

[ ] Prompt regression tests

[ ] Benchmark suite

[ ] Routing evaluation

---

# Documentation Milestones

## POC

Goal

Prove hardware-aware local routing.

Exit Criteria

- Stable CLI
- Automatic routing
- Context detection

Status

[-]

---

## MVP

Goal

Daily-driver local AI assistant.

Deliverables

- Repository compiler
- Prompt system
- Configuration
- Installation
- Tests

Status

[ ]

---

## Phase 1

Goal

Professional developer tool.

Deliverables

- Provider abstraction
- Plugin architecture
- Repository intelligence
- Improved telemetry

Status

[ ]

---

## Phase 2

Goal

Context Operating System.

Deliverables

- Knowledge Compiler
- Context Compiler
- Memory Compiler
- Incremental context generation

Status

[ ]

---

## Phase 3

Goal

Distributed local AI.

Deliverables

- Multi-machine orchestration
- GPU delegation
- Raspberry Pi workers
- Remote execution

Status

[ ]

---

# Design Rules

Every task should:

- affect one subsystem
- be independently reviewable
- be independently testable
- be independently reversible
- preferably complete within two hours

Large features should always be decomposed into atomic tasks before implementation.