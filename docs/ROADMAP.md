# Open Mobile — Roadmap

The roadmap tracks delivery stages and the next actionable step. Architecture decisions live in [ARCHITECTURE.md](ARCHITECTURE.md); individual tasks live in [BACKLOG.md](BACKLOG.md).

## Current checkpoint

- Foundation Decisions: complete (6/6 accepted).
- Next technical stage: Technical Discovery.
- Product code and engineering harness: not implemented.

## Delivery stages

In the [planned harness](ENGINEERING.md#mvp-harness-implementation), JSON reports cover automated checks. PR feedback stays in GitHub threads. Experiments cannot replace the four required reviews without an approved policy change.

| Stage | Scope and exit condition | Status |
| --- | --- | --- |
| 1. Foundation Decisions | Accept MVP scope, licensing, engineering governance, specification-driven development, quality governance and success criteria. | Completed |
| 2. Technical Discovery | Inspect actual Exact and Firebase APIs, native SDKs, toolchains and external module packaging mechanisms. Record evidence, constraints and open questions. | Next |
| 3. Proof of Concept | Validate packaging, registration, integration and distribution of an external native module in Exact on the target platforms. Document failures and feasibility limitations. | Pending |
| 4. Technical Architecture | Refine module boundaries, contracts, packaging and verification design using discovery and PoC evidence. Obtain required architectural approvals. | Pending |
| 5. Engineering Harness | Implement the accepted GitHub Actions harness, reproducible checks, independent review, structured JSON reports, protected gates and baseline evaluations. | Pending |
| 6. MVP Implementation | Deliver approved Firebase P0 modules and applicable recipes, examples, skills, tests and compatibility records. Track P1 extensions separately according to the approved MVP scope. | Pending |
| 7. Product Validation | Verify the applicable Definition of Done, compatibility, security, clean installation, Agent Evals and benchmark results. Resolve blocking findings. | Pending |
| 8. Public Release | Complete release gates, licensing and discovery requirements, obtain human approval, publish and verify the actual artifacts. | Pending |
| 9. Continuous Improvement | Monitor upstream changes, maintain compatibility, prepare reviewed fixes and improve the product and harness from measured outcomes. Start maintenance incrementally as modules become available. | Ongoing after release |

## Resume here

Use the [task map](../AGENTS.md) to find the sources for your task. Technical Discovery starts with how external native modules are packaged and distributed in Expo Exact. Verify actual APIs, toolchains and platform constraints and record the evidence before moving to the proof of concept.

## Maintaining the roadmap

Update the checkpoint, stage status and next action after each completed stage or material blocker. Link to evidence and tasks rather than duplicating their contents. Mark stages complete only after applicable verification and review. The stages express dependency order; discovery, verification and harness improvements may iterate as evidence warrants. No delivery dates are committed.
