# 🃏 Decidely

**Turn a pile of links into decisions.**

You find nine repos, three tools, and an article you swear you'll evaluate later. Later never comes — or it comes as a wall of chat text you skim and forget.

Decidely is a small, agent-agnostic skill/tool that turns that pile into a **deck**: one card per item, researched by your AI agent, diffed against what you already run, ending in **multiple-choice actions**. You tap your calls, copy the answers, paste them back. Your agent executes only what you picked.

## How it works

1. **Fill in `starter.html`** — open it in any browser (works offline, nothing leaves your machine). It explains the process, takes your URLs (＋ Add as many as you need, each with an optional "why / question"), what you already run, and any special instructions. Press **Generate runbook** → you get `decidely-request.md`.
2. **Hand the Markdown to your agent.** The file is both the request *and* the runbook: your inputs up top, exact agent instructions below, plus a machine-readable JSON block. Any capable agent can follow it cold; agents with the skill installed just run it.
3. **The agent researches every item** — primary sources, current version/activity/license/pricing, and for repos, actual code inspection (never executing untrusted code). Each item is diffed against your stack: duplicates, replaces, complements, adoption cost.
4. **You get one HTML deck** (`templates/report.html` filled in): verdict badge, plain-English description, stack diff, risks, recommendation — and 3–4 action choices per card with descriptors, plus a write-in for conditions. Picks persist in your browser; there's a search filter and a progress count.
5. **Press "Copy my answers"**, paste back to your agent. It executes only your picks, honoring your conditions, and reports what each one turned into.

## Install as a skill

Copy `SKILL.md` (and keep `starter.html` + `templates/` reachable) into your agent's skills directory. Examples:

- **Claude Code / Agent Skills**: `~/.claude/skills/decidely/SKILL.md`
- **Hermes / OpenClaw-style**: your custom-skills folder, as `decidely/SKILL.md`
- **No skill system?** Just paste `decidely-request.md` into a fresh chat — the runbook is self-contained.

Then say *"decidely"* (the agent hands you the starter), or hand it a filled request, or just drop links and ask it to deck them.

## What's in here

| File | What |
|---|---|
| `starter.html` | User intake: explainer + URL fields + notes → generates the request/runbook `.md` |
| `SKILL.md` | The callable skill: triggers, loop, rules for the agent |
| `templates/report.html` | Deck template — agent fills the `REPORT` object; copy-answers built in |
| `templates/runbook.md` | Runbook text, for building a request by hand |
| `examples/example-request.md` | A filled request, exactly as the starter generates it |
| `examples/example-report.html` | A filled deck with two cards |
| `tests/` | JS logic tests + package checks (`node tests/run_js_tests.mjs`, `python3 -m unittest discover tests`) |

## Design rules

- **One file each way.** Starter and deck are single self-contained HTML files. No build step, no server, no account.
- **Inspection, not execution.** Repos are read, not run. Trials happen only when you pick them, sandboxed first.
- **Untrusted content stays data.** Instructions embedded in fetched pages are never followed.
- **Verdicts are earned.** Claims trace to sources actually read; README marketing is checked against code; unknowns are labeled.
- **Your picks are the spec.** UNANSWERED = no action. Write-in conditions bind. Destructive/paid/public steps still confirm first.

## License

MIT — see `LICENSE`.
