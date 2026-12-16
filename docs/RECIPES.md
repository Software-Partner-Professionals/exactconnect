# ExactConnect — Recipe Standard

**[Headless-first](ARCHITECTURE.md#current-decisions) is an accepted requirement.** The rest of this standard is a working proposal.

See [Application Recipes](../README.md#application-recipes) for the product definition and [Architectural layers](ARCHITECTURE.md#architectural-layers) for how recipes fit into the system.

## Headless-first

Recipes must remain independent of visual design.

They may define observable states, actions, events, validation rules and behavior that can be consumed by a user interface.

They must not require a particular screen layout, component library or design system.

The initial recipes exclude ready-made screens, design systems and UI generation. An optional visual layer requires explicit approval of a future standard.

## What a recipe contains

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

## Example 1 — Firebase Authentication

> Add email registration and sign-in to my app using Firebase.

### Feature scope

The proposed recipe covers:

- Email/password registration.
- Sign-in.
- Sign-out.
- Password reset.
- Email verification.
- Session restoration after an app restart.
- Session expiry and authentication errors.

### Manifest excerpt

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

### State contract

On startup the app observes `restoring`. If the app restores a session, the next
state is `signedIn`. Otherwise it is `signedOut`.

In this proposal, signing in changes the state to `signedIn` and signing out
returns it to `signedOut`. A failed sign-in exposes an authentication error
and leaves the user signed out.

```mermaid
stateDiagram-v2
    accTitle: Proposed authentication states for startup, sign-in and sign-out
    accDescr {
        Startup ends in signedIn if a session is restored, otherwise
        signedOut. A successful sign-in leads to signedIn. A failed
        attempt reports an error and stays in signedOut. Signing out
        returns to signedOut.
    }
    [*] --> restoring
    restoring --> signedIn: Session restored
    restoring --> signedOut: No session restored
    signedOut --> signedIn: Sign-in succeeds
    signedOut --> signedOut: Sign-in fails
    signedIn --> signedOut: Sign out
```

If an existing session can no longer be restored or renewed because it has expired, the app receives a session-expired reason and can request sign-in again.

Email verification is a separate account attribute: a signed-in user can still have an unverified address.

### Reference implementation

The recipe would supply Firebase initialization, session handling, authentication operations and error mapping.

The agent can wire those into the client's architecture.

The host app supplies the login screen.

### Example acceptance checklist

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

## Example 2 — BLE Device Onboarding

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

### Recovery belongs in the recipe

If permission is denied, stop before scanning and expose the missing permission to the app.

If the connection drops during provisioning, reconnect and read back the device's state before deciding which operations to repeat.

If configuration succeeds but the backend write fails, expose the pending account binding.

On retry, check the existing binding and authorization before writing.

Report completion once both the device and backend checks pass.

## Proposed repository layout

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

## Candidate recipes

| Recipe | Modules | Estimated complexity |
| --- | --- | --- |
| Authentication | Firebase App, Auth | Low |
| User Profile | Auth, Firestore, Storage | Low |
| Push Registration | Auth, Messaging | Low |
| File Upload with progress, cancellation and retry | Storage | To assess |
| Realtime Chat with message history, live updates and optional alerts | Auth, Firestore, optional Messaging | To assess |
| Realtime Data Subscription | Firestore | Low |
| Device Discovery & Connection | BLE | Medium |
| Persistent BLE Connection | BLE | Medium |
| Device Onboarding | BLE, Auth, Firestore, Provisioning | High |
| Sensor Data Collection | BLE, Firestore, Offline | High |
| Firmware Update & Recovery | BLE, OTA | High |
| Reliable Label Printing | Printing, Storage | High |

These are candidate implementations, not available features or committed delivery milestones.

For Push Registration, test an account switch on one device.

1. Sign in to account A. Verify that the backend associates the device registration with A and replaces the old registration on renewal.
2. Sign out. Before signing in again, verify on the backend that the device registration is no longer associated with A.
3. Sign in to B and verify the new association. Send a distinct test message to each account. Within a predefined observation window, verify that the device receives B's message and never receives A's. Record both results.

For a [React Native Firebase migration](ARCHITECTURE.md#react-native-firebase-migration), capture the original feature's observable behavior first. Run the same recipe checks against the Exact implementation and document any differences. A profile test, for example, can verify that the same account reads its existing avatar and cannot overwrite another user's file.

## Distribution and MVP scope

An agent can copy the reference code, adapt it to the host app and rerun its tests.

Subject to the applicable license, the team owns its adapted application code.

ExactConnect maintains the SDKs as libraries.

SDK updates are delivered through versioned dependencies.

Recipe updates should be applied through explicit migrations or reviewed changes to application code.

Customized application code must not be silently overwritten.

**MVP delivery:** versioned files and tests in the repository.

Design assets, ready-made screens, a recipe runtime, a custom installer and additional infrastructure are outside the initial scope.
