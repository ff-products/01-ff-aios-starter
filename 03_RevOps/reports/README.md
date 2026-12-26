# One-page report

One job: one page that answers one question from data the person gives you, and says what to do next. Works with this workspace alone.

## Inputs

- **This run:** the question, who will read the report, the date it covers up to, and the data file or records it comes from.
- **Every run:** the priorities in `00_AIOS/company/profile_snapshot/intake.md` (saved by `/intake`), so the page speaks to what the business is working on.

Use only the data named for this report. Do not add a figure from memory or from an older report.

## Process

1. If the question or the data is missing, ask once.
2. Check the data before you use it: count the rows and note blanks, duplicates and dates that do not fit.
3. Work each number out from the data, and keep the total it came from beside it, such as "2 of 6".
4. Put the answer in the first two lines. Then one table or short list that shows it, then the one next step, who could take it and by when. If nobody was named, say so.
5. Finish with what the data cannot show. A small change in a few people is not a trend.

## Outputs

- The report: `03_RevOps/reports/YYYY-MM-DD_<topic>.md`, one page, with the data source named at the top.
- Client names and other private details stay in the source. Use the labels the data already uses.

## Who receives it

The person who asked. Sharing it with anyone else is a separate step that needs their clear yes.

## Check

The person who asked answers yes to all four:

- The first two lines answer my question.
- I picked two numbers, looked them up in the data, and both matched.
- Every number shows its total or its source.
- I know the next step and what the report could not tell me.

A competitor report for a client is a different job: see [its result page](../../01_Creation/outputs/competitor_report/README.md), which needs Evergreen access.
