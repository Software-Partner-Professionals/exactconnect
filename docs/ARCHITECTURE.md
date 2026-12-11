# Open Mobile — Architecture

**Status:** Draft

This document defines the architecture and proposed technical standards of Open Mobile.

Product vision, guiding principles and product scope are defined in [README.md](../README.md).

Repository-wide instructions for AI agents are defined in [AGENTS.md](../AGENTS.md).

Unless explicitly marked as implemented or verified, technical examples in this document represent working proposals.

## 1. Architecture Overview

Open Mobile is a modular application capability ecosystem.

It complements existing mobile application frameworks by providing reusable integrations, machine-readable capabilities, application recipes, agent instructions and verification evidence.

Open Mobile does not introduce a mandatory application runtime.

### Architectural layers

```mermaid
flowchart TD
    A[Application / Coding Agent]
    S[Agent Skills]
    R[Application Recipes]
    C[Capability Registry]
    M[SDK Modules]
    F[Framework Adapters]
    N[Native Implementations]
    P[Platform APIs / Vendor SDKs / Devices]
    V[Verification]

    A --> S
    A --> R
    A --> M
    S --> C
    S --> R
    C -. describes .-> M
    R --> M
    M --> F
    F --> N
    N --> P
    V -. verifies .-> R
    V -. verifies .-> M
    V -. verifies .-> N
```

These layers represent responsibilities rather than mandatory runtime dependencies.

Not every module requires a native implementation, a framework adapter or a recipe.

### Architecture constraints

- Modules must be independently usable.
- Shared infrastructure should remain minimal.
- Modules should use the mechanisms provided by the target framework where appropriate.
- Open Mobile should not duplicate framework responsibilities without a demonstrated need.
- Native implementations should remain reusable across frameworks where practical.
- Local functionality should not depend on Open Mobile-hosted services unless the capability explicitly requires them.
- Visual design must remain independent of application functionality.

Use the smallest implementation that satisfies the validated requirements. Add directories when they have useful files. Introduce modules and abstractions to meet demonstrated needs. Extend the existing architecture documentation when it can cover a change.

### Architecture enforcement

Apply Architecture as Code, Architecture Fitness Functions, Mechanical Enforcement, Dependency Governance, Boundary Enforcement, Architecture Drift Detection and Policy as Code. Make verifiable architecture rules executable and run applicable checks before merging code.

Enforce allowed module dependencies and layer boundaries, prevent dependency cycles and internal API access by consumers, validate schemas and module structure, detect breaking public contract changes, enforce public/commercial dependency separation, and check documentation and metadata consistency.

Start with existing tools, linters, schema validators, architecture tests and small scripts rather than building a custom enforcement engine. Introduce and refine checks incrementally from observed failures during harness development. Select specific tools after technical discovery.

### Framework strategy

Expo Exact is the initial target framework.

Framework-specific integration should be separated from reusable native and domain logic where practical.

Additional framework adapters may be introduced after the initial architecture has been validated.

Open Mobile does not commit to supporting multiple frameworks from the first release.

The external module packaging, registration and distribution mechanisms available in Exact must be validated through reference implementations.

## 2. Module Standard

A module is an independently usable unit of implementation, documentation, structured knowledge and verification.

Modules should expose a predictable API and provide the information necessary for both developers and AI agents to integrate them.

### Module responsibilities

A module should define:

- Its public API.
- The capabilities it provides.
- Required and optional dependencies.
- Supported platforms.
- Platform-specific limitations.
- Configuration requirements.
- Required permissions.
- Error behavior.
- Lifecycle and resource management.
- Compatibility evidence.
- Migration and versioning information.

When adding or changing a module, implement the applicable error and lifecycle behavior, provide working examples and integration instructions, and update documentation and capability metadata. Add or update applicable tests and record their results.

### Proposed module structure

```text
packages/
└── example-module/
    ├── package.json
    ├── module.json
    ├── README.md
    ├── src/
    ├── native/
    ├── adapters/
    ├── examples/
    ├── skills/
    ├── tests/
    ├── compatibility/
    └── migrations/
```

This is a proposed logical structure.

The final directory layout and framework-specific files must follow the validated requirements of Exact and the relevant native toolchains.

Not every module needs every directory.

Create directories only when they contain useful implementation, documentation or verification assets.

### Shared core

Modules may share common contracts, types, error conventions and diagnostic utilities.

A shared core must remain minimal.

A module should not depend on a shared runtime unless the dependency provides a necessary technical capability.

### Public API

Public APIs should be:

- Typed.
- Consistent with the conventions of the target framework.
- Explicit about asynchronous behavior.
- Explicit about side effects.
- Testable.
- Documented.
- Backward compatible where practical.

Platform-specific functionality may be exposed when it cannot be represented accurately through a shared abstraction.

### Lifecycle management

Modules should explicitly define the behavior of:

- Initialization and shutdown.
- Resource ownership.
- Subscriptions and event listeners.
- Cancellation and timeouts.
- Background and foreground transitions.
- Connection loss and recovery.
- Native resource cleanup.

The requirements apply where relevant to the module.

### Definition of Done

Completion is evaluated at three distinct levels. Apply requirements proportionately to the approved scope and capability.

#### Level 1 — Task Done

- Acceptance criteria are satisfied and applicable tests pass.
- Changes remain within scope, without unintended changes.
- Affected specifications, documentation and progress are current.

#### Level 2 — Module Done

- Required capabilities, public contracts, error handling and lifecycle behavior are implemented and verified.
- Applicable unit, contract, integration and platform tests pass.
- Manifests, documentation, verified examples, Agent Skills and basic applicable agent evaluations are complete.
- Known limitations and verification evidence are recorded.

#### Level 3 — Release Ready

The module must meet Level 2 and the following applicable release requirements:

- Public API and capability descriptions are documented.
- Public modules satisfy applicable Discoverability by Design requirements: English documentation, machine-readable metadata, verified examples, discoverable Agent Skills and links from Agent Resources.
- Installation has been tested in a clean application.
- Required configuration and permissions are documented.
- Applicable unit and integration tests pass.
- Working examples are verified.
- Known limitations are documented.
- Errors and recovery behavior are documented.
- Platform compatibility claims have supporting evidence.
- Hardware compatibility claims have physical test evidence.
- Applicable agent integration tasks have been evaluated.
- Licensing terms are established.

- Applicable security and dependency checks, license notices, changelog and required migration guidance are complete.
- Required CI checks and independent review are complete, and release approval has been obtained.

Apply Evidence over Claims, Quality by Design, Fail Fast, No Silent Failures, Reproducible Verification and Quality Ownership. Report implementation complete with verification pending when mandatory checks remain outstanding; do not mark the task done or module release-ready until the relevant requirements are met. The exact tools, quantitative thresholds and release gates will be refined using the first reference modules.

## 3. Capability Registry

Agents use module manifests to find capabilities, dependencies and platform limits for a task.

The registry should enable capability discovery independently of package names.

A capability describes an operation or behavior available through a module.

### Capability metadata

Capability descriptions should contain, where applicable:

- A stable capability identifier.
- The module and version providing the capability.
- Supported platforms.
- Required dependencies.
- Required configuration.
- Required permissions.
- Input and output contracts.
- Known limitations.
- Side effects.
- Error and recovery information.
- Verification requirements.
- References to available evidence.

### Proposed module manifest

Illustrative values:

```json
{
  "module": "bluetooth",
  "version": "1.0.0",
  "capabilities": [
    "device.discovery",
    "device.connection",
    "gatt.read",
    "gatt.write",
    "gatt.subscribe",
    "connection.recovery"
  ],
  "platforms": {
    "ios": {
      "support": "full"
    },
    "android": {
      "support": "full"
    },
    "web": {
      "support": "limited"
    }
  },
  "dependencies": {
    "required": ["core"],
    "optional": [
      "device-provisioning",
      "firmware-update",
      "diagnostics"
    ]
  },
  "verification": {
    "required": [
      "unit-tests",
      "integration-tests",
      "physical-device-tests"
    ]
  }
}
```

This manifest is a working proposal.

Module names, versions, dependency declarations and platform support values are illustrative.

In particular, the example does not establish a mandatory shared core or verified platform compatibility.

### Registry implementation

The initial registry should be derived from versioned module manifests.

A separate registry service is not required for the initial implementation.

Machine-readable specifications may be introduced once the manifest format has been validated through reference modules.

Documentation, capability indexes and compatibility views should be generated from authoritative structured data where practical.

## 4. Knowledge Graph

The graph lets an agent trace which modules provide a capability, what they depend on and which tests support a compatibility claim.

### Proposed relationships

| Relationship | Meaning |
| --- | --- |
| `REQUIRES` | A module requires another module. |
| `PROVIDES` | A module provides a specific capability. |
| `COMPATIBLE_WITH` | A module works with another module. |
| `REPLACES` | A module can serve as an alternative to another solution. |
| `VERIFIED_ON` | A capability has been verified on specific hardware. |
| `CONFLICTS_WITH` | Two modules have a known incompatibility. |
| `REQUIRES_PERMISSION` | A capability requires a system permission. |
| `TESTED_BY` | A test verifies the specified behavior. |

### Starting point

Once module data is available, a generator can build the graph from versioned manifests.

A graph database is optional.

Relationships should be derived from authoritative metadata and verification evidence rather than maintained as a separate, manually duplicated source of truth.

Compatibility relationships should include version constraints where applicable.

### Long-term goal

Given business requirements, an agent could use the graph to select an application architecture by matching capabilities, resolving dependencies and checking compatibility.

The graph should help an agent distinguish between:

- Available capabilities.
- Required capabilities.
- Compatible combinations.
- Known conflicts.
- Unverified combinations.
- Missing capabilities.

An absent compatibility record must not automatically be interpreted as incompatibility.

## 5. Agent Experience (AX)

Agent Experience is defined as a product principle in the root README.

This section describes the technical requirements supporting it.

### What this means for a library

| Traditional library | Open Mobile |
| --- | --- |
| API reference | Typed API with a machine-readable specification |
| Tutorial | Executable recipe |
| Stack trace | Structured error with recovery instructions |
| Sample code | Example compiled and tested in CI |
| List of platforms | Machine-readable compatibility matrix |
| Changelog | Structured migration instructions |
| GitHub issues | Searchable catalog of known problems and remedies |
| Installation guide | Automated configuration and verification |

These are target standards. Document prerequisites explicitly and include versioned compatibility information where available.

The initial modules should implement the minimum necessary mechanisms before introducing additional infrastructure.

### What each module should include

- **Entry point:** a short README and, where useful, a module-specific `AGENTS.md` that tells the agent where to start and where to find the module's contract and limitations.

- **Task instructions:** portable Agent Skills that the agent loads when a task requires detailed guidance. Installation instructions and recovery procedures can be consulted independently.

- **Contract and evidence:** a typed API, working examples, acceptance tests and a catalog of known limitations. An agent should be able to tell which outcome counts as success and how to check it.

### Self-explaining errors

Consider a failed BLE connection.

A raw diagnostic might read:

```text
Bluetooth error: 133
```

The proposed module error gives the agent a recovery path:

```json
{
  "code": "BLE_CONNECTION_FAILED",
  "retryable": true,
  "possibleCauses": [
    "DEVICE_OUT_OF_RANGE",
    "GATT_SESSION_STALE"
  ],
  "recommendedActions": [
    "DISCONNECT",
    "RESCAN",
    "RECONNECT"
  ],
  "documentation": "ble/connection-recovery"
}
```

The observed fact is that the connection failed.

The entries in `possibleCauses` are hypotheses.

An agent can follow the recommended actions and check whether the connection recovers.

A successful retry alone does not establish what caused the original failure.

### Error design

Errors should provide, where applicable:

- A stable error code.
- A human-readable explanation.
- The operation that failed.
- The original native error code.
- Whether retrying may be appropriate.
- Possible causes.
- Recommended recovery actions.
- Relevant documentation.

Errors must distinguish observed facts from suspected causes.

Recovery actions must respect authorization, safety and the current application state.

Retries should be bounded and must account for whether an operation is safe to repeat.

Sensitive information must not be exposed through diagnostics.

## 6. Agent Interface Standard

Open Mobile should support the complete integration lifecycle.

| Stage | Agent responsibility |
| --- | --- |
| Discover | Find modules matching application requirements. |
| Inspect | Understand the existing application and its constraints. |
| Plan | Resolve dependencies, configuration and compatibility. |
| Install | Install appropriate module versions. |
| Configure | Configure services and permissions. |
| Implement | Integrate the selected capabilities. |
| Verify | Run tests and confirm observable behavior. |
| Repair | Diagnose failures and apply supported recovery procedures. |
| Maintain | Upgrade integrations and validate migrations. |

### Agent Skills

Skills should provide task-oriented instructions instead of duplicating complete API documentation.

They should explain:

- When the skill should be used.
- Prerequisites.
- Relevant module contracts.
- Recommended execution steps.
- Verification steps.
- Known failure scenarios.
- When human intervention is required.

Skills should remain independent of individual AI models and coding tools wherever practical.

### Discoverability by Design

Design discoverability into modules from the start. Every public module should provide a concise English README stating its purpose, target framework, supported capabilities, prerequisites, installation, limitations and verified compatibility. Publish Markdown documentation, machine-readable manifests, tested code examples and task-oriented Agent Skills, linked from [Agent Resources](AGENT_RESOURCES.md).

Maintain accurate repository descriptions and relevant GitHub topics. Keep knowledge consistent with released versions and accessible through standard tools without requiring a proprietary agent service. External indexing and recommendations are not guaranteed.

Track the P0 release requirements in the [Discovery Checklist](BACKLOG.md#open-mobile--discovery-checklist-p0). Future delivery channels such as Context7 and llms.txt do not block P0.

### Progressive disclosure

An agent should be able to start from a concise entry point and load detailed knowledge only when required.

Detailed examples, compatibility records and recovery procedures should remain separately discoverable.

Keep local instructions concise and link them to the relevant contracts, implementation and tests.

### Documentation quality

Treat documentation as a versioned product artifact. Keep it concise, clear, structured, actionable and current. Prefer verified facts, contracts, runnable examples and explicit limitations over generic explanations. Use one authoritative source, link rather than duplicate, update existing material, and remove obsolete or redundant content. Distinguish planned capabilities from available and verified behavior.

Apply Documentation as Code, Executable Documentation, Living Documentation, Version-aware Documentation, Progressive Disclosure and machine-readable, task-oriented documentation. Update affected documentation, manifests, examples, skills and resource links in the same PR as the corresponding public changes. Generate derived documentation from authoritative contracts where practical.

Enforce an Anti-Slop and Documentation Hygiene policy: maximize information density, minimize unnecessary context, prioritize clarity and freshness, and treat documentation debt as technical debt. Avoid filler, repetition, speculative claims and documents with no clear purpose. Preserve useful evidence and accepted decisions during cleanup.

Keep documentation close to the implementation it describes. Record verified, reusable findings in their authoritative location, such as a decision, contract, compatibility record, troubleshooting guide, test, skill or specification. Keep raw conversation logs out of the documentation.

Use the [layered verification and independent review](#layered-verification-and-independent-review) pipeline and [MVP harness implementation](#mvp-harness-implementation) for documentation as well as code.

#### Documentation verification layers

| Check | Method |
| --- | --- |
| Links, structure, required fields and resource indexes | Markdown linting, link checks and deterministic validation of manifests, schemas, skills and resource references. |
| Public API and version accuracy | Compare documented signatures, identifiers and versions with authoritative contracts and metadata. |
| Executable examples | Compile and run applicable examples and record actual results. |
| Documentation drift | Inspect Git diffs and traceability links to identify changes affecting documentation, examples, manifests, recipes, skills or compatibility evidence; flag missing updates for verification. |
| Context budget and duplication | Measure document size and token estimates; detect exact duplicate passages and flag possible stale references. Establish budgets from representative agent tasks. |
| Semantic quality and freshness | Independent Documentation Reviewer checks factual accuracy against code, contracts, tests and versions, clarity, completeness and actionable guidance. |
| Anti-slop and redundancy | Independent Anti-Slop Reviewer identifies filler, unnecessary complexity, semantic duplicates and obsolete content; recommend precise edits, consolidation or removal. |

Run deterministic checks first, then independent semantic reviews in separate contexts where practical. For documentation-only PRs, use Documentation and Anti-Slop review roles; add Specification, Architecture, Test or Security review when changes affect their domains. Review evidence and challenge unsupported claims or inconsistent findings for significant changes. Reviewers assess content quality, not whether AI authored it.

Bind concise, evidence-backed findings to the reviewed revision using the common structured review format. Resolve blocking findings and re-run affected checks after edits. Treat heuristic duplication, size and staleness warnings as signals for review, not proof of defects. Periodically prune and consolidate documentation, preserving accepted decisions and evidence. Start with Markdown, manifests, tests and simple checks; select tools, thresholds and risk-based review budgets during harness design.

### Tooling

A custom CLI or MCP server may eventually expose registry, configuration and verification operations.

Both should consume the same underlying specifications and structured knowledge.

Neither is required for the initial implementation.

The initial agent interface consists of repository documentation, manifests, skills, executable examples and tests.

### Agent permissions

Agents must not assume that capability availability implies authorization to execute it.

Operations affecting external services, production data, physical devices or firmware must respect explicit permissions and appropriate approval boundaries.

## 7. Application Recipes

**Recipe Standard · Working proposal.**

A recipe gives an agent a tested way to add a complete feature to an Exact application.

It combines SDK capabilities, defines the feature's observable behavior and includes tests the agent can run after adapting it.

The application owns its screens and visual design.

The distinction between SDKs, capabilities, recipes and skills is defined in the root README.

### Headless-first

Recipes must remain independent of visual design.

They may define observable states, actions, events, validation rules and behavior that can be consumed by a user interface.

They must not require a particular screen layout, component library or design system.

The initial recipes exclude ready-made screens, design systems and UI generation. An optional visual layer requires explicit approval of a future standard.

### What a recipe contains

| Component | What the agent can learn or use |
| --- | --- |
| Manifest | Identifier, version, required modules, compatibility and input parameters. |
| Functional specification | The user outcome, scope and criteria for completion. |
| Behavior and state | Operation sequence, observable states and events, failure handling and recovery. |
| Data contracts | Data types, validation rules and which component owns persistence. |
| Reference implementation | Working code that uses the SDKs and passes the recipe's tests. |
| Configuration | Service setup, dependencies, permissions and environment variables. |
| Security and constraints | Authorization requirements, platform limits and prohibited operations. |
| Acceptance tests | Repeatable checks of the feature's behavior after integration. |
| Agent instructions | How to apply the recipe, what can be adapted and how to verify the result. |

Match the detail to the feature.

A simple subscription may need only its input, emitted values and cancellation behavior.

A multi-step device setup needs to describe partial completion and recovery.

These components represent required knowledge where applicable, not a mandatory list of separate files.

### Example 1 — Firebase Authentication

> Add email registration and sign-in to my app using Firebase.

#### Feature scope

The proposed recipe covers:

- Email/password registration.
- Sign-in.
- Sign-out.
- Password reset.
- Email verification.
- Session restoration after an app restart.
- Session expiry and authentication errors.

#### Manifest excerpt

The platforms below are proposed targets.

```json
{
  "id": "firebase-authentication",
  "requires": [
    "firebase-app",
    "firebase-auth"
  ],
  "platforms": [
    "ios",
    "android"
  ]
}
```

#### State contract

On startup the app observes `restoring`, followed by `signedIn` or `signedOut`.

A failed sign-in exposes an authentication error and leaves the user signed out.

If an existing session can no longer be restored or renewed because it has expired, the app receives a session-expired reason and can request sign-in again.

Email verification is a separate account attribute: a signed-in user can still have an unverified address.

#### Reference implementation

The recipe would supply Firebase initialization, session handling, authentication operations and error mapping.

The agent can wire those into the client's architecture.

The host app supplies the login screen.

#### Example acceptance checklist

These are proposed checks.

An agent integrating the recipe records the observed result for each one.

- [ ] Register a new account and verify that the expected user exists.
- [ ] Sign in with valid credentials and observe a signed-in session.
- [ ] Submit an incorrect password and observe the expected authentication error.
- [ ] Restart the app and confirm that a valid session is restored.
- [ ] Sign out and confirm that local session state is cleared.
- [ ] Complete a password reset and sign in with the new password.

The full suite would also exercise email verification and session expiry.

Completion requires passing the applicable checks in the integrated app.

### Example 2 — BLE Device Onboarding

The goal is to configure a physical device and bind it to the signed-in user's account.

Device configuration and account binding can succeed or fail independently.

| Step | Operation | Responsible component |
| --- | --- | --- |
| 1 | Verify the user session. | Firebase Auth |
| 2 | Check the required Bluetooth permissions. | BLE SDK |
| 3 | Discover compatible devices. | BLE SDK |
| 4 | Connect and identify the selected device. | BLE SDK |
| 5 | Apply device configuration. | Provisioning SDK |
| 6 | Authorize the request and bind the device to the account. | Firebase / application backend |
| 7 | Verify the device configuration and the stored account binding. | BLE + Firestore |

#### Recovery belongs in the recipe

If permission is denied, stop before scanning and expose the missing permission to the app.

If the connection drops during provisioning, reconnect and read back the device's state before deciding which operations to repeat.

If configuration succeeds but the backend write fails, expose the pending account binding.

On retry, check the existing binding and authorization before writing.

Report completion once both the device and backend checks pass.

### Proposed repository layout

All paths below are relative to `recipes/firebase-authentication/`.

| Path | Contents |
| --- | --- |
| `README.md` | Feature summary, prerequisites and entry points. |
| `recipe.json` | Machine-readable manifest. |
| `SPEC.md` | Functional scope, behavior, constraints and acceptance criteria. |
| `SKILL.md` | Instructions for the agent applying the recipe. |
| `contracts/` | Types, states and events consumed by the app. |
| `reference/` | Adaptable reference implementation. |
| `configuration/` | Service and permission configuration. |
| `tests/acceptance/` | Checks of user-visible outcomes. |
| `tests/integration/` | Checks across SDK, service and device boundaries. |

This structure is illustrative.

For a simple recipe, the functional specification and usage documentation may be consolidated into its README.

Create additional files only when they provide a clear benefit.

### Candidate recipes

| Recipe | Modules | Estimated complexity |
| --- | --- | --- |
| Authentication | Firebase App, Auth | Low |
| User Profile | Auth, Firestore, Storage | Low |
| Push Registration | Auth, Messaging | Low |
| Realtime Data Subscription | Firestore | Low |
| Device Discovery & Connection | BLE | Medium |
| Persistent BLE Connection | BLE | Medium |
| Device Onboarding | BLE, Auth, Firestore, Provisioning | High |
| Sensor Data Collection | BLE, Firestore, Offline | High |
| Firmware Update & Recovery | BLE, OTA | High |
| Reliable Label Printing | Printing, Storage | High |

These are candidate implementations, not available features or committed delivery milestones.

### Distribution and MVP scope

An agent can copy the reference code, adapt it to the host app and rerun its tests.

Subject to the applicable license, the team owns its adapted application code.

Open Mobile maintains the SDKs as libraries.

SDK updates are delivered through versioned dependencies.

Recipe updates should be applied through explicit migrations or reviewed changes to application code.

Customized application code must not be silently overwritten.

**MVP delivery:** versioned files and tests in the repository.

Design assets, ready-made screens, a recipe runtime, a custom installer and additional infrastructure are outside the initial scope.

## 8. Native and Hardware Adapter Standard

Open Mobile should separate reusable capability APIs from vendor-specific and platform-specific implementations where practical.

### Adapter responsibilities

An adapter should translate a shared capability contract into the operations provided by a specific platform, device, protocol or vendor SDK.

For example:

```text
Application
    |
Open Mobile Printing API
    |
    +-- Zebra Adapter
    +-- Brother Adapter
    +-- Epson Adapter
```

Each adapter should declare the functionality it actually supports.

Unsupported features must not appear to be available through the shared API.

Vendor-specific functionality may be exposed explicitly when it cannot be represented accurately by the common contract.

### Hardware profiles

Hardware profiles should describe relevant properties such as:

- Manufacturer.
- Device model.
- Protocol.
- Connection type.
- Firmware version.
- Supported capabilities.
- Known limitations.
- Configuration requirements.
- Available verification evidence.

The exact profile schema should emerge from reference hardware integrations.

### Separation of concerns

Hardware-specific behavior should remain in adapters or device profiles rather than leaking into unrelated application logic.

Framework adapters should not duplicate reusable hardware communication logic.

### Extensibility

The adapter architecture should allow additional devices and manufacturers to be supported without redesigning the entire module.

Third-party adapter contributions may be supported after the initial standards have been validated.

## 9. Verification Standard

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

Assign maturity based on evidence and applicable Definition of Done and release requirements. Do not infer maturity solely from a verification level. Maintain compatibility matrices at capability and configuration level; distinguish verified, unverified and known incompatible configurations. Revalidate affected claims after relevant changes. Physical evidence is required for hardware-dependent compatibility claims, not a universal prerequisite for all modules.

### Verification evidence

A verification record should identify, where applicable:

- Module and version.
- Framework and version.
- Native SDK and version, where applicable.
- Operating system and version.
- Device model.
- Firmware version.
- Test scenario.
- Test environment.
- Test result.
- Execution date.
- Supporting logs or artifacts.
- Known limitations.

A result applies to the configuration and behavior that were tested.

Distinguish implemented behavior, tested behavior, verified compatibility, untested assumptions and known limitations in verification and completion reports.

An untested configuration must be identified as unverified.

### Verified releases

A release may reference its supporting verification evidence.

Relevant verification should be repeated when changes to the module, framework, operating system, vendor SDK or firmware may invalidate previous results.

Compatibility claims must not be broader than their supporting evidence.

### Failure reporting

Failed, skipped and blocked tests must be reported accurately.

A skipped test must not be represented as a successful test.

## 10. Hardware Testing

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

## 11. Agent Evaluations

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

Where practical, compare Open Mobile integrations against equivalent tasks using alternative libraries or direct vendor documentation.

Comparisons should use equivalent requirements, environments and evaluation criteria.

Record the agent, model, tool configuration and relevant versions.

Benchmark results should not be generalized beyond their tested conditions.

No performance or success-rate targets should be represented as achieved until measured.

## 12. Security and Privacy

Security requirements apply to SDKs, recipes, tools, agents and verification infrastructure.

### General requirements

- Use explicit permissions.
- Apply least privilege.
- Use secure defaults.
- Validate untrusted inputs.
- Protect credentials and sensitive application data.
- Document external network dependencies.
- Avoid hidden telemetry.
- Do not include secrets in examples, manifests or test results.

### Security principles and dependency governance

Apply Security by Design, Secure by Default, Principle of Least Privilege, Defense in Depth, Explicit Trust Boundaries, Fail Secure, Privacy by Design and Data Minimization. Use proportionate threat modeling for significant features and changes.

Minimize dependencies and justify new ones. Control build and test dependency versions and document supported dependency ranges for distributed modules. Assess dependency health, vulnerabilities, license compatibility and software supply-chain risk. Significant production dependencies require prior approval.

### Security harness

MVP requirements: secret scanning, dependency vulnerability scanning, license scanning, applicable static application security testing (SAST), permission validation and automated vulnerability monitoring.

Before public release, generate a software bill of materials (SBOM) and build provenance appropriate to the distributed artifacts, and prepare `SECURITY.md` with supported versions, private vulnerability reporting and coordinated disclosure procedures. Evaluate artifact signing during distribution design. Use fuzzing according to risk; external security audits are deferred.

Triage vulnerability findings, assess affected modules and versions, prepare scoped fixes, run regression and compatibility checks, and obtain required review and release approval. Use established tools where practical; specific tools and severity-based release thresholds will be selected during harness and release design.

### Device security

Hardware capabilities should account for:

- Device identification.
- Authorization.
- Secure communication.
- Credential handling.
- Ownership and account binding.
- Firmware integrity where relevant.
- Recovery from interrupted operations.

A recipe must not treat device discovery or connection as proof of ownership.

### Agent security

Agent instructions and external device responses must not be treated as authorization to bypass application security.

Apply agent sandboxing where practical, secrets isolation, explicit tool permission boundaries, untrusted input handling, prompt injection resistance, protected policies and auditability of significant operations. Respect application and device authorization when running security checks. Agents must not expand their own permissions or change protected policies without approval.

Sensitive operations should have explicit authorization boundaries.

Operations that modify firmware, production data or device configuration must account for failure and recovery.

## 13. Distribution, Versioning and Maintenance

Modules, recipes, skills and specifications should be versioned.

### Module distribution

Modules should use the package distribution and dependency mechanisms supported by the target framework.

Applications should be able to adopt individual modules independently.

The final package naming and distribution conventions must be validated through the reference implementations.

### Versioning

Versioning should distinguish compatible changes from breaking changes.

Semantic Versioning is the accepted convention for public releases.

Compatibility information should refer to explicit versions or version ranges.

### Release gates

Apply the Level 3 Definition of Done and mandatory gates for build, tests, contracts, architecture, security, licensing, documentation, compatibility, clean installation, Agent Evals, discoverability and human release approval. A failed, missing or blocked mandatory result prevents release. Mutation testing initially remains reporting-only as defined in the testing policy.

Use focused PRs, applicable automated checks and independent review, then verify the release candidate in a clean application before explicit human approval and publication. Bind verification and provenance to the exact source revision and release artifact. Publish immutable, versioned artifacts, support independent module releases where dependencies permit, and retain reproducible build instructions and a recovery plan for defective releases. Verify published packages and monitor post-release issues.

#### Documentation gate

Treat documentation as part of the merge and release candidate, not a separate post-release task. Use the [documentation verification layers](#documentation-verification-layers) and protected risk-based review routing to require applicable deterministic checks and independent semantic reviews of affected documentation and code changes.

For public API or capability changes, verify the corresponding contracts, documentation, examples, manifests, skills, recipes, compatibility evidence and Agent Resources. Review the release candidate against its actual version and packaged contents. Missing or failed mandatory checks, stale or unsupported compatibility claims, and unresolved blocking review findings prevent the applicable merge or release. A valid structured report with a passing status and supporting evidence is required for every mandatory review; absent, malformed or outdated reports do not count as passes.

Use revision-bound findings and re-run affected checks after corrections. The deterministic policy engine evaluates required statuses and unresolved findings; disagreements about semantic findings are resolved through independent review or human judgment, not a majority vote or an implementation agent's self-approval. Apply existing human approval boundaries and the limited direct-main exception for explicitly requested minor documentation changes.

Do not allow agents to approve their own releases or bypass protected checks. Use GitHub Actions and protected merge and release rules as specified in the [MVP harness implementation](#mvp-harness-implementation). Select individual verification tools, review routing rules, severity criteria, thresholds and distribution mechanisms during harness design.

### Migrations

Breaking changes should provide:

- A description of the change.
- Affected APIs and capabilities.
- Required migration steps.
- Updated configuration requirements.
- Verification instructions.

Where practical, migrations should be machine-readable and executable.

### Continuous maintenance

Apply Continuous Compatibility, Upstream Monitoring, Automated Impact Analysis, Proactive Maintenance, Backward Compatibility, Deprecation Policy, Migration-first Breaking Changes, Continuous Revalidation, Maintenance Automation and Self-healing CI.

Monitor relevant Exact runtime, API and toolchain changes; Firebase SDKs, APIs and configuration; iOS, Swift and Xcode; Android SDK, Kotlin and Gradle; dependency versions, vulnerabilities and licenses. Include hardware firmware, protocols and vendor SDKs when hardware capabilities enter scope.

Use the MVP GitHub Actions harness to detect relevant updates, identify affected modules and contracts, run targeted compatibility checks, and prepare scoped maintenance PRs when fixes are needed. Reuse deterministic checks, independent risk-based review and human approval boundaries. Update documentation and compatibility evidence after verification. Agents may diagnose and repair CI failures but must not weaken checks, alter protected policies or bypass release gates.

When changing existing functionality, assess compatibility and update affected tests and capability metadata.

Maintain machine-readable compatibility records at capability and configuration level. Distinguish Verified, Unverified, Incompatible and Revalidation Required; record Deprecated independently as a lifecycle designation so it does not erase compatibility evidence. Mark affected evidence for revalidation when upstream or implementation changes may invalidate it.

Define supported versions based on actual evidence, maintenance cost and user needs rather than promising every historical configuration. Preserve public contracts where practical; breaking changes require prior approval, versioning, migration guidance and updated verification. Start with monitoring, targeted tests and agent-assisted PRs; defer a standalone maintenance platform and advanced automation until justified.

### Licensing boundaries and ownership

Open Mobile adopts an open-core model with modular commercialization.

The following principles are accepted:

1. The main repository is intended to become public.
2. All Open Mobile Firebase integrations will be open source and free to use, including commercial use by organizations of any size, without organization-size or revenue restrictions, under Apache-2.0.
3. Separate closed-source commercial modules and products are permitted.
4. Commercial modules may use public contracts and extend the ecosystem.
5. Public modules must not require commercial modules.
6. Applications must not require a connection to an Open Mobile licensing server at runtime.
7. External contributions are permitted.
8. Customers retain control of their application code, subject to applicable third-party license terms.
9. Individual modules may have different licensing terms and must explicitly declare their applicable license.
10. Confidential business strategy, pricing and partnerships must remain outside the public repository.

#### Accepted licensing policy

| Asset | License or policy |
| --- | --- |
| Public Firebase SDKs | Apache-2.0 |
| Example code | Apache-2.0 |
| Recipe reference implementations | Apache-2.0 |
| Agent Skills | Apache-2.0 |
| Manifests and technical specifications | Apache-2.0 |
| Descriptive documentation and articles | CC BY 4.0 (CC-BY-4.0) |
| Closed-source modules | Commercial license |
| Open Mobile name and logo | Separate brand usage policy |

Apply the appropriate license notices and attribution to distributed assets, including third-party material. Clearly distinguish technical specifications and code examples from descriptive documentation where they coexist.

The license texts, repository and package-level notices, contribution procedures, detailed commercial terms and brand usage policy must be prepared before the relevant public release. This decision records the licensing policy; it is not itself a license grant.

Licensing mechanisms should not introduce unnecessary runtime dependencies or undisclosed data collection.

No module should be published under assumed licensing terms.

## 14. Initial Reference Implementations and MVP Scope

The initial reference modules should validate the architecture rather than merely populate the module catalog.

**Accepted scope (2026-12-10):** Firebase-first, targeting Expo Exact. BLE and other physical-device integrations are outside the MVP.

| Firebase module | Priority |
| --- | --- |
| Firebase App | P0 |
| Authentication | P0 |
| Cloud Firestore | P0 |
| Cloud Storage | P0 |
| Cloud Messaging | P0 |
| Crashlytics | P0 |
| Analytics | P1 |
| Remote Config | P1 |
| Cloud Functions (client integration) | P1 |
| App Check | P1 |
| Realtime Database | P1 |
| Performance Monitoring | P1 |

P0 defines the core MVP. P1 extends the MVP before or after the first public release, depending on implementation complexity. Priorities do not imply verified support or committed release dates.

### Firebase reference implementations

Validate:

- External service and native module integration.
- Independent module installation and composition.
- Configuration and applicable platform permissions.
- Typed APIs, asynchronous events, session and lifecycle handling.
- Structured errors and recovery behavior.
- Capability manifests, agent instructions and integration testing.

### Initial recipe

Firebase Authentication is the proposed first recipe.

It should validate the relationship between SDKs, capabilities, reference implementations, skills and acceptance tests.

### Deferred hardware validation

BLE remains a future reference implementation for device discovery, asynchronous events, GATT operations, connection recovery, physical verification and hardware compatibility records. Hardware-specific quality requirements remain applicable when hardware modules are introduced.

See [BACKLOG.md](BACKLOG.md) for deferred capabilities and tooling.

## 15. Architecture Decisions and Open Questions

### Engineering governance

The following engineering governance principles are accepted. [AGENTS.md](../AGENTS.md) defines the operational rules.

| Area | Accepted direction |
| --- | --- |
| Agent Autonomy | Always / Ask First / Never boundaries; routine implementation within approved scope is autonomous. |
| Context Engineering | Task Router, progressive disclosure and scoped instructions; evaluate optional code and knowledge graph navigation tools later. |
| Engineering Harness | Reproducible workflows, GitHub Actions orchestration for the MVP, automated enforcement and continuous improvement from actual task outcomes. |
| Knowledge Management | Preserve verified, reusable findings and resumable task state in authoritative resources. |
| Git Workflow | Task-scoped branches, worktrees for parallel work, focused PRs, Conventional Commits, CI and independent review for significant changes; no agent self-merge. Minor documentation changes on main require an explicit user request. |
| Self-improvement | Analyze recurring failures, add regression coverage or improve the harness; compare against baselines where practical. Changes to evaluation criteria, approval boundaries and global rules require approval. |
| Discoverability by Design | Public modules satisfy applicable discovery requirements; see Section 6 and the P0 Discovery Checklist. |
| Vendor Independence | Portable instructions, open data formats, provider-independent tools and comparable evaluations. |

The initial harness should be minimal, useful and progressively improved. Specific build tools, CI workflows, graph tooling, evaluation implementations and automated checks will be selected during technical discovery and harness design. The accepted principles do not imply that these tools are already implemented.

Keep the repository usable without graph navigation tooling. Evaluate optional tools against the [navigation task in the backlog](BACKLOG.md#engineering-harness-follow-up).

Use portable `AGENTS.md` and `SKILL.md` instructions, Markdown, JSON and JSON Schema, standard tooling and provider-independent verification. Vendor-specific integrations may supplement authoritative knowledge and should link to it. Compare agent performance with common tasks and acceptance criteria. Supporting every coding tool is outside the MVP requirements.

### Layered verification and independent review

Use deterministic-first verification: executable checks for build, tests, architecture, schemas, API differences, security, documentation consistency and applicable mutation testing. Separate semantic review from implementation. Use specialized independent reviewers for specification, architecture, code, tests, documentation and anti-slop, security and adversarial verification according to change risk. Reviewers should work in separate contexts where practical, and support significant findings with evidence. Multiple model providers are an optional experiment, not a requirement or a guarantee of independence.

Route reviews using protected rules based on the change scope, affected contracts, dependencies and risk. Agents may escalate risk but must not unilaterally lower mandatory requirements. Apply incremental verification to changed and affected areas; use broader independent and adversarial review for significant or sensitive changes. Documentation review combines deterministic checks with independent semantic assessment of accuracy, clarity, brevity, freshness and redundancy.

Return concise, schema-validated review results with reviewer identity or role, source revision, status, rule, severity, affected location, finding, evidence and required action where applicable. Bind results to the reviewed revision; invalidate affected results after subsequent changes. Deterministic policy rules evaluate mandatory checks and unresolved blocking findings, rather than asking an LLM to decide whether to bypass them. Review findings may require independent resolution or human judgment; semantic assessments are not deterministic.

Protect quality policies, review routing, gate configuration and evaluation criteria from unilateral modification by implementation agents. Reducing required checks or review scope and changing protected policies or accepted evaluation criteria requires approval. Enforce separation of duties and existing human approval boundaries. The harness governs agents, not the reverse.

#### MVP harness implementation

Use GitHub Actions as the selected deterministic orchestration mechanism for the MVP. Implement:

- Version-controlled quality rules, check configuration and risk-based review routing.
- Reusable verification scripts for code, contracts and documentation.
- Specialized reviewer instructions and portable Agent Skills.
- Structured JSON review and verification reports, validated against versioned schemas and bound to the reviewed revision.
- Protected merge and release rules that enforce mandatory checks and human approval boundaries.

Keep verification logic portable and callable outside GitHub Actions where practical. Do not build a custom multi-agent platform for the MVP. Select concrete verification tools, LLM providers and models, thresholds, required reviewer combinations and review budgets experimentally using measured quality, cost and latency. This is the accepted implementation direction, not a claim that the harness is operational.

Maintain reproducible bootstrap, build, lint, test and verification workflows.

### Specification policy

Classify each task before implementation according to its complexity, risk and impact:

| Level | Required preparation |
| --- | --- |
| Small Change | Task description and acceptance criteria; no separate specification document is required. |
| Feature | Functional and technical specification before implementation. |
| Architectural Change | Specification, impact analysis and explicitly approved architectural decision before implementation. |

Agents may prepare specifications autonomously but must not expand an approved scope or bypass Ask First requirements. Update existing specifications where applicable rather than creating duplicate documents. Keep specifications as short as the task permits while retaining verifiable acceptance criteria.

### Specification standard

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

Store feature and task specifications in `docs/specs/`. Store machine-readable specifications, schemas and contracts in `specs/`, following the module standard for module-local contracts. Create directories only when they have useful content; no specification generator is required initially.

### Specification lifecycle

Use Markdown specifications with lightweight YAML metadata: `id`, `title`, `status`, `type` and `module` where applicable.

The normal lifecycle is Draft → In Review → Approved → In Progress → In Verification → Completed. Exceptional states are Blocked, Rejected and Superseded.

Agents may draft specifications, implement approved work and update progress. A human or independent agent reviews the specification. Agents may approve specifications within previously approved scope; architectural changes, scope extensions and other Ask First decisions require explicit human approval. Completion requires actual verification against the acceptance criteria and applicable review.

If new evidence invalidates or exposes a gap in a specification, document the problem, propose the change and obtain approval whenever it affects approved scope, acceptance criteria or another Ask First boundary. Update the specification before continuing affected implementation. Never weaken criteria merely to make work pass.

Keep current status, completed work, unresolved blockers and next steps in the specification or its linked task so another agent can resume without prior conversation history.

### Task decomposition

Decompose larger approved specifications into focused, independently verifiable tasks. Each task records its objective, scope, dependencies, inputs (relevant knowledge, contracts and files), expected outputs, acceptance criteria, verification method and current status.

Establish shared public contracts before parallel implementation. Make dependencies explicit, coordinate overlapping file ownership, and parallelize only independent work. Leave sufficient progress and context for another agent to resume. Agents may propose the decomposition autonomously without expanding approved scope.

Use Markdown specifications, GitHub Issues, pull requests, task-scoped branches and worktrees as appropriate. A custom orchestration system, workflow engine or separate task database is not required initially.

### Contract-driven development

Define public contracts before implementation and parallel work. Public contracts specify the applicable API signatures and data types, events, errors, state transitions, lifecycle, permissions, side effects, compatibility guarantees and observable behavior. Keep a single authoritative definition and prefer machine-readable formats where practical.

Public contracts are documented, versioned and tested. Internal interfaces are implementation details and are not stable extension points for consumers. Native implementations must satisfy common behavioral guarantees and document unavoidable platform differences. Verify implementations through contract tests.

Use Semantic Versioning for public releases. Breaking public contract changes require prior human approval, appropriate versioning, migration guidance and updated verification evidence. Do not select a contract format or code generator until technical discovery validates the target framework's mechanisms.

### Traceability

Maintain end-to-end, bidirectional traceability between significant requirements, specifications, public contracts, implementation, tests, verification evidence and releases. Use stable identifiers for significant requirements and specifications, and links to relevant contracts, code, tests, issues, pull requests and versioned verification records. Keep traceability proportional to complexity; individual methods and tests do not require separate identifiers unless useful.

Use these links for impact analysis before changing requirements, contracts or dependencies, and to identify affected tests and compatibility evidence. Automate consistency checks where practical. Incrementally derive engineering knowledge graph relationships from authoritative artifacts rather than maintaining duplicate records or requiring a graph database initially.

### Success criteria and measurement

Evaluate the effectiveness of the engineering process separately from product correctness, agent integration experience and adoption.

| Area | Metrics |
| --- | --- |
| Engineering effectiveness | Task Success Rate, First-pass Success Rate, Lead Time, Cost per Successful Task, Token Efficiency, Human Intervention Rate, Rework Rate, Escaped Defects. |
| Product quality | Contract Compliance, Mutation Score, Verified Capability Coverage, Compatibility Coverage, Regression Rate, Documentation Accuracy, Documentation Freshness, Maintenance Lead Time. |
| Agent Experience (AX) | Discovery Rate, Capability Selection Accuracy, Integration Success Rate, Time to Working Integration, Hallucinated API Rate, Recovery Success Rate, Context Efficiency. |
| Adoption and discoverability | AI Recommendation Rate, Coding Agent Adoption, Organic Discoverability, Package Downloads, Active Integrations (where reliably measurable), External Contributions. |

Prioritize agent task success, verified software quality, cost, elapsed time and integration success in the MVP. Add adoption metrics after public release; use privacy-respecting, reliable measurements without hidden telemetry. Do not equate downloads or recommendations with active usage. Hardware metrics follow the introduction of hardware modules.

#### Measurement-driven improvement

Apply Baseline-first, Empirical Engineering, Controlled Experiments, Evaluation Integrity, Metric-driven Improvement, Quality-adjusted Cost and Continuous Benchmarking. Avoid optimizing proxy metrics at the expense of actual outcomes (Goodhart's Law).

Use representative tasks with versioned starting environments, acceptance criteria and evaluator configurations. Record model/tool versions, actual outcomes, cost, token usage where observable, time and human interventions. Define units, denominators, observation windows and missing-data handling before comparing results. Use repeated comparable runs where practical; distinguish required human approvals from corrective interventions. Include failed attempts when measuring cost per successful task.

Establish a baseline before choosing quantitative targets. State a hypothesis, run a controlled experiment, repeat comparable evaluations, compare quality, cost and time, and adopt or reject the change based on evidence. Do not silently change evaluation criteria or claim unmeasured improvements. Keep benchmark tasks and results reproducible; protect evaluation integrity from implementation agents.

Investigate the cause of recurring failures. Propose or add a focused regression test, eval, diagnostic, instruction or tooling improvement. Apply the baseline comparison where practical and record verified findings.

### Foundation decisions complete

All six foundation areas are accepted: MVP Scope, Licensing and Ownership, Engineering Governance, Specification-driven Development, Quality Governance, and Success Criteria. This closes the foundation decision phase, not technical discovery or implementation.

See the [roadmap and resume checkpoint](ROADMAP.md) for delivery stages, dependencies and next steps. Retain unresolved technical questions and approval boundaries.

### Current decisions

| Decision | Status |
| --- | --- |
| SDK modules are independently usable. | Current direction |
| Expo Exact is the initial framework target. | Current direction |
| Recipes are headless-first. | Accepted |
| Engineering governance: all eight areas in this section are accepted. | Accepted |
| Specification policy: Small Change, Feature and Architectural Change require proportionate preparation. | Accepted |
| Common specification standard and separation of task specifications from machine-readable contracts. | Accepted |
| Specification lifecycle with lightweight metadata, explicit approval boundaries and resumable progress. | Accepted |
| Task decomposition: focused, independently verifiable tasks with explicit dependencies and resumable progress. | Accepted |
| Contract-driven development: contract first, public/internal separation, contract tests, Semantic Versioning and approved breaking changes. | Accepted |
| Traceability: stable identifiers, bidirectional links, impact analysis and verification evidence proportional to task complexity. | Accepted |
| Specification-driven development: all six areas are accepted. | Accepted |
| Three-level Definition of Done: Task Done, Module Done and Release Ready; completion requires applicable verification evidence. | Accepted |
| Testing policy: risk-based software tests and independent Agent Evals, isolated Firebase test environments, and regression-first verification. | Accepted |
| Mutation testing: incremental, risk-based test effectiveness analysis in the MVP harness; reporting first, baseline-driven thresholds later. | Accepted |
| Architecture enforcement: executable architecture rules and incremental automated checks using existing tools where practical. | Accepted |
| Verification levels V0–V5 and independent maturity levels M0–M2 / Deprecated; capability-level evidence, compatibility matrices and continuous revalidation. | Accepted |
| Security and dependency governance: secure defaults, least privilege, supply-chain controls, agent isolation, security harness and public-release security artifacts. | Accepted |
| Documentation quality: concise, actionable, version-aware documentation; deterministic checks, independent Documentation and Anti-Slop review, freshness and deduplication. | Accepted |
| Release gates: mandatory evidence, revision-bound documentation and code review, immutable artifacts, provenance and human approval. | Accepted |
| Layered verification: deterministic-first checks, risk-based independent agent review, commit-bound structured findings and protected quality policies. | Accepted |
| MVP harness: GitHub Actions orchestration, versioned rules, verification scripts, reviewer Skills, JSON reports and protected merge/release rules; no custom multi-agent platform. | Accepted |
| Compatibility and maintenance policy: upstream monitoring, impact analysis, machine-readable compatibility, targeted revalidation and reviewed maintenance PRs. | Accepted |
| Quality governance: all eight areas are accepted. | Accepted |
| Success criteria: engineering effectiveness, product quality, AX, adoption and baseline-first controlled improvement. | Accepted |
| Foundation decisions: all six areas are accepted. | Accepted |
| Discoverability by Design is a product principle and a public-module release requirement. | Accepted |
| Open core with modular commercialization and the ten licensing and ownership principles in Section 13. | Accepted |
| Licensing policy: Apache-2.0 for public technical assets, CC-BY-4.0 for descriptive documentation, commercial terms for closed modules and separate brand rules. | Accepted |
| Firebase-first MVP: six P0 modules and six P1 extensions; BLE and physical-device integrations deferred. | Accepted |
| Visual design integration is outside the MVP. | Deferred |
| Public documentation excludes confidential business strategy. | Accepted |
| Native implementations should be reusable where practical. | Current direction |
| Hardware compatibility claims require physical evidence. | Current direction |

### Working proposals

| Proposal | Status |
| --- | --- |
| Machine-readable module manifests | Proposed |
| Capability Registry | Proposed |
| Knowledge Graph derived from manifests | Proposed |
| Structured error and recovery contracts | Proposed |
| Verification levels V0–V5 | Accepted; see Section 9 |
| Hardware adapter standard | Proposed |
| Agent evaluation methodology | Proposed |
| Semantic Versioning | Accepted; see Contract-driven development |
| Automated upstream maintenance | Accepted initial scope; see Continuous maintenance |

### Open questions

- How are external native modules packaged and distributed in Exact?
- Which responsibilities require a shared Open Mobile core?
- What is the minimum useful capability manifest?
- What is the appropriate public API convention?
- How should platform-specific functionality be exposed?
- How should module compatibility records be represented?
- How should verification evidence be stored and published?
- What is the minimum useful hardware test environment?
- How should recipe migrations be represented?
- How should Agent Skills be distributed and discovered?
- How should license notices, third-party attribution, contribution terms, commercial license agreements and brand usage rules be implemented before public distribution?

### Decision management

Keep architecture decisions in this document while the project remains small.

Introduce separate Architecture Decision Records when the number or complexity of decisions justifies them.

Document the context, rationale, alternatives and consequences of important decisions. For a significant architectural change, identify the affected decision, obtain approval before implementation and update the authoritative architecture documentation. Mark unresolved decisions and technical assumptions explicitly.

Do not treat a working proposal as an accepted architectural decision without explicit approval.
