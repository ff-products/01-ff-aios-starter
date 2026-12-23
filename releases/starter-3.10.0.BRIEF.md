# Starter 3.10.0

Approved source revision `eb738e58a5cc698369838334e23d9130ef0728c9`. The package contains 123 managed files, 78 seed files and 25 skills. Use the release only after the published tag passes its strict check.

## Joining a company

Open the private workspace your company assigned. Start with AGENTS.md. Run `python3 scripts/aios/aios.py start` and check the workspace and your role. If either is wrong, stop and contact the workspace owner. Choose the individual path in the onboarding wizard. Save the first draft for your assigned reviewer. Keep your local identity private.

## Setting up or upgrading a workspace

Follow [Getting started](../GETTING_STARTED.md) for setup. The wizard separates founder setup from the first operator assignment. A subscription alone does not require adding a billing key.

Before an upgrade, preserve a clean recovery point and run the upgrade preview. Review ownership of the four new directory guides in 00_AIOS, 02_Team_Ops, 03_RevOps and 04_Attention. Keep existing company guidance under company control. Resolve manual reader conflicts before applying any change. For older folder layouts check hosting paths and CODEOWNERS after any proposed move.

Run `python3 scripts/aios/aios.py verify --target .` in the installed workspace. Reopen it and check that the operator can find their saved draft. If verification fails, pause work and use the recorded backup to restore the prior version. Check local edits separately before restoring managed files.

## Maintainer scan

The private protected-text scan covered 334 tracked files against 10 sources. There were zero findings, none requiring classification, and zero exemptions. The fingerprint list SHA-256 was `33eba38ac5ebc94cee40235fa61c2af498edc666928e8cbc41524ff73f6b08ef`. This was a local maintainer check, separate from CI.
