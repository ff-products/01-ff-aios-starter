# Starter 3.11.0

**Draft. Not approved, tagged or installable yet.** Source revision `65a7e9f4cf148082fd50530370e7789cb126a017`. The package contains 123 managed files, 82 seed files and 25 skills. Use the release only after its record says `"status": "approved"` and the published tag passes its strict check.

## What changed since 3.10.0

Everything here merged in #118, except the version lines.

- The setup guide installs this release. The guide inside 3.10.0 still installed 3.9.0.
- Four new pages for first-week jobs: client call prep, meeting to tasks, a short email and a one-page report. The fifth job, company facts, already had one. All five are linked from [Your first-week jobs](../docs/output-routing.md#your-first-week-jobs).
- Outputs that need Evergreen access say so first, and name what to use without it.
- The task tracker says which status words it accepts.
- Each foundation worksheet says where to save the filled-in copy.
- The `start` skill's upgrade steps work on a release tag.
- The version file says 3.11.0. It was left at 3.9.0 in 3.10.0.

No installer or script code changed. No folder moves.

## Upgrading from 3.10.0

Follow [the install guide](../docs/INSTALL_AND_UPGRADE.md#what-upgrade-actually-does). Commit your work and run the preview first.

- Your own files keep their exact contents. That includes starter files you edited, so your older `README.md` or `AGENTS.md` doesn't pick up the new wording.
- A starter file you deleted stays deleted.
- If you already made a file at one of the four new page paths, the upgrade stops before changing anything and names it. Move or rename your file, commit, then run it again.

The four paths are `01_Creation/outputs/short_email/README.md`, `02_Team_Ops/routines/meeting_notes/README.md`, `03_RevOps/customer_journey/client_call_prep/README.md` and `03_RevOps/reports/README.md`.

## Maintainer checks

Run on a maintainer's machine with a test-only approval, in throwaway folders: a clean install, an update from the published 3.10.0 tag, and a rollback. The installer refused this draft record, as it should.

The private protected-text scan found nothing. The fingerprint list SHA-256 was `33eba38ac5ebc94cee40235fa61c2af498edc666928e8cbc41524ff73f6b08ef`. A separate scan found no client names, keys or internal links. It found the publisher's founder named in three files, all unchanged since 3.10.0. Both ran outside CI.

Not tested: a real GitHub account, a live client workspace or Windows. Approval of this release doesn't authorize a client upgrade.
