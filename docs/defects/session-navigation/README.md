# Session navigation recovery — review packet

## Problem and evidence

The reported production screenshot shows Sam / Participant on My registrations while the private read returns FORBIDDEN. The same permission text is used for role rejection, not session timeout. The configured session lifetime remains a fixed eight hours. The report that multiple accounts encounter this issue is retained; this patch does not claim every possible production 403 has been reproduced.

Production readback in this investigation confirmed Chrome's current `/api/auth/me` identity as Sam / PARTICIPANT. A full load followed by Discover → My registrations rendered the actual registrations successfully. No account credentials, role rows, sessions, or business records were changed during this investigation.

The existing client reads identity only at startup. A different tab can change the shared cookie while an already open page continues to display its old identity. There is also no identity reconciliation after a role-rejection response. Two regressions against the existing API client failed because both `api()` and `collection()` rejected FORBIDDEN without requesting an identity refresh. A CSRF-error negative control passed before the change.

## Change

- Check `/auth/me` before mounting a page after in-app navigation or browser history navigation.
- Recheck identity on window focus and when a tab becomes visible; preserve form state when the identity is unchanged.
- Signal successful login/logout to other same-origin tabs using a random localStorage value. No identity, credential, cookie, or token is stored in that signal. If storage is unavailable, focus/navigation checks still work.
- Invalidate old request generations and cached CSRF state when the account changes; remount private page state for the new account, including same-role switches.
- After a FORBIDDEN role response, recheck identity. Do not turn legitimate forbidden access into success, and do not automatically replay any read mutation, login, booking, publication, cancellation, capacity update, or check-in.
- Keep backend authorization, event time rules, and session lifetime unchanged.

## Validation

- Client TypeScript compile: PASS.
- Production client build with Vite: PASS.
- Targeted Vitest run: 22 PASS across session reconciliation, permission recovery, and existing CSRF/stale-response tests.
- Native browser checks of the compiled client against a localhost-only fake service: PASS for participant→organizer with a storage signal, organizer→participant with focus/visibility fallback, participant→different participant, and cross-tab logout. The appropriate menu and access page changed without reloading the old app tab. Allowed private-page navigation worked. Fake-service receipt: 0 HTTP 403 responses during these cases; 4 authorized private collection reads.
- Test server bound only to 127.0.0.1; it used in-memory synthetic users and no Cloud, production credentials, or database. It has been stopped and test tabs were closed.

Receipts are in the main workspace `output/demo-live-20261214/session-fix-tests.json` and `session-fix-local-ui-requests.json`. These are local validation receipts, not Cloud deployment evidence. No real-browser regression against a deployed patched build has been performed because deployment is not authorized.

## Release boundary and next step

This change is isolated on `codex/fix-session-navigation`, based on PR #128 head 765af30. PR #128 and its reviewed report/persistence packet are unchanged. No merge, restart, Cloud rollout, deploy, issue closure, IAM change, or credential reset has occurred. This patch has NOT reached the public URL.

For recording on the currently deployed build, use one account per browser context and reload an already open page after changing accounts. Edge windows within one profile share cookies; normal Chrome windows within one profile share cookies; all Chrome Incognito windows share their own context. This is a workaround, not the permanent source fix.

Before changing the assessed public release, review this small code diff and agree on the target image/commit, CI result, one deployment operation, and post-deploy account/navigation checks. An assessed-version change also requires updating version/evidence references honestly; existing persistence receipts must not be relabeled as evidence for a new image.

## Hosted CI follow-up

Exact cb2de5c hosted CI run 49151938354 passed the application/API suite but found an expiry-notice regression in UI-REVIEW-04 on desktop and mobile: revalidation removed expired identity before a private request could emit the old expiry event, so the expected notice was absent. No Cloud image build or deployment had occurred. Added a failing regression for that transition, then restored the existing notice only for authenticated→anonymous revalidation, with negative controls for anonymous startup and intentional logout. Existing browser assertions were retained unchanged. This minimal follow-up stays within the authorized session-navigation patch; deploy only after the new exact head passes hosted CI.
