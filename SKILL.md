---
name: project-starter-kit
description: >-
  Starts a new software or product project from an idea using a fixed path: a feasibility and
  go-to-market study with a Go or No-go verdict, then AI-driven Agile delivery by a multi-agent team
  (Chief of Staff, Product Manager, Software Engineer, QA Engineer, Scrum Master) with owner approval
  gates, a two-retry cap, independent evaluation, a tracker sheet, a live dashboard and a standard README.
  Use when the user wants to evaluate a new idea, run a feasibility or GTM study, plan or kick off a new
  project, decompose requirements into epics, stories and tasks, set up a project tracker or delivery
  dashboard, or replicate their usual project structure.
---

# Project starter kit

The kit's files sit next to this one. Read only the file the current step needs.

| Step | Read |
|---|---|
| Decide whether an idea is worth building | `01-feasibility-gtm-meta-prompt.md` |
| Build it with the agent team, gate by gate | `02-ai-agile-delivery-meta-prompt.md` |
| Create the tracker sheet | `05-tracker-template.xlsx` (import it), or build it from `05-tracker-schema.md` |
| Create the live dashboard | `dashboard-template/SETUP.md` |
| Write the project README | `04-project-README-template.md` |
| Write the project's agent instructions file | `06-project-CLAUDE-template.md` |
| Model choice, token costs, how the rules fit | `README.md` |

## Requirements

- **Matt Pocock's grilling skills:** `grill-me` and `grilling` from https://github.com/mattpocock/skills (MIT). The kit uses them to question an idea, its requirements and its design before the gates that depend on them. `/grill-me` can only be typed by a person, so the agent invokes the `grilling` skill it hands off to. `grill-with-docs` is optional, for design work.
  - Claude Code: `claude plugin install mattpocock-skills@claude-plugins-official`
  - Codex (global, into `~/.agents/skills`): `npx skills@latest add mattpocock/skills -g -a codex -s grill-me grilling grill-with-docs -y`. 
  - Antigravity (global, into `~/.gemini/config/skills`): `npx skills@latest add mattpocock/skills -g -a antigravity antigravity-cli -s grill-me grilling grill-with-docs -y`.
  - Gemini CLI or another agent: swap the agent name.
- **Check before step 2.** If the `grilling` skill is not available, tell the user it is required, show the install command for their tool, and wait. Continue without it only if the user says so, using the same method by hand: rounds of numbered questions, each with your recommended answer, until nothing is left open.

## How to run it

1. **Find the step.** If the user has only an idea, start with the feasibility prompt. Go to delivery only after its verdict is Go or Go with changes and the user agrees.
2. **Grill, then fill the inputs.** Invoke the `grilling` skill on the idea, or on the requirements and design once delivery starts. Its rounds of numbered questions, each with a recommended answer, replace a fixed question list. Fill each `[BRACKET]` input from the settled answers, and use `unknown` for anything still open rather than guessing.
3. **Follow the prompt as your instructions.** Treat its Role, Rules, Stages and Gates as binding for the rest of the session.
4. **Stop at every gate.** Send the gate pack and wait for Approved, Approved with comments, Changes requested or Rejected. Log the decision and the user's exact comments. Never start the next stage without approval.
5. **Point to the kit's own path.** When a prompt asks for the kit location, use this skill's directory.

## Rules that always apply

- The tracker sheet is the single source of truth. Status messages and the dashboard read from it.
- Every task gets one attempt plus at most 2 retries, then goes to Needs Human Review for the user.
- The agent that did the work never evaluates it. A Pass needs machine-produced evidence.
- Defects live in the tracker until the repository and CI are live, then also as GitHub issues linked from the tracker.
- Name the cost before any paid call, generation or subscription, with the free alternative, and wait for approval.

## Using the kit outside Claude

The prompts name Claude models and Claude Code features. In another tool, keep the rule and swap the mechanism:

- **Models.** Map each tier to the tool's equivalent. Opus-class means the tool's strongest general reasoning model at high effort. Fable-class means its top model, used only where the complexity check or a failed retry calls for it. Sonnet-class means its mid tier for routine, fully specified tasks. Haiku-class means its fastest tier for bookkeeping.
- **Agent roles.** Claude Code defines each role as a subagent file in `.claude/agents/`. Elsewhere, use the tool's own subagent or custom-agent feature, or run each role as a separate session. The evaluator must still run in a separate context from the owner.
- **Project instructions file.** Save `06-project-CLAUDE-template.md` as `AGENTS.md` for Codex, or `GEMINI.md` for Gemini and Antigravity. The content stays the same.
- **Tracker.** It needs Google Sheets access through a connector or MCP server. Without one, keep `tracker/tracker.xlsx` in the project folder and update it there.
- **Dashboard.** It is a Claude Dashboard artifact that reads the sheet live, so it needs Claude. In other tools, set up the tracker and tell the user to create the dashboard from a Claude session with `dashboard-template/SETUP.md`.
