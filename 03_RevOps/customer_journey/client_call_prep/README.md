# Client call prep

One job: a one-page brief the person can read in two minutes before a call with a client. Works with this workspace alone.

## Inputs

- **This run:** who the call is with, when, how long, what the client last asked, and the facts the person gives you or points to.
- **Every run:** the company facts in `00_AIOS/company/profile_snapshot/intake.md` (run `/intake` first if it is missing), the [decisions log](../../../00_AIOS/decisions_log.md), and this client's open rows in the [task tracker](../task_tracker.md).

Open this client's records only. Leave other clients' files closed.

## Process

1. If you do not know who the call is with or what it is for, ask once.
2. Write what is true now, with the date and source of each fact. Mark anything you were not told as `not known`.
3. List the client's own questions first, word for word. Under each, write what can honestly be said today and what cannot.
4. Name the one result that would make the call worth having, then a short running order that fits the time.
5. List what the person must check or decide before the call. Prices, promises and dates nobody has approved belong here, never in the talking points.

## Outputs

- The brief: `03_RevOps/records/client_success/YYYY-MM-DD_<client>_call_prep.md`, one page, with the date of the call.
- Use initials or the client's reference in the file name and on the page, never a full name.
- Keep the progress facts the call depends on, such as sessions attended or a result with its date. Without them the page is no use.
- Leave out health, payment, identity and contact details, and say where the person can look them up. If someone who can open this repository should not see this client's progress, ask the person where to save the page before you write it.

## Who receives it

The person taking the call. It is not sent to the client.

## Check

The person taking the call answers yes to all four:

- Every question the client asked is there, and the answer does not claim more than the facts show.
- Every number has a date and a source.
- No unapproved price, promise or date is in the talking points.
- I could run the call from this page.

After the call, use [meeting to tasks](../../../02_Team_Ops/routines/meeting_notes/README.md) for what was agreed.
