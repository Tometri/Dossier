---
tags:
  - project
  - ai-agent
  - python
  - eidolons-reverie
created: 2026-12-14
status: active
---

# Ursidae

Eidolon's Reverie's AI harness. Personal-first general assistant in
Python, grown from [[BuildYourOwnClaudeCode]] (Build 14, completed
Dec 14, 2026) into a living system the same day.

- Repo: `github.com/Tometri/Ursidae` (private)
- License: deliberately undecided (all rights reserved)
- Rule: build in roadmap order unless change is necessary

## What exists (Dec 14, 2026)

**Tier 1 — foundations (complete)**
- Command Permissions: allow/deny/ask gate, glob rules, deny floor
  for secrets, `--yes` never overrides deny
- Sessions: append-only JSONL archive, `--continue` / `--resume`
- Web Search + Fetch: Mojeek → Bing → Marginalia chain (DuckDuckGo
  died to anti-bot challenges), WebFetch ask-tier
- Model Router: rotation on 404/429, `/model --refresh` live free
  roster, per-day request ledger, roster rescue capped at 8 attempts

**Tier 2 — becomes a service (complete)**
- Daemon: `ursidae serve`, token auth required, localhost default,
  Tailscale bind explicit, systemd unit in `deploy/`
- Memory tiers: FTS5 index over sessions + notes, MemorySearch,
  `/compact`, deterministic recall injection
- Proactive scheduler: jobs.json, quiet hours, report-only
- MCP client: stdio JSON-RPC, tools behind the permission gate

**Tier 3 — reach (mostly done)**
- Self-authoring skills: staged drafts, operator promotion, never
  self-approved
- Image input, git state sync, persona prompt, slash commands

## Remaining

- Connectors (GitHub, Gmail, Calendar, lab VMs, radio)
- Full browsing automation
- ACP editor integration
- Hand-written LSP client (replace challenge-supplied one)
- Streaming/multi-line REPL, phone/web PWA client, local model
  fallback, operational-event archiving, aesthetics

## Lessons from production (Dec 14)

- **OST incident:** a typo ("ost" for "most") became a fictional
  acronym; the model burned 9 requests grepping for it. Typos cost
  quota; prompt fatigue trains blind approval.
- **Blind approval:** WebFetch prompts showed no URL until the
  subject map learned the new tools. Approving without seeing the
  target defeats the ask tier.
- **Dead default model:** free roster churn 404'd the pinned slug;
  the router now rotates and rescues from the live roster.
- **Tool choice is the weak point:** the free model would not call
  MemorySearch despite persona steering. Deterministic recall
  injection fixed it — behavior that must happen belongs in the
  harness, not the prompt.
- **Invented table:** with search dead, the model fabricated a
  Linux+ domain breakdown. Grounding failures are fluent.

## Design decisions

Daemon on Kerberos, single-writer sync (git + Tailscale), terminal
→ web/PWA client, four-tier proactive guardrails, staged skill
promotion. Full record in repo `docs/design.md` and
`docs/decisions-8-12.md`.

Related: [[BuildYourOwnClaudeCode]], [[Study-Index]]
