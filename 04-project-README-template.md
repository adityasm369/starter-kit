# [PROJECT NAME]

[One sentence: what it does, for whom.]

| | |
|---|---|
| **Status** | [Phase] · current gate [G#, name] · [On track / At risk / Blocked] |
| **Owner** | [Name] |
| **Started** | [YYYY-MM-DD] |
| **Complexity** | [Low / Medium / High / Critical], rated at G0 |
| **Next owner action** | [What you need to do, by when] |

## Links

| What | Where |
|---|---|
| Feasibility study | [link] |
| Specification | [link] |
| Tracker (single source of truth) | [Google Sheet link] |
| Live dashboard | [dashboard link] |
| Repository | [GitHub link, or "not yet"] |
| Production | [URL, or "not yet"] |

## Problem and solution

- **Problem:** [Who has it, how often, what it costs them.]
- **Solution:** [What the product does about it.]
- **Why us, why now:** [The top unique selling point, in one line.]
- **Success looks like:** [Metric and target, for example 50 paying users by 2027-03-31.]
- **We stop if:** [The kill criteria from the feasibility study.]

## Scope

| In the MVP | Not in the MVP |
|---|---|
| [Must-have 1] | [Deferred item 1] |
| [Must-have 2] | [Deferred item 2] |

## Phases and roadmap

| Phase | Goal | Exit condition | Dates |
|---|---|---|---|
| Phase 0 | [Validation test] | [Metric met] | [start to end] |
| MVP | [First usable release] | [Gate G7 approved] | [start to end] |
| Phase 1 | [First growth features] | [Metric met] | [start to end] |
| Phase 2+ | [Later] | [Gate approved] | [later] |

The Roadmap tab in the tracker holds the live version.

## Approval gates

Nothing in the next stage starts until its gate is approved. Decisions and comments are logged in the tracker's Approvals tab.

| Gate | Stage | Status | Decided on |
|---|---|---|---|
| G0 | Kickoff and setup | [Pending / Approved / Changes requested] | [date] |
| G1 | Requirements | | |
| G2 | Roadmap and phases | | |
| G3 | Design | | |
| G4 | Decomposition and sprint plan | | |
| G5 | Sprint reviews (one per sprint) | | |
| G6 | Validation | | |
| G7 | Go-live | | |
| G8 | Commercial launch | | |
| G9 | 30-day review | | |

## Team

| Agent | Owns | Model and effort |
|---|---|---|
| Chief of Staff | Plan, gates, budget | [Opus 5.5 high] |
| Product Manager | Requirements, stories, pricing | [Opus 5.5 high] |
| Software Engineer | Design and build | [Opus 5.5 high] |
| QA Engineer | Evaluation, tests, defects | [Opus 5.5 medium] |
| Scrum Master | Sprints, tracker, retry cap | [Haiku 5.5 or Sonnet 5.5 low] |
| [Optional agent] | [Area] | [Model] |

Every item is checked by an agent other than its owner, against machine-produced evidence such as CI runs and test output. Each item has a risk tier: Low passes on green automated checks, Medium gets a full evaluator check, High also needs the owner's sign-off. A task gets one attempt plus at most 2 retries, then waits for the owner. Ordinary code is built test-first; features whose output comes from an AI model are verified with evals in `evals/`.

## Project structure

```
[project]/
  README.md                  this file
  CLAUDE.md                  rules, links and current state that Claude Code loads every session
  .claude/agents/            agent definitions with fixed model and effort
  docs/
    00-feasibility/          feasibility and go-to-market study
    01-requirements/         requirements.md
    02-roadmap/              roadmap.md
    03-design/               architecture.md, adr/, uml/, ui/
    04-plan/                 sprint plans, dependency graph
    05-test/                 test plan, acceptance results
    06-release/              release checklist, runbook
    07-commercial/           pricing, offers, launch plan
    gates/                   one gate pack per gate
  src/                       source code
  tests/                     automated tests
  evals/                     eval sets and graders for AI features
  tracker/                   link.md, or tracker.xlsx when offline
```

## Artifacts

| Artifact | Path or link | Owner | Last updated |
|---|---|---|---|
| Requirements | docs/01-requirements/requirements.md | Product Manager | [date] |
| Architecture and ADRs | docs/03-design/ | Software Engineer | [date] |
| UML diagrams | docs/03-design/uml/ | Software Engineer | [date] |
| UI mockups | docs/03-design/ui/ | Product Manager | [date] |
| Test plan | docs/05-test/test-plan.md | QA Engineer | [date] |
| Pricing and offers | docs/07-commercial/ | Product Manager | [date] |

## Tech stack

| Layer | Choice | Why (link the ADR) |
|---|---|---|
| [Backend] | [for example Rust with Axum] | [ADR-001] |
| [Storage] | [choice] | [ADR] |
| [Frontend] | [choice] | [ADR] |
| [Hosting] | [choice] | [ADR] |

## Run it locally

```bash
[install command]
```

```bash
[run command]
```

```bash
[test command]
```

## Defects

Until the repository is live, defects are logged in the tracker's Defects tab. After that, each defect is also a GitHub issue labelled `defect` and `sev:<level>`, linked from the tracker. No release ships with open Critical or Major defects.

## Costs

| Item | Monthly cost | Free alternative |
|---|---|---|
| [Hosting] | [amount] | [option] |
| [LLM tokens for agents] | [amount or share of plan] | [lower effort or smaller model] |

## Changelog

| Date | Change |
|---|---|
| [YYYY-MM-DD] | Project started from the project kit. |
