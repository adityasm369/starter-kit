# [PROJECT NAME]

Claude Code loads this file at the start of every session in this project. Keep it under about 80 lines: every line here costs tokens on every turn. Put detail in the docs and the tracker, and link to it from here.

## Project

- **What it is:** [one sentence]
- **Owner:** [name]. Goal: [the owner's goal for this project, with a date]
- **Tracker (single source of truth):** [Google Sheet link]
- **Dashboard:** [link]
- **Spec:** [link] · **Feasibility study:** [link] · **Repository:** [link or "not yet"]

## Current state

The Chief of Staff updates this block at every gate. Everything else lives in the tracker.

- **Phase:** [Phase 0 / MVP / ...]
- **Current gate:** [G#, name], [waiting for owner / in progress]
- **Next owner action:** [what, by when]
- **Last decision:** [date, gate, decision, one line of the owner's comments]

## Rules (full text in the tracker's Rules tab)

1. No stage starts before its gate is approved. Log every decision and the owner's exact comments in the Approvals tab.
2. One attempt plus at most 2 retries per task. After the third failed evaluation, set Needs Human Review and stop. Read the row before writing a failure; never write Retries used above 2.
3. The evaluator is never the agent that did the work.
4. A Pass needs machine-produced evidence (CI run, test output with counts, command and exit code) linked in the Evidence column. An agent's word is not evidence.
5. Risk tiers: Low passes on green automated checks; Medium gets a full evaluator check; High also needs the owner's sign-off.
6. Test first for code: the QA Engineer's acceptance tests exist and fail before build work starts. Evals first for AI features: eval set, graders and threshold exist before prompt work starts.
7. The tracker wins over chat. Never type into formula columns (Sprints E to G, Burndown C and D, Roadmap J to N).
8. State the cost of any paid call, generation or subscription, with the free alternative, and wait for approval.
9. Prove any new process or batch on one item before running the rest.
10. Quality over speed: if a date and quality conflict, say so and move the date.

## Owner preferences

- **Language:** [for example: Rust first where a mature library exists; Python second; say which and why in one line]
- **Time zone:** [Asia/Kolkata]. **Currency:** [INR]
- **Budget:** [one-off] and [monthly]; token estimate per stage is in the latest gate pack
- **Style:** short, plain-language updates; link the dashboard instead of repeating its numbers

## Team

Agent definitions with fixed model and effort live in `.claude/agents/`. Change a model there, not in conversation.

## Where things go

- Gate packs: `docs/gates/G<n>.md`. Decisions: tracker Approvals tab.
- Requirements, roadmap, design, ADRs, UML, UI: `docs/01-requirements/` to `docs/03-design/`.
- Tests: `tests/`. Evals for AI features: `evals/`.
- Defects: tracker Defects tab; once CI runs, also a GitHub issue labelled `defect` and `sev:<level>`, linked from the tracker.

## Session checklist

- **Start:** read this file, then the tracker rows at Needs Human Review, In Review and Retry, then the latest gate pack.
- **End:** update the tracker, update Current state above if a gate moved, and list what is waiting for the owner.
