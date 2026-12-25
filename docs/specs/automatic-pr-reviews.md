---
id: automatic-pr-reviews
title: Run two Gemini batch reviews and a local Astra review
type: Feature
status: In Verification
---

# Automatic Gemini reviews and an independent Astra review

## Objective and scope

Start Gemini Neon and Gemini Hydrogen together on ready pull requests through
[Vertex Batch](https://docs.cloud.google.com/gemini/platform/models/consumption-options/batch-inference).
The third reviewer is a separate, read-only GPT-6.3 Astra session in local
Codex. Its verdict is independent of the session implementing the changes.
Follow the [three-review merge requirements](../ENGINEERING.md#layered-verification-and-independent-review).
The workflow cannot approve, merge, or push changes.

## Review loop

Drafts wait. CI reuses work for the same comparison. On new input it waits
five minutes, then starts both Gemini jobs together. After three automatic
rounds, a maintainer decides whether to fund another. An isolated local
Astra reviewer sees the same input without the Gemini feedback. A separate
implementation session collects all three reviews and groups confirmed fixes
in one push. Three passes, tests and resolved discussions precede a human
merge decision.

```mermaid
flowchart TD
    accTitle: Three independent reviews for one pull request
    accDescr {
        Arrows follow a ready PR through two parallel Gemini jobs and
        a local Astra review. One combined fix returns to the start.
        Retries reuse existing work. Additional rounds need approval.
    }
    D[Draft · no paid calls] -->|Ready| R{New comparison?}
    R -->|Yes| L{Three rounds used?}
    L -->|Yes| H[Wait for a maintainer]
    H -->|Exact comparison approved| W[Wait five stable minutes]
    L -->|No| W
    W --> N[Gemini Neon · Batch]
    W --> G[Gemini Hydrogen · Batch]
    R -->|Retry| B[Reuse jobs and results]
    N --> C[Collect both Gemini results]
    G --> C
    B --> C
    C --> A[Verify or obtain isolated local Astra review]
    A --> F{All three reviews complete?}
    F -->|Blocked| P[Reconcile missing evidence]
    F -->|Fixes needed| I[Local implementation · test and push one commit]
    I --> R
    F -->|Three passes| T[Verify tests and resolve discussions]
    T --> M[Human merge decision]
```

## Requirements and acceptance criteria

- Skip drafts, closed PRs and unauthorized forks. Check readiness again at
  submission and publication. Do not send code or make paid calls for drafts.
- Wait for five minutes of stability before reserving a new comparison. A
  burst of pushes must yield only the latest pair of jobs. Reconciliation
  of an already reserved comparison does not wait or use another round.
- Allow three automatic rounds per PR over its lifetime. Each covers two
  independent jobs. Require one explicit maintainer decision for each new
  comparison after that, including after a reopen or a change to the base.
- Keep the same complete diff, requirements and revision pins for all three
  reviewers. Do not share earlier verdicts with them. Require one distinct
  COMMENT review per model on the current head. Fail closed on missing,
  unverifiable or inconsistent results. Stale answers cannot publish.
- Run only pinned automation. Treat proposed code, PR text, filenames and
  model replies as untrusted data. Never execute PR code, follow PR links
  or send secrets to a reviewer. Reuse verified results on retries. Never
  fall back to online generation.
- After all three reviews arrive, the local implementation session checks
  the combined findings, fixes confirmed issues together, runs the affected
  tests and pushes one commit to the existing PR. If no edits are needed,
  do not create an empty commit.

## Verification plan

Run the offline tests for eligibility, timing, round reservations, retries,
model identity, signed reviews and stale answers. Check both workflow pins.
After deployment, keep a test PR in draft, mark it ready and push twice within
five minutes. Verify no earlier job was submitted. Check the two Batch jobs,
the local Astra review and all three COMMENT reviews. Repeat the same event.
Exercise the three-round stop and authorize just the fourth comparison.

## Operation

Put the intended outcome and acceptance checks in the PR description. Leave
previous reviews out of the input. The script omits standalone HTML template
comments. Use plain text when describing HTML comment syntax. Ambiguous Markdown
requires manual inspection. An empty description or a recognizable copied review
receipt or verdict heading in the packet stops provider calls. The script cannot
recognize every paraphrase. It checks for copied inline and reply markers before
stripping template comments. Check the visible text before requesting review.
Reviewers should return BLOCKED if they lack context and include any confirmed
findings. A blocked review still fails the job. The script checks the description,
rules and diff for common credentials and recognizable session identifiers
before sending them. It rejects exact matches for the configured receipt
keys in review inputs and model prose. It also checks each side of a hunk
without diff markers.
It cannot detect every secret or unlabeled identifier.
Inspect changes before pushing or labeling a fork.

Each verdict needs an explanation. For a PASS, the evidence starts with the
exact path of a changed file, one space and an observation about that file.
Maintainers verify that the observation supports the verdict. Each response
allows 20 findings and 1,600 characters per string. On overflow, reviewers
prioritize blockers and summarize the rest for manual review.
If the formatted GitHub review would exceed its size budget, the script
abbreviates manual findings and labels the summary. It keeps the verdict,
priority, impact and location of each finding. A long path may appear as
a prefix and the SHA-256 digest of the complete UTF-8 path.

The [workflow](../../.github/workflows/model-reviews.yml) runs on GitHub-hosted
Ubuntu runners. Each PR has a concurrency group. Pushes to main and a six-hour
scan read the current target branch tip. Bulk runs rotate through groups of up to
64 eligible PRs every six hours, ordered by PR number. Within each group a scan
skips comparisons with three verified passes. It reuses recorded verdicts and
requests only missing reviews. After three minutes the selector stops checking
history and sends the remaining eligible PRs to their individual jobs for
verification. Individual PR events bypass the batch limit.

For each new comparison the runner waits five minutes before reserving
a round. A superseded head or a switch to draft ends the wait without a
model call. The per-PR concurrency group keeps the latest waiting job.
The runner checks eligibility again before each submission and publication.
Switching a PR to draft cannot cancel work already accepted by Vertex.

A round covers both Gemini jobs and the local Astra review of the same
packet. Each PR has three immutable automatic reservations. The bucket
keeps only opaque identifiers and packet digests in the round ledger.
Partial submissions count toward the ceiling. Retries reuse their reservation
and skip the wait. Closing, reopening and changes to base or SDK never reset
the count. After three reservations an admin or maintainer must dispatch
**Gemini Batch reviews** on main with the PR number and the exact
`approve_round` value from the blocked run. This authorizes only the named
comparison. Rerunning another person's workflow cannot grant approval.

Neon and Hydrogen each receive a separate single-request job with the
complete comparison. No earlier findings are shared. CI does not need
OpenAI credentials. A missing or failed local verdict cannot prevent
the Gemini requests or trigger a replacement pair.

A pending batch leaves the run unsuccessful. The runner exits after submission.
The next six-hour scan or a manual retry retrieves results, verifies the
request, role, model version, response ID and current PR, then posts each
verified review. Vertex can queue work for up to 72 hours and process it
for up to another 24 hours. Collecting a result again may repeat token counts
in the log. It does not start another job.

To reconcile sooner, run **Actions → Gemini Batch reviews → Run workflow**
on main with just the PR number. The same comparison and acceptance text
reuse the bot's posted reviews. The comparison key binds all three reviewers
to the exact packet, including the rendered diff, base, head, dependency
revision, rules and acceptance text. Changes to the packet, role prompts,
schema or generation settings start a new round. Edits to stripped template
comments or outer whitespace leave the review input unchanged.

### Local Astra review and grouped fixes

Use a trusted checkout of the exact review script pinned by the workflow.
Keep the local directory private and outside the PR. Set `GITHUB_REPOSITORY`
to the owner and repository, `PR_NUMBER` to the number and `INCLUDE_SDK` to
the caller's setting. Use the same signed-in GitHub account throughout.
Run this only after both Gemini reviews are present.

```bash
umask 077
work=$(mktemp -d)
review_script="$PWD/scripts/pr_review/review.py"
GH_TOKEN="$(gh auth token)" python3 -I "$review_script" astra-input > "$work/input.json"
```

Open an independent, ephemeral, read-only `gpt-6.3-astra` session outside
the checkout. Give it only the prompt and response schema from that file.
Disable tools, inherited instructions and access to previous reviews.
Verify the model, session, full packet and completed response. Save the
structured answer privately as `answer.json` in the same directory.
Do not pass the GitHub token to the model.

```bash
jq -n --slurpfile input "$work/input.json" --slurpfile answer "$work/answer.json" \
  '{key: $input[0].key, answer: $answer[0]}' > "$work/result.json"
GH_TOKEN="$(gh auth token)" python3 -I "$review_script" astra-note \
  < "$work/result.json" > "$work/note.json"
```

A maintainer verifies the findings and submits one COMMENT review on the
given commit using the generated body unchanged. Attach distinct findings
to the affected lines or files and reference shared discussions. CI checks
the author's permission, original unedited review, comparison key, model,
verdict and pins. For PASS, CI also verifies the cited path against the
changed files and checks for a supporting observation beyond the verdict.
The maintainer verifies the claim and the local session itself. A copied
or edited review cannot replace that evidence. Reconcile CI after posting.

```bash
GH_TOKEN="$(gh auth token)" python3 -I "$review_script" collect > "$work/feedback.json"
```

Only the implementation session reads this untrusted feedback. Check all
three reviews, current threads and human comments on GitHub. Resolve
duplicates and verify each proposed fix against the source. Run the affected
checks, make one commit with the confirmed fixes and push once to the same
PR branch. Recheck the head immediately before pushing. If nothing needs
changing, explain the disposition and leave the branch unchanged. Never
use a second model call to recover a missing GitHub post without checking
the original job and submission.

### Trusted workflow and storage

The workflow uses [pull_request_target](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target)
with write permission for PR comments. Only the pinned review script runs. It
reads the file list, patches and raw diff from the same comparison of the live
base and head commits. GitHub may combine nearby hunks in the JSON patch
but split them in the raw diff. Both representations must have valid hunk
lengths, matching change counts, identical changed lines and coordinates,
and consistent shared context. Reviewers receive the raw diff with file
modes, PR text and repository rules from the base. Missing, empty or incomplete policy files
stop the review. It never checks out the PR,
interpolates its content in shell commands or lets a reviewer call tools.
For fork PRs, a maintainer must add the `review-models` label to authorize
provider costs. Bulk selection can queue a labeled fork. Before sending the
packet or posting a review, the job verifies that the latest label application
belongs to an account with the Maintain or Admin role. It rechecks the
application event ID after the permission lookup. Removing the label pauses
review of subsequent pushes.

Before rollout, create a protected `model-reviews` environment in each repository.
Restrict it to the trusted default branch and control which workflows can use it.
Store `REVIEW_RECEIPT_KEY` only there. Generate a separate random key of at least
32 bytes per repository. Both jobs use the environment without creating a deployment.
[Reusable workflow callers](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)
pass the Google provider settings by name. The protected jobs read the
receipt key and bucket from their repository's environment. Never pass the receipt key from an unprotected caller.
Verify that the OIDC subject for the environment matches the federation policy.

Configure the following Actions secrets separately for each repository.

| Secret | Purpose |
| --- | --- |
| `REVIEW_WIF_PROVIDER` | Full Google Cloud workload identity provider resource name |
| `REVIEW_SERVICE_ACCOUNT` | Email of the repository's dedicated inference service account |
| `REVIEW_BATCH_BUCKET` | Name of this repository's private Cloud Storage bucket without a URI scheme |
| `REVIEW_PROJECT` | Google Cloud project ID approved for global Vertex AI requests |

Use [Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-deployment-pipelines)
with repository IDs, the approved workflow on main and GitHub-hosted runners.
Grant the repository identity service usage and Vertex batch job creation and
read access. Grant object creation and viewing only on its own bucket.
Allow the Vertex service agent to read inputs and write outputs. Enforce
public access prevention and uniform bucket access. Expire `reviews/` inputs,
job references and outputs after seven days. Account for soft-delete retention.

Preserve the reservations under `claims/` outside that lifecycle
rule. The ledger stores only digests and round numbers. A retry can resume
an interrupted input upload or reuse an identical uploaded request. Only
after verifying the input and current comparison does the runner reserve
the paid submission with an atomic create-only write. An existing submission
claim without a job reference, a failed job or an expired output blocks automatic
resubmission. Inspect the private job history first. A maintainer can recover
the exact job reference or complete a fresh reviewed comparison. Do not remove
claims on a timer or enable online fallback.

No Google service account key is needed. Confirm model availability and the latest Neon
and Hydrogen IDs before rollout. Update the script and tests together, then
pin the reviewed script commit in both checkout steps. Offline CI checks that
the pins agree and point to the tested script. Update reusable workflow
callers to the reviewed workflow commit.

Keep the pinned script commit reachable after integration. A merge commit
preserves its history. Before a squash or rebase, retain the original commit
under a protected tag so deleting the PR branch cannot orphan the pin.
After integration, clone the repository with full history and tags. Run
the pin check from the [offline workflow](../../.github/workflows/test-model-reviews.yml)
on the default branch and confirm both jobs resolve to the tested script.

Run `python3 -B scripts/pr_review/test_review.py` from the repository root.
A manual review is required for comparisons with 300 or more files, binary or
incomplete patches, packets larger than 240,000 bytes, unsupported Git paths,
file-level findings or missing context.
File findings appear in the signed review under **Manual review** with a FAIL
or BLOCKED verdict. Maintainers verify them and open or reuse a file discussion.

The script checks inline locations against the PR snapshot used for commenting.
Additions must match the reviewed line and text. Deletions also need the same
old path and patch. If the snapshot is unavailable, retry the unposted review.
If a location differs, the signed review lists its side and line under
**Manual review** and keeps other valid inline findings. The job reports MANUAL
and cannot pass until the comparison is reconciled, even for a suggestion.
A retry reuses that signed MANUAL result after the snapshot catches up.
Check the affected lines manually and record the resolution. A new comparison
is required for a fresh automated verdict.

For Gemini, retries verify an HMAC-SHA256 signature over the repository, PR number, comparison, model,
verdict, review text, inline comments and shared replies. A keyed fingerprint
in each signed review detects session reuse within the same round across
retries. A signed fingerprint stays reserved if a discussion is unavailable.
The provider session ID stays private. A missing key blocks provider
calls. A separate signature identifies older rounds even if their discussions
changed or a model was retired. Only configured models can fill current slots.

After rotating the key, check old reviews and discussions manually. For routine
rotation, the protected environment can temporarily retain the last trusted key
as `REVIEW_PREVIOUS_RECEIPT_KEY`.
It only identifies earlier comparisons on the same head. Only the active key
signs reviews, validates current verdicts and authenticates reusable discussions.
Start a new comparison after rotation. If the previous key was compromised,
discard it. Push a new head when earlier signatures cannot be identified.
Reconcile recurring findings on unverified discussions manually.

At the same location, matching issue text or a matching remedy reuses the thread.
Matching preserves case and normalizes whitespace. Each shared reply has its
own signature so a retry can find it even if the review failed to post.
The script checks the original signature before reusing a moved discussion.
Each shared reference records the line at reuse. The review requires manual
reconciliation if that line changes or becomes unavailable on a retry.
If a post fails, it checks the comparison again, continues independent reviews
and reports the failure. If a discussion is unavailable, deleted or edited,
a retry reserves the affected review, requests missing reviews and fails
until it can verify both Gemini passes. The visible round and model or a surviving
inline finding can reserve a slot after receipt damage. Only a valid signature
can establish a pass.
For an unrelated Actions bot review on the same head, the script checks the
GitHub review node, body and edit history. It skips unrelated, unedited reviews.
An unidentified or edited submission with no usable markers stops the retry.
Check its associated comments before requesting a replacement. Reconcile damaged
inline comments and replies manually before posting at the same location.
Maintainers verify claims and reconcile differently worded duplicates or
existing discussions. Check the individual reviews and all
[merge requirements](../ENGINEERING.md#merge-authority)
before merging. This workflow cannot approve or merge a PR.
