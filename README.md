# Project kit: from idea to a paying product with an AI Agile team

A reusable starting point for new projects, built from the Personal TODO Tracker project. It gives every idea the same path: a feasibility and go-to-market study, then delivery by a multi-agent team in sprints, with your approval at every vital stage, a live dashboard, and a standard README.

## What's in the kit

| File | Use it for |
|---|---|
| `01-feasibility-gtm-meta-prompt.md` | Deciding whether an idea is worth building: market, competition, technical, resource and budget feasibility, go-to-market, pricing, and a Go or No-go verdict. 4 gates. |
| `02-ai-agile-delivery-meta-prompt.md` | Building it: requirements, roadmap, design, decomposition into stories and tasks with dependencies, sprints, validation, deployment, subscription and launch offers. 10 gates. |
| `dashboard-template/` | The live dashboard: `index.html`, `prepare_dashboard.py`, and `SETUP.md`. |
| `04-project-README-template.md` | The README every project starts with: status, links, scope, gates, team, structure, artifacts. |
| `05-tracker-template.xlsx` | The tracker itself. Save it as a Google Sheet to start a project: tabs, gate rows, dropdowns, colour rules and formulas included. |
| `05-tracker-schema.md` | The tracker sheet: every tab, column, allowed value, formula and rule. The prompts and dashboard both depend on it. |
| `06-project-CLAUDE-template.md` | The project's `CLAUDE.md`: rules, links and current state that Claude Code loads in every session, so the rules survive past the first chat. |
| `SKILL.md`, `tools/install-skill.sh` | The skill entry point, and the script that installs it globally for Claude Code, Codex, Gemini CLI and Antigravity. |
| `tools/build_tracker_template.py` | Rebuilds the tracker template from the schema. Standard-library Python only. |

## Install as a global skill

The kit is also an agent skill (`SKILL.md`), so Claude Code, Codex, Gemini CLI and Antigravity can all use it in any project. Install or update it with:

```bash
tools/install-skill.sh
```

It keeps one shared copy in `~/.agents/skills/project-starter-kit`, which Codex and Gemini CLI read, and links it into `~/.claude/skills` for Claude Code and `~/.gemini/config/skills` for Antigravity. After that, ask any of them to "start a new project from my starter kit" or "run a feasibility study on this idea".

## Requirements

The kit questions every idea hard before it plans anything, using Matt Pocock's grilling skills ([mattpocock/skills](https://github.com/mattpocock/skills), MIT). Install them once. In Claude Code:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

For Codex, install them globally into `~/.agents/skills`, the same folder the starter-kit skill uses:

```bash
npx skills@latest add mattpocock/skills -g -a codex -s grill-me grilling grill-with-docs -y
```

For Antigravity (the IDE and the `agy` CLI), install them into `~/.gemini/config/skills`, where the starter-kit link lives:

```bash
npx skills@latest add mattpocock/skills -g -a antigravity antigravity-cli -s grill-me grilling grill-with-docs -y
```

For Gemini CLI or another agent, swap the agent name. Don't install them into `~/.claude/skills` as well: the plugin already provides them in Claude Code, and a second copy would load them twice.

Agents invoke the `grilling` skill, because `/grill-me` can only be typed by a person. You can start the same interview yourself at any time by typing `/grill-me`.

## Start a new project

1. **Study.** Open a new Claude session. Paste `01-feasibility-gtm-meta-prompt.md` with your idea filled in. It opens by grilling you about the idea, one round of numbered questions at a time, until nothing is left open. Approve or send back each of its 4 gates. Stop here if the verdict is No-go. That is the kit working, not failing.
2. **Folder.** Create the project folder and open Claude Code in it.
3. **Deliver.** Paste `02-ai-agile-delivery-meta-prompt.md` with the study link and the kit path filled in. Its first stage builds the README, CLAUDE.md, tracker, dashboard and agent files for you, then stops at Gate G0.
4. **Approve as you go.** At each gate, answer Approved, Approved with comments, Changes requested or Rejected. Your comments are logged in the tracker's Approvals tab and shown on the dashboard.
5. **Watch the dashboard,** not the chat. It reads the tracker live.

## How the rules fit together

- **Gates:** no stage starts before you approve the previous one. A gate sent back twice triggers a scope conversation.
- **Two-retry cap:** each task gets one attempt plus at most 2 retries, then waits for you.
- **Independent evaluation:** the agent that did the work never marks it passed.
- **Risk tiers:** Low-risk work passes on green automated checks, Medium gets a full evaluator check, and High-risk work (auth, payments, personal data, deployment) also needs your sign-off. Your approvals go where the risk is.
- **Machine-checked evidence:** a Pass needs proof a machine produced, such as a CI run or test output. The evaluator confirms the tests actually ran, not just that an agent said so.
- **Test first:** for ordinary code, the QA Engineer writes failing acceptance tests before the Software Engineer starts, so the tests check what you asked for, not what an agent happened to build.
- **Evals for AI features:** any feature whose output comes from a model is verified by an eval set, graders and a pass threshold, rerun on every prompt or model change.
- **Defects:** in the tracker's Defects tab until the repository and CI are live, then also as GitHub issues, linked from the tracker.
- **One source of truth:** the tracker sheet. The dashboard and status messages read from it.

## Choosing the model

Default to **Claude Opus 5.5 at effort `high`**. Opus 5.5 defaults to `medium`, so set `high` explicitly. Then let the complexity check in the first gate of each prompt adjust it.

| Complexity (rated at F0 and G0) | Planning and design | Build | Evaluation and bookkeeping |
|---|---|---|---|
| Low or Medium | Opus 5.5, high | Opus 5.5 high; Sonnet 5.5 high for routine, fully specified tasks | QA on Opus 5.5 medium; Scrum Master on Haiku 5.5 or Sonnet 5.5 low |
| High | Opus 5.5 xhigh; Fable 5.2 high for architecture and go/no-go | Opus 5.5 high or xhigh | QA on Opus 5.5 high for security and release checks |
| Critical (regulated data, payments, real users at risk) | Fable 5.2 high | Opus 5.5 xhigh; Fable 5.2 high for the riskiest components | QA and Security Reviewer on Opus 5.5 high or Fable 5.2 high |

**Escalation triggers during a project:** move a task to the next model up after it fails its second retry, when it touches security, payments or concurrency, or when an architecture decision is hard to reverse. Move routine work down when it passes first time at the lower tier.

**Fix it in place, don't rely on memory.** The delivery prompt defines each agent as a Claude Code subagent file with its model and effort in the frontmatter. Change the file to change the model.

## What it costs in tokens

API prices per million tokens, from Anthropic's model list cached on 2026-11-03. Check the current prices before a large run.

| Model | Input | Output | Blended rate* |
|---|---|---|---|
| Claude Fable 5.2 | $8 | $40 | about $11 |
| Claude Opus 5.5 | $4 | $20 | about $5.60 |
| Claude Sonnet 5.5 | $2 | $10 | about $2.80 |
| Claude Haiku 5.5 | $0.10 | $0.50 | about $0.14 |

*Blended assumes 90% input and 10% output tokens with no caching. Agent sessions re-read their context every turn, so input dominates, and prompt caching cuts the input cost a lot.

**Fable 5.2 costs about twice Opus 5.5 per token** and tends to run longer turns, so use it only where the complexity check or a failed retry calls for it. On a Claude subscription there is no per-token bill, but bigger models use up your plan's limits faster. Check your usage page before switching a whole stage up.

Rough starting ranges for planning. These are estimates, not measurements:

| Work | Tokens | Opus 5.5 cost |
|---|---|---|
| Feasibility study with web research | 0.5M to 2M | about $3 to $11 |
| Delivery stages S0 to S4 (setup to sprint plan) | 1M to 3M | about $6 to $17 |
| One build task, including evaluation | 0.1M to 0.5M | about $0.60 to $3 |

Every gate pack reports tokens used against the estimate, and the Approvals tab keeps the history. After your first project, replace these ranges with your own numbers.

## Keeping the kit honest

- The kit is a starting point. If a rule slows a small project down for no gain, cut it in that project's README and say why.
- When you improve a prompt during a project, copy the change back into the kit so the next project starts from the better version.

## Licence

MIT. See `LICENSE`.
