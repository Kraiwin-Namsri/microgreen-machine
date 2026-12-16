# Design

This folder holds the team's mock report and the design choices of every team member.

## Mock report: the leading document

The team's mock report is the leading document for the whole design.
The rest of the repository (specifications, CAD, test plans, parts list) follows it.
If a file in the repository disagrees with the mock report, the mock report wins and the file is updated.

- `mock-report.md` - the mock report as a Markdown file, so every team member can edit it on the GitHub website.
  It is a placeholder until the report is available.
- When the report is final, a PDF export is added next to it as `mock-report.pdf`.

To edit the mock report on the GitHub website: open `design/mock-report.md`, click the pencil icon (**Edit this file**), make your changes and click **Commit changes**.

## Recording a design choice (no AI or git needed)

Every team member can record their own design choices, also without AI and without git.
Each choice is one short Markdown file in `decisions/`, based on `decisions/TEMPLATE.md`.
You can add one on the GitHub website:

1. Open `design/decisions/TEMPLATE.md` and copy its text (the copy button above the file).
2. Go to the `design/decisions/` folder and click **Add file** > **Create new file**.
3. Name the file `YYYY-MM-DD-short-title.md`, for example `2026-12-16-bucket-door-hinge.md`.
4. Paste the template, fill it in (Dutch or English are both fine) and click **Commit changes**.
   If GitHub asks, choose **Create a new branch and start a pull request**; a teammate then merges it.

A few lines are enough; the choice does not need to be complete.
If the choice changes the design, also update the mock report.

## Related folders

- `docs/design/` - design specifications and design history from the Notion workspace and the shared drive.
- `docs/decisions/` - earlier team decisions.
- `hardware/weighing-bucket/decisions/` - detailed design decisions for the weighing bucket.
