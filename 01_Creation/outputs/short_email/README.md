# Short email

One job: one short email from one person to one person, ready to check and send. Works with this workspace alone. A campaign or a sequence to a list is a different job and belongs in `04_Attention/campaigns/emails/`.

## Inputs

- **This run:** who it goes to, the one thing they should know or do, and the facts it must contain.
- **Every run:** the voice samples in `00_AIOS/company/profile_snapshot/intake.md` (saved by `/intake`) and any rules in [QC preferences](../../../00_AIOS/review_queue/qc_preferences.md).

If both are blank, write plainly and say the voice has not been set up yet.

## Process

1. If the reader, the purpose or a needed fact is missing, ask once. Never fill in a name, a time or a price.
2. Put the point in the first line. Ask for one thing.
3. Write the way the voice samples sound. Take the sound from them, never their facts.
4. Run `/humanize` and keep only the cleaned text, without its list of changes. Then compare each fact with the request again.

## Outputs

- The draft: `01_Creation/outputs/copy/YYYY-MM-DD_<topic>_email.md`, with the subject, the body and `DRAFT, not sent` on the first line.
- Under the draft, a short list of anything still missing, such as the reader's name or the time zone.

## Who receives it

The person who asked. They check it and send it from their own email. Sending is a separate step that needs their clear yes.

## Check

The person who asked answers yes to all four:

- The first line says why I am writing.
- It asks for one thing.
- Every fact matches what I gave.
- It sounds like me, and I would send it with no more than one small change.
