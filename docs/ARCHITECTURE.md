# ExactConnect — Architecture

This document describes ExactConnect's system design and technical standards. The [decision index](#current-decisions) and [working proposals](#working-proposals) record the approval status of individual designs. See the [roadmap checkpoint](ROADMAP.md#current-checkpoint) for delivery status.

Product vision, guiding principles and product scope are defined in [README.md](../README.md).

Repository-wide instructions for AI agents are defined in [AGENTS.md](../AGENTS.md). See [Engineering](ENGINEERING.md) for specifications, verification, release and the MVP harness.

Unless explicitly marked as implemented or verified, technical examples in this document represent working proposals.

## 1. Architecture Overview

ExactConnect is a collection of independent SDK modules for mobile apps.

It complements existing mobile application frameworks by providing reusable integrations, machine-readable capabilities, application recipes, agent instructions and verification evidence.

ExactConnect does not introduce a mandatory application runtime.

### Architectural layers

```mermaid
flowchart TD
    accTitle: ExactConnect architectural layers
    accDescr {
        Solid arrows show how the layers work together. Dotted arrows
        connect the registry to the modules it describes and verification
        to the layers it checks.
    }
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

Applications and coding agents can use Agent Skills, follow application
recipes or call SDK modules directly. Skills guide agents through recipes
and the capability registry, which describes the modules. Recipes use
SDK modules. A module can call a framework adapter, which delegates to
native code to reach platform APIs, vendor SDKs or devices. Verification
covers recipes, modules and native implementations.

These layers represent responsibilities rather than mandatory runtime dependencies.

Not every module requires a native implementation, a framework adapter or a recipe.

### Architecture constraints

- Modules must be independently usable.
- Shared infrastructure should remain minimal.
- Modules should use the mechanisms provided by the target framework where appropriate.
- ExactConnect should not duplicate framework responsibilities without a demonstrated need.
- Native implementations should remain reusable across frameworks where practical.
- Local functionality should not depend on ExactConnect-hosted services unless the capability explicitly requires them.
- Visual design must remain independent of application functionality.

Use the smallest implementation that satisfies the validated requirements. Introduce modules and abstractions to meet demonstrated needs. Extend the existing architecture documentation when it can cover a change.

See [Architecture enforcement](ENGINEERING.md#architecture-enforcement) for checks that enforce these boundaries.

### Framework strategy

Expo Exact is the initial target framework.

Framework-specific integration should be separated from reusable native and domain logic where practical.

Additional framework adapters may be introduced after the initial architecture has been validated.

ExactConnect does not commit to supporting multiple frameworks from the first release.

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

Follow the [repository layout](../README.md#repository-layout) when adding implementation, documentation or verification assets.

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

### React Native Firebase migration

**Design proposal for Technical Architecture.** Both [starting points](../README.md#new-apps-and-migrations) should use the same modules without requiring React Native. Before choosing a public signature, compare the modular Firebase JavaScript SDK, React Native Firebase and what Exact can support.

Prefer familiar names and argument order where the result, errors, permissions and lifecycle agree. Where they differ, expose the Exact behavior explicitly and show the required client change. [Exact does not run React Native plugins](https://github.com/expo/exact/blob/7e3c8e1d4482d6bcc90114da5fcd28a7d520b7c7/README.md#L111-L121). Matching imports or method names alone cannot establish compatibility.

Each Firebase module would have a short migration guide with a before-and-after example and a failing case. For each operation, record the versions of React Native Firebase and the target SDK module, the Exact revision and the target platform. Show the equivalent operation or explain the gap. Record the [compatibility status](#continuous-maintenance) alongside the [verification level](ENGINEERING.md#verification-levels) and supporting test. List required client edits separately from backend changes.

| What the app uses | What to check during a migration |
| --- | --- |
| Accounts and sessions | Sign in with an existing test account and verify the same user ID. Test session restoration after restart and record whether a fresh sign-in is needed. |
| Firestore, Storage and backend functions | Check existing paths, data formats, access rules and function inputs and outputs. Exercise an allowed operation and a denied one. Record any required changes to rules, data or deployed code. |
| TypeScript and UI | Test reusable business logic separately. Identify React hooks, native bindings, navigation and screens that need an Exact implementation. |
| Notifications | Compare registration, renewal, sign-out, receipt and tap behavior on each platform. Check whether the existing sender and payload still work. |

[Apps in one Firebase project share backend resources](https://firebase.google.com/docs/projects/learn-more). Reusing that project does not establish client compatibility or guarantee that the backend can stay unchanged.

#### Messaging choices to test

Reuse Exact's permission, display and navigation features where they meet the app's needs. Test Firebase App and Auth with and without `@exact/push`. An app using [Expo Push Service](https://github.com/expo/exact/blob/7e3c8e1d4482d6bcc90114da5fcd28a7d520b7c7/docs/reference.md#L5801-L5836) should be able to keep that route. For apps with a Firebase sender, investigate direct Firebase Cloud Messaging (FCM) registration on both platforms and [topic subscriptions](https://firebase.google.com/docs/cloud-messaging/topic-messaging) for public updates.

- **iOS.** Check how to associate the [APNs token with Firebase](https://firebase.google.com/docs/cloud-messaging/ios/get-started). Compare [Exact's restrictions on app code at delivery](https://github.com/expo/exact/blob/7e3c8e1d4482d6bcc90114da5fcd28a7d520b7c7/docs/reference.md#L5661-L5685) with [React Native Firebase message handlers](https://rnfirebase.io/messaging/usage). Test foreground, background and launch behavior separately.
- **Android.** [Exact uses token mode for Expo](https://github.com/expo/exact/blob/7e3c8e1d4482d6bcc90114da5fcd28a7d520b7c7/docs/reference.md#L5742-L5757). Test Firebase Installation ID registration separately because enabling it disables the token API that Expo needs. Check for dependency conflicts, duplicate Firebase initialization and duplicate notifications.

Recheck upstream support before building a wrapper or native extension. Record incompatible configurations and test delivery separately from registration. Leave the implementation choice open until the PoC evidence is reviewed.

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

| Traditional library | ExactConnect |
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

ExactConnect should support the complete integration lifecycle.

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

Track the P0 release requirements in the [Discovery Checklist](BACKLOG.md#exactconnect--discovery-checklist-p0). Future delivery channels such as Context7 and llms.txt do not block P0.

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

Recipes compose SDK capabilities into headless application features. The host application owns its visual presentation.

See the [Recipe Standard](RECIPES.md) for behavior, contracts, examples and distribution.

## 8. Native and Hardware Adapter Standard

ExactConnect should separate reusable capability APIs from vendor-specific and platform-specific implementations where practical.

### Adapter responsibilities

An adapter should translate a shared capability contract into the operations provided by a specific platform, device, protocol or vendor SDK.

For example:

```text
Application
    |
ExactConnect Printing API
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

Before public release, complete the applicable MVP security checks above. Generate a software bill of materials (SBOM) and build provenance appropriate to the distributed artifacts and prepare `SECURITY.md` with supported versions, private vulnerability reporting and coordinated disclosure procedures. Evaluate artifact signing during distribution design. Apply risk-based fuzzing. External security audits are deferred.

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

Apply agent sandboxing where practical, secrets isolation, explicit tool permission boundaries, untrusted input handling, prompt injection resistance, protected policies and auditability of significant operations. Agents must respect existing sandbox restrictions and tool permissions. Respect application and device authorization when running security checks. Agents must not expand their own permissions or change protected policies without approval.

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

When changing existing functionality, assess compatibility and update affected tests and capability metadata. Document deprecations and migrations.

Maintain machine-readable compatibility records at capability and configuration level. Distinguish Verified, Unverified, Incompatible and Revalidation Required; record Deprecated independently as a lifecycle designation so it does not erase compatibility evidence. Mark affected evidence for revalidation when upstream or implementation changes may invalidate it.

Define supported versions based on actual evidence, maintenance cost and user needs rather than promising every historical configuration. Preserve public contracts where practical; breaking changes require prior approval, versioning, migration guidance and updated verification. Start with monitoring, targeted tests and agent-assisted PRs; defer a standalone maintenance platform and advanced automation until justified.

### Licensing boundaries and ownership

ExactConnect adopts an open-core model with modular commercialization.

The following principles are accepted:

1. The main [ExactConnect repository](https://github.com/Software-Partner-Professionals/exactconnect) is public.
2. All ExactConnect Firebase integrations will be open source and free to use, including commercial use by organizations of any size, without organization-size or revenue restrictions, under Apache-2.0.
3. Separate closed-source commercial modules and products are permitted.
4. Commercial modules may use public contracts and extend the ecosystem.
5. Public modules must not require commercial modules.
6. Applications must not require a connection to an ExactConnect licensing server at runtime.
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
| ExactConnect name and logo | Separate brand usage policy |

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

All six foundation areas are accepted: MVP Scope, Licensing and Ownership, Engineering Governance, Specification-driven Development, Quality Governance, and Success Criteria.

See the [roadmap and resume checkpoint](ROADMAP.md) for delivery stages, dependencies and next steps. Retain unresolved technical questions and approval boundaries.

### Current decisions

Each status describes the design decision. Delivery, implementation and verification are tracked separately.

| Decision | Status |
| --- | --- |
| [Independently usable SDK modules](#architecture-constraints) | Current direction |
| [Expo Exact as the initial framework target](#framework-strategy) | Current direction |
| [One SDK for new Exact apps and migrations from React Native Firebase](../README.md#new-apps-and-migrations) | Current direction |
| <a name="headless-first"></a>Recipes are [headless-first](RECIPES.md#headless-first). | Accepted |
| <a name="engineering-governance"></a>[Engineering governance](ENGINEERING.md#engineering-governance): all eight areas are accepted. | Accepted |
| <a name="specification-policy"></a>[Specification policy](ENGINEERING.md#specification-policy) | Accepted |
| <a name="specification-standard"></a>[Specification standard and document ownership](ENGINEERING.md#specification-standard) | Accepted |
| <a name="specification-lifecycle"></a>[Specification lifecycle](ENGINEERING.md#specification-lifecycle) | Accepted |
| <a name="task-decomposition"></a>[Task decomposition](ENGINEERING.md#task-decomposition) | Accepted |
| <a name="contract-driven-development"></a>[Contract-driven development](ENGINEERING.md#contract-driven-development) | Accepted |
| <a name="traceability"></a>[Traceability](ENGINEERING.md#traceability) | Accepted |
| Specification-driven development, all six areas above | Accepted |
| <a name="definition-of-done"></a>[Three-level Definition of Done](ENGINEERING.md#definition-of-done) and <a name="level-3--release-ready"></a>[release readiness](ENGINEERING.md#level-3--release-ready) | Accepted |
| <a name="testing-policy"></a>[Testing policy](ENGINEERING.md#testing-policy) | Accepted |
| <a name="mutation-testing"></a>[Mutation testing](ENGINEERING.md#mutation-testing) | Accepted |
| <a name="architecture-enforcement"></a>[Architecture enforcement](ENGINEERING.md#architecture-enforcement) | Accepted |
| <a name="verification-levels"></a><a name="maturity-levels"></a>[Verification levels V0–V5](ENGINEERING.md#verification-levels) and independent [maturity levels M0–M2 / Deprecated](ENGINEERING.md#maturity-levels) | Accepted |
| [Security and dependency governance](#12-security-and-privacy) | Accepted |
| <a name="documentation-quality"></a>[Documentation quality and review](ENGINEERING.md#documentation-quality) and <a name="documentation-verification-layers"></a>[verification layers](ENGINEERING.md#documentation-verification-layers) | Accepted |
| <a name="release-gates"></a>[Release gates](ENGINEERING.md#release-gates) and <a name="documentation-gate"></a>[documentation gate](ENGINEERING.md#documentation-gate) | Accepted |
| <a name="layered-verification-and-independent-review"></a>[Layered verification and independent review](ENGINEERING.md#layered-verification-and-independent-review) | Accepted |
| <a name="mvp-harness-implementation"></a>[MVP engineering harness](ENGINEERING.md#mvp-harness-implementation) | Accepted |
| [Compatibility and maintenance policy](#continuous-maintenance) | Accepted |
| Quality governance: all eight areas are accepted. | Accepted |
| <a name="success-criteria-and-measurement"></a>[Success criteria and measurement](ENGINEERING.md#success-criteria-and-measurement) | Accepted |
| [All six foundation areas](#foundation-decisions-complete) | Accepted |
| [Discoverability by Design](#discoverability-by-design) as a product principle and public-module release requirement | Accepted |
| Publish machine-readable module manifests for [P0 under OM-013](BACKLOG.md#exactconnect--discovery-checklist-p0). | Accepted |
| [Open core, modular commercialization and ten ownership principles](#licensing-boundaries-and-ownership) | Accepted |
| [Licensing policy](#accepted-licensing-policy) | Accepted |
| [Firebase-first MVP](#14-initial-reference-implementations-and-mvp-scope), with hardware deferred | Accepted |
| Visual design integration is outside the MVP. | Deferred |
| Public documentation excludes confidential business strategy. | Accepted |
| [One source for shared SDK documentation](ENGINEERING.md#shared-standards-across-repositories) | Accepted |
| [Reuse native implementations where practical](#framework-strategy) | Current direction |
| [Physical evidence for hardware compatibility claims](ENGINEERING.md#verification-levels) | Current direction |
| [Semantic Versioning for public releases](#versioning) | Accepted |
| [Automated upstream maintenance (initial scope)](#continuous-maintenance) | Accepted |

### Working proposals

| Proposal | Status |
| --- | --- |
| [Module manifest format](#proposed-module-manifest) for the [P0 requirement](BACKLOG.md#exactconnect--discovery-checklist-p0) | Proposed |
| [Capability Registry](#3-capability-registry) | Proposed |
| [Knowledge Graph derived from manifests](#4-knowledge-graph) | Proposed |
| [Structured error and recovery contracts](#error-design) | Proposed |
| [Firebase API mapping, migration guides and messaging options](#react-native-firebase-migration) | Proposed |
| [Hardware adapter standard](#8-native-and-hardware-adapter-standard) | Proposed |
| [Agent evaluation methodology](ENGINEERING.md#agent-evaluations) | Proposed |
| [Recipe Standard](RECIPES.md) beyond the accepted headless-first requirement | Proposed |

### Open questions

- How are external native modules packaged and distributed in Exact?
- Which responsibilities require a shared ExactConnect core?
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
