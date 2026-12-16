# Agent Resources

Developers and coding agents can start here to integrate ExactConnect into Expo Exact apps. Repository contributors should also follow [AGENTS.md](../AGENTS.md).

## Current status

The Firebase-first MVP is planned. See the [roadmap checkpoint](ROADMAP.md#current-checkpoint) for progress. There are no verified installation commands, public package identifiers or compatibility claims yet.

## Start here

| Resource | Purpose |
| --- | --- |
| [Project overview](../README.md) | Product scope, principles and ecosystem. |
| [MVP scope](ARCHITECTURE.md#14-initial-reference-implementations-and-mvp-scope) | Approved Firebase module priorities. |
| [Module Standard](ARCHITECTURE.md#2-module-standard) | Module structure and public contracts. |
| [Capability Registry](ARCHITECTURE.md#3-capability-registry) | Capability discovery and metadata. |
| [Agent Interface Standard](ARCHITECTURE.md#6-agent-interface-standard) | How agents consume ExactConnect resources. |
| [Application Recipes](RECIPES.md) | Headless, reusable application features. |
| [Verification Standard](ENGINEERING.md#verification-standard) | Tests, evidence and compatibility claims. |

## Integration workflow

Choose a [starting point](../README.md#new-apps-and-migrations). For a new app, describe the feature and the test that proves it works. For a migration, inventory the React Native Firebase calls, existing backend contracts and platform behavior. Use the [migration questions](ARCHITECTURE.md#react-native-firebase-migration) to report gaps and unknowns before changing the app.

1. Identify the capabilities required by the application.
2. Select modules using their published manifests and compatibility records.
3. Read the relevant module documentation, prerequisites and Agent Skills.
4. Follow the verified installation and configuration instructions.
5. Compose capabilities using tested examples or headless recipes.
6. Run applicable verification steps and report limitations.

This is the intended workflow, not an available end-to-end integration procedure. Do not invent missing APIs, package names, commands or compatibility information.

## Resource index

| Resource | Status |
| --- | --- |
| Firebase module catalog and installation guides | Planned |
| Machine-readable manifests and capability index | Planned |
| API references and tested examples | Planned |
| Module-specific Agent Skills | Planned |
| Headless application recipes | Planned |
| Version and platform compatibility records | Planned |
| React Native Firebase migration guides and per-operation comparisons | Proposed |
| Integration diagnostics and verification guides | Planned |
| Agent evaluation tasks and results | Planned |

Add links to actual resources here as they become available. Link to authoritative files instead of duplicating their contents.

## Discoverability and future delivery

Discoverability by Design is an accepted product principle. Maintain English, Markdown-first, version-aware documentation with explicit prerequisites, working examples, limitations and verification evidence.

The [P0 Discovery Checklist](BACKLOG.md#exactconnect--discovery-checklist-p0) tracks the outstanding release requirements.

Potential delivery channels to evaluate as the documentation matures:

- `llms.txt` and an expanded machine-readable documentation export.
- A public Agent Resources page on the documentation site.
- Context7 indexing and portable Agent Skills distribution.

These are planned or candidate delivery channels, not active integrations or mandatory MVP infrastructure.

## Maintenance

Update this index whenever a public module, capability, recipe, skill or verification resource is introduced, moved or removed, or its availability changes. Keep status and links consistent with the actual implementation. Do not present planned or unverified functionality as available.
