# ExactConnect — Engineering

Engineering policies for specifications, verification, release and the MVP harness. See [AGENTS.md](../AGENTS.md) for repository-wide instructions and [ARCHITECTURE.md](ARCHITECTURE.md) for system design, technical standards and decision status.

## Engineering governance

The following engineering governance principles are accepted. [AGENTS.md](../AGENTS.md) defines the operational rules.

| Area | Accepted direction |
| --- | --- |
| Agent Autonomy | Always / Ask First / Never boundaries; routine implementation within approved scope is autonomous. |
| Context Engineering | Task Router, progressive disclosure and scoped instructions; evaluate optional code and knowledge graph navigation tools later. |
| Engineering Harness | Reproducible workflows, GitHub Actions orchestration for the MVP, automated enforcement and continuous improvement from actual task outcomes. |
| Knowledge Management | Preserve verified, reusable findings and resumable task state in authoritative resources. |
| Git Workflow | Use task-scoped branches, separate worktrees for parallel work, focused PRs, Conventional Commits, CI and [independent review as required by policy](#layered-verification-and-independent-review). Follow the [merge authority rules](#merge-authority). Use a PR unless branch protections allow an [explicitly requested minor documentation edit on `main`](#documentation-gate). |
| Self-improvement | Analyze recurring failures, add regression coverage or improve the harness; compare against baselines where practical. Changes to evaluation criteria, approval boundaries and global rules require approval. |
| Discoverability by Design | Public modules satisfy applicable discovery requirements; see [Discoverability by Design](ARCHITECTURE.md#discoverability-by-design) and the [P0 Discovery Checklist](BACKLOG.md#exactconnect--discovery-checklist-p0). |
| Vendor Independence | Portable instructions, open data formats, provider-independent tools and comparable evaluations. |

The initial harness should be minimal, useful and progressively improved. Use discovery findings to select build tools, CI workflows, graph tooling, evaluations and automated checks during harness design. The accepted principles do not imply that these tools are already implemented.

Keep the repository usable without graph navigation tooling. Evaluate optional tools against the [navigation task in the backlog](BACKLOG.md#engineering-harness-follow-up).

Use portable `AGENTS.md` and `SKILL.md` instructions, Markdown, JSON and JSON Schema, standard tooling and provider-independent verification. Vendor-specific integrations may supplement authoritative knowledge. Duplicating or replacing authoritative knowledge in vendor-specific integrations is prohibited. Compare agent performance with common tasks and acceptance criteria. Supporting every coding tool is outside the MVP requirements.

## Shared standards across repositories

Maintain shared SDK guidance in this repository. [Architecture](ARCHITECTURE.md) records decisions and proposals. This guide defines engineering and verification rules. The [recipe standard](RECIPES.md), [integration index](AGENT_RESOURCES.md), [roadmap](ROADMAP.md) and [backlog](BACKLOG.md) each have one source. Other repositories link here and keep only their own instructions, safeguards, proposals and evidence. Separate copies can disagree about what to build next.

Keep the public checkout self-contained. External contributors can use a public issue or PR. Maintainers handle the following checks.

1. Identify affected repositories and the approved decision or versioned contract. Follow the [specification lifecycle](#specification-lifecycle) for changes to accepted criteria. Verify [public access to the contract](#contract-driven-development) before implementing public behavior.
2. Pin the source revision and the revision of each affected repository. Compare approval boundaries, contracts, observable behavior, tests, evidence and release criteria. Keep these guarantees consistent for each capability. Resolve conflicts against the approved decision or contract before implementation. Record revisions, justified differences and the next action in the tracking task.
3. Change the shared rule once. Update affected implementations, tests, links or local safeguards where needed. Check consumers even when they need no edits. Access rules, license notices, maintainer procedures and local work history may differ.
4. Review each PR on its own base and head. Link the PRs and both commit IDs in the maintainer-only task. Track checks separately and keep the task open until every affected repository is verified. Public tasks need a self-contained outcome and public links only.

### Before every public push

Check the first push and every update, including changes to just one repository. Inspect outgoing branch names, tags and annotations, author, committer and tagger metadata, each commit message and patch, the final diff, links, evidence and draft or existing PR text. Stop if any part of the outgoing history or PR contains private references, credentials, confidential plans, company procedures, private audits or session data. A later deletion does not clear earlier commits.

Include public acceptance criteria and reproducible results when opening or updating the PR. For an authorized change without a PR, include them in the public commit message.

## Architecture enforcement

Apply Architecture as Code, Architecture Fitness Functions, Mechanical Enforcement, Dependency Governance, Boundary Enforcement, Architecture Drift Detection and Policy as Code. Make verifiable architecture rules executable and run applicable checks before merging code.

Enforce allowed module dependencies and layer boundaries, prevent dependency cycles and internal API access by consumers, validate schemas and module structure, detect breaking public contract changes, enforce public/commercial dependency separation, and check documentation and metadata consistency.

Start with existing tools, linters, schema validators, architecture tests and small scripts rather than building a custom enforcement engine. Introduce and refine checks incrementally from observed failures during harness development. Select specific tools after technical discovery.

## Layered verification and independent review

Use deterministic-first verification: executable checks for build, tests, architecture, schemas, API differences, security, documentation consistency and applicable mutation testing. Separate semantic review from implementation. Use specialized independent reviewers for specification, architecture, code, tests, documentation and anti-slop, security and adversarial verification according to change risk. Support significant findings with evidence.

Software Partner Professionals (SPP) maintainers arrange four independent reviews for every public pull request. Contributors can submit changes without company accounts, model subscriptions or access to a private project board. Maintainers record the public acceptance criteria and verification results on the PR, keeping private task details, session identifiers and credentials out of public discussions.

Use separate, fresh sessions of GPT-6.3, GPT-6.2, Gemini Neon and Gemini Hydrogen. Select the latest available version of each Gemini family. Give all four the same requirements and diff without sharing other verdicts. Require a passing review from each model for the same base and head commits before merge. Revalidate all four after either commit changes. A missing model blocks merge. Assign required specialist roles to these reviewers and add independent sessions when needed. Human approval and repository protections still apply.

Route reviews using protected rules based on the change scope, affected contracts, dependencies and risk. Agents may escalate risk but must not unilaterally lower mandatory requirements. Apply incremental verification to changed and affected areas; use broader independent and adversarial review for significant or sensitive changes. Documentation review combines deterministic checks with independent semantic assessment of accuracy, clarity, brevity, freshness and redundancy.

Maintainers post one GitHub review thread per distinct fix. Combine findings that require the same change. Anchor it to the affected diff line or to the file when no line fits. Label it **Blocking** or **Suggestion**, explain the impact with evidence and propose a concrete fix. Reuse an existing thread for the same issue. Verify the fix or agreed disposition before resolving it. An outdated or closed thread alone does not prove a fix.

Maintainers submit a separate GitHub pull request review for every model verdict, including clean passes and additional specialist reviews. Use the `COMMENT` event on the reviewed head, even when two sessions use the same model. Include the provider, exact model, role, verdict, both commit IDs and a brief supporting fact or link. Link to shared findings instead of repeating them. On public PRs, use only public evidence and accessible links.

Before merging, verify that each required reviewer has a separate passing review in the PR conversation for the current base and head. A missing post blocks merge. A summary or protected check cannot replace these reviews. Do not generate separate PR review reports or empty threads. Unresolved blockers prevent merge. Repeat affected checks after edits.

Deterministic policy rules evaluate mandatory check statuses and unresolved blocking findings. Agents must respect the resulting gate decision. Semantic disagreements require independent review or human judgment. Majority voting and self-approval cannot resolve them.

Protect quality policies, review routing, gate configuration and evaluation criteria from unilateral modification by implementation agents. Reducing required checks or review scope and changing protected policies or accepted evaluation criteria requires approval. Enforce separation of duties and existing human approval boundaries. The harness governs agents, not the reverse.

### Merge authority

While ExactConnect has one active maintainer, that maintainer may merge their own PR. An agent acting for the maintainer may merge its own work only on the maintainer’s explicit instruction. Record that authorization on the PR. Before merging, verify all four independent reviews on the current base and head, required specialist reviews, passing mandatory checks and resolution of every blocker. Keep the PR requirement and branch protections in force.

Limit any GitHub exception to that maintainer and to PR merges. It permits no direct pushes, self-approval of reviews or releases, or skipped checks. As soon as a second maintainer joins, remove the GitHub exception and restore the usual approval rules. Authors and agents must then leave their own PRs for someone else to merge.

### MVP harness implementation

Use GitHub Actions as the selected deterministic orchestration mechanism for the MVP. Implement:

- Version-controlled quality rules, check configuration and risk-based review routing.
- Reusable verification scripts for code, contracts and documentation.
- Specialized reviewer instructions and portable Agent Skills.
- Individual model reviews and threads for fixes tied to the reviewed commits. Validate JSON reports for all automated checks against versioned JSON schemas and bind them to the tested revision.
- Protected merge and release rules that enforce mandatory checks and human approval boundaries.

Keep verification logic portable and callable outside GitHub Actions where practical. Do not build a custom multi-agent platform for the MVP. Use measured quality, cost and latency to evaluate verification tools, model choices, thresholds, reviewer combinations and review budgets. Experiments cannot replace the required four reviews without an approved policy change. This is the accepted implementation direction, not a claim that the harness is operational.

Maintain reproducible bootstrap, build, lint, test and verification workflows.

## Specification policy

Classify each task before implementation according to its complexity, risk and impact:

| Level | Required preparation |
| --- | --- |
| Small Change | Task description and acceptance criteria; no separate specification document is required. |
| Feature | Functional and technical specification before implementation. |
| Architectural Change | Specification, impact analysis and explicitly approved architectural decision before implementation. |

Agents may prepare specifications autonomously but must not expand an approved scope or bypass Ask First requirements. Update existing specifications where applicable rather than creating duplicate documents. Keep specifications as short as the task permits while retaining verifiable acceptance criteria.

## Specification standard

Feature and architectural change specifications use a common structure, scaled to the task:

| Section | Purpose |
| --- | --- |
| Objective | Intended outcome and rationale. |
| Scope | Work included. |
| Non-goals | Explicit exclusions. |
| Requirements | Functional and technical requirements. |
| Public Contracts | APIs, types, events and data formats. |
| Constraints | Applicable limits and accepted decisions. |
| Dependencies | Dependencies and required versions. |
| Acceptance Criteria | Observable, verifiable conditions for acceptance. |
| Verification Plan | How the criteria will be tested. |
| Open Questions | Unresolved decisions and assumptions. |
| Progress | Completed and remaining work. |

Omit sections that do not apply. Reference existing authoritative contracts and decisions rather than duplicating them. Keep requirements and acceptance criteria verifiable and update progress as work proceeds.

Store feature and task specifications in `docs/specs/` and shared machine-readable specifications, schemas and contracts in `specs/`. Keep module-local contracts with their modules. See the [repository layout](../README.md#repository-layout) for directory creation. No specification generator is required initially.

## Specification lifecycle

Use Markdown specifications with lightweight YAML metadata: `id`, `title`, `status`, `type` and `module` where applicable.

The normal lifecycle is Draft → In Review → Approved → In Progress → In Verification → Completed. Exceptional states are Blocked, Rejected and Superseded.

Agents may draft specifications, implement approved work and update progress. A human or independent agent reviews the specification. Agents may approve specifications within previously approved scope. Architectural changes, scope extensions, changes to approved acceptance criteria and other Ask First decisions require explicit human approval. Completion requires actual verification against the acceptance criteria and applicable review.

If new evidence invalidates or exposes a gap in a specification, document the problem, propose the change and obtain approval whenever it affects approved scope, acceptance criteria or another Ask First boundary. Update the specification before continuing affected implementation. Never weaken criteria merely to make work pass.

Keep current status, completed work, unresolved blockers and next steps in the specification or its linked task so another agent can resume without prior conversation history.

## Task decomposition

Decompose larger approved specifications into focused, independently verifiable tasks. Each task records its objective, scope, dependencies, inputs (relevant knowledge, contracts and files), expected outputs, acceptance criteria, verification method and current status.

Establish shared public contracts before parallel implementation. Make dependencies explicit, coordinate overlapping file ownership, and parallelize only independent work. Leave sufficient progress and context for another agent to resume. Agents may propose the decomposition autonomously without expanding approved scope.

Use Markdown specifications, GitHub Issues, pull requests, task-scoped branches and worktrees as appropriate. A custom orchestration system, workflow engine or separate task database is not required initially.

## Contract-driven development

Before implementing new or changed public behavior, including parallel implementation, define and link to its authoritative public contract. If it is missing or inaccessible, obtain any required approval and have maintainers publish a self-contained public definition first. Verify that contributors can follow the link from a public checkout without privileged access. Keep private contracts and implementation details private.

Public contracts specify the applicable API signatures and data types, events, errors, state transitions, lifecycle, permissions, side effects, compatibility guarantees and observable behavior. Keep a single authoritative definition and prefer machine-readable formats where practical.

Public contracts are documented, versioned and tested. Internal interfaces are implementation details and are not stable extension points for consumers. Native implementations must satisfy common behavioral guarantees and document unavoidable platform differences. Verify implementations through contract tests.

Use Semantic Versioning for public releases. Breaking public contract changes require prior human approval, appropriate versioning, migration guidance and updated verification evidence. Do not select a contract format or code generator until technical discovery validates the target framework's mechanisms.

### Implementing a capability

1. Select one observable outcome from the applicable contract. For new or changed public behavior, verify [public access to the contract](#contract-driven-development). Identify the owning module, supported configurations and an existing reference implementation where available. Verify the framework and native SDK versions before relying on an API.
2. Implement the smallest change that satisfies the outcome. Isolate platform details where practical and document any platform-specific behavior callers must handle. Reuse existing framework mechanisms before introducing shared infrastructure.
3. Verify the same observable guarantees on each supported platform. Cover success, failure and recovery, including cancellation and resource cleanup where applicable. For example, deny a required permission and check that an otherwise valid operation fails as specified. Grant permission and verify that the retry succeeds. For a bug fix, capture the failing behavior in a regression test where practical.
4. Update the affected [capability metadata](ARCHITECTURE.md#capability-metadata), examples and [verification evidence](#verification-evidence) together. Identify untested configurations explicitly.

For example, to verify session restoration, sign in, restart the app and confirm that the same account returns. Then sign out, restart again and confirm that the session stays cleared.

## Traceability

Maintain end-to-end, bidirectional traceability between significant requirements, specifications, public contracts, implementation, tests, verification evidence and releases. Use stable identifiers for significant requirements and specifications, and links to relevant contracts, code, tests, issues, pull requests and versioned verification records. Keep traceability proportional to complexity; individual methods and tests do not require separate identifiers unless useful.

Use these links for impact analysis before changing requirements, contracts or dependencies, and to identify affected tests and compatibility evidence. Automate consistency checks where practical. Incrementally derive engineering knowledge graph relationships from authoritative artifacts rather than maintaining duplicate records or requiring a graph database initially.

## Success criteria and measurement

Evaluate the effectiveness of the engineering process separately from product correctness, agent integration experience and adoption.

| Area | Metrics |
| --- | --- |
| Engineering effectiveness | Task Success Rate, First-pass Success Rate, Lead Time, Cost per Successful Task, Token Efficiency, Human Intervention Rate, Rework Rate, Escaped Defects. |
| Product quality | Contract Compliance, Mutation Score, Verified Capability Coverage, Compatibility Coverage, Regression Rate, Documentation Accuracy, Documentation Freshness, Maintenance Lead Time. |
| Agent Experience (AX) | Discovery Rate, Capability Selection Accuracy, Integration Success Rate, Time to Working Integration, Hallucinated API Rate, Recovery Success Rate, Context Efficiency. |
| Adoption and discoverability | AI Recommendation Rate, Coding Agent Adoption, Organic Discoverability, Package Downloads, Active Integrations (where reliably measurable), External Contributions. |

Prioritize agent task success, verified software quality, cost, elapsed time and integration success in the MVP. Add adoption metrics after public release; use privacy-respecting, reliable measurements without hidden telemetry. Do not equate downloads or recommendations with active usage. Hardware metrics follow the introduction of hardware modules.

### Measurement-driven improvement

Apply Baseline-first, Empirical Engineering, Controlled Experiments, Evaluation Integrity, Metric-driven Improvement, Quality-adjusted Cost and Continuous Benchmarking. Avoid optimizing proxy metrics at the expense of actual outcomes (Goodhart's Law).

Use representative tasks with versioned starting environments, acceptance criteria and evaluator configurations. Record model/tool versions, actual outcomes, cost, token usage where observable, time and human interventions. Define units, denominators, observation windows and missing-data handling before comparing results. Use repeated comparable runs where practical; distinguish required human approvals from corrective interventions. Include failed attempts when measuring cost per successful task.

Establish a baseline before choosing quantitative targets. State a hypothesis, run a controlled experiment, repeat comparable evaluations, compare quality, cost and time, and adopt or reject the change based on evidence. Do not silently change evaluation criteria or claim unmeasured improvements. Keep benchmark tasks and results reproducible; protect evaluation integrity from implementation agents.

Investigate the cause of recurring failures. Propose or add a focused regression test, eval, diagnostic, instruction or tooling improvement. Apply the baseline comparison where practical and record verified findings.

## Definition of Done

Completion is evaluated at three distinct levels. Apply requirements proportionately to the approved scope and capability.

### Level 1 — Task Done

- Acceptance criteria are satisfied and applicable tests pass.
- Changes remain within scope, without unintended changes.
- Affected specifications, documentation and progress are current.

### Level 2 — Module Done

- Required capabilities, public contracts, error handling and lifecycle behavior are implemented and verified.
- Applicable unit, contract, integration and platform tests pass.
- Manifests, documentation, verified examples, Agent Skills and basic applicable agent evaluations are complete.
- Known limitations and verification evidence are recorded.

### Level 3 — Release Ready

The module must meet [Level 2 — Module Done](#level-2--module-done) and the following applicable release requirements:

- Public API and capability descriptions are documented.
- Public modules satisfy applicable Discoverability by Design requirements: English documentation, machine-readable metadata, verified examples, discoverable Agent Skills and links from Agent Resources.
- Installation has been tested in a clean application.
- Required configuration and permissions are documented.
- Known limitations, errors and recovery behavior are documented.
- Platform compatibility claims have supporting evidence.
- Hardware compatibility claims have physical test evidence.
- Applicable agent integration tasks have been evaluated.
- Licensing terms are established.
- Applicable security and dependency checks, license notices, changelog and required migration guidance are complete.
- Required CI checks and independent review are complete, and release approval has been obtained.

Apply Evidence over Claims, Quality by Design, Fail Fast, No Silent Failures, Reproducible Verification and Quality Ownership. Report implementation complete with verification pending when mandatory checks remain outstanding; do not mark the task done or module release-ready until the relevant requirements are met. The exact tools, quantitative thresholds and release gates will be refined using the first reference modules.

## Verification Standard

Verification provides reproducible evidence that a capability behaves as described.

Generating code or successfully compiling a project does not establish that its complete behavior is correct.

Apply the same quality standards to generated and manually written code.

### Testing policy

Test software correctness and agent integration effectiveness independently.

MVP verification includes applicable static analysis, unit, contract, integration, iOS and Android platform, end-to-end, regression, clean-app installation, compatibility and security tests, plus separate Agent Evals. Performance testing depends on module requirements and risks. Hardware-in-the-loop tests for external devices are deferred beyond the Firebase-first MVP.

Prefer Test-driven Development, Risk-based Testing, Test Isolation, Deterministic Testing, Negative Testing, Regression-first Bug Fixing, Test Integrity, Behavior over Coverage and Test Automation First. Reproduce bugs before fixing where practical; never weaken acceptance criteria or tests merely to obtain a pass.

Use mocks and fakes for isolated behavior, Firebase Emulator Suite for supported local integrations, and an isolated real Firebase test project for actual service behavior and services unavailable in the emulator. Never use production customer data for testing. Select test frameworks, execution cadence and any quantitative coverage thresholds during harness design; avoid arbitrary coverage requirements.

#### Mutation testing

Include risk-based mutation testing of unit-tested production logic in the MVP engineering harness. Prefer incremental mutation testing of changed or critical code, especially error handling, session management, validation, permissions, retry behavior, lifecycle and data transformations.

Use Mutation-driven Test Improvement: investigate surviving and uncovered mutants, distinguish equivalent mutants and tool limitations from genuine test gaps, improve behavioral assertions, then rerun the analysis. Record mutation scores and baseline results; do not artificially improve scores by weakening tests or excluding difficult mutants without a documented justification.

Start in reporting mode without an arbitrary merge-blocking score. Once representative baselines are available, consider a Mutation Score Ratchet and module-specific thresholds subject to approval. Run focused checks locally and for relevant PRs, broader checks on scheduled CI and critical release checks as practical. Select tools and cadence based on the validated Exact toolchain and measured cost.

### Verification levels

| Level | Scope |
| --- | --- |
| V0 — Static | Type checking, compilation and static analysis. |
| V1 — Unit | Isolated module logic and applicable test effectiveness evidence. |
| V2 — Integration | Interaction with external services, native SDKs or other modules. |
| V3 — Platform | Behavior on a specified operating system and runtime. |
| V4 — Physical | Behavior on specific physical hardware and firmware. |
| V5 — Field | Evidence from real application deployments. |

These levels describe independent categories of evidence, not an automatically cumulative ranking. Verification is capability-specific and configuration-specific.

They are not an external certification or a guarantee of reliability in every environment.

Modules should define the verification requirements appropriate to their capabilities.

A hardware-dependent capability requires physical evidence before hardware compatibility is claimed.

### Maturity levels

Track module maturity independently of verification levels.

| Level | Meaning |
| --- | --- |
| M0 — Experimental | Early implementation, limited verification and potentially changing API. |
| M1 — Preview | Working SDK with basic documentation and tests; significant changes remain possible. |
| M2 — Stable | Verified SDK with a stable public contract, complete documentation and compatibility policy. |
| Deprecated | Module being withdrawn with a documented migration path. |

Assign maturity based on evidence and applicable Definition of Done and release requirements. Do not infer maturity solely from a verification level. Maintain compatibility matrices at capability and configuration level. An unverified configuration has no compatibility verdict. Classify it as verified or incompatible only when evidence supports that status. Revalidate affected claims after relevant changes. Physical evidence is required for hardware-dependent compatibility claims, not a universal prerequisite for all modules.

### Verification evidence

A verification record should identify, where applicable:

- Module and version.
- Framework and version.
- Native SDK and version, where applicable.
- Operating system and version.
- Device model.
- Firmware version.
- Test scenario and a link to the executed test or reproducible manual procedure at the tested revision.
- Test environment.
- Test result.
- Execution date.
- Supporting logs or artifacts.
- Known limitations.

Link each capability-level claim to versioned verification evidence. Limit the claim to the module version, configuration and behavior the evidence supports. Explain why any reused evidence still applies. For public claims, link to the public result and the executed test or equivalent steps at the tested revision. Document the setup, prerequisites and test data. Verify from a public checkout that contributors can read the result and reproduce the check without privileged access. If any result, test, fixture or infrastructure is private, publish a sanitized result and verify an equivalent procedure with accessible dependencies. Withhold the claim if safe public reproduction is impossible.

Distinguish implemented behavior, tested behavior, verified compatibility, untested assumptions and known limitations in verification and completion reports.

An untested configuration must be identified as unverified.

### Verified releases

Apply the [release gates](#release-gates) to the exact source revision and release artifact. Follow the [evidence requirements](#verification-evidence) for each published capability claim for that version. Links to those records are optional in release notes that make no capability claims.

Relevant verification should be repeated when changes to the module, framework, operating system, vendor SDK or firmware may invalidate previous results.

Compatibility claims must not be broader than their supporting evidence.

### Failure reporting

Failed, skipped and blocked tests must be reported accurately.

A skipped test must not be represented as a successful test.

## Hardware Testing

Software simulation is useful but does not establish physical hardware compatibility.

### Hardware-in-the-loop

Where practical, hardware testing should exercise real interactions between applications, operating systems and devices.

Potential scenarios include:

- Device discovery.
- Initial connection.
- Reconnection after connection loss.
- Data transfer.
- Device configuration.
- Firmware update and recovery.
- Interrupted operations.
- Background and foreground transitions.
- Repeated operation.
- Long-running stability.

Test scenarios should reflect the actual capabilities and risks of the device.

### Device simulation

Simulated devices may be used to test deterministic behavior and controlled failure scenarios.

Possible simulated conditions include:

- Connection timeouts.
- Unexpected responses.
- Invalid data.
- Interrupted transfers.
- Partial configuration.
- Device unavailability.

Simulation must not replace physical testing where the compatibility claim depends on real hardware.

### Hardware compatibility records

Physical test results should contribute to versioned compatibility records.

These records should be available to developers and AI agents when selecting devices, adapters and module versions.

### Initial implementation

Start with a small, reproducible physical test setup.

Do not introduce a remote hardware lab or dedicated orchestration infrastructure before the initial hardware testing workflow has been validated.

## Agent Evaluations

Agent Experience should be evaluated independently from ordinary module correctness.

A module can function correctly while remaining difficult for an agent to integrate.

### Evaluation tasks

An evaluation should provide the agent with a realistic implementation task and a defined starting environment.

Example tasks:

- Install and configure Firebase Authentication.
- Implement session restoration.
- Discover and connect to a BLE device.
- Recover from a documented connection failure.
- Upgrade a module across a version change.

### New app, migration and discovery experiments

These are proposed experiments for [OM-021](BACKLOG.md#engineering-harness-follow-up). They use the existing [measurement rules](#measurement-driven-improvement). No results or thresholds have been established.

| Experiment | Task and comparison | Evidence to collect |
| --- | --- | --- |
| Build a new app | Start from a clean Exact app. Implement Firebase authentication with and without this SDK. In both runs, test successful sign-in, a wrong password, session restoration after restart and sign-out. | Tests passed, time to a working feature, errors, corrections, human interventions, tokens and cost per successful run. |
| Migrate an existing app | Start from the same React Native Firebase feature in both runs. Port it to Exact with and without this SDK. Use equivalent isolated backend fixtures and the same behavior tests. | Record what passed, time and cost, reusable TypeScript kept or changed, client rewrites, and every change to backend code, data, configuration or rules. Check the [migration assumptions](ARCHITECTURE.md#react-native-firebase-migration). |
| Discover a solution unaided | Start a fresh session in a neutral app with access to public resources. Describe the outcome without naming this SDK or suggesting a library. Try both a simple notification and a feature that must keep an existing Firebase sender. | Count discovery, selection and verified completion separately over all attempts. Record the sources consulted and why the chosen approach fits. A working solution using Exact alone can pass. |

For the first two comparisons, hold the agent, tools, platform versions, test data, budget and acceptance tests constant within each pair. Repeat independently and include failures. For discovery, exclude preinstalled skills for this SDK, project instructions and prior conversation hints. Report missing observations explicitly. Choosing a package in a trial does not establish real-world adoption.

For migration and notification discovery, report each result by [operating system and version](#verification-evidence). Mark untested platforms explicitly.

### Evaluation metrics

Measure outcomes such as:

- Successful task completion.
- Passing acceptance tests.
- Time to working implementation.
- Required human interventions.
- Tool calls and token usage, where observable.
- Recovery from known failures.
- Unnecessary dependencies.
- Unnecessary application changes.

### Comparison

Where practical, compare ExactConnect integrations against equivalent tasks using alternative libraries or direct vendor documentation.

Comparisons should use equivalent requirements, environments and evaluation criteria.

Record the agent, model, tool configuration and relevant versions.

Benchmark results should not be generalized beyond their tested conditions.

No performance or success-rate targets should be represented as achieved until measured.

## Documentation quality

Treat documentation as a versioned product artifact. Keep it concise, clear, structured, actionable and current. Prefer verified facts, contracts, runnable examples and explicit limitations over generic explanations. Use one authoritative source, link rather than duplicate, update existing material, and remove obsolete or redundant content. Distinguish planned capabilities from available and verified behavior.

Apply Documentation as Code, Executable Documentation, Living Documentation, Version-aware Documentation, Progressive Disclosure and machine-readable, task-oriented documentation. Update affected documentation, manifests, examples, skills and resource links in the same PR as the corresponding public changes. Generate derived documentation from authoritative contracts where practical.

Enforce an Anti-Slop and Documentation Hygiene policy: maximize information density, minimize unnecessary context, prioritize clarity and freshness, and treat documentation debt as technical debt. Avoid filler, repetition, speculative claims and documents with no clear purpose. Preserve useful evidence and accepted decisions during cleanup.

Keep documentation close to the implementation it describes. Record verified, reusable findings in their authoritative location, such as a decision, contract, compatibility record, troubleshooting guide, test, skill or specification. Keep raw conversation logs out of the documentation.

Use the [layered verification and independent review](#layered-verification-and-independent-review) pipeline and [MVP harness implementation](#mvp-harness-implementation) for documentation as well as code.

### Diagrams

Use Mermaid by default for diagrams and schematics in Markdown. Put the
editable source in a fenced `mermaid` block next to the text it illustrates.
Summarize the diagram in prose for readers without a renderer. When you
edit the diagram, update the summary and accessible description together,
then preview the result.

Start from the [architecture flowchart](ARCHITECTURE.md#architectural-layers)
for relationships or the [authentication state diagram](RECIPES.md#state-contract)
for transitions. Give each diagram a short `accTitle` and an `accDescr` that
explains what the arrows mean.

Check that labels are legible and arrows match the text in
[GitHub’s Markdown preview][preview] or a local render. To preview the
authentication example locally, run the following from the repository root
with Node.js and npm installed. The command uses the tested version of
[Mermaid CLI](https://github.com/mermaid-js/mermaid-cli).

[preview]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams#creating-mermaid-diagrams

```sh
preview=$(mktemp -d) &&
  npx --package=@mermaid-js/mermaid-cli@11.12.0 mmdc \
    -i docs/RECIPES.md -o "$preview/recipes.md" &&
  printf 'Preview files in %s\n' "$preview"
```

Open the generated SVG in that directory. Commit only the Markdown source.

### Documentation verification layers

| Check | Method |
| --- | --- |
| Links, structure, required fields and resource indexes | Markdown linting, link checks and deterministic validation of manifests, schemas, skills and resource references. |
| Public API and version accuracy | Compare documented signatures, identifiers and versions with authoritative contracts and metadata. |
| Executable examples | Compile and run applicable examples and record actual results. |
| Documentation drift | Inspect Git diffs and traceability links to identify changes affecting documentation, examples, manifests, recipes, skills or compatibility evidence; flag missing updates for verification. |
| Context budget and duplication | Measure document size and token estimates; detect exact duplicate passages and flag possible stale references. Establish budgets from representative agent tasks. |
| Semantic quality and freshness | Independent Documentation Reviewer checks factual accuracy against code, contracts, tests and versions, clarity, completeness and actionable guidance. |
| Anti-slop and redundancy | Independent Anti-Slop Reviewer identifies filler, unnecessary complexity, semantic duplicates and obsolete content; recommend precise edits, consolidation or removal. |

Documentation-only PRs require independent Documentation and Anti-Slop reviewers. Add Specification, Architecture, Test or Security reviewers when changes affect their domains. Review evidence and challenge unsupported claims or inconsistent findings for significant changes. Assess content quality regardless of authorship.

Treat heuristic duplication, size and staleness warnings as signals for review. Verify them before treating them as defects. Periodically prune and consolidate documentation, preserving accepted decisions and evidence. Start with Markdown, manifests, tests and simple checks. Select tools, thresholds and risk-based review budgets during harness design.

## Release gates

Apply the Level 3 Definition of Done and mandatory gates for build, tests, contracts, architecture, security, licensing, documentation, compatibility, clean installation, Agent Evals, discoverability and human release approval. A failed, missing or blocked mandatory result prevents release. Mutation testing initially remains reporting-only as defined in the testing policy.

Use focused PRs, applicable automated checks and independent review, then verify the release candidate in a clean application before explicit human approval and publication. Bind verification and provenance to the exact source revision and release artifact. Publish immutable, versioned artifacts, support independent module releases where dependencies permit, and retain reproducible build instructions and a recovery plan for defective releases. Verify published packages and monitor post-release issues.

### Documentation gate

Include documentation in the merge and release candidate. Apply the [documentation verification layers](#documentation-verification-layers) and [protected review routing and thread requirements](#layered-verification-and-independent-review) to affected documentation and code changes.

For public API or capability changes, verify the corresponding contracts, documentation, examples, manifests, skills, recipes, compatibility evidence and Agent Resources. Review the release candidate against its actual version and packaged contents. Missing, blocked or failed mandatory checks, stale or unsupported compatibility claims, and unresolved blocking review findings prevent the applicable merge or release.

Change `main` directly only for explicitly requested minor documentation changes and only if repository protections permit it. Otherwise use a PR. Existing human approval requirements still apply.

Do not allow agents to approve their own releases or bypass protected checks. Use GitHub Actions and protected merge and release rules as specified in the [MVP harness implementation](#mvp-harness-implementation). Select individual verification tools, review routing rules, severity criteria, thresholds and distribution mechanisms during harness design.
