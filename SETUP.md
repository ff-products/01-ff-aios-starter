# Connect this workspace

Use the existing GitHub App to read Evergreen. Verify the identity can open `funnel-futurist/ff-evergreen-intelligence/AGENTS.md` and follow the link to one requested result. If the host does not open this workspace’s [AGENTS.md](AGENTS.md), read it explicitly. If the read fails, tell the repository owner what failed. Never paste credentials or install a local substitute.

Keep company access, private records and permission to act with the workspace owner. The job determines the deliverable. There is no method list to configure.

From the installed workspace run `python3 scripts/aios/aios.py start --target .` to confirm the assigned role. If this fails, stop and ask the owner to check the installation record and membership.

For an existing workspace, use the [transition checklist](docs/INSTALL_AND_UPGRADE.md#moving-an-existing-company-to-one-entry). For a new company, begin with the [private records](00_AIOS/README.md#first-company-handoff). If setup stalls, preserve the exact command and sanitized error, the last successful step and the smallest missing permission. Give them to the owner. Never share raw configuration, a key or a full environment listing.

## Before inviting anyone

1. **Secure it (airlocks)** Require 2FA, owner protections, backups and review of the approved release described in [installation](docs/INSTALL_AND_UPGRADE.md).
2. **Invite your team** Grant only the required access after checking those protections.

## Access by role
| Who or what | Gets | How |
|---|---|---|
| The founder | Owner or admin of the repository, with two-factor sign-in on | Card: [Turn on GitHub 2FA](docs/human_steps/turn_on_github_2fa.md) |
| Each operator | **Write** on this repository, with 2FA on; their GitHub username in `.aios/config.json` with their role | A founder edits `.aios/config.json` (a founder-only file) |
| Your existing assistant integration | Access to this company repository for the agreed work; separately authorized Read access to Evergreen | Card: [Verify assistant GitHub access](docs/human_steps/configure_github_agent_app.md) |
| Vercel (if you deploy a site) | Access to this repository | Card: [Connect Vercel to a GitHub repository](docs/human_steps/connect_vercel_to_a_repo.md) |
| Supabase (if you have a database) | A token scoped to the one project and the permissions named | Card: [Create a Supabase access token](docs/human_steps/create_a_supabase_token.md) |

Use the assistant provider's existing integration on the selected repositories. Verify the actual executing identity and the capabilities the job needs. Do not build or install a custom FF App for ordinary client setup. A custom App needs a decision recorded by the client's owner. An account-owner acceptance alone is not a successful method read.

When someone leaves: [Remove an org member](docs/human_steps/remove_an_org_member.md), then change any shared secret they knew.

## 4. Secrets
Secret **values** live in the approved secret store, ignored local `.env` or the tool that uses them. Verify that no secret is staged before committing; an ignore rule does not prevent a forced add. `.aios/config.json` records only *where* each one lives, for example `env:ANTHROPIC_API_KEY`.

Every key in this Starter is optional:

| Name | For |
|---|---|
| `ANTHROPIC_API_KEY` | scripts that call Anthropic directly |
| `OPENAI_API_KEY` | scripts that call OpenAI directly |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | the Google Drive connection |

`start` and `verify` list which ones are set.

## 5. The pull-request reviewer
Follow `docs/PR_REVIEWER_SETUP.md`. It reviews every pull request. A real danger found by its deterministic check (leaked secrets or env files, destructive or security-weakening SQL, file names with spaces, or a broken symlink under `.claude/`), an error-level finding from the AI review when one is set up, or a check that did not finish, fails the `pr-gate` status; everything else is advice.

## 6. A site, if you have one
A new site lives in `03_RevOps/site/`, and Vercel's Root Directory is `03_RevOps/site`. A site that came across from Starter 2.x stays at `02_Team_Ops/projects/<site>/` until you choose to move it. Either way, the site deploys from `main` only, and Vercel's Root Directory must name its folder exactly.
- Card: [Connect Vercel to a GitHub repository](docs/human_steps/connect_vercel_to_a_repo.md)

## 7. Backups, if you have a database
Take one before any risky change, and on a schedule you choose. Keep the files out of every repository.
- Card: [Download a Supabase backup](docs/human_steps/download_a_supabase_backup.md)


## Verify before use

Check installed files against the exact approved release. Confirm the owner, access decision, input location and receiver before starting. Never fetch a different version to bypass missing access.
