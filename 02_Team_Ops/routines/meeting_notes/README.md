# Meeting to tasks

One job: turn the notes from one meeting into a short record, plus tasks a person can start. Works with this workspace alone.

## Inputs

- **This run:** the raw notes or transcript, the meeting date and who was there.
- **Every run:** the [task tracker](../../../03_RevOps/customer_journey/task_tracker.md) and the [decisions log](../../../00_AIOS/decisions_log.md), so nothing is added twice.

Leave other meetings and the rest of the company folder closed unless the notes point to them.

## Process

1. If the notes, the date or the names are missing, ask for them once.
2. Sort every line into one of four kinds: **decided**, **task**, **open question** or **just talk**. "We liked the idea" is not a decision.
3. For each task write one action, one owner and one date, using only what the notes say. If nobody took it, the owner is `Unassigned`. If no date was said, write `no date`. Never pick an owner or date yourself.
4. Show the person the unassigned tasks and open questions. Their answers settle them, not a guess.

## Outputs

- The record: `02_Team_Ops/routines/meeting_notes/YYYY-MM-DD_<topic>.md`, with the date of the meeting and the four kinds as headings.
- Decisions: one row each in the decisions log, with who decided.
- Tasks: one row each in the task tracker. Work nobody has started goes in **Up Next**, with the date in **Depends On**, for example `Due 2026-12-28`. Move the row to **Active** when work starts. Keep the tracker's own column names and status words, because the status page refuses any others.
- If the team already runs its tasks in another tool, give the person the task list to enter there and link the meeting record. Do not keep the same task in two places.

## Who receives it

The person who ran the meeting checks the record. Each owner gets their own tasks from that person. Saving a file here tells nobody, and nothing is sent without a clear yes.

## Check

The person who ran the meeting answers yes to all four:

- Every task can be traced to a line in the notes.
- Every task has an owner or says `Unassigned`, and has a date or says `no date`.
- Nothing undecided is in the decisions log.
- Reopened in a new session, "what came out of that meeting?" gives the same tasks.

**If your company has Evergreen access,** its AI-Augmented Team methods include a fuller meeting method. Use the revision your company selected, and save the result here in the same way.
