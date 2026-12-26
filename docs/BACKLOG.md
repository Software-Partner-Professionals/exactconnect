# ExactConnect — Product and Technical Backlog

This backlog tracks approved outstanding work and future development ideas. See [ROADMAP.md](ROADMAP.md) for delivery stages and the current checkpoint. The P0 Discovery Checklist contains approved public MVP release requirements; post-MVP candidates are not delivery commitments or accepted technical designs.

## Current scope boundary

- MVP: Firebase-first. The approved P0/P1 module priorities are defined in [ARCHITECTURE.md](ARCHITECTURE.md#14-initial-reference-implementations-and-mvp-scope).
- Supabase, Bluetooth Low Energy (BLE) and other device integrations are planned beyond the MVP.
- Headless recipes and agent-friendly, machine-readable knowledge remain product principles.

## ExactConnect — Discovery Checklist (P0)

Accepted: Discoverability by Design. Complete these requirements before the public MVP release and apply module-level requirements incrementally.

- [ ] **OM-011 — Public, clear README and GitHub topics.** README exists; finalize accurate product descriptions, relevant topics and public accessibility before release.
- [ ] **OM-012 — English technical documentation.** Document actual APIs, installation, prerequisites, version compatibility and limitations for released modules.
- [ ] **OM-013 — Machine-readable manifests.** Define and validate the module/capability manifest format and publish accurate manifests.
- [ ] **OM-014 — Tested code examples.** Provide reproducible integration examples and record actual verification results.
- [ ] **OM-015 — Agent Skills.** Publish portable, task-oriented integration skills with prerequisites, steps, verification and recovery guidance.
- [ ] **OM-016 — Markdown documentation.** The Markdown documentation and [Agent Resources](AGENT_RESOURCES.md) scaffold exist; complete actual module documentation and verify resource links.

Mark tasks complete only after implementation and verification. P1 delivery channels (llms.txt, Context7, public documentation portal, external indexing, ecosystem distribution and discovery benchmarks) are outside this P0 checklist.

## Engineering Harness follow-up

- [ ] **OM-017 — Evaluate graph-based code and knowledge navigation tools.** Compare graph-based tools and simpler alternatives on representative repository tasks. Measure task success, retrieval accuracy, token use, latency, maintenance effort and portability. Adopt only if evidence shows meaningful improvement. No specific tool is selected; this is not an MVP release blocker.

- [ ] **OM-019 — Implement the MVP engineering harness.** Follow the [accepted design](ENGINEERING.md#mvp-harness-implementation) for GitHub Actions, versioned rules, reusable checks, reviewer skills and protected gates. Keep PR feedback in GitHub review threads and use structured JSON reports for automated checks. Model experiments cannot replace the [required reviews](ENGINEERING.md#layered-verification-and-independent-review) without an approved policy change. Do not build a custom multi-agent platform for the MVP.

- [ ] **OM-020 — Implement initial compatibility and maintenance workflow.** Use the accepted [continuous maintenance policy](ARCHITECTURE.md#continuous-maintenance) for upstream monitoring, affected-module analysis, targeted compatibility tests, machine-readable evidence and reviewed maintenance PRs. Advanced automation remains a post-MVP candidate (OM-008).

- [ ] **OM-021 — Establish evaluation baselines.** Define representative engineering and agent integration tasks, protected acceptance criteria, reproducible environments and metric definitions. Measure actual success, quality, cost, time and interventions before setting targets; extend measurement according to the accepted [success criteria](ENGINEERING.md#success-criteria-and-measurement).

- [x] **OM-022 — Use Mermaid by default for documentation diagrams.**
  Applied the [diagram guidance](ENGINEERING.md#diagrams) to the architecture
  and authentication examples. Both rendered with Mermaid CLI 11.12.0.
  Verified the SVG titles, descriptions and ARIA references.

## Post-MVP candidates

| ID | Idea | Intended value |
| --- | --- | --- |
| OM-001 | BLE SDK | Device discovery, connection, GATT operations and connection recovery. |
| OM-002 | Hardware capabilities and vendor adapters | Provisioning, OTA/DFU, diagnostics, printing, scanning, RFID, NFC, USB and other device integrations as demand warrants. |
| OM-003 | Device simulation and digital twins | Reproduce device behavior, timeouts, disconnections, malformed responses, firmware incompatibilities and interrupted operations without requiring hardware for every test. Start with simple mocks and simulators before considering synchronized digital twins. |
| OM-004 | Hardware verification lab | Reproducible physical tests, device and firmware compatibility records, automated regression scenarios and eventually remote hardware test execution. Simulation must not substitute for physical compatibility evidence. |
| OM-005 | ExactConnect CLI | Deterministic discovery, dependency checks, configuration, integration diagnostics and verification for developers and coding agents. |
| OM-006 | ExactConnect MCP server | Expose capability discovery, contracts, recipes, compatibility evidence and verification tools directly to agents. |
| OM-007 | Shared tooling layer | CLI and MCP should use the same underlying structured data and operations, not separate implementations. Neither should be a mandatory mobile runtime dependency. |
| OM-008 | Advanced automated SDK maintenance | Extend the initial maintenance workflow (OM-020) with broader upstream and hardware monitoring, impact analysis, automated fixes and regression verification while retaining approval boundaries. |
| OM-009 | Additional framework adapters | Evaluate support beyond Exact once reusable implementations and demand have been demonstrated. |
| OM-010 | Optional visual recipe layer | Explore design system and design-tool integration without changing the headless recipe contract or requiring a particular UI. |

## Tooling concepts

Illustrative CLI commands (not implemented):

```text
exactconnect search bluetooth
exactconnect inspect ble
exactconnect add firebase-auth
exactconnect doctor
exactconnect verify ble
exactconnect compatibility check
exactconnect recipe add device-onboarding
```

Illustrative MCP tools (not implemented):

- `search_capabilities`, `get_module_contract`, `resolve_dependencies`
- `get_recipe`, `check_compatibility`, `diagnose_integration`
- `get_verified_devices`, `run_hardware_test`

Prefer read-only discovery and diagnostics by default. Configuration changes and hardware operations must respect explicit authorization and safety boundaries.

## Design constraints

- Keep module manifests, capability relationships, compatibility evidence and test results machine-readable and versioned.
- Prefer existing framework mechanisms and simple verification scripts before introducing standalone tooling or services.
- Introduce new infrastructure only when an actual use case demonstrates its value.
- Keep confidential business strategy outside the public-facing repository.
