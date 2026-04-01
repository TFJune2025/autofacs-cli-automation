# AutoFACS Public-Facing Operational Boundaries

[← Back to README](../README.md) · [Docs index](README.md) · [Architecture](architecture.md) · [Workflow patterns](example-workflows.md)

This repository documents the public-facing architecture, execution model, and workflow discipline behind **AutoFACS CLI Automation**. It is intended to explain how the system works without publishing private datasets, credentials, internal infrastructure details, or non-public model artifacts.


The goal is clarity, not obscurity: visitors should be able to understand how the automation framework works, what problems it solves, and what kinds of safeguards it uses.

## 1. What is intentionally shared

This repository is meant to share:

- the control-plane design
- mode-based workflow discipline
- manifest-driven resource handling patterns
- evidence and logging standards
- non-destructive workflow principles
- examples of how Gemini CLI can be constrained for real operational work

## 2. What is intentionally abstracted

Some details are abstracted because they are private, environment-specific, or not appropriate for a public repo.

### Remote resources

The project may interact with synchronized storage, mount-backed resources, or large data surfaces. Public docs describe the **pattern** for safe interaction rather than exposing internal mount layouts, folder IDs, or operational path details.

That means this repository describes ideas such as:

- verify connectivity before remote-dependent work
- use manifests or indexes as the source of truth
- avoid recursive discovery on fragile storage boundaries
- restrict operations to exact or pre-verified paths when possible

### Internal logic and model artifacts

This repository does not publish:

- private datasets
- model weights or checkpoints
- internal storage topology
- credentials or auth material
- private runbooks or sensitive governance text
- exact internal runtime sentinels or repo-specific protocol challenge strings

Where necessary, internal implementation details are summarized at the category level rather than reproduced verbatim.

### Prompt-governance internals

The public docs can explain the structure of the prompt system without exposing every private runtime invariant.

That means this repository can safely describe:

- shared front matter for all sessions
- task-class prompt templates
- safe-halt and no-mixed-mode rules
- evidence-first workflow design
- governance-probe patterns that check whether the runtime is using updated governance surfaces

But it does not need to publish:

- private source-of-truth file layouts
- exact sentinel strings
- internal operational challenge-response text
- private prompt fragments that are only meaningful inside the original repo

## 3. What is not abstracted away

This documentation should still remain concrete about the operating model.

Examples of details that are appropriate to describe publicly include:

- that the framework uses audit, implementation, and ops modes
- that logs are required before a session is considered complete
- that storage boundaries are treated as operational constraints
- that automation is expected to be non-destructive and Git-aware
- that human review remains part of important state changes

## 4. Logging and evidence boundaries

The repository can document the **log-proof pattern** without exposing private log contents.

Publicly shareable ideas include:

- every session should have a unique timestamped log
- logs should show what was done, why it was done, and what files were touched
- completion claims should be evidence-backed rather than purely narrative
- validation gaps should remain open when proof is incomplete

## 5. Why these boundaries help

These boundaries are not meant to make the project vague. They make it possible to publish the engineering ideas without publishing the parts that should stay private.

That keeps the repo useful as:

- a portfolio artifact
- a public architecture reference
- a prompt-governance case study
- a documentation layer for the automation track


## See also

- [Architecture](architecture.md)
- [Workflow patterns](example-workflows.md)
- [Prompt library](prompt-library.md)
- [Prompt evolution and governance](prompt-evolution.md)
- [Root README](../README.md)