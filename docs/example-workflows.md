# AutoFACS Framework: Operational Workflow Patterns

[← Back to README](../README.md) · [Docs index](README.md) · [Architecture](architecture.md) · [Public-facing boundaries](public-safe-boundaries.md)

The workflow patterns below show how **AutoFACS CLI Automation** applies mode discipline, bounded execution, storage safety, and evidence-first review to real technical work. These are not generic "AI agent" sketches; they are examples of how a governed Gemini CLI workflow can support CV/ML operations without drifting across unsafe boundaries.

## 1. Audit and research workflow

**Context:** Investigating system state, doctrine, or storage truth without introducing side effects.

### Typical use cases

- audit which files are actually DVC-tracked
- verify whether a prior scheduler diagnosis is supported by evidence
- compare tracker wording against the doctrinal source of truth
- inspect a logic rule before proposing a change

### Standard pattern

1. start in **audit / evidence** mode
2. establish the exact files or reports in scope
3. inspect only the relevant artifacts
4. avoid mutation, cleanup, staging, or deletion
5. end with visible log proof or evidence summary

### Why it matters

This pattern prevents a common failure mode in automation projects: investigation silently turning into implementation.

## 2. Corrective documentation workflow

**Context:** Fixing overstated wording or certainty drift in docs and trackers without turning the session into new engineering work.

### Typical use cases

- downgrade a “confirmed” root-cause statement to a hypothesis
- add a historical correction note to a tracker entry
- correct public documentation so it matches the available evidence

### Standard pattern

1. confirm the task is in **corrective documentation / tracker** mode
2. inspect the named evidence surfaces first
3. make only the wording change required
4. preserve append-only history where applicable
5. leave unresolved claims explicitly unproven if evidence is incomplete

### Why it matters

Documentation cleanup is safer and more credible when it is treated as its own job rather than hidden inside broader implementation work.

## 3. Bounded implementation workflow

**Context:** Applying a targeted change to a known file or a small group of files.

### Typical use cases

- update a manifest-refresh script
- harden a verification surface
- revise a README or architecture document to reflect real system behavior
- patch a specific logic path after confirming the current implementation

### Standard pattern

1. confirm the task is in **implementation** mode
2. read the target file in full before editing
3. keep scope limited to the named files
4. make a surgical change rather than a broad rewrite unless a rewrite is explicitly justified
5. run immediate self-checks
6. prepare the result for human review

### Why it matters

This pattern preserves local context, reduces accidental drift, and makes the resulting diff easier to review.

## 4. Narrow refactor workflow

**Context:** Improving a code surface without changing external behavior.

### Typical use cases

- reorganize a small function or helper block
- reduce duplication in a narrow module
- improve readability while keeping behavior stable

### Standard pattern

1. confirm the task is in **refactor** mode
2. define the exact behavior-preservation boundary
3. restrict work to the named code surface
4. avoid doctrine, scheduler, or tracker drift unless explicitly part of the target
5. verify that the external behavior remains unchanged

### Why it matters

Refactors become safer when they are clearly separated from feature work and documentation correction.

## 5. Remote-resource workflow

**Context:** Interacting with mount-backed or remote-dependent resources safely.

### Typical use cases

- refresh a local manifest that represents remote storage state
- verify whether a remote-dependent automation loop is healthy
- inspect storage boundaries without recursively exploring the backing mount

### Standard pattern

1. perform a connectivity or readiness check first
2. use a local manifest or exact known path instead of recursive discovery
3. explicitly prune fragile resource boundaries from broad search operations
4. keep the operation narrow and measurable
5. record evidence of what was actually checked or updated

### Why it matters

This pattern reduces hangs, non-responsiveness, and false conclusions caused by treating fragile storage like an ordinary local directory tree.

## 6. Governance-probe workflow

**Context:** Checking whether the runtime is actually using the intended governance surfaces.

### Typical use cases

- verify that updated session front matter is present
- confirm that active audit templates align with the intended governance model
- detect whether the runtime is mixing legacy and updated governance surfaces

### Standard pattern

1. keep the probe narrow and read-only
2. inspect only the explicitly named governance surfaces
3. compare what is expected against what is actually present
4. classify the state as updated, stale, or mixed
5. halt without implementation when the governance surface is not validated

### Why it matters

A prompt system is only useful if the runtime is actually loading the intended version.

## 7. Operational integrity workflow

**Context:** Running scheduled or repeatable checks that help the control plane stay honest.

### Typical use cases

- verify control-plane files are present
- check whether a manifest refresh also propagates to DVC state
- confirm that recent runs produced the expected logs or freshness signals
- identify overstated completion claims

### Standard pattern

1. reconcile the observed state against the declared state
2. run a narrow compliance or verifier surface
3. collect evidence rather than narrative claims alone
4. summarize anomalies for human review
5. leave unresolved items explicitly open if validation is incomplete

### Why it matters

Automation becomes much more trustworthy when it can detect its own gaps instead of hiding them behind optimistic status language.

## 8. Non-destructive lifecycle workflow

**Context:** Replacing, deprecating, or reorganizing project artifacts over time.

### Typical use cases

- move legacy scripts out of the active lane
- archive older training artifacts while preserving traceability
- update documentation and indexes after a file move

### Standard pattern

1. verify what still depends on the old artifact
2. move deprecated files to an archive-style location rather than deleting them
3. update manifests, indexes, or docs to reflect the new state
4. preserve history in Git and session logs

### Why it matters

This pattern supports forensic traceability and makes it easier to understand how the system evolved.

## See also

- [Architecture](architecture.md)
- [Prompt library](prompt-library.md)
- [Prompt evolution and governance](prompt-evolution.md)
- [Public-facing boundaries](public-safe-boundaries.md)
- [Root README](../README.md)