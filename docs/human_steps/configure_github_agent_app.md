# Verify GitHub App access

The owner connects the existing GitHub App to the private workspace and grants read access to Evergreen. Verify the assistant identity that will actually run the work.

1. Open the company entry. Confirm the workspace and role.
2. Open the Evergreen entry, then the requested output. Record the observed revision with the work. Avoid using the owner’s personal access as evidence for a different identity.
3. If the read fails, report the missing repository or source. Do not broaden access or copy a private method into the workspace.
4. For an action such as a repository change, separately confirm who can authorize it and what the connection supports.

## It worked when

The intended reader could open both entries and the output, with company information staying private.

## Send back

"Assistant identity: `<label>`; selected repositories: `<names>`; AIOS read: `<passed/refused>`; Evergreen read at commit: `<sha or refused>`; missing: `<capability>`." Record no credentials.

## Video and checks

- **Video:** still to find; no transcript verified.
- **Steps checked against:** official GitHub documentation, read 2026-10-30: [About GitHub Apps and integrations](https://docs.github.com/en/apps/using-github-apps/about-using-github-apps).
