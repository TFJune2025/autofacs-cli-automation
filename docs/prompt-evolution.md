# Prompt Evolution and Governance

[← Back to README](../README.md) · [Docs index](README.md) · [Prompt library](prompt-library.md) · [Architecture](architecture.md)

The uploaded prompt artifacts show a transition from a **monolithic historical prompt** to a **task-class prompt library**.

That evolution is one of the most interesting engineering parts of this repository, because it reflects an attempt to move from general-purpose prompting toward a more reliable operating model for Gemini CLI.

## 1. Earlier pattern: one large prompt

The historical prompt archive shows a broad, highly structured “mega prompt” that tried to carry the entire session contract in one file.

That approach had strengths:

- a strong protocol identity
- explicit safety language
- detailed logging and verification requirements
- clear emphasis on non-destructive, mount-safe behavior

But it also has an obvious scaling problem: when one prompt tries to govern every class of work, sessions are more likely to drift, bloat, or blend incompatible responsibilities.

## 2. Newer pattern: split by task class

The newer prompt set takes a different approach.

Instead of one giant prompt, it separates the workflow into smaller, reusable artifacts:

- shared front matter for all sessions
- task-specific prompts for audit, documentation correction, implementation, and refactor work
- governance-probe patterns for checking whether the runtime is using updated governance surfaces
- checklists and support materials for consistency

This is a more software-like design: responsibilities are split instead of stacked into one file.

## 3. Design improvements visible in the newer prompt set

Several improvements are visible across the uploaded prompt templates.

### Narrower permissions
Different task classes have different allowed actions.

### Stronger no-mixed-mode behavior
The prompt set repeatedly emphasizes that audit and implementation should not be blended casually.

### Better output control
Each task class limits its required output to the sections relevant for that job.

### More explicit uncertainty handling
The prompt system encourages the runtime to distinguish proof, inference, and unknowns instead of narrating certainty too early.

### Safer governance checks
The governance-probe pattern acknowledges a subtle but important problem: a prompt library is only useful if the runtime is actually loading the updated governance surfaces.

## 4. What is public-safe to say about the prompt work

From the uploaded artifacts, it is fair to say publicly that significant work went into:

- converting a monolithic prompt into a reusable library
- defining task classes with different command budgets and output rules
- creating shared front matter for all sessions
- adding checklist-driven discipline for audit work
- tightening evidence standards and safe-halt behavior
- building a governance-check pattern to detect stale or mixed prompt surfaces

That is a meaningful engineering subsystem in its own right.

## 5. Why this belongs in the repo narrative

For portfolio purposes, the prompt library is not just auxiliary documentation. It is part of the project architecture.

It shows that the CLI layer was treated as a real engineering surface:

- designed
- iterated
- decomposed
- constrained
- audited

That is stronger than simply saying the project “uses prompts.”

## See also

- [Prompt library](prompt-library.md)
- [Architecture](architecture.md)
- [Workflow patterns](example-workflows.md)
- [Public-facing boundaries](public-safe-boundaries.md)
