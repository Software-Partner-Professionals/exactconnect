# ExactConnect

ExactConnect is an independent project planning AI-native integrations for Expo Exact. Each module will give developers and coding agents setup instructions, example code and tests they can run in their own app.

## Project status

**There is no SDK to install yet.** See the [roadmap](docs/ROADMAP.md#current-checkpoint) for the current stage and [next experiment](docs/ROADMAP.md#resume-here). SDK implementation and the automated verification system are still planned. Package names, installation steps and platform compatibility are unverified.

The six core modules (P0) are Firebase App, Authentication, Cloud Firestore, Cloud Storage, Cloud Messaging and Crashlytics. The [MVP scope](docs/ARCHITECTURE.md#14-initial-reference-implementations-and-mvp-scope) lists six further Firebase integrations as P1. Supabase and Bluetooth Low Energy (BLE) are planned for after the Firebase MVP.

## New apps and migrations

We plan to support two starting points with the same independent modules.

- **Build a new Expo Exact app.** Start with a feature such as [sign-in](docs/RECIPES.md#example-1--firebase-authentication). A developer or coding agent should be able to choose the modules, configure them, run the tests and recover from common errors. The app supplies its own screens.
- **Migrate from React Native Firebase.** Start with a working feature and its tests. The goal is to keep the Firebase backend and reuse compatible TypeScript logic while adapting the client to Exact. The [migration proposal](docs/ARCHITECTURE.md#react-native-firebase-migration) explains which differences to check.

Both paths should lead to the same working feature. We have yet to measure how much code can be reused or how much time either path saves.

## Documentation

| I want to… | Start with |
| --- | --- |
| Check whether an integration is available | [Agent Resources](docs/AGENT_RESOURCES.md) and [resource index](docs/AGENT_RESOURCES.md#resource-index) |
| Understand what has been agreed | [Decisions](docs/ARCHITECTURE.md#current-decisions) and [working proposals](docs/ARCHITECTURE.md#working-proposals) |
| Follow development | [Roadmap](docs/ROADMAP.md#resume-here) and [backlog](docs/BACKLOG.md) |
| Contribute | [Repository instructions](AGENTS.md) and [verification requirements](docs/ENGINEERING.md#verification-standard) |

## Application Recipes

A recipe combines SDK capabilities into a feature with testable behavior. For example, the proposed [authentication recipe](docs/RECIPES.md#example-1--firebase-authentication) describes what should happen when a password is wrong or a session expires. The app supplies the screens and controls. This separation is required. The rest of the recipe standard is a proposal.

## Design principles

- **Independent modules.** Each module should work on its own. Keep native code reusable across frameworks where practical. The developer controls the app, its data and the integration.
- **Usable by people and agents.** Prioritize agent usability when designing a module while keeping it easy for developers to use. A capability manifest describes operations, requirements and limitations in a machine-readable form. A portable skill guides an agent through setup, verification and recovery. [Agent experience](docs/ARCHITECTURE.md#5-agent-experience-ax) measures whether it can complete those steps unaided.
- **Evidence for each version.** Maintain tested examples and compatibility records as dependencies change. Hardware support requires physical device tests. Request permissions explicitly and protect user data by default.

ExactConnect is designed to work within existing frameworks. Apps keep their own runtime, backend and UI. Building a new language, renderer, low-code platform, UI generator or coding agent is outside the scope.

## Repository Layout

The [task map](AGENTS.md#task-map) points to the guides in `docs/`. The directories below are planned. Create each one when it has useful content.

| Path | Purpose |
| --- | --- |
| `docs/specs/`, `specs/` | Task specifications and shared machine-readable contracts, respectively |
| `packages/`, `recipes/` | SDK modules and reference features |
| `skills/`, `evals/` | Agent instructions and evaluation tasks |
| `lab/`, `apps/` | Physical device evidence and supporting applications |

## License

[LICENSE.md](LICENSE.md) lists the terms for this repository. Technical specifications and code examples use Apache-2.0. Descriptive documentation uses CC BY 4.0. See [NOTICE](NOTICE) for attribution.

The [licensing policy](docs/ARCHITECTURE.md#licensing-boundaries-and-ownership) provides for open-source Firebase modules under Apache-2.0, including commercial use by organizations of any size. Separate commercial extensions and brand terms may apply.
