# Open Mobile — Roadmap

The roadmap tracks delivery stages and the next actionable step. Architecture decisions live in [ARCHITECTURE.md](ARCHITECTURE.md); individual tasks live in [BACKLOG.md](BACKLOG.md).

## Current checkpoint

- Foundation Decisions: complete (6/6 accepted).
- Next stage: Technical Discovery.
- Product code and engineering harness: not implemented.
- Last updated: 2026-12-12.

## Delivery stages

Model experiments cannot replace the [four required reviews](ENGINEERING.md#layered-verification-and-independent-review) without an approved policy change.

| Stage | Scope and exit condition | Status |
| --- | --- | --- |
| Foundation Decisions | Accept MVP scope, licensing, engineering governance, specification-driven development, quality governance and success criteria. | Completed |
| Technical Discovery | Inspect actual Exact and Firebase APIs, native SDKs, toolchains and external module packaging mechanisms. Record evidence, constraints and open questions. | Next |
| Proof of Concept | Validate packaging, registration, integration and distribution of an external native module in Exact on the target platforms. Document failures and feasibility limitations. | Pending |
| Technical Architecture | Refine module boundaries, contracts, packaging and verification design using discovery and PoC evidence. Obtain required architectural approvals. | Pending |
| Engineering Harness | Implement the [GitHub Actions harness](ENGINEERING.md#mvp-harness-implementation) with reproducible checks, independent PR review, GitHub threads for fixes, JSON reports for automated checks, protected gates and baseline evaluations (OM-019, OM-021). | Pending |
| MVP Implementation | Deliver approved Firebase P0 modules and applicable recipes, examples, skills, tests and compatibility records. Track P1 extensions separately according to the approved MVP scope. | Pending |
| Product Validation | Verify the applicable Definition of Done, compatibility, security, clean installation, Agent Evals and benchmark results. Resolve blocking findings. | Pending |
| Public Release | Complete release gates, licensing and discovery requirements, obtain human approval, publish and verify the actual artifacts. | Pending |
| Continuous Improvement | Monitor upstream changes, maintain compatibility, prepare reviewed fixes and improve the product and harness from measured outcomes (OM-020). Start maintenance incrementally as modules become available. | Ongoing after release |

## Resume here

Start Technical Discovery with the [external native module question in Exact](ARCHITECTURE.md#open-questions). Inspect packaging, registration, integration and distribution on the target platforms. Verify the actual APIs, toolchains and platform constraints. Before the proof of concept, record sources, versions, unresolved questions and what the experiment must demonstrate.

Use the [task map](../AGENTS.md#task-map), [framework strategy](ARCHITECTURE.md#framework-strategy) and [verification standard](ENGINEERING.md#verification-standard). Do not treat illustrative APIs or packaging designs as verified. Do not start production implementation or introduce speculative infrastructure before the relevant evidence and approvals.

## Maintaining the roadmap

Refer to stages by name and tasks by their stable IDs. Update the checkpoint, stage status and next action after each completed stage or material blocker. Link to evidence and tasks rather than duplicating their contents. Mark stages complete only after applicable verification and review. The stages express dependency order; discovery, verification and harness improvements may iterate as evidence warrants. No delivery dates are committed.
