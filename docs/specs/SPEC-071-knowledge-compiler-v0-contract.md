# SPEC-071 — Knowledge Compiler v0 Contract

Status: Draft
Depends on: SPEC-070
Stage: Implementation Contract

## Purpose

Define the smallest useful Knowledge Compiler that can be implemented, tested, and committed without expanding the kernel architecture.

## v0 Scope

The v0 compiler reads canonical project files and emits deterministic continuation artifacts.

It must not use an LLM.

It must not infer architecture.

It must not modify source files.

It must only read repository state and write generated context outputs.

## Inputs

Canonical inputs:

- docs/specs/
- context/snapshots/
- README.md if present
- git metadata
- source tree listing

Ignored inputs:

- generated compiler outputs
- temporary files
- editor swap files
- cache directories
- virtual environments
- model files
- runtime state under ~/.local-ai unless explicitly mounted as input

## Outputs

Generated outputs:

- context/generated/PROJECT_STATE.md
- context/generated/NEXT_ACTIONS.md
- context/generated/LLM_BOOTSTRAP.md
- context/generated/MANIFEST.json

All generated outputs are disposable.

## Determinism Requirements

Given the same repository state, the compiler must produce byte-identical outputs.

Required rules:

- sort paths lexicographically
- sort specs by spec ID
- normalize timestamps or exclude them from deterministic files
- include hashes in MANIFEST.json
- never depend on filesystem traversal order

## Collector Contract

Each collector returns structured facts.

Collectors must not write files.

Required v0 collectors:

- SpecCollector
- SnapshotCollector
- GitCollector
- SourceTreeCollector

## Reducer Contract

Reducers transform facts into compact project state.

Reducers must be pure functions.

Required v0 reducers:

- canonical spec index
- latest snapshot selector
- next action extractor
- project metadata reducer

## Emitter Contract

Emitters write generated artifacts.

Emitters must receive reduced state, not raw repository scans.

Required v0 emitters:

- ProjectStateEmitter
- NextActionsEmitter
- LlmBootstrapEmitter
- ManifestEmitter

## CLI Contract

Command:

```bash
macai compile-context
