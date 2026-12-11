# Open Mobile

**The AI-native foundation for building production-ready mobile applications.**

Open Mobile is an ecosystem of reusable, composable and verifiable mobile application capabilities designed for human developers and AI coding agents.

Building a mobile application should not require repeatedly solving the same integration, configuration, compatibility and reliability challenges.

Open Mobile aims to make existing technologies, native platform capabilities and physical devices easier to discover, integrate, compose, verify and maintain.

Expo Exact is the initial target framework.

## Vision

Open Mobile is designed for a future in which AI agents are active participants throughout the software development lifecycle.

An agent should be able to understand application requirements, discover relevant capabilities, select compatible modules, integrate them and verify the resulting implementation.

The objective is not simply to generate applications faster, but to make them more reliable, maintainable and predictable.

## Principles

1. **Agent-first** — An AI agent can discover, install, configure and verify a module on its own.

2. **Composable** — Modules work together to deliver complete features with little integration code.

3. **Machine-readable** — Module architecture, capabilities, limitations, dependencies and compatibility are described in a structured format.

4. **Physically verified** — Hardware compatibility claims are backed by tests on physical devices.

5. **Continuously maintained** — Open Mobile continually checks the compatibility and quality of its modules.

6. **Headless-first** — Application functionality and behavior remain independent of visual design.

7. **Native-first** — Native platform capabilities should not be unnecessarily restricted by generic cross-platform abstractions.

8. **Developer ownership** — Developers retain control over their applications, data and integration decisions.

9. **Framework resilience** — Native implementations and integration knowledge should remain reusable across frameworks where practical.

10. **Security and privacy by design** — Modules should use explicit permissions, transparent data handling and secure defaults.

11. **Discoverability by Design** — Public modules and integration resources are designed to be discoverable, understandable and usable by developers and coding agents through accurate, structured, version-aware documentation and tested examples.

## Ecosystem

Open Mobile is organized around five complementary building blocks.

### SDK Modules

Reusable integrations with external services, native platform APIs and physical devices.

Each module should be independently usable while remaining compatible with the broader Open Mobile ecosystem.

### Capabilities

Machine-readable descriptions of what a module provides, including its requirements, dependencies, supported platforms and limitations.

Agents use capability manifests to discover functionality based on application requirements rather than package names alone.

### Application Recipes

A recipe gives an agent a tested way to add a complete feature to an application.

It combines SDK capabilities, defines the feature's observable behavior and includes tests the agent can run after adapting it.

The application owns its screens and visual design.

See the [Recipe Standard](docs/RECIPES.md) for behavior, contracts and examples.

### Agent Skills

Reusable instructions that teach agents how to discover, install, configure, integrate, verify, troubleshoot and maintain Open Mobile capabilities.

Skills should remain portable across AI coding tools wherever practical.

### Verification

Reproducible evidence of correctness, compatibility and reliability.

For hardware-dependent capabilities, verification extends beyond software simulation to testing on supported physical devices.

## Agent Experience (AX)

**Agent Experience measures how effectively an agent can use a module on its own.**

AX takes priority when designing a module, without compromising the human developer experience.

Give the agent an integration task and measure how often it completes the task, verifies the result and recovers from a known failure without human help.

An agent should be able to:

- Discover relevant capabilities.
- Understand dependencies and platform limitations.
- Select compatible module versions.
- Configure required services and permissions.
- Integrate functionality into an existing application.
- Verify the implementation through reproducible tests.
- Diagnose failures and recover from known problems.
- Safely maintain and upgrade integrations.

See [Agent Experience in Architecture](docs/ARCHITECTURE.md#5-agent-experience-ax) for the supporting technical standards.

## SDK, Capability, Recipe and Skill

| Element | Responsibility | Example |
| --- | --- | --- |
| SDK | Gives an application access to a technology. | Firebase Auth or BLE |
| Capability | Describes an operation an SDK provides. | Sign in or discover a nearby device |
| Recipe | Implements a complete feature using one or more SDK capabilities. | Register a BLE device to the signed-in user's account |
| Skill | Guides an agent through applying, adapting and verifying the recipe. | Integrate device registration into an existing app and run its acceptance tests |

## Module Ecosystem

The intended ecosystem includes the following capability domains.

| Domain | Potential capabilities |
| --- | --- |
| Cloud integrations | Firebase, storage, messaging, analytics |
| Identity | Authentication, session management, authorization |
| Connected devices | BLE, discovery, communication, provisioning |
| Device lifecycle | Firmware updates, recovery, diagnostics |
| Industrial hardware | Printing, scanning, RFID, NFC |
| Application data | Local persistence, offline operation, synchronization |
| Payments | Payment provider integrations |
| Platform capabilities | Permissions, background operations, native services |

This list describes the intended product direction, not currently available functionality.

## Non-Goals

Open Mobile is not intended to become:

- A replacement for existing mobile application frameworks.
- A new rendering engine or programming language.
- A low-code or no-code application builder.
- A general-purpose backend platform.
- A proprietary AI coding agent.
- A mandatory application runtime.

Open Mobile should complement existing technologies rather than duplicate their responsibilities.

Visual design systems, ready-made application screens and UI generation are outside the initial product scope.

## Project Status

The six foundation decision areas are accepted. See the [roadmap and resume checkpoint](docs/ROADMAP.md) for the current stage and next action. The implementation and engineering harness are not yet operational.

The MVP is Firebase-first. Its core (P0) covers Firebase App, Authentication, Cloud Firestore, Cloud Storage, Cloud Messaging and Crashlytics. Six additional Firebase integrations are planned as P1 extensions. See [MVP scope](docs/ARCHITECTURE.md#14-initial-reference-implementations-and-mvp-scope) for the approved priorities. BLE and other physical-device integrations are deferred beyond the MVP.

The [decision index](docs/ARCHITECTURE.md#current-decisions) records approval status. [Working proposals](docs/ARCHITECTURE.md#working-proposals), illustrative manifests and integration examples describe designs under consideration. Implementation and verification have their own status and evidence.

No platform or hardware compatibility claim should be inferred from an illustrative example.

## Repository Layout

Create each directory when it has its first useful file.

| Path | What belongs here |
| --- | --- |
| `README.md` | Product description, vision and guiding principles. |
| `AGENTS.md` | Repository-wide working instructions for AI agents. |
| `docs/ARCHITECTURE.md` | Architecture, technical standards and design decisions. |
| `docs/ENGINEERING.md` | Engineering workflow, specifications, verification, release and harness. |
| `docs/RECIPES.md` | Proposed headless recipe standard, examples and delivery. |
| `docs/ROADMAP.md` | Delivery stages, progress and next action. |
| `docs/AGENT_RESOURCES.md` | Entry point for agents and developers integrating Open Mobile. |
| `docs/specs/` | Feature and task specifications, acceptance criteria and progress. |
| `specs/` | Shared machine-readable specifications, schemas and contracts that agents and tools can validate. |
| `packages/` | SDK modules, including future Firebase, BLE and printing integrations. |
| `recipes/` | Reference implementations that compose SDK capabilities into complete application features. |
| `skills/` | Reusable instructions that teach agents how to carry out specific tasks. |
| `evals/` | Tasks and evaluation criteria for measuring how successfully agents use Open Mobile. |
| `lab/` | Physical device tests, run results and the compatibility records those results support. |
| `apps/` | The landing page, documentation site and demo applications. |

## Documentation

- [Agent Resources — integration entry point](docs/AGENT_RESOURCES.md)
- [Architecture and technical standards](docs/ARCHITECTURE.md)
- [Engineering policies and verification](docs/ENGINEERING.md)
- [Repository instructions for AI agents](AGENTS.md)
- [Product and technical backlog](docs/BACKLOG.md)
- [Roadmap and resume checkpoint](docs/ROADMAP.md)

## License

Open Mobile adopts an open-core model. All Firebase integrations are intended to be open source, with commercial use permitted regardless of organization size. Separate commercial modules and products may extend the ecosystem.

Public Firebase SDKs, example code, recipe reference implementations, Agent Skills, manifests and technical specifications are intended to be released under Apache-2.0. Descriptive documentation and articles are intended to be released under CC-BY-4.0. Closed-source modules use commercial terms; the Open Mobile name and logo are subject to separate brand usage rules.

See the [licensing and ownership policy](docs/ARCHITECTURE.md#licensing-boundaries-and-ownership). Applicable license texts and notices must be established before public distribution. This README does not itself grant a license.

---

**Discover. Compose. Verify. Maintain.**
