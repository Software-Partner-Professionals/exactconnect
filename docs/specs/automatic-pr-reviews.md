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

## Activation

Before enabling triggers or scans, [reconcile the reservation ledger](#reservation-ledger)
and inventory every open manual comparison. Keep each reservation and its
submission channel. Finish pending manual work under the four-review rule
or establish a fresh comparison with different revisions after reconciling
the original jobs. Editing the description alone cannot change the channel.
Record unresolved cases privately and keep them blocked. Never resubmit the
same revisions through CI to complete a manual round.

Deploy on `main` with ordinary PR triggers and scans enabled. The first
eligible PR can serve as the live test. Merging this workflow alone never
reduces the number of required reviewers. Until a maintainer verifies the
hosted loop and explicitly records activation for this repository on the
rollout PR, require four passing reviews, including GPT-6.2 Astra. Treat a
missing or ambiguous activation record as an unverified rollout.

During rollout, a maintainer checks the current PR head, target tip, SDK
revision when applicable, acceptance text and original review submissions
immediately before merge. Keep this manual check until GitHub enforces
the review outcome on the PR head. A successful scheduled job or a
resolved thread alone cannot establish that the comparison passed.
Stop on missing, stale, negative or unverifiable evidence.

1. Check the protected environment, hosted identity, script pins and the
   actual base, head and SDK revision. Verify both signed Gemini reviews,
   their discussions and the original local Astra COMMENT. Check a successful
   three-pass run and reconcile the same comparison again without new jobs.
   In each consuming repository, run its pinned reusable workflow caller
   with the explicit secret mappings and environment-only values. Record
   the caller and workflow revisions, successful selection and both
   submissions. Keep secret values out of the evidence. A direct SDK run
   cannot establish that the caller resolves its environment secrets.
2. Keep the four-review rule for any pre-activation integration or repair.
   Use the same packet for all four reviewers. When both signed reviews are
   available, give GPT-6.2 the identical comparison in a separate read-only
   session. If the hosted workflow cannot start, confirm there are no open
   claims or requests for the repair comparison before using the
   [bootstrap procedure](#manual-review-for-unsupported-comparisons).
   Never replace uncertain work. Investigate it first.
3. A maintainer records the verified run, pins and review links on the
   [SDK rollout PR](https://github.com/Software-Partner-Professionals/exactconnect/pull/8)
   and explicitly activates the three-review requirement for future SDK
   comparisons on `main`. List pre-activation comparisons that still require
   four reviews and confirm that no pending manual work can be resubmitted.
   Each consuming repository links its own rollout PR
   in its engineering guide and records activation there independently.
   Review the evidence independently before relying
   on that decision. A later outage does not reinstate manual substitution.

## Review loop

The following loop describes the activated policy for PRs targeting `main` only. Drafts wait. CI reuses work for the same comparison. On new input it waits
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
  burst of pushes must yield only the latest pair of jobs. Fetch existing
  jobs without waiting. If a reservation still has unsent work on retry,
  wait five stable minutes before sending it. Reuse the same round.
- Allow three automatic rounds per PR over its lifetime. Each covers two
  independent jobs. Require one explicit maintainer decision for each new
  comparison after that, including after a reopen or a change to the base.
- Keep the same complete diff, requirements and revision pins for all three
  reviewers. A caller that includes SDK rules must provide both `AGENTS.md`
  and `docs/ENGINEERING.md` at the same SDK revision. Missing rules block
  the comparison. Do not share earlier verdicts. Require one distinct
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
Use the first real scan for hosted verification. For a separately authorized
exercise, keep a test PR in draft, mark it ready and push twice within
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
scan read the current target branch tip. Each scheduled scan prioritizes
eligible PRs with outstanding batches. Queue hints include the live base, head, SDK revision and acceptance
text in their hash. Changing the text drops the old priority. Restoring it
brings back any still-pending work without another paid submission.
Reserve up to 64 slots for other eligible PRs, rotating by PR number every
six hours. Outstanding work uses the rest of the
[256-job matrix](https://docs.github.com/en/actions/reference/limits).
If the priority window fills, the selector warns and rotates through the
outstanding PRs. A failed, cancelled or expired job never counts as a
review. Retire the priority hint once every job has either produced a
posted review or reached one of those terminal states. Keep failed
comparisons blocked and reconcile them without resubmitting.
Terminal outcomes include provider-reported partial failures, request
errors and truncated or invalid answers in completed batch output. A row
error retires priority only when the complete echoed request matches.
Missing or mismatched requests keep their priority for reconciliation.
None of these outcomes authorizes a replacement.
The three-minute budget covers PR discovery, queue listing and history.
Scheduled discovery rotates its first page using the open PR count and
wraps to earlier pages. If the count is unavailable, each four-scan cycle
starts on pages one, two and twice on a later page. The later page advances
from three through 100 before repeating. The second visit covers the rest
of a full page when repeated timeouts interrupt the next fetch.
On interrupted discovery, rotate through at most 64 known candidates
without priority. Advance that window on each visit to the same starting
page. Complete listings advance the backfill window on every scan. If discovery fails before finding any eligible PR, the
scan reports a failure. Dispatch missing urgent PRs individually.
Leave unfinished history checks to the individual jobs. Before skipping
or reporting success, verify Astra and both Gemini reviews against the
same refreshed discussion list and recheck the live comparison.
Missing or changed evidence leaves the PR in the matrix.

For each new comparison the runner waits five minutes before reserving
a round. A superseded head or a switch to draft ends the wait without a
model call. The runner compares the PR edit history and the latest relevant timeline event at both
ends of the wait and again before submission. This catches restored descriptions,
title changes, retargeting, draft cycles and force pushes between polls.
For forks, the authorizing label application must also remain unchanged.
After the final permission and label lookups, compare the edit and timeline
markers with the original quiet period, then recheck eligibility and revisions.
The per-PR concurrency group
keeps the latest waiting job. The runner checks eligibility again after
writing each submission claim. A failed check leaves the claim in place
for manual reconciliation without sending a paid request.
Before each submission, reply and review, the runner rebuilds the comparison
key, including the rendered diff, and checks eligibility again.
Switching a PR to draft cannot cancel work already accepted by Vertex.

A round covers both Gemini jobs and the local Astra review of the same
packet. Each PR has three immutable automatic reservations. The bucket
keeps only opaque identifiers and packet digests in the round ledger.
Partial submissions count toward the ceiling. A retry never submits an
existing job again. Previously unsent jobs share one fresh stability wait.
Closing, reopening, repository renames and changes to base or SDK never
reset the count. After three reservations an admin or maintainer must dispatch
**Gemini Batch reviews** on main with the PR number and the exact
`approve_round` value from the blocked run. This authorizes only the named
comparison. Rerunning another person's workflow cannot grant approval.

Neon and Hydrogen each receive a separate single-request job with the
complete comparison. No earlier findings are shared. CI does not need
OpenAI credentials. A missing or failed local verdict cannot prevent
the Gemini requests or trigger a replacement pair.

A pending batch leaves the run unsuccessful. The runner exits after submission.
The next six-hour scan or a manual retry retrieves results, verifies the
entire echoed request (including the role, schema and generation settings),
model version, response ID and current PR, then posts each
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

### Manual review for unsupported comparisons

Use this procedure before activation under the four-review rule. Skip `astra-input`, `astra-note` and `collect` during
bootstrap. They require an automated packet and both bot reviews.

After activation on `main`, manual inspection can inform triage. It cannot
replace the two signed Gemini reviews. Split an unsupported comparison
into independently reviewable PRs or keep it blocked. Restore a missing
workflow before resuming automation. Other target branches retain their
own rules.
Never use a manual submission to replace a pending, failed or uncertain job.
Reconcile existing work first. Keep fork authorization, the stability wait,
round limits and spending approvals in force.

1. Read the review rules on the target branch. Bootstrap requires GPT-6.3,
   GPT-6.2, Neon and Hydrogen. Include any required specialists.
2. Record the live target tip, head, applicable SDK commit and acceptance
   text. In a trusted local clone with both commits available, set `base` and
   `head` to the verified full commit IDs. Save the following files in a
   private directory outside the checkout.

   ```bash
   set -eu
   umask 077
   work=$(mktemp -d)
   git diff --no-ext-diff --no-textconv --no-color "$base...$head" > "$work/change.diff"
   git diff --no-ext-diff --no-textconv --numstat -z "$base...$head" > "$work/files"
   git show "$base:AGENTS.md" > "$work/AGENTS.md"
   git show "$base:docs/ENGINEERING.md" > "$work/ENGINEERING.md"
   ```

3. Compare every path and change count with the full paginated PR inventory.
   Verify modes against the raw diff headers and pinned Git trees using
   `git ls-tree -r` at the merge base and head. Reconcile any difference with
   the live base. Inspect the diff
   and rules for secrets, missing content and earlier feedback. Combine them
   with the repository, PR number, pins, title, acceptance text and any
   required SDK rules in one UTF-8 packet. Record its SHA-256 digest privately.
   If any reviewer cannot inspect the complete change, including binary
   content, split it into independently reviewable PRs or keep it blocked.
   Never truncate a packet to fit. Include the pinned implementation and
   check results when acceptance depends on another repository.
4. Reserve the comparison using the [shared round ledger](#manual-spending-approval).
   Verify readiness and pins again. Give each fresh, isolated reviewer the
   identical packet and its own role. Use separate Vertex Batch jobs for the
   Gemini pair and read-only local sessions for GPT. Check model identity,
   session independence, input digest and completion before accepting a verdict.
5. Recheck the comparison. Post each result as a separate maintainer
   `COMMENT` on the head with round, provider, model, role, verdict, full pins
   and supporting evidence. Attach each distinct finding once. Read back the
   posts, verify fixes and rerun review after changes. Manual posts cannot
   satisfy a required signed CI check. Keep the PR blocked until all
   [merge requirements](../ENGINEERING.md#merge-authority) are met.

### Reservation ledger

Use the numeric GitHub ID of the **base repository** and the PR number.
Hash the UTF-8 string `repo-id:ID#NUMBER` with SHA-256 and use lowercase hex
for the scope. For example, repository 13 and PR 7 use `repo-id:13#7`.
The same scope covers automated and manual work. A repository rename
preserves the PR allowance. A CI channel also records the digest of the
original repository name because the name affects the packet and job key.
If the name changes, reconcile existing work before using new revisions.

Before the first use of this scope in a repository, pause all writers.
A maintainer checks the dedicated bucket and private job history, including
manual runs and every former repository name. For each PR, inspect the old
scopes derived from `OWNER/REPOSITORY#NUMBER`. Include closed PRs that could
reopen. Account for all paid work, including jobs without a recorded outcome.

1. Reconcile all numbered and approved reservations under `claims/rounds/`,
   submission channels under `claims/channel/` and manual job claims under
   `claims/manual/`. Keep the old objects and original job references.
   Copy each distinct reservation into the ID scope with create-only writes
   and verify it by reading it back. Preserve the full spent count across
   names, including partially submitted rounds. Keep numbered slots contiguous.
   Stop on collisions, gaps, uncertain ownership or missing history.
2. Reconstruct missing channels from verified evidence. Keep manual channels
   manual. For CI, include the SHA-256 digest of the original exact
   `OWNER/REPOSITORY` as `source`. Preserve existing submission claims and
   job keys. Reconcile previously verified Astra submissions before allowing
   their comparison to pass. Use fresh revisions if identity is uncertain.
3. Only after verifying the migration or confirming an empty history, create
   `claims/scope-v2` once with `ifGenerationMatch=0`. Store the numeric ID,
   for example `{"repository_id":13}`, and verify it by reading it back.
   The runner cannot initialize this marker. A missing or mismatched marker
   blocks new reservations. Keep older writers disabled.

### Manual spending approval

Use the protected bucket for this repository. Keep the decision, hashes,
job references and review data private. Use lowercase SHA-256 hex
digests over the exact UTF-8 bytes throughout.

1. Compute the packet digest and the digests of the final Neon and Hydrogen
   JSONL inputs. Hash the ASCII string
   `manual-v1:PACKET:NEON:HYDROGEN` with those three digests substituted.
   This is the manual key. The packet binds the repository, PR number,
   base, head, applicable SDK pin, requirements and full diff.
2. Verify the [reservation ledger](#reservation-ledger) marker and derive the
   scope from the base repository ID and PR number. Under `claims/rounds/<scope hash>/`, inspect slots `1`, `2`, `3` and
   `approved-<manual key>`. Reconcile prior manual and automated submissions,
   including any jobs predating this ledger. Reuse an existing reservation
   and its results. Stop on missing history, uncertain state, mismatched
   inputs or a concurrent review. Never reset the count on a new head.
3. Record an explicit maintainer decision for the PR, revisions, packet
   digest, manual key and one pair before spending. When the workflow
   cannot print an approval key, use this private decision for that
   comparison only. Never dispatch an unsupported comparison.
4. After five stable minutes, claim the submission channel before taking
   a slot. Join the full base, head and SDK commit IDs with a colon between
   values. Use a single hyphen for an absent SDK pin. Hash the resulting
   ASCII string with SHA-256 and use lowercase hex. Create
   `claims/channel/<scope hash>/<revision hash>` with
   `{"channel":"manual"}` and `ifGenerationMatch=0`. Verify the stored value.
   CI uses the same path with `{"channel":"ci","source":"NAME_DIGEST"}`
   as defined above. This prevents a second
   submission through a different channel even when a manual packet has
   additional evidence. On conflict, reconcile the original work. Never
   replace the channel. Keep the chosen channel for these revisions.
   Reconcile older manual reservations before enabling hosted scans.
   Backfill missing channel markers for open manual comparisons first.
5. Create the first unused numbered slot or,
   after all three, `approved-<manual key>`. Use `ifGenerationMatch=0`
   and the same JSON record as CI, with `key` set to the manual key and
   `packet` to the packet digest. Read it back. A conflict requires
   reconciliation. A manual reservation uses a slot even if only one
   job starts. A later automated comparison sees the same spent slots.
6. For each model create a separate immutable claim under
   `claims/manual/<scope hash>/<manual key>/<model>` before its request.
   Recheck readiness, authorization and pins immediately before sending.
   Save the returned job reference privately. A claim without a confirmed
   outcome requires investigation. Never submit that job again on a retry.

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
GH_TOKEN="$(gh auth token)" python3 -I "$review_script" astra-note \
  "$work/input.json" \
  < "$work/answer.json" > "$work/note.json"
```

Pass the original answer directly. The parser rejects duplicate object
keys and trailing JSON documents. Reformatting it first can hide conflicts.
The helper reconstructs the prompt, schema, model and comparison key and
requires the saved input to match in full.

A maintainer verifies the findings and the earlier session. Keep the
original note. Immediately before publishing, repeat the check using the
original input and answer. If the first command used a shared discussion
mapping, pass the same mapping after the input path on every invocation.

```bash
GH_TOKEN="$(gh auth token)" python3 -I "$review_script" astra-note \
  "$work/input.json" \
  < "$work/answer.json" > "$work/refreshed.json" || exit 1
cmp "$work/note.json" "$work/refreshed.json" || exit 1
```

This rechecks the PR state, fork authorization and full comparison after
triage. Stop on any failure or difference. Submit one COMMENT on the
given commit using the unchanged `body` from `refreshed.json`.

- For `comments`, use the [REST review endpoint](https://docs.github.com/en/rest/pulls/reviews#create-a-review-for-a-pull-request)
  with the returned comments and commit ID.
- For `threads`, use [GitHub GraphQL](https://docs.github.com/en/graphql/reference/mutations#addpullrequestreviewthread)
  for the whole review. Check for an existing pending review first. Create one
  with `addPullRequestReview` on this PR and the returned commit as `commitOID`,
  omitting the event. Use `addPullRequestReviewThread` with that pending
  `pullRequestReviewId` and each generated thread, including `subjectType`
  FILE or LINE. Verify the draft threads, refresh the note again and
  compare it with the original using the same two commands. Submit that review once with `submitPullRequestReview`,
  the generated body and event COMMENT. Reconcile any interrupted draft
  before retrying. Do not post separate file comments.


Check that each finding has its own new comment or an existing discussion.
For line comments the helper checks the GitHub commenting snapshot, including
the original deletion patch. A mismatched location stops note generation.
Reconcile the diff before publishing.

For shared findings, supply the same optional second file argument to both
`astra-note` runs. It maps one-based finding numbers to existing root comment
IDs on the PR. For example, `{"2": 12345}` reuses comment 12345 for the second
finding. Use a distinct root at the same path, side and line for each
mapping. File findings require a file root. Check the issue and remedy
yourself. The note links to each existing thread and displays Astra’s own
priority, impact, issue and remedy, including escalations. If the review
would exceed 65,536 bytes, it keeps the links, priorities and impacts and
shows a SHA-256 digest of each full shared note. Check those details against
the original local answer before publishing. The note records the root IDs
and a digest of those roots
and the generated comments. CI and `collect` recheck that evidence. Missing,
moved or edited discussions require reconciliation. A specialist using the
same model posts a separate review with a distinct role. Reserve the primary
role and the attestation marker for `astra-note` alone. CI checks
the author's permission, original unedited review, comparison key, model,
verdict and pins. For PASS, CI also verifies the cited path against the
changed files and checks for a supporting observation beyond the verdict.
The observation must be visible and use the exact formatting from `astra-note`.
The maintainer verifies the claim and the local session itself. An edited
maintainer review on this head requires reconciliation even if both the
heading and marker disappeared. CRLF and LF are equivalent for parsing.
CI checks edit history against the original body. Inspect the original
record and start a fresh head if its identity cannot be verified.
Reconcile CI after posting.

Once both Gemini reviews have a verified PASS or FAIL, CI checks Astra
even if a Gemini review failed. The review job saves a create-only digest
of the original Astra review ID, author ID, commit and body under
`claims/astra/<comparison key>`. Keep this record beyond output expiry.
Unverified contributors cannot claim the slot. If a verified reviewer
loses access or the original submission disappears or changes, reconcile
that record. Another maintainer's PASS cannot replace it. A read-only
scan cannot skip a PR without a matching record.

After verifying all three submissions, the trusted review job prints a
`Verified Gemini feedback` digest. Reconcile CI after posting Astra to obtain
it. A FAIL permits a grouped fix and still blocks merge. Before reporting three
passes, CI requires a complete refreshed discussion snapshot and the
same verified digest for both reads. Per-review checks can reserve a
slot during an outage but cannot establish a passing run. For each new
Astra thread verify the original commit and, for line discussions, the
original line against the attested location.

The maintainer must verify the workflow, pinned script and current PR
comparison. Copy only the 64 hexadecimal characters following that label
from the trusted job log into `ci_digest`. Never take it from a PR comment,
a model or untrusted code. The digest covers the comparison, both Gemini
review IDs, bodies, the bot discussion snapshot and the verified Astra
identity digest. It matches evidence
from the trusted log but cannot authenticate a signature locally.

```bash
GH_TOKEN="$(gh auth token)" python3 -I "$review_script" collect \
  "$ci_digest" > "$work/feedback.json"
```

After checking Astra, collection refreshes the reviews and comments. It
uses that snapshot for the final Astra check, comparison with the trusted
digest and feedback returned to the implementation session.
Omitting the digest gives a blocked preview for triage. A stale digest,
missing discussion or changed receipt cannot unlock the preview with the
previous evidence. Require `ci_evidence_matches` and check the original
reviews and discussions again before acting. A scheduled job runs on
the default branch. It does not publish a required check on the PR head.
If a Gemini location needs manual reconciliation, `collect` retains all
available reviews and comments for triage. The `manual_anchors` list names
the affected models and `blocked` remains true. If the independent local
review is missing or cannot be verified, `astra_status` reports `MISSING`
or `UNVERIFIED`. The blocked preview includes the Gemini pair and available
comments without treating the local review as verified. If discussion
retrieval fails, `discussions_available` and `ci_evidence_matches` are both
false. Retry collection before using the feedback for a fix.

Only the implementation session reads this untrusted feedback. A complete
set can include a BLOCKED verdict and retained findings. If `blocked` is true,
use the feedback for triage only. Reconcile the missing evidence before
pushing. Collection cannot turn a blocked result into a pass. Check all
three reviews, current threads and human comments on GitHub. Resolve
duplicates and verify each proposed fix against the source. Run the affected
checks, make one commit with the confirmed fixes and push once to the same
PR branch. Recheck the head immediately before pushing. If nothing needs
changing, explain the disposition and leave the branch unchanged. A disputed
FAIL or BLOCKED still blocks merge. Ask an independent reviewer or a maintainer
to assess the evidence. A genuine clarification of the acceptance criteria
or a correction to the change starts a fresh comparison under the same spending
limits. Without a substantive change, retain the original result. Never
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
Store `REVIEW_RECEIPT_KEY` and `REVIEW_BATCH_BUCKET` only there.
Generate a separate random key of at least
32 bytes per repository. Both jobs use the environment without creating a deployment.
The [caller](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)
maps all six names explicitly, including secrets held only in the environment.
GitHub requires the caller to pass each name even if the caller job cannot
read the value. The protected jobs resolve the environment values, which
take precedence over repository secrets of the same name. Leave the previous key unset outside
rotation. The selector stops on an empty active key or bucket.
Verify that the OIDC subject for the environment matches the federation policy.

```yaml
secrets:
  REVIEW_PROJECT: ${{ secrets.REVIEW_PROJECT }}
  REVIEW_WIF_PROVIDER: ${{ secrets.REVIEW_WIF_PROVIDER }}
  REVIEW_SERVICE_ACCOUNT: ${{ secrets.REVIEW_SERVICE_ACCOUNT }}
  REVIEW_RECEIPT_KEY: ${{ secrets.REVIEW_RECEIPT_KEY }}
  REVIEW_PREVIOUS_RECEIPT_KEY: ${{ secrets.REVIEW_PREVIOUS_RECEIPT_KEY }}
  REVIEW_BATCH_BUCKET: ${{ secrets.REVIEW_BATCH_BUCKET }}
```

Configure these provider settings separately for each repository.

| Secret | Purpose |
| --- | --- |
| `REVIEW_WIF_PROVIDER` | Full Google Cloud workload identity provider resource name |
| `REVIEW_SERVICE_ACCOUNT` | Email of the repository's dedicated inference service account |
| `REVIEW_PROJECT` | Google Cloud project ID approved for global Vertex AI requests |

Use [Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-deployment-pipelines)
with repository IDs, the approved workflow on main and GitHub-hosted runners.
Grant the repository identity service usage and Vertex batch job creation and
read access. Grant object creation, reading and listing only on its own bucket.
Set `REVIEW_BATCH_BUCKET` to the private bucket name without a URI scheme.
Scheduled selection uses a read-only Cloud Storage token. The runner records
opaque pending and completion markers under `reviews/queue/`. They expire with
the other review objects and affect scheduling only. Every job still verifies
the current comparison, reservations and posted reviews.
Allow the Vertex service agent to read inputs and write outputs. Enforce
public access prevention and uniform bucket access. Expire `reviews/` inputs,
job references and outputs after seven days. Account for soft-delete retention.

Preserve the reservations under `claims/` outside that lifecycle
rule. The ledger stores only the repository ID, channel labels, digests and round numbers. A retry can resume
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
in each signed review detects repeated Vertex `responseId` values within
the same round across retries. A signed fingerprint stays reserved if a
discussion is unavailable. Distinct response IDs alone cannot prove
isolation. Use separate single-request jobs and exclude every other
reviewer's feedback from each input. Keep provider response IDs private. A missing key blocks provider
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
Gemini can reuse a previous verified Astra root by posting a signed reply.
The helper checks the original maintainer review and its bound comments first.
For a carried discussion, authenticate the original commit and line before
matching its current location. A surviving finding marker or primary role
heading can identify a damaged attestation. Reconcile affected locations
before reuse. Independent findings elsewhere can still be posted.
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
