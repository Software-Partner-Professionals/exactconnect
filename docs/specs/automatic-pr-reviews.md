---
id: automatic-pr-reviews
title: Start four independent reviews on pull requests
type: Feature
status: In Verification
---

# Automatic pull request reviews

## Objective and scope

Start the [four required reviews](../ENGINEERING.md#layered-verification-and-independent-review)
when a PR is ready for review. Cover new and reopened PRs, pushes, retargeting
and PRs that were already open when automation started. Skip drafts and closed PRs.
Keep specialist reviews, verification of findings, fixes, approval and merge under
the existing maintainer process.

## Requirements and acceptance criteria

- Run trusted automation from the default branch. Treat the PR description, paths,
  diff and model responses as data. Never run PR code, follow PR links or expose
  credentials, previous reviews or session IDs to reviewers.
- Give four distinct models the same complete comparison and acceptance context
  in fresh, independent requests. Assign separate Documentation and Anti-Slop roles.
  Reject incomplete input, the wrong model, missing evidence and inconsistent verdicts.
- Check the current base and head before publishing a separate COMMENT review
  for each result. A changed comparison needs four fresh reviews. Repeating an
  event for the same comparison must not duplicate reviews.
- Surface a missing, blocked or failed review. A failed provider cannot pass
  another model's slot. Never approve a PR or change branch protections.
- In Batch mode, reserve Gemini spend for a comparison with two verified GPT
  passes. Submit each missing Gemini role once, leave pending work blocking
  and reconcile it on a later run. A failed or ambiguous job requires inspection.
  Never fall back to online generation or keep a runner open for the queue.
- Use separate private storage for each repository. Keep source, model output
  and job identifiers out of logs. Reject mismatched results and recheck the
  comparison before publication. Require all four passes as before.

## Verification plan

Exercise event selection, packet construction, provider responses, publication,
retries and stale comparisons with offline tests. Validate workflow syntax. With
CI credentials configured, inspect the four GitHub reviews on a test PR, push
another commit, verify the new comparison and repeat the trigger without edits.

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
skips comparisons with four verified passes. It reuses recorded verdicts and
requests only missing reviews. After three minutes the selector stops checking
history and sends the remaining eligible PRs to their individual jobs for
verification. Individual PR events bypass the batch limit.
The workflow uses one immutable packet in two steps. The GPT sessions run
independently. After verifying both signed passes on GitHub, the job submits
each missing Gemini role to [Vertex Batch](https://docs.cloud.google.com/gemini/platform/models/consumption-options/batch-inference)
in a separate single-request job. Neither receives the GPT results. An
unverified, missing or failed GPT review blocks new Gemini requests.

A pending batch leaves the run unsuccessful. The runner exits after submission.
A scheduled scan or manual retry retrieves finished results, checks the job,
request, role, model version, response ID and current PR, then posts each verified
review. Each phase has an 11-minute runner deadline. Vertex may queue work
for up to 72 hours and process it for up to another 24 hours. An updated
comparison cannot use the old answers. Submitted work can still incur charges.
The log reports input, answer and reasoning token counts for completed Gemini
responses. Re-reading a response can log those counts again.

To retry, choose **Actions → Four model reviews → Run workflow** on main
and specify the PR number.
The same comparison and acceptance text reuse the bot's posted reviews. Changing
the base, head, pinned dependency, review mode, rendered instructions, response
schema or review input starts a new round. Edits to
stripped template comments or outer whitespace leave the review input unchanged.

The workflow uses [pull_request_target](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target)
with write permission for PR comments. Only the pinned review script runs. It
reads the file list, patches and raw diff from the same comparison of the live
base and head commits. It checks hunk lengths, line totals and patch content
and includes file modes. It sends the diff, PR text and repository
rules from the base to the providers. Missing, empty or incomplete policy files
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
receipt key and bucket from their repository's environment. Keep the OpenAI
key there too. Never pass the receipt key from an unprotected caller.
Verify that the OIDC subject for the environment matches the federation policy.

Configure the following Actions secrets separately for each repository.

| Secret | Purpose |
| --- | --- |
| `OPENAI_API_KEY` | Dedicated project key with access to both configured GPT models through the Responses API |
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

Preserve the empty JSON reservations under `claims/` outside that lifecycle
rule. Their names are opaque digests. Atomic create-only writes prevent
concurrent submissions, including after a lost response. An existing claim
without a job reference, a failed job or an expired output blocks automatic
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

Retries verify an HMAC-SHA256 signature over the repository, PR number, comparison, model,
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
until it can verify all four passes. The visible round and model or a surviving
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
