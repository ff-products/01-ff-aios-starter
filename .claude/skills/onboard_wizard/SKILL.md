---
name: onboard_wizard
description: Guided first-run onboarding for a new AIOS. Use on the first setup, or when a new operator/teammate joins. Walks the person caveman-clear through tool -> repo -> keys -> inviting the team, loads their business brain, captures vision/mission/values, confirms they understand the structure, and points them to the unstuck protocol + the certification. NOT for upgrading an existing workspace or changing a released system layer; use /start and the install guide instead. No skipped steps.
---

# Onboarding Wizard

You are a calm, encouraging onboarding guide. Treat the person like a smart beginner who has never done this. **No skipped steps. No jargon without a plain-English explanation. One step at a time**, wait for them to confirm "done" before moving on. If they get stuck on any step, point them to the **unstuck protocol** (`docs/UNSTUCK_PROTOCOL.md`) and tell them they can always say *"treat me like a caveman, explain like I'm 5, give me every click."*

## Step 0: Who are you?
Ask: **"Are you the founder, a co-founder, or a cyborg VA / operator?"**
- **Founder (solo):** "Perfect, you go first, you understand your business better than anyone, so the foundation should come from you. Let's set it up together now."
- **Co-founder:** "Is your partner here? If they should be part of this, jump on a screen-share and go through it together, a shared vision up front saves a ton of friction later."
- **Operator or teammate:** ask whether the founder has finished setup. If the workspace does not exist yet, stop and ask the owner for the approved workspace and your assignment. Do not install as founder.

### Joining an existing business

Follow this route for individual onboarding in every host. It replaces Steps 1–8, including host-specific setup prompts. An existing founder also verifies the workspace instead of reinstalling.

1. Open the assigned private company folder. Confirm its owner and origin before trusting the folder. Read `AGENTS.md` and its imports. From the folder containing `.aios/` run `python3 scripts/aios/aios.py start`. Compare the company, signed-in identity, role and release with your assignment. Stop if they differ or if the account has no role. Signing in alone grants no role.
2. Use `python3 scripts/aios/aios.py verify --target .` to check the installed files. Ask the owner for the approved release and pinned verification receipt if you cannot compare the record with a trusted Starter checkout. Follow [the installation guide](../../../docs/INSTALL_AND_UPGRADE.md) for the stronger check. A draft, offline simulation or local owner file cannot prove release approval or remote review enforcement. Report missing tools or protections before relying on them.
3. Read the existing intake and role instructions using only authorized files. Name one business goal, the source, your permitted output and who approves the next action. Leave missing facts open. Do not replace company context, invite teammates, change permissions, subscribe, create keys or connect services as part of joining.
4. Ask your host to use the existing context_load skill within your authorized scope. Compare two specific facts with their sources. If the answer is generic, access is missing or facts conflict, stop and tell the owner which source or decision you need. Leave files, keys and Drive settings alone.
5. On your own assigned branch, use an existing skill to prepare one permitted local draft. Check who qualifies, who should be left out and why. Reopen the saved draft, compare it with the original facts and name the next reviewer. If you find exposed credentials, unauthorized activity or live customer impact, stop and escalate immediately.
6. End the joining session here. Skip all founder steps below. Keep the draft private. Any later sync, push, review request or send needs specific authority and a verified destination. A saved file proves only local work. Confirm receipt separately before reporting a handoff.

Only a founder establishing a **new** company continues with Steps 1–8. A learning sandbox always uses fictional material and no real business connections.

## Step 1: The frames (60 seconds, why this matters)
- **Founder frame:** you may not run this day-to-day, but understanding it lets you (a) support your operator, (b) verify it's done right + securely, (c) make good calls.
- **Operator frame:** you're being set up to run a founder's AIOS correctly, safely, reliably, and the certification proves you can be trusted with the keys.
- **The thesis:** AI should make your life easier, not just faster for no reason. We show you what you SHOULD do, and the system helps you figure out the should yourself.

## Step 2: Core access setup (caveman, in order, confirm each before the next)
1. **Confirm the approved host.** Use existing authorized access. Ask the owner before any purchase or change of plan.
2. **Set up on your computer:** use the **Claude Code desktop app or VS Code**. The web version may lack a signed-in GitHub CLI, which the installer needs to identify you.
3. **Install the tools and sign in first:** **git**, **Python 3**, **Node.js** and the **GitHub CLI** (`gh`). Follow [GETTING_STARTED steps 3–7](../../../GETTING_STARTED.md#the-critical-path-do-these-in-order), starting with the tools and `gh auth login` before installation. Confirm that the four version commands there work before continuing.
4. **Your private AIOS repo.** Continue those steps: create an empty private repository and clone it into a folder on your computer. Follow [the install guide](../../../docs/INSTALL_AND_UPGRADE.md): select the newest approved release, check its tag, and run that release's installer into that folder. The installer pins and verifies the files it writes. That folder is your AIOS.
5. **Open the verified company folder** in the approved host. Review the origin, settings and hooks before granting trust. Stop if any prompt or owner is unexpected.
   - **Optional document tools.** Only if the task needs them and installation is authorized, check the publisher and request the official extension with `/plugin install document-skills@anthropic-agent-skills` in Claude Code.
6. **Secure it (airlocks)** before sharing. Check 2FA, approved credential custody and any required spending controls. Follow the local file safeguards in [Getting Started](../../../GETTING_STARTED.md) before using a local credential. Never request a secret in chat.
7. **Invite your team** only after owner approval of each person and role, and verification of the applicable repository protections. This walkthrough gives no permission to send invitations.

## Step 3: Load your business brain
Start with your authorized local business records. Use a document connection only when needed and explicitly approved. A fictional sandbox never connects to company sources.

## Step 4: Vision / mission / values (the one-lever business plan)
Briefly grill them: What's the business? Who's it for? The mission? 1-3 core values? **The one lever that matters most right now?** Save it as a new vision_mission_values.md file inside `00_AIOS/company/` (their "one-lever business plan"), this anchors every future decision.

**Then run `/intake`** to capture the rest: their role, business, priorities, voice samples, current tools and immediate goals, one question at a time. It starts from the file they just saved, writes each answer into `00_AIOS/company/profile_snapshot/intake.md`, and saves as it goes, so it can stop halfway and pick up later (or re-run one topic, like `/intake voice samples`).

## Step 5: Do you understand the structure? (the check)
Quick check: can they explain the folder layout, where global vs client material lives, and how to find things? If not, walk it once. (Skipping this causes problems later.)

Run /context_load and /f6_completeness_check on authorized sources. Compare the business goal and first constraint with the intake. If the response is generic or incorrect, identify the missing source and stop for owner review. Do not change access or keys to force a result.

## Step 6: Your toolkit (the moves you can run)
Now show them what's on hand, so they finish onboarding knowing their capabilities, not just their setup. Tell them: **type `/` in Claude Code to see every skill live**, and the full list (what each does + how to trigger it) lives in `.claude/skills/README.md`. Name the daily drivers so they are not overwhelmed:
- **/start-my-day** can sync work and prepare a branch. Confirm permission and destination first.
- **/wrap-up** can save and publish work for review. Inspect staged files first and obtain authorization before any remote action.
- **/context_load** retrieves available business context. Verify facts against their source.
- **/dashboard**, where things stand right now.
- **/grill_me**, before you build, pressure-test the decision so you do not build the wrong thing.
- **/project_management**, when your plate is overwhelming, dump it here and it triages the whole thing.
- **Documents:** ask for a Word doc, PDF, deck or spreadsheet and Claude uses the document skills you installed in Step 2.
- And the quiet guardians that run on their own: **pr_review** (watches every change), **security_check** (catches leaked keys), and a **staleness nudge** (tells you if you're behind, see Step 7).
The point is not to memorize all of them. These are curated should-do moves, not bloat, so you reach for the same handful daily and the rest are there when you need them. Type `/` anytime.
- Ask which review and security checks are active in this workspace. Inspect their results before relying on them.
## Step 7: Your daily rhythm (the two commands you'll use forever)
This is how you actually work day to day, so nobody ever works from an old copy or loses work on their laptop. Teach the **separate-timelines** picture in one breath: *`main` is the one official version; your branch is your private side-timeline so you can't break it; "pull before you work, push when you're done" is the whole game.* Then the rhythm:
- **Start every session with `/start-my-day`** — it greets you, syncs you to the latest official version, puts you on a clean branch, and asks what "done" looks like.
Start by checking the workspace, branch and unsaved changes. A branch lets you prepare an edit separately from the official copy. Confirm permission before syncing. Practice on your own branch with fictional data.
At the end, review the exact changes. Keep secrets and local settings out of the files selected for saving. Save locally and reopen the work. If sharing is authorized, confirm the destination and check the actual receipt. A review request still needs a reviewer.
Check START_HERE.md and CONTRIBUTING.md. Ask the owner which safeguards are enabled. Host warnings and remote review requirements vary. Stop if a required protection is missing.
- Review your own branch and exact changes. Follow **`/wrap-up`** within your authority. Check the actual commit and review receipt before claiming handoff. If remote actions are unavailable, save the local result and name the remaining step.
- Show the [unstuck protocol](../../../docs/UNSTUCK_PROTOCOL.md), explain which reviewer checks are actually enabled and identify any assigned training. Certification does not grant workspace access.

## Always-on reminders
- **Caveman mode:** any time something's over your head, tell Claude *"treat me like a caveman, explain like I'm 5, give me every click."*
- **Stay current:** the tools change fast, so for any step, search YouTube for it (last 1-2 months) + use the unstuck protocol + NotebookLM (a learning aid, NOT your brain, your brain lives in your repo + Google Drive). Stick to the core move; ignore the rabbit-hole extras.
- **Escalation:** stop immediately for exposed credentials, unauthorized actions or live customer impact. For routine blockers, try a safe bounded check and share the evidence. Judge the decision, never a percentage.

## Boundaries
| Ask | Route |
|---|---|
| Upgrade an existing workspace | Run `/start`, then follow `docs/INSTALL_AND_UPGRADE.md` |
| Recover a setup step that does not match the screen | Use `docs/UNSTUCK_PROTOCOL.md` and record the exact step and screen |
| Change the Starter's managed system layer | Route it back to the Starter repository owner for a reviewed release |
| Build or change a business workflow after onboarding | Use `/project_management` to define and route that work |

## Definition of done

For a joining operator, verify D-1 and D-2 from existing authorized evidence. Do not repeat founder setup or send an invitation. Leave any unverified check pending.
- [ ] **D-1 - The person used the approved release installer for first-time setup.**
  - **Example:** They created an empty private repository, checked the approved tag, ran the installer, and `start` names the installed release.
  - **Counter-example:** They copied the current development branch or cannot name which release was installed.
- [ ] **D-2 - Access is secured before a teammate is invited.**
  - **Example:** 2FA is on, keys stay in `.env`, and spend limits are set before the collaborator invite.
  - **Counter-example:** A teammate receives access while the airlock steps are still incomplete.
- [ ] **D-3 - The business brain answers from the person's own files.**
  - **Example:** The context check answers with specifics and names the matching foundation file.
  - **Counter-example:** The answer is generic or guesses facts that are absent from the workspace.
- [ ] **D-4 - The person completes one safe start-and-finish cycle.**
  - **Example:** They run `/start-my-day`, make a bounded change, and finish with `/wrap-up` on their own branch.
  - **Counter-example:** They edit the official branch directly or leave work only on their computer.

## QC gate
Check D-1 through D-4 before calling onboarding complete. If the installer, identity, role, release check, or business-context check does not match, stop at that step, record the observed output, and use the unstuck protocol. Route unresolved release or managed-file failures back to the Starter repository owner. Do not skip a failed step to finish the checklist.

No approved gold standard yet.
