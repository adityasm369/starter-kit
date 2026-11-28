# Project tracker schema

The tracker is one spreadsheet per project. It is the single source of truth for every agent and for the live dashboard. Column names must match this file exactly, because the dashboard reads columns by name.

**Where it lives.** Use a Google Sheet so agents and the dashboard read and write it live. Set its time zone to the owner's zone (default `Asia/Kolkata`). The owner gets an Excel copy any time with File > Download > Microsoft Excel (.xlsx). If no Google connector is available, keep `tracker/tracker.xlsx` in the project folder and accept that the dashboard is then refreshed by hand, not live.

**Fastest start.** Upload `05-tracker-template.xlsx` to Google Drive, open it with Google Sheets and choose File > Save as Google Sheets. Then set the time zone (File > Settings) and fill in the Rules tab placeholders. The template already has every tab, the gate rows G0 to G9, dropdowns, the retry limit, colour rules and formulas. Its formulas work in both Excel and Google Sheets, and stay blank until a row's key cell is filled. After changing this file, rebuild the template with `python3 tools/build_tracker_template.py`.

## Tabs

Create the tabs in this order: Rules, Roadmap, Backlog, Approvals, Defects, Sprints, Burndown. Freeze row 1 on every tab.

### Rules

Two columns, `Topic` and `Rule`. Paste the rules from the last section of this file, with the project name filled in.

### Backlog

| Col | Name | Allowed values or format |
|---|---|---|
| A | ID | `E01` epic, `S01.1` story, `T01.1.1` task, `G1` gate, `C-001` change request |
| B | Type | Epic, Story, Task, Gate, Change |
| C | Parent | ID of the parent epic or story, blank for epics and gates |
| D | Title | Short, plain language |
| E | What needs to be done | One or two sentences |
| F | Exit criteria | Yes/no checks. Stories use Given / When / Then |
| G | Owner | Agent role, for example Product Manager |
| H | Evaluator | A different agent role from Owner. The project owner evaluates Gates |
| I | Phase | For example Phase 0, MVP, Phase 1, Phase 2+ |
| J | Sprint | `S0`, `S1`, ... or blank if not yet planned |
| K | Priority | P0, P1, P2 |
| L | Points | Number, only on the lowest-level item (tasks, or stories with no tasks). Blank on epics and gates |
| M | Status | To Do, In Progress, In Review, Retry, Needs Human Review, Blocked, Done |
| N | Retries used | 0, 1 or 2 |
| O | Last evaluation | Pass, Fail, or blank |
| P | Needs approval | Yes, No |
| Q | Approved by owner | Approved, Rejected, or blank |
| R | Done date | `YYYY-MM-DD` |
| S | Notes | Free text: evaluation reasons, owner comments, scope moves |
| T | Depends on | Comma-separated IDs that must be Done first, or blank |
| U | Risk tier | Low, Medium, High. Set at decomposition; Medium if unsure |
| V | Evidence | Link or pointer to machine-produced proof: CI run, test output, command and exit code, automated screenshot |
| W | Verification | Test (code with deterministic output), Eval (output comes from an AI model), Review (documents and decisions) |

Validation: dropdowns on B, K, M, O, P, Q, U and W. Column N accepts only whole numbers 0 to 2 (reject input). Conditional formatting: M = Needs Human Review in red; M = Retry in amber; M = Done in green; N outside 0 to 2 as a solid red cell.

### Approvals

One row per gate decision. The dashboard shows the newest rows in its Decisions log.

| Col | Name | Format |
|---|---|---|
| A | ID | `A-001`, `A-002`, ... |
| B | Date | `YYYY-MM-DD` |
| C | Gate or item | Gate ID and name, for example `G3 Design`, or a backlog ID |
| D | Stage | The stage the gate closes |
| E | Decision | Approved, Approved with comments, Changes requested, Rejected |
| F | Comments | The owner's words, copied exactly |
| G | Follow-up items | IDs created from the comments, comma-separated |
| H | Decided by | The project owner's name or role |
| I | Model and tokens used | For example `Opus 5.5 high, about 420K tokens` for the work the gate closes |

### Defects

| Col | Name | Format |
|---|---|---|
| A | ID | `D-001`, `D-002`, ... |
| B | Title | What is wrong, in one line |
| C | Severity | Critical (blocks use), Major (breaks a feature), Minor (has a workaround), Trivial (cosmetic) |
| D | Linked item | Backlog ID or spec section |
| E | Found by | Agent role or person |
| F | Owner | Agent role fixing it |
| G | Status | Open, In Progress, Fixed, Verified, Closed, Won't Fix |
| H | Opened | `YYYY-MM-DD` |
| I | Closed | `YYYY-MM-DD` |
| J | Steps or evidence | How to reproduce, or what proves it |
| K | Issue link | GitHub issue URL once the repository is live, else blank |

### Sprints

| Col | Name | Content |
|---|---|---|
| A | Sprint | `S0`, `S1`, ... |
| B | Phase | Phase name |
| C | Start | `YYYY-MM-DD` |
| D | End | `YYYY-MM-DD` |
| E | Committed points | `=IF($A2="","",SUMIFS(Backlog!$L:$L,Backlog!$J:$J,$A2))` |
| F | Done points | `=IF($A2="","",SUMIFS(Backlog!$L:$L,Backlog!$J:$J,$A2,Backlog!$M:$M,"Done"))` |
| G | Remaining points | `=IF($A2="","",E2-F2)` |
| H | Goal | One sentence |

### Burndown

One row per calendar day of each sprint. Only A and B are typed.

| Col | Name | Content |
|---|---|---|
| A | Date | A date in the sprint |
| B | Sprint | Sprint ID |
| C | Ideal remaining | `=IF($A2="","",ROUND(VLOOKUP($B2,Sprints!$A:$E,5,FALSE)*(VLOOKUP($B2,Sprints!$A:$D,4,FALSE)-$A2)/(VLOOKUP($B2,Sprints!$A:$D,4,FALSE)-VLOOKUP($B2,Sprints!$A:$C,3,FALSE)),1))` |
| D | Actual remaining | `=IF($A2="","",IF($A2>TODAY(),"",VLOOKUP($B2,Sprints!$A:$E,5,FALSE)-SUMIFS(Backlog!$L:$L,Backlog!$J:$J,$B2,Backlog!$M:$M,"Done",Backlog!$R:$R,"<="&$A2)))` |

### Roadmap

One row per milestone, in order. A to I are typed; J to N are formulas over Backlog rows 2 to 500.

| Col | Name | Content |
|---|---|---|
| A | Step | 1, 2, 3, ... |
| B | Milestone | Short name |
| C | What happens | One sentence |
| D | Who acts | Starts with `You` when the project owner must act, else the agent roles |
| E | Phase | Phase name |
| F | Start | `YYYY-MM-DD` |
| G | End | `YYYY-MM-DD` |
| H | Backlog items | Comma-separated Backlog IDs |
| I | Done when | Yes/no condition |
| J | Items done | `=IF($H2="","",SUMPRODUCT(ISNUMBER(SEARCH(","&Backlog!$A$2:$A$500&",",","&SUBSTITUTE($H2," ","")&","))*(Backlog!$A$2:$A$500<>"")*(Backlog!$M$2:$M$500="Done")))` |
| K | Items total | `=IF($H2="","",LEN(SUBSTITUTE($H2," ",""))-LEN(SUBSTITUTE(SUBSTITUTE($H2," ",""),",",""))+1)` |
| L | Progress | `=IF($H2="","",IF(K2=0,0,J2/K2))` formatted as percent |
| M | Status | `=IF($H2="","",IF(J2=K2,"Done",IF(SUMPRODUCT(ISNUMBER(SEARCH(","&Backlog!$A$2:$A$500&",",","&SUBSTITUTE($H2," ","")&","))*(Backlog!$A$2:$A$500<>"")*(Backlog!$M$2:$M$500<>"To Do"))>0,"In progress","Not started")))` |
| N | On track? | `=IF($H2="","",IF(M2="Done","Done",IF(TODAY()>G2,"Late",IF(TODAY()<F2,"Upcoming",IF(M2="Not started","Start now","On track")))))` |

Conditional formatting on N: Late red and bold, Start now amber and bold, Done green, On track blue.

## Rules tab text

Paste each rule as one row. Replace `[PROJECT]` and `[SPEC]`.

| Topic | Rule |
|---|---|
| Purpose | This sheet is the single source of truth for building [PROJECT]. Agents and the dashboard read and write it. The spec is [SPEC]. |
| Item types | Epic > Story > Task, plus Gate and Change rows. The current phase is broken into tasks, the next phase stops at stories, and later phases stay at epic level until their gate is approved. |
| Owner and evaluator | Owner is the agent doing the work. Evaluator is a different agent who checks the exit criteria. An item is never evaluated by its own owner. The project owner evaluates every Gate. |
| Exit criteria | Every exit criterion must be answerable yes or no by reading or running something. Stories use Given / When / Then. The evaluator marks Pass only if every criterion is met. |
| Evaluation record | After each evaluation the evaluator sets Last evaluation to Pass or Fail and writes the date and a one-line reason in Notes. |
| Risk tiers | Low: reversible changes fully covered by automated checks, such as docs, copy, config or tests-only work; the evaluator confirms the checks ran and passed, with no line-by-line review. Medium (the default): normal feature work; the evaluator checks every exit criterion against evidence. High: anything touching auth, payments, personal data, data migrations, deployment, security or other hard-to-reverse changes; evaluator check, plus the Security Reviewer when the team has one, plus Needs approval = Yes so the project owner signs off. Raise a tier when in doubt; only the Chief of Staff lowers one, with a reason in Notes. |
| Evidence | A Pass needs evidence a machine produced, linked in the Evidence column: a CI run, test output with counts, a command with its exit code, or an automated screenshot. An agent saying "tests pass" is not evidence. The evaluator re-runs the checks or reads the CI log, and confirms that tests actually ran (count above zero, none skipped to hide a failure) and that each exit criterion maps to at least one test or check. Before CI exists, the evaluator runs the command and pastes the output. |
| Test first | For Test stories, the QA Engineer writes acceptance tests from the Given / When / Then before the Software Engineer starts, and they must fail on the current code. The Software Engineer adds unit tests with the code but never weakens or deletes an acceptance test; changing one needs the Product Manager's agreement in Notes. The evaluator confirms from commit order or CI history that the acceptance tests existed and failed before the implementation. |
| Evals | For Eval stories, where the output comes from an AI model, the eval set, graders and pass threshold exist before prompt work starts. The set holds representative, edge and adversarial cases and lives in the repository under evals/. Grade with code checks first, then a fixed rubric or a judge model different from the model being graded, spot-checked by a person. Evals run in CI whenever the prompt, model, tools or data change, and a score below threshold blocks release like a failing test. Pin the model version and record cost and latency per call. |
| Retry rule | A task may be retried at most 2 times. On a failed evaluation: if Retries used is 0 or 1, add 1 and set Status to Retry; the owner reworks it. If Retries used is already 2, set Status to Needs Human Review and stop. No agent works on the item until the project owner decides. |
| Retry cap guard | Agents writing through an API can bypass the sheet's 0 to 2 limit. Before recording a failed evaluation, read the row's current Retries used and Status, then follow the Retry rule. Never write a number above 2. |
| Owner decision | For an item at Needs Human Review, the project owner sets Approved by owner to Approved or Rejected. Approved: the item moves to Done. Rejected: the owner writes what must change in Notes, and either resets Retries used to 0 for a fresh attempt or cuts the item. |
| Gates | Gate rows have Needs approval = Yes and no points. No work from the next stage starts until its gate row is Done. Every decision is logged in the Approvals tab with the owner's comments copied exactly. |
| Gate decisions | Approved: move on. Approved with comments: log the comments, turn each actionable comment into a backlog item, move on. Changes requested: log the comments, turn them into Change rows, redo and resubmit the same gate. Rejected: stop the stage; the Chief of Staff proposes options. A gate sent back twice triggers a scope conversation with the owner before a third submission. |
| Dependencies | An item becomes Ready only when every ID in Depends on is Done. Agents pick only Ready items. |
| Done | Status = Done only when Last evaluation = Pass and either Needs approval = No or Approved by owner = Approved. Set Done date to the day it became Done. |
| Defects | Until the repository is live, defects live only in the Defects tab. Once it is live, every new defect is also a GitHub issue labelled `defect` and `sev:<severity>`, its URL goes in Issue link, and open defects are migrated the same day. The Defects tab stays the dashboard's source; the QA Engineer mirrors issue status after each evaluation. No release with open Critical or Major defects. |
| Points and burndown | Points go only on the lowest-level item. Sprints, Burndown and Roadmap calculate from the Backlog, so never type numbers into their formula columns. |
| Scope changes | Only the Scrum Master moves items between sprints, with a reason in Notes. New work enters as a To Do row with an owner, evaluator and exit criteria. |
