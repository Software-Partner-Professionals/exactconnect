# Open Mobile — Architecture

**Status:** Draft

This document defines the architecture and proposed technical standards of Open Mobile.

Product vision, guiding principles and product scope are defined in [README.md](../README.md).

Repository-wide instructions for AI agents are defined in [AGENTS.md](../AGENTS.md). See [Engineering](ENGINEERING.md) for specifications, verification, release and the MVP harness.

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

See [Architecture enforcement](ENGINEERING.md#architecture-enforcement) for checks that enforce these boundaries.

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

The requirements apply where relevant to the module. See the [Definition of Done](ENGINEERING.md#definition-of-done) for completion criteria.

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

Keep local instructions concise and link them to the relevant contracts, implementation and tests. See [Documentation quality](ENGINEERING.md#documentation-quality) for documentation standards and review.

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

See [Verification Standard](ENGINEERING.md#verification-standard).

## 10. Hardware Testing

See [Hardware Testing](ENGINEERING.md#hardware-testing).

## 11. Agent Evaluations

See [Agent Evaluations](ENGINEERING.md#agent-evaluations).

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

Modules, recipes, skills and specifications should be versioned. See [Release gates](ENGINEERING.md#release-gates) for release verification and approval.

### Module distribution

Modules should use the package distribution and dependency mechanisms supported by the target framework.

Applications should be able to adopt individual modules independently.

The final package naming and distribution conventions must be validated through the reference implementations.

### Versioning

Versioning should distinguish compatible changes from breaking changes.

Semantic Versioning is the accepted convention for public releases.

Compatibility information should refer to explicit versions or version ranges.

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

### Foundation decisions complete

All six foundation areas are accepted: MVP Scope, Licensing and Ownership, Engineering Governance, Specification-driven Development, Quality Governance, and Success Criteria. This closes the foundation decision phase, not technical discovery or implementation.

See the [roadmap and resume checkpoint](ROADMAP.md) for delivery stages, dependencies and next steps. Retain unresolved technical questions and approval boundaries.

### Current decisions

| Decision | Status |
| --- | --- |
| SDK modules are independently usable. | Current direction |
| Expo Exact is the initial framework target. | Current direction |
| Recipes are headless-first. | Accepted |
| [Engineering governance](ENGINEERING.md#engineering-governance): all eight areas are accepted. | Accepted |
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
| Verification levels V0–V5 | Accepted; see [Verification levels](ENGINEERING.md#verification-levels) |
| Hardware adapter standard | Proposed |
| Agent evaluation methodology | Proposed |
| Semantic Versioning | Accepted; see [Contract-driven development](ENGINEERING.md#contract-driven-development) |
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
