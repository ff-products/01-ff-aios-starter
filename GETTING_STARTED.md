# Getting Started: from nothing to operating (caveman mode, no skipped steps)

> **Getting implementation help from FF?** Your private AIOS belongs to your own GitHub account or organization. Give FF the scoped access agreed for setup and support. Your own assistant connects through its existing GitHub integration. Follow the same approved-release installation and verification route below; a helper can complete the authorized steps with you.

> **Already installed?** Open your private company workspace, not the Starter source folder. Read `AGENTS.md`, run the role check below and use **`/onboard_wizard`** for authorized first-time or individual onboarding. A new founder installs the approved release first. If a step does not match, use [docs/UNSTUCK_PROTOCOL.md](docs/UNSTUCK_PROTOCOL.md) and record what you expected and what happened.

## Which folder should I open?

**Joining a business?** Ask the owner for its private repository link and your assigned role. A repository is a project folder with a history of saved changes. Open that company copy, read its existing entry instructions (`AGENTS.md` from Starter 3.9 on), then run `python3 scripts/aios/aios.py start` in its root folder (the folder containing `scripts/` and `.aios/`). Stop if the company or role is wrong; the owner resolves access and role configuration. Do not make yourself founder, install Starter, or repeat the founder setup below. Use [START_HERE.md](START_HERE.md) for the working routine. If individual onboarding is assigned, tell the wizard you are joining an existing business; keep company setup, connections and invitations with their authorized owners. Begin with one in-role draft for review.

**Practising for certification?** Use [your learning sandbox](docs/LEARNING_SANDBOX.md). This is a separate private workspace. Use an invented business and invented records, even when the onboarding wizard asks about Drive or a customer. Never connect your employer’s accounts here.

**Setting up a new company?** Continue below. Starter is the source of the installer. Your private company copy is where you will work. Access to Starter does not give you permission to copy protected Evergreen methods.

### Know what each tool is doing

Git keeps the history on your computer. GitHub hosts a shared copy. The terminal is a window where you type instructions. Open it in your project folder. Run one line at a time. The GitHub command-line tool (`gh`) identifies the signed-in account. Python runs the installer. Node runs JavaScript tools. The signed-in GitHub account must match the role assigned in this workspace. Signing in does not grant repository access or a role.

An API lets software request something from another service. MCP lets an assistant discover and call connected tools. A database stores records. A deployment puts a version somewhere people can use it. None is needed to draft your first local task. If a later step asks for a connection, have its owner confirm the account and permitted actions first. An environment variable is a named setting supplied to a running program. Record the setting name only. Never paste the secret in a file or chat.

### How to check the first result

Open the installed company folder in your assistant. Read `AGENTS.md` first. Confirm the assigned role with `start`; the wizard does not grant a role. For authorized onboarding, follow `onboard_wizard`. If a shortcut is missing, open `.claude/skills/onboard_wizard/SKILL.md` in that installed folder. Save only the intake and one priority your role may change. Close the session and start another in the same folder. Ask which task is due, which source says so and who approves it. If it guesses, check the folder and saved intake before connecting a tool or sending anything.

## Two things to know before you click anything
1. **A GitHub account is the real first step.** Your AIOS lives in a private GitHub repository, so you make that account first, before anything else.
2. **Assistant access and API credentials serve different purposes.** Use the assistant account your company has approved. A script that calls a provider directly may require a separate credential. Check with the account owner before setting up a connection.

**Before setup**, confirm that you can install the required tools or ask the device administrator to help. Each teammate needs an individual GitHub account. Only connect Drive if the work requires it and the owner has approved access.

---

## The critical path (do these in order)

1. **Create your GitHub account, then turn on 2FA.** Go to github.com, sign up (free is fine), verify your email, pick a professional username (it shows in your repo URL). Then immediately: Settings → Password and authentication → enable Two-factor authentication with an authenticator app (not SMS), and save your recovery codes. A compromised GitHub account means someone else owns your brain. Lock it now.

2. **Confirm access to the approved assistant.** The walkthrough below uses Claude Code. If your company already provides access, use that account. If access is missing, ask the owner which supported setup to use before starting a subscription or changing a plan.

3. **Install the four tools the setup needs, then sign in to GitHub.** You need **git**, **Python 3**, **Node.js** and the **GitHub CLI** (`gh`). Node.js runs two of the safety checks (one of them stops risky git commands); without it Claude Code skips them without saying so. Install it from https://nodejs.org (the LTS version). Mac: open Terminal and type `git --version` (accept the install prompt if it appears) and `python3 --version` (the same prompt installs it). Install `gh` from https://cli.github.com. Windows: install git from git-scm.com/download/win, Python 3 from python.org (tick "Add python to PATH"), and `gh` from https://cli.github.com. Then run `gh auth login` and follow it. Each of `git --version`, `python3 --version`, `node --version` and `gh --version` should print a number. Signing in identifies your GitHub account. The workspace configuration assigns your role. Run the role check in the installed workspace and stop if the result differs from your assignment.

4. **Run the setup in the Claude Code desktop app or VS Code, not the web version.** Claude Code on the web isn't guaranteed to have a signed-in `gh`, and without it the workspace can't tell who you are, so it treats even a founder as unidentified. Do the setup, installs, upgrades and founder changes on your computer. Day-to-day operator work on the web is fine later.

5. **Create an empty private repository on GitHub.** github.com → New repository → name it something like `my-aios` → set it to **Private** → leave "Add a README" unticked → Create. It stays empty until the next step fills it. That repo *is* your AIOS. (Taking the AIOS Operator certification? Use the sandbox name the certification gives you. See [docs/LEARNING_SANDBOX.md](docs/LEARNING_SANDBOX.md).)

6. **Install the approved release into it (new founder only).** Keep the Starter source and your company workspace as two separate folders. Start in a parent folder where neither clone already exists. Replace `YOUR_GITHUB_LOGIN` with your actual repository owner before running the second line. Run one line at a time:
   ```sh
   git clone https://github.com/ff-products/01-ff-aios-starter.git
   git clone https://github.com/YOUR_GITHUB_LOGIN/my-aios.git
   cd 01-ff-aios-starter
   git tag --list 'starter-*' --sort=-version:refname
   ```
   In this **Starter folder**, open `releases/` and find the newest version whose record says `"status": "approved"`. Match its `release_id`, version and tag. A tag or a newer source feature is not approval. The lines below use `starter-3.11.0`. If `releases/` shows a newer approved record, or your owner assigns a different approved release, put that release's name in every line below that says `starter-3.11.0`, and use its matching record and tag throughout [the install guide](docs/INSTALL_AND_UPGRADE.md#getting-an-exact-release). Do not install a draft, superseded release or mutable `main`.

   Still in the Starter folder, check the approved tag:
   ```sh
   python3 scripts/aios/aios.py release check-tag starter-3.11.0 --release-id starter-3.11.0
   ```
   Stop if it refuses. Only after it passes:
   ```sh
   git checkout starter-3.11.0
   ```
   Follow [Your organization config](docs/INSTALL_AND_UPGRADE.md#your-organization-config) and save `my-org.json` in this Starter folder. It names the actual target repository and the founder's real assigned GitHub identity. Credential references are not secret values. An operator cannot self-assign founder; a delegated installation needs its separately approved route.
   Run the installation line by itself. If it refuses, stop; do not continue to the target commands.
   ```sh
   python3 scripts/aios/aios.py install --release releases/starter-3.11.0.json --target ../my-aios --config my-org.json
   ```
   After a successful install, change to the target and check it:
   ```sh
   cd ../my-aios
   python3 scripts/aios/aios.py start
   python3 scripts/aios/aios.py verify --target . --repo ../01-ff-aios-starter
   ```
   You are now in the **installed company folder**, not Starter. The `--repo` path checks the installed record against the separate approved Starter source. If installation, role or verification refuses, preserve the output and stop before proceeding. Before adding any secret, follow step 9. To save the install, run these from the company folder:
   ```sh
   git add -A
   git diff --cached --name-only
   ```
   **Stop and inspect that staged-name list before committing.** It must contain only the intended installation files, with no real `.env`, credential or unrelated private files. An ignore rule does not protect a file already tracked or force-added. If anything is unexpected, do not commit or push; keep the draft and get a reviewed correction. A filename check is not a replacement for the normal secret checks. Only after the list is correct, run `git commit -m "Install AIOS"`, then `git push`. Already used "Use this template"? Follow the install guide's existing recovery section instead of overwriting that workspace.

7. **Open the installed company folder and its entry file.** VS Code: File → Open Folder → pick `my-aios`, not `01-ff-aios-starter`. From Starter 3.9 on, a fresh install has `AGENTS.md` as your constitution and `CLAUDE.md` as a compatibility pointer containing `@AGENTS.md`. Read and maintain your company instructions in `AGENTS.md`; leave that pointer intact. You should also see `SETUP.md` and the domain folders `00_AIOS` to `05_Jobs` plus `99_Archive`. Run `python3 scripts/aios/aios.py start` from this folder. A new founder should see their GitHub name, founder role and the installed release. A joining operator should see the role the owner assigned, not founder. Existing older installations follow [the reviewed 3.9 entry-adoption route](docs/INSTALL_AND_UPGRADE.md#upgrading-to-39-agentsmd-becomes-the-one-entry); do not paste over either entry file. The founder then fills in this company's `estate.yaml` registry row ([SETUP.md](SETUP.md) step 2); until its `repo` line is filled in, `python3 scripts/aios/aios.py instance check` flags it.

8. **Credentials are optional and need an authorized job.** Claude Code's subscription and an API credential are different things. A first local draft needs no new API key. Before creating a key, adding a connection or accepting spend, confirm the service owner, permitted actions, payer, budget and approved custody route for that job. Follow [the existing keys lesson](docs/keys_lesson_outline.md) and its pinned standard. An alert is not an enforced spend cap. Onboarding does not authorize a purchase, new access or secret sharing. Never paste a credential value into a chat.

9. **Only if the approved custody route uses a local `.env`, check first.** An ignore rule is a safeguard, not a guarantee that a file can never upload. From your installed company folder, before a person enters any secret, run these filename-only checks:
   ```sh
   git check-ignore -- .env
   git ls-files -- .env
   ```
   The first must name `.env`; the second must print nothing. If either result differs, stop and use the owner's reviewed correction before entering a value. Do not assume an existing file is safe because its name starts with a dot. Only after these checks may the authorized person enter the approved values in the chosen local store. A local `.env` is plain text, not encrypted storage. Do not ask the agent to open, search, source or print a real `.env`. Never force-add it. After staging any later work, inspect `git diff --cached --name-only` before committing, as in step 6; no real credential file belongs in that list. Keep secret values out of all tracked files and chats.

10. **Run `/onboard_wizard` in the installed company folder.** In Claude Code, type `/onboard_wizard` and press Enter. It asks who you are (founder / operator / VA), captures your vision, mission, and values, confirms your folder structure, and personalizes your AIOS to your real business. Answer each question; wait for it to say done.

11. **Team access is an owner decision, not an onboarding side effect.** The founder confirms the people, repository and permitted roles before any invitation. Reuse existing membership. Where the repository supports role selection, give only the approved role; a personal repository may not offer separate Write and Read menus. Do not grant Admin or change visibility to work around a missing control. The founder maintains the workspace role configuration through [SETUP.md](SETUP.md#3-access-to-grant-all-at-once). A joining operator does not invite people or edit their own role.

12. **Learn the sync loop: commit, push, pull.** Commit = save a labeled snapshot locally. Push = upload your commits to GitHub so the team sees them. Pull = download what teammates pushed. Claude does these for you when you ask, but the habit is simple: pull at the start of a session, commit + push at the end. That keeps everyone in sync.

13. **Turn on the PR reviewer (2 minutes).** Open [docs/PR_REVIEWER_SETUP.md](docs/PR_REVIEWER_SETUP.md) and follow it. A PR (pull request) is a proposed change before it's merged. The reviewer reads every PR, flags real risks, suggests fixes for safe things, and approves good work. Its checks fail the PR's `pr-gate` status for leaked secrets or env files, destructive or security-weakening SQL, file names with spaces, or a broken symlink under `.claude/`, and so does an error-level finding from the AI review when one is set up, or a check that did not finish; whether that stops a merge depends on your branch protection. Everything else is advice. It's your safety net.

14. **Bookmark the unstuck protocol.** Open [docs/UNSTUCK_PROTOCOL.md](docs/UNSTUCK_PROTOCOL.md) and pin it. The order: caveman-mode Claude → screenshot + AI → YouTube (last 1-2 months) → NotebookLM → escalate to a human. Between Claude Code and this, you'll solve ~99% yourself.

15. **Connect a document source only when an authorized job needs it.** Reuse the company's approved connection and setup instructions. Its owner must confirm the account, selected documents and permitted read or write actions before use. Do not create a project, credential or access grant merely to finish onboarding. A first local draft can use authorized local files; keep missing facts unknown. A saved source link does not prove the assistant can read it or that it stays current. Verify the particular authorized read separately before relying on it.

---

## You're set up when all of these are true
For the selected role: required tools are available · the company folder and assigned identity/role are correct · the approved install is verified (or the owner has supplied the existing workspace) · the entry instructions are understood · authorized onboarding and one saved draft can be reopened · the unstuck protocol is bookmarked. New keys, spend, invitations and external connections are not required merely to complete this local entry check; each has its separate owner gate.

**Check the first useful result:** use `/context_load` and `/f6_completeness_check` only within your assigned read scope, then ask *"what do you understand about my business, and which authorized source says so?"* Compare the answer with that source and reopen the saved draft in a fresh session. A generic answer is a reason to inspect the folder, available context and actual read result; it does not diagnose a missing API key or authorize a new connection. Keep missing facts unknown and route any needed access to its owner.

**Then do one real job.** [Your first-week jobs](docs/output-routing.md#your-first-week-jobs) lists five that work right after setup, with no key, connection or Evergreen access: company facts, client call prep, meeting to tasks, a short email and a one-page report. The two outputs marked **Needs Evergreen access** in [the output index](01_Creation/outputs/README.md) do not work until your company has that access.

Caveman version: **right workspace + assigned role + approved installation + safe first draft + reopen it.**

---

*This is your AIOS. From Starter 3.9 on, `AGENTS.md` is yours to shape as you grow; keep `CLAUDE.md` importing it. Preserve the guardrails: secrets out of the repo, reversible by default, lean over bloated, never run skills you do not trust. Existing installations keep their instructions until the reviewed entry-adoption step is complete.*
