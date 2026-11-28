# Live dashboard template

A live project dashboard that reads the tracker sheet (see `../05-tracker-schema.md`) each time someone opens it. It is a Claude Dashboard artifact: the page below plus six live queries on the Google Sheets connector.

## What it shows

- **Header tiles:** items waiting for your approval, items with an evaluator, points done of total, open Critical or Major defects.
- **Road to done:** one block per roadmap step, coloured On track, Start now, Late, Upcoming or Done, plus your next action.
- **Needs your approval:** items at Needs Human Review, with a warning if any row breaks the 2-retry cap.
- **Approval gates ahead:** gate rows and other sign-off items not yet reached.
- **Decisions log:** your latest gate decisions and comments, from the Approvals tab.
- **Sprint burndown:** ideal versus actual remaining points, with a sprint picker.
- **Work items by phase and status**, and **progress by agent.** Phases and agents come from the Backlog, so no code changes per project.
- **Defects:** counts by severity, and every defect not yet verified.

## Set it up for a new project (about 5 minutes)

1. Build the tracker sheet first and copy its ID: the long part of the URL between `/d/` and `/edit`.
2. Run the script. It fills in the project name and sheet ID:

   ```bash
   python3 prepare_dashboard.py "<Project name>" <sheet-id> ./dashboard-out
   ```

3. In a Claude session, ask: "Create a dashboard artifact from the Dashboard type (https://claude.ai/artifact/GZLZthZ2sQjn7T16skfdeF) titled `<Project name> delivery`, then write the documents listed in `./dashboard-out/writes.json` to it with one ArtifactData batch." Claude creates the artifact and loads all eight documents in one step. If that link stops working, ask Claude for the Dashboard type from its artifact type list.
4. Open the dashboard. The first time, it asks to use your Google Sheets connector. Allow it.
5. Paste the dashboard link into the project README and the tracker's Rules tab.

## Things to know

- Every reader's page runs the six queries with their own Google access. Anyone you share the dashboard with also needs read access to the sheet.
- The page draws only what the sheet holds. If a number looks wrong, fix the sheet, not the page.
- Column names are the contract. Renaming a tracker column breaks the matching chart or table until both names agree.
