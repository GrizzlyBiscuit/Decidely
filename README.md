# 🃏 Decidely

**Turn a pile of links into decisions.**

You find nine repos, three tools, and an article you swear you'll evaluate later. Later never comes — or it comes as a wall of chat text you skim and forget.

Decidely is a small, agent-agnostic skill/tool that turns that pile into a **deck**: one card per item, researched by your AI agent, diffed against what you already use for the same job — which the agent finds and inspects itself, ending in **multiple-choice actions**. You tap your calls, copy the answers, paste them back. Your agent executes only what you picked.

## How it works

1. **Fill in `starter.html`** — open it in any browser (works offline, nothing leaves your machine). It explains the process, takes your URLs (＋ Add as many as you need, each with an optional "why / question") and any special instructions. **No stack homework:** you never describe what you already run. Press **Generate runbook** → you get `decidely-request.md`.
2. **Hand the Markdown to your agent.** The file is both the request *and* the runbook: your inputs up top, exact agent instructions below, plus a machine-readable JSON block. Any capable agent can follow it cold; agents with the skill installed just run it.
3. **The agent researches every item** — primary sources, current version/activity/license/pricing, and for repos, actual code inspection (never executing untrusted code). For each item the agent inspects your existing possible matches itself — from the conversation/memory, workspace/projects/repos, installed tools/skills, relevant config/inventory, and connected services it already has authorized access to — names the incumbent with evidence and confidence (or "no incumbent found" plus the sources checked), and diffs link vs incumbent: duplicates, replaces, complements, where each wins/loses, switching and adoption cost.
4. **You get one HTML deck** (`templates/report.html` filled in): verdict badge, plain-English description, your current match, link-vs-incumbent diff, risks, recommendation — and 3–4 incumbent-informed action choices per card (replace current, pilot alongside it, keep current and skip, …) with descriptors, plus a write-in for conditions. Picks persist in your browser; there's a search filter and a progress count.
5. **Press "Copy my answers"**, paste back to your agent. It executes only your picks, honoring your conditions, and reports what each one turned into.

## Install as a skill

Copy this folder (or at least `SKILL.md`, `starter.html`, and `templates/`) wherever your agent loads reusable skills or instructions from, keeping the relative layout intact:

- **Agent supports skills:** install it as a `decidely` skill using that agent's normal skill location and format.
- **Agent supports project instructions:** point it at `SKILL.md` from your instruction file.
- **No skill system?** Just paste `decidely-request.md` into a fresh chat — the runbook is self-contained.

## Compatibility

- **Computer:** any modern Windows, macOS, Linux, or mobile browser. The starter and deck are single HTML files with no build step, server, account, or network dependency.
- **Agent:** any assistant that can read Markdown and research links. Filesystem access helps it save the deck; code-inspection tools help with repositories, but neither is required for the basic flow. If an agent cannot browse or inspect code, it should say so on the affected cards instead of guessing.
- **Data:** form inputs stay in the browser until you download or copy the generated Markdown; the starter autosaves a draft in browser local storage (Clear draft wipes it) and deck picks persist the same way (Clear picks wipes them), Copy works from file:// and mobile too: Clipboard API in secure contexts, a textarea+execCommand fallback in insecure/file contexts, and selected-text plus download-answers if both are blocked. The generated Markdown contains your links and notes, so hand it only to an agent you trust with them. The incumbent inspection uses only sources that agent already has authorized access to; the runbook tells it not to read secrets or unrelated private material, and not to expand access for the deck, and never paste passwords or tokens into it — credentials embedded in URLs are stripped automatically.

Then invoke it the way your agent invokes skills — `/decidely` or just "decidely" (the agent hands you the starter) — or hand it a filled request, or drop links and ask for them to be evaluated.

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
- **The agent does the stack homework.** It finds and inspects your current possible matches itself; asking you to describe your stack is a failure, not intake.
- **Your picks are the spec.** UNANSWERED = no action. Write-in conditions bind. Destructive/paid/public steps still confirm first.

## License

MIT — see `LICENSE`.
