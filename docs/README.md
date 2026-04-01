# AutoFACS CLI Automation Docs Index

[← Back to README](../README.md)

This folder is the documentation set for the public-facing **AutoFACS CLI Automation** repository. Read it as a connected package:

1. [Architecture](architecture.md) — what the control plane is and how it is structured
2. [Workflow patterns](example-workflows.md) — how audit, implementation, refactor, corrective-doc, governance-probe, and storage-safe work are carried out
3. [Prompt library](prompt-library.md) — the public-facing map of the Gemini CLI prompt artifacts
4. [Prompt evolution and governance](prompt-evolution.md) — why the prompt system moved away from a monolithic prompt
5. [Public-facing boundaries](public-safe-boundaries.md) — what the repo explains directly and what it deliberately abstracts
6. [Example configuration](../examples/example_config.py) — a code example that matches the documented execution model

## Recommended reading order

- Start with the [root README](../README.md) for the project-level overview.
- Continue to [Architecture](architecture.md) for the system model.
- Use [Prompt library](prompt-library.md) and [Prompt evolution and governance](prompt-evolution.md) to understand the CLI design.
- Use [Workflow patterns](example-workflows.md) for concrete examples.
- Finish with [Public-facing boundaries](public-safe-boundaries.md) to understand what is intentionally abstracted in this repo.

## Why this index exists

Without an index, even small repositories can feel fragmented. This page makes the docs easier to browse as a coherent set instead of a loose collection of markdown files.