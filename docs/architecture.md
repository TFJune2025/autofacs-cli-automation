# AutoFACS CLI / Automation Architecture

[← Back to README](../README.md) · [Docs index](README.md) · [Workflow patterns](example-workflows.md) · [Prompt library](prompt-library.md) · [Public-facing boundaries](public-safe-boundaries.md)

**AutoFACS CLI Automation** is the control-plane layer behind the broader AutoFACS effort. Its job is not to replace the CV/ML system itself, but to govern how sensitive engineering work around that system gets executed.

In practice, that means this layer sits between:

- the **domain system** — data, curation, training, evaluation, and inference logic
- the **operator or CLI agent** — Gemini CLI sessions performing audit, implementation, refactor, or ops work
- the **state and storage surfaces** — manifests, DVC boundaries, logs, and environment-dependent resources

The architecture prioritizes **safety, auditability, predictability, bounded scope, and non-destructive execution**.

## 1. High-level model

```mermaid
graph TD;
    A[CV / ML Workflows] --> B[Prompt Templates];
    B --> C[Gemini CLI Session];
    C --> D[Protocol Gate];
    D --> E[Named-File Scope];
    E --> F[Execution or Audit];
    F --> G[Log Proof];
    G --> H[Human Review];
```

The key idea is that the CLI does not operate as a free-form assistant. It operates through a governed session contract, acting as the authoritative interface for CLI-mediated work around the AutoFACS system.

## 2. Architectural layers

### A. Domain layer

This is the broader AutoFACS system: the CV/ML logic, data handling, training lanes, evaluation routines, and inference-facing workflows.

This repository does not attempt to duplicate that domain logic. It documents the operational framework that helps those workflows run safely.

### B. Prompt-governance layer

The prompt-governance layer defines **how** work is allowed to happen.

It includes:

- shared session front matter
- task-class templates
- evidence discipline
- named-file scope
- safe-halt rules
- session-output schema constraints

This is the layer that turns Gemini CLI from a broad conversational agent into a bounded engineering operator.

### B. Execution layer

The execution layer is the actual CLI session.

A session is expected to:

1. acknowledge the governing runtime rules
2. declare its mode and scope
3. stay inside the approved command and file boundary
4. either complete a narrow task or halt safely
5. produce visible proof of what happened

### C. Storage and state layer

This layer covers the operational surfaces that can easily cause automation drift:

- manifests and indexes
- DVC boundaries
- logs and run evidence
- mount-backed or remote-dependent resources
- environment-specific configuration

Several recurring design ideas live here:

- **remote-as-fixed access** — fragile or mount-backed storage should be accessed through manifests, exact known paths, or narrow verifier surfaces rather than recursive discovery
- **state awareness** — the control plane should reconcile declared state and observed state rather than relying on memory or optimistic assumptions
- **environment-aware execution** — runtime behavior can be constrained by backend, platform, or hardware profile requirements when the task depends on them

The automation framework treats these as explicit boundaries rather than invisible implementation detail.

## 3. Why task-class templates exist

The prompt artifacts show an evolution away from a single large “do everything” prompt and toward a small governed library of task-specific templates.

That shift solves several recurring problems:

- mixed-mode sessions that blur diagnosis and implementation
- overly broad search behavior
- agent drift into unrelated fixes
- weak evidence standards
- output bloat that hides what actually changed

The public-facing summary is simple: **different task classes should have different permissions, output rules, and evidence thresholds**.

## 4. Supported task classes

The current public-facing task classes are:

- **Audit / evidence** — inspect and report facts only
- **Corrective documentation / tracker** — fix overstated wording or certainty claims
- **Implementation** — make a narrow change after evidence is established
- **Refactor** — improve structure without changing behavior
- **Governance probe** — verify that the runtime is actually using the intended governance surfaces

These are described in more detail in the [Prompt library](prompt-library.md).

## 5. Control principles

Several principles appear repeatedly across the prompt system and workflow docs:

### Single-mode execution
A session should do one kind of work at a time.

### Named-file scope
If the relevant files are already known, broad discovery is treated as a liability rather than a convenience.

### Diagnosis/implementation separation
Evidence gathering and file mutation are separate jobs unless explicitly combined.

### Evidence-first claims
The framework prefers “proven / inferred / unvalidated” style thinking over confident narrative guesses.

### Non-destructive history
Git and archived artifacts preserve change history; the workflow does not normalize casual deletion.

## 6. Human review and evidence

This system is designed around the idea that automation should be inspectable.

That leads to several recurring requirements:

- visible session logs
- explicit verification steps
- human review for meaningful changes
- narrow, reviewable diffs rather than sprawling edits
- Git-draft style review instead of silent code mutation
- unresolved items staying open when validation is incomplete

In practice, this means the control plane is not judged only by whether it changed a file. It is judged by whether it left behind a reviewable, evidence-backed trail of what was done and what remains unproven.

## 7. How to read the rest of this documentation

Use the rest of the docs as a connected set:

- read [Workflow patterns](example-workflows.md) for concrete execution examples
- read [Prompt library](prompt-library.md) for the public-safe prompt artifact map
- read [Prompt evolution and governance](prompt-evolution.md) for the design logic behind the prompt system
- read [Public-facing boundaries](public-safe-boundaries.md) for what is intentionally abstracted in this repo
- go back to the [root README](../README.md) for the repo-level overview