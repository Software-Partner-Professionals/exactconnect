# ExactConnect — Roadmap

The roadmap tracks delivery stages and the next actionable step. Architecture decisions live in [ARCHITECTURE.md](ARCHITECTURE.md); individual tasks live in [BACKLOG.md](BACKLOG.md).

## Current checkpoint

- Foundation Decisions: complete (6/6 accepted).
- Technical Discovery: complete.
- Next stage: Proof of Concept.
- Product code and engineering harness: not implemented.
- Last updated: 2026-12-13.

## Delivery stages

Model experiments cannot replace the [four required reviews](ENGINEERING.md#layered-verification-and-independent-review) without an approved policy change.

| Stage | Scope and exit condition | Status |
| --- | --- | --- |
| Foundation Decisions | Accept MVP scope, licensing, engineering governance, specification-driven development, quality governance and success criteria. | Completed |
| Technical Discovery | Inspect actual Exact and Firebase APIs, native SDKs, toolchains and external module packaging mechanisms. Record evidence, constraints and open questions. | Completed |
| Proof of Concept | Validate packaging, registration, integration and distribution of an external native module in Exact on the target platforms. Document failures and feasibility limitations. | Next |
| Technical Architecture | Refine module boundaries, contracts, packaging and verification design using discovery and PoC evidence. Obtain required architectural approvals. | Pending |
| Engineering Harness | Implement the [GitHub Actions harness](ENGINEERING.md#mvp-harness-implementation) with reproducible checks, independent PR review, GitHub threads for fixes, JSON reports for automated checks, protected gates and baseline evaluations (OM-019, OM-021). | Pending |
| MVP Implementation | Deliver approved Firebase P0 modules and applicable recipes, examples, skills, tests and compatibility records. Track P1 extensions separately according to the approved MVP scope. | Pending |
| Product Validation | Verify the applicable Definition of Done, compatibility, security, clean installation, Agent Evals and benchmark results. Resolve blocking findings. | Pending |
| Public Release | Complete release gates, licensing and discovery requirements, obtain human approval, publish and verify the actual artifacts. | Pending |
| Continuous Improvement | Monitor upstream changes, maintain compatibility, prepare reviewed fixes and improve the product and harness from measured outcomes (OM-020). Start maintenance incrementally as modules become available. | Ongoing after release |

During Technical Architecture, use the PoC results to assess [Firebase migration choices](ARCHITECTURE.md#react-native-firebase-migration) before approving the public API. The [proposed evaluation tasks](ENGINEERING.md#new-app-migration-and-discovery-experiments) cover both starting points and unaided discovery.

## Resume here

Test the [external native module question](ARCHITECTURE.md#open-questions) in clean Exact apps for iOS and Android. Use the [Swatch package exports](https://github.com/expo/exact/blob/d42561a7e219c01a728f1ac1324e64cfaa5435bd/packages/fixtures/swatch/package.json) as a reference. Install one external package, let Exact generate the extension map, build each app and record a native call on each platform.

Discovery covered [package selection with a supplied map](#package-selection-check). It did not establish native linking, execution, Firebase initialization or distribution. Record the sources, versions, unresolved questions and expected results before the experiment. Report the first failing step and the actual result for each target.

Use the [task map](../AGENTS.md#task-map), [framework strategy](ARCHITECTURE.md#framework-strategy) and [verification standard](ENGINEERING.md#verification-standard). Do not treat illustrative APIs or packaging designs as verified. Do not start production implementation or introduce speculative infrastructure before the relevant evidence and approvals.

## Maintaining the roadmap

Refer to stages by name and tasks by their stable IDs. Update the checkpoint, stage status and next action after each completed stage or material blocker. Link to evidence and tasks rather than duplicating their contents. Mark stages complete only after applicable verification and review. Verify each stage’s prerequisites before starting it, including Technical Discovery before the proof of concept. Revisit discovery, verification and harness work as evidence warrants. No delivery dates are committed.

## Package selection check

Can Exact select several native implementations from one extension map? With [Exact d42561a](https://github.com/expo/exact/commit/d42561a7e219c01a728f1ac1324e64cfaa5435bd) and Bun 1.4.2 on macOS, both selectors returned all three classes below. The check copies source fixtures into a temporary consumer and supplies the map directly. It skips package installation, compiler discovery and native builds.

Run this block from the root of a clean checkout of that Exact commit. Compare both sorted lists with the recorded output. The script removes its temporary consumer when it finishes.

```sh
EXACT_FEEDBACK=0 bun - <<'JS'
import { cpSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { appleImplementations, androidImplementations } from './js/bake/src/typescript.mjs'

const dir = mkdtempSync(join(tmpdir(), 'exact-selection-'))
const extensions = {
  swatch: '@fixture/swatch',
  geolocation: '@exact/geolocation',
  push: '@exact/push'
}
try {
  const dependencies = {}
  for (const [key, name] of Object.entries(extensions)) {
    const source = key === 'swatch' ? 'fixtures/swatch' : key
    cpSync('packages/' + source, join(dir, 'node_modules', name), { recursive: true })
    dependencies[name] = '*'
  }
  writeFileSync(join(dir, 'package.json'), JSON.stringify({ name: 'probe', dependencies }))
  console.log(appleImplementations(dir, 'ios', extensions).map(m => m.className).sort())
  console.log(androidImplementations(dir, extensions).map(m => m.className).sort())
} finally {
  rmSync(dir, { recursive: true, force: true })
}
JS
```

```text
[ "GeolocationModule", "PushModule", "SwatchModule" ]
[ "exact.geolocation.GeolocationModule", "exact.push.PushModule", "fixture.swatch.SwatchModule" ]
```

The [proof of concept](#resume-here) must still show whether a clean app can generate the map and call the selected code.
