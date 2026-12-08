# Shadow Monarch — Antigravity, Codex, and Claude Skill

A full-spectrum **Shadow Monarch + IT** skill suite (`63` skills, version `1.0.0`) for Antigravity, Codex, and Claude: combining **sovereign AI token & context efficiency ("Mana Conservation")** with source-verified contracts, strict types (`no any`, `no typecasting`), automatic dead-code elimination, and source-driven document rules. It covers **all IT roles, languages, AI/RAG/GPU infrastructure, and specialized sub-tasks** through a 3-Layer Progressive Foreign Key routing index (`55` reference modules loaded strictly on demand):

- **33 Role & Domain Guides**: Core Mindset, Execution Approval Protocol (`EXECUTION-APPROVAL-PROTOCOL`), Official-First & Dependency Verification (`OFFICIAL-FIRST-DEPENDENCY-POLICY`), Codebase Intelligence (`CODEBASE-INTELLIGENCE`), Cross-Model Parity (`CROSS-MODEL-PARITY`), Research Source Policy (`RESEARCH-SOURCE-POLICY`), Consulting Intelligence Core (`CONSULTING-INTELLIGENCE-CORE`), Shadow Monarch Token & Context Efficiency (`TOKEN-EFFICIENCY`), Architecture, Pre-Sales/TOR/KAK & Server Sizing, Backend, Database, Frontend, UI/UX Design (`DESIGN`), UI/UX, Art Direction & Product Interface Knowledge Base v2 ID (`UI_UX_Design_Knowledge_Base_v2_Art_Direction_Web_Mobile_ID`), Mobile Illustration/Lottie Motion Design (`MOBILE-DESIGN`), Mobile Architecture, Refactoring & Dead Code Cleanup, AppSec, VAPT Pentesting/DevSecOps, DevOps, Cloud/SRE/K8s/Terraform, Enterprise Integration (Kafka/IAM/Payment Ledger), Testing Strategy, Debugging, Code Review, AI/LLM Core, AI Agents & MCP, PM/System Analysis (PRD/SRS/FSD), IT PMO/Scrum/ITIL/UU PDP Governance, Technical Writing & `.md` → `.docx` Pipelines, Data Automation/ETL, and Data Analytics/BI/`dbt`/ML.
- **9 Language Guides (`lang-*`)**: TypeScript/JavaScript (Node, NestJS, Express, React, Next.js), Go, .NET/C#, Python (FastAPI, Django, Flask), Java/Kotlin (Spring Boot), PHP/Laravel, Rust (`tokio`, `axum`), Dart/Flutter, and Modern C/C++20/Embedded (ESP32/STM32/CMake/Wasm).
- **13 Specialized Sub-Task & Tooling Guides (`sub-*`)**: Advanced RAG/Hybrid Search/Reranking/Vector DBs/GraphRAG, AI & GPU Infrastructure (`vLLM`/`SGLang`/`TGI`/`Ollama`, VRAM Sizing, K8s GPU, `LiteLLM` Gateways), LLM Fine-Tuning (`LoRA`/`QLoRA`/`DPO`/Unsloth, Guardrails, LLMOps Tracing), Vue 3/Nuxt/Angular Signals/Tailwind/React Native/Jetpack Compose/SwiftUI, PostgreSQL/Redis/Elasticsearch/MongoDB, Playwright/Cypress/`k6`/Bruno/TCM/UAT, OpenAPI 3.1/DBML/Strict Mermaid/`python-docx` & Node `docx` Generators, PowerShell/Bash/Taskfiles, OpenTelemetry/PromQL/LogQL/Grafana/Profiling, WebSockets/SSE/WebRTC/MQTT IoT/Electron/Tauri/Chrome MV3, Indonesian Fintech & Gov (SNAP BI, TTE BSrE/e-Meterai, SatuSehat FHIR/BPJS, Tax PPN/PPh), GIS/PostGIS/MapLibre/Vector Tiles, and Computer Vision/OCR/Whisper/FFmpeg.

> Control complexity instead of being controlled by it. Conserve Mana (tokens); summon only the exact Shadow Generals the battle requires.

## Add Shadow context to a project (`shadow init`)

```powershell
python shadow-init/scripts/shadow_init.py <your-project> --dry-run
python shadow-init/scripts/shadow_init.py <your-project>
```

Appends an **optional** block to the project's `AGENTS.md` and `CLAUDE.md` naming the skills and language guides for its stack. Existing text is never changed, and teammates without Shadow Monarch are told to ignore the block. In an agent session, say `shadow init`.

## How it works

The skill uses 3-layer progressive Foreign Key loading so it stays small in context:

```text
shadow-monarch/
├─ SKILL.md          core rules + Shadow Monarch token doctrine + 3-layer Foreign Key router
├─ GLOBAL.md         account-wide summary for Claude / global agent instructions
├─ agents/openai.yaml Codex display name and invocation prompt
└─ reference/        55 focused modules loaded only when the active task needs them
   ├─ Role & Domain (33):
   │  CORE.md  EXECUTION-APPROVAL-PROTOCOL.md  OFFICIAL-FIRST-DEPENDENCY-POLICY.md
   │  CODEBASE-INTELLIGENCE.md  CROSS-MODEL-PARITY.md  RESEARCH-SOURCE-POLICY.md
   │  CONSULTING-INTELLIGENCE-CORE.md  TOKEN-EFFICIENCY.md
   │  ARCHITECTURE.md  PRESALES-PROPOSAL-KAK.md
   │  BACKEND.md  DATABASE.md  FRONTEND.md  DESIGN.md
   │  UI_UX_Design_Knowledge_Base_v2_Art_Direction_Web_Mobile_ID.md
   │  MOBILE-DESIGN.md  MOBILE.md  REFACTORING.md  SECURITY.md  SECOPS-PENTEST.md
   │  DEVOPS.md  CLOUD-SRE.md  ENTERPRISE-INTEGRATION.md  TESTING.md  DEBUGGING.md
   │  CODE-REVIEW.md  AI-LLM.md  AGENTS-MCP.md  PRODUCT-ANALYSIS.md
   │  IT-PMO-GOVERNANCE.md  DOCS-PIPELINE.md  DATA-AUTOMATION.md  DATA-ANALYTICS-ML.md
   ├─ Languages (9):
   │  lang-TYPESCRIPT-NODE.md  lang-GO.md  lang-DOTNET.md  lang-PYTHON.md
   │  lang-JAVA-KOTLIN.md  lang-PHP-LARAVEL.md  lang-RUST.md  lang-DART-FLUTTER.md
   │  lang-CPP-SYSTEMS.md
   └─ Sub-Task & Tooling Authoring Rules (13):
      sub-RAG-VECTOR-KNOWLEDGE.md  sub-AI-INFRA-SERVING.md  sub-LLM-FINETUNING-LLMOps.md
      sub-FRONTEND-MOBILE-STACKS.md  sub-DATA-STORES.md  sub-QA-AUTOMATION.md
      sub-SPECS-DOCX-CODE.md  sub-SHELL-CLI-AUTOMATION.md  sub-OBSERVABILITY-PROFILING.md
      sub-REALTIME-IOT-DESKTOP.md  sub-FINTECH-ID-ECOSYSTEM.md  sub-GIS-GEOSPATIAL.md
      sub-VISION-OCR-MEDIA.md
shadow-discovery/    /shadow-discovery (Requirement engineering, FR/NFR, scope & Given/When/Then criteria)
shadow-architect/    /shadow-architect (System design, C4 diagrams, ADRs & capacity sizing)
shadow-plan/         /shadow-plan (Epic -> Story -> Task breakdown, dependency graph & DoR/DoD)
shadow-bootstrap/    /shadow-bootstrap (Zero-to-runnable project foundation & strict toolchain setup)
shadow-design/       /shadow-design (Design system tokens, user flows, wireframes & 5-state contracts)
shadow-init/         /shadow-init (Optional AGENTS.md & CLAUDE.md context for a repository, append only)
shadow-pentest/      /shadow-pentest (Authorized, scoped penetration testing with a target gate)
shadow-marketing/    /shadow-marketing (Sales copy, campaigns, conversion & launch plans)
shadow-frontend/     /shadow-frontend (UI implementation, component primitives & no-raw-native-control checker)
shadow-auth/         /shadow-auth (AuthN/AuthZ, RBAC/ABAC, OAuth2/OIDC, SSO, audit trail & tenant isolation)
shadow-data/         /shadow-data (Zero-downtime Expand-Contract migrations, seeds, backfills & ACID integrity)
shadow-db/           /shadow-db (Multi-DB introspect, ERD/DBML, Star Schema DW, Pentaho .ktr/.kjb & Cron)
shadow-api/          /shadow-api (OpenAPI 3.1 Compact/Modular, Postman v2.1 sync & HTTP testing)
shadow-cache/        /shadow-cache (TanStack Query, Redis caching, stampede protection & Idempotency-Key)
shadow-integrate/    /shadow-integrate (Payment gateways, HMAC webhooks, SMTP, retries & Outbox pattern)
shadow-accessibility/ /shadow-accessibility (WCAG 2.2 AA/AAA audit, keyboard navigation & ARIA live regions)
shadow-quality/      /shadow-quality (Static analysis, strict typecheck/lint, fitness rules & drift gates)
shadow-test/         /shadow-test (Polyglot Unit, Integration, Property-Based, Mutation & Contract Testing)
shadow-debug/        /shadow-debug (Systematic causal debugging, hypothesis falsification, bisect & repro proof)
shadow-refactor/     /shadow-refactor (Characterization tests, branch-by-abstraction & incremental legacy refactor)
shadow-concurrency/  /shadow-concurrency (State machines, outbox/inbox idempotency, locking, retries & DLQ durability)
shadow-domain/       /shadow-domain (DDD bounded contexts, aggregate invariants, domain events vs CRUD boundaries)
shadow-search/       /shadow-search (Lexical BM25, Indonesian analyzers, vector ANN, hybrid RRF, NDCG & tenant ACL)
shadow-realtime/     /shadow-realtime (WebSockets, SSE Last-Event-ID resume, token revocation & slow-consumer backpressure)
shadow-supplychain/  /shadow-supplychain (CycloneDX/SPDX SBOM reconciliation, typosquatting, pinned SHAs & SLSA provenance)
shadow-eval/         /shadow-eval (AI/RAG Triad Evals & OWASP Top 10 for LLM 2026 & Agentic Top 10 / NIST AI 600-1 Red-Teaming)
shadow-sec/          /shadow-sec (STRIDE threat modeling, SBOM & NIST SSDF SP 800-218 / OWASP ASVS 5.0 audit)
shadow-privacy/      /shadow-privacy (Indonesia UU PDP UU No. 27/2022 & GDPR privacy, consent, DPIA & 72h breach gate)
shadow-perf/         /shadow-perf (Pre-UAT Gate ONLY: OpenAPI-to-k6 load testing & SQL EXPLAIN profiling)
shadow-uat/          /shadow-uat (Requirement Traceability Matrix, Staging UAT scenarios, evidence & sign-off)
shadow-release/      /shadow-release (SemVer changelog, pre-flight checklist, migration gate & rollback verification)
shadow-compat/       /shadow-compat (API backward compatibility, dependency upgrades & cross-browser/device matrix)
shadow-browser/      /shadow-browser (Playwright E2E UI & 375px mobile viewport verification)
shadow-video/        /shadow-video (Narrated tutorial videos & GUI E2E from one scene file: Playwright + Azure TTS + ffmpeg)
shadow-mobile/       /shadow-mobile (OWASP MASVS v2.1.0, iOS PrivacyInfo.xcprivacy, Android Play Integrity & store gates)
shadow-ops/          /shadow-ops (Immutable Docker/K8s, Nginx/Caddy, Linux systemd/PM2, CI/CD & backups)
shadow-observe/      /shadow-observe (SLI/SLO error budgets, burn-rate alerts & OpenTelemetry correlation)
shadow-finops/       /shadow-finops (FinOps Framework & FOCUS cost governance, K8s right-sizing & LLM token budgets)
shadow-resilience/   /shadow-resilience (Automated backup restore drills, RPO/RTO proof & graceful degradation)
shadow-maintain/     /shadow-maintain (Post-production Harwat/OMKT, SLA triage, hotfix workflow & blameless RCA)
shadow-handover/     /shadow-handover (Client BAST, source/SBOM inventory, credential transfer, manuals & ToT)
shadow-doc/          /shadow-doc (Hybrid .json Canonical AST + .md Importer -> .docx / .xlsx / .pdf)
shadow-git/          /shadow-git (Safe team branch sync, git merge-tree dry-run & smart conflict resolution)
shadow-presales/     /shadow-presales (Tender intelligence, 3-scenario sizing, 3-5 yr TCO/NPV & Perpres 46/2025 RAB vs PPK HPS)
shadow-grc/          /shadow-grc (COBIT 2019, ISO 27001:2022 Clauses 4-10 + 93 SoA, SPBE/Indeks KAMI, POJK 11/2022 & PADK OJK 1/2026)
shadow-modernize/    /shadow-modernize (8-area technical due diligence, business-rule archaeology & Strangler vs Rewrite TCO)
shadow-pmo/          /shadow-pmo (Contractual hierarchy CR triage, PERT + CPM + Monte Carlo P50/P80/P90 & EVM)
shadow-ea/           /shadow-ea (TOGAF 10 ADM, 6-Domain SPBE crosswalk, TIME portfolio rationalization & ABB/SBB)
handoff/             /handoff (Cross-agent AI session handoff & context compaction)
context7/            /context7 (Live official library documentation lookup)
antislop/            /antislop (Anti-AI slop core design & implementation rules)
antislop-ui/         /antislop-ui (UI, component contrast & web vitals engineering)
antislop-layoutmobile/ /antislop-layoutmobile (Mobile responsive layout & overflow engineering)
antislop-human/      /antislop-human (Accessibility, WCAG contrast & keyboard navigation)
antislop-copywriting/ /antislop-copywriting (Copywriting, messaging & anti-AI-writing patterns)
antislop-code/       /antislop-code (Code comment hygiene & clean codebase practices)
mcp-servers/         Custom MCP servers (shadow-api-mcp, shadow-db-mcp, shadow-handoff-mcp)
evals/               test prompts to check the skill works (not part of the upload)
```

`SKILL.md` tells the agent which reference files to read for each task. For example, a NestJS bug that only happens in Docker
loads `CORE` + `DEBUGGING` + `BACKEND` + `DEVOPS` + `lang-TYPESCRIPT-NODE`, and nothing else.

## Install

### Claude Code, Codex, Gemini CLI and Antigravity (one command)

**Windows (PowerShell)**
```powershell
git clone https://github.com/RidhuanDEV/claude-skills.git
cd claude-skills
./install.ps1
```

**macOS / Linux**
```bash
git clone https://github.com/RidhuanDEV/claude-skills.git
cd claude-skills
./install.sh
```

The script:
1. syncs every skill folder (all `*/SKILL.md`, currently 63) into each agent's user skill directory:
   `~/.claude/skills`, `~/.codex/skills`, `~/.agents/skills`, `~/.gemini/skills` and `~/.gemini/config/skills`;
2. adds `shadow-monarch/GLOBAL.md` between marker comments to `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and
   `~/.gemini/GEMINI.md`, backing up each existing file first. Running it again updates the block instead of duplicating it.
   Text outside the markers is never changed.

**The sync is additive: it never deletes anything and never overwrites a file it cannot restore.**

| Situation at the destination | What the installer does |
|---|---|
| Skill folder or file is missing | Adds it. |
| File differs and the checkout copy is **newer** | Saves the previous copy under `~/.skill-sync-backups/<timestamp>/`, then updates it. |
| File differs and the installed copy is **newer or edited by you** | Keeps your copy and prints `kept`. |
| File exists only at the destination (yours, or no longer shipped) | Leaves it alone. |
| Folder or file is a junction or symlink (for example from `install-codex.ps1`) | Skips it. The installer never writes through a link, so it cannot touch the checkout it points to. |
| Install base resolves to a drive root such as `C:\` or `/c` | Refuses to run. |

Preview a run with `./install.sh --dry-run` or `./install.ps1 -DryRun`; it writes nothing. To rehearse in a throw-away
profile, set `SHADOW_PROFILE_ROOT` to an existing absolute directory; every target is then placed under it.
To drop a skill folder you no longer want, delete it yourself.

Both scripts honour `CLAUDE_CONFIG_DIR` and `CODEX_HOME` when you keep those folders somewhere else. Nothing in the repo
assumes a particular drive, user name or checkout location.

### Codex with live links (Windows, optional)

```powershell
./install-codex.ps1                                   # links into %USERPROFILE%\.agents\skills
./install-codex.ps1 -SkillsDirectory <your-skills-dir>
```

This creates one directory junction per skill pointing at this checkout, so edits here are live without reinstalling.
It preserves conflicting installations, does not touch `AGENTS.md` or `config.toml`, and is safe to re-run.
Invoke with `$shadow-monarch`; if a skill does not appear, restart Codex.

### Claude apps (claude.ai / desktop / mobile)

1. Zip the `shadow-monarch` folder so that the zip contains the folder with `SKILL.md` inside it:
   - Windows: `Compress-Archive -Path shadow-monarch -DestinationPath shadow-monarch.zip -Force`
   - macOS/Linux: `zip -r shadow-monarch.zip shadow-monarch`
2. Make sure **Settings → Capabilities → Code execution and file creation** is on, then go to **Customize → Skills →
   + → Create skill → Upload a skill** and pick the zip (menu names may change over time).
3. Optional: paste the contents of `shadow-monarch/GLOBAL.md` into your profile's personal preferences so the core rules
   apply to every chat. It is about 3k characters, well under the preferences limit.

## Test it

See [`evals/README.md`](evals/README.md): realistic prompts with the points a good answer must hit,
plus how to compare with the skill turned off.

## Updating

Codex junctions read this folder directly; re-run `install-codex.ps1` if you move the checkout.
After pulling a new version: re-run the install script (Claude Code). It updates older installed files, adds new ones, and
keeps anything you edited. Then re-upload the zip (Claude apps; the uploaded copy does not update itself). If `GLOBAL.md` changed, paste it into your profile preferences again.

## Companion: GameDev skills for Roblox

Roblox game development has its own skill set in a separate repository, [RidhuanDEV/roblox-skills](https://github.com/RidhuanDEV/roblox-skills), so you can install either package or both. The Shadow router hands off to `gamedev-router` when it recognises a Roblox-specific API, Luau, or a shared API name with game context. A Roblox topic mention can put GameDev on the shortlist for the model to select. Web dashboards, Git, CI and repository documentation stay with Shadow. If GameDev is absent and the request would otherwise hand off, the router reports `family_handoff.status = not_installed`.

## Configure for your environment

These are opt-in and live in your own settings, never in this repo:

- **Safety hook (Claude Code).** `shadow-monarch/hooks/shadow_guard.py` asks before git publishing or destructive
  commands, recursive deletes, global installs and infra destroys, and blocks piping a downloaded script into a shell.
  Copy the `hooks` block from [docs/claude-code-hooks.example.json](docs/claude-code-hooks.example.json) into
  `~/.claude/settings.json`. It points at `$HOME/.claude/skills/...`; change the path if you run it from a checkout.
  Then open `/hooks` once or restart Claude Code.
- **Skill listing budget.** With 63 skills, Claude Code's default listing budget shows most descriptions as name-only.
  Setting `"skillListingBudgetFraction": 0.02` in `~/.claude/settings.json` lists them all
  (see [docs/claude-code-wave2.settings.json](docs/claude-code-wave2.settings.json)).
- **Your SSO SDK.** The auth and dependency rules use `your-org-sso` (`file:../sdk/sso-client`) as the example of an
  internal SDK that must never be swapped for a public look-alike package. Replace it with your own SDK name in
  `shadow-monarch/GLOBAL.md` if you want the rule to name it.
- **MCP servers.** `mcp-servers/` holds the optional `shadow-api`, `shadow-db` and `shadow-handoff` servers. Register
  them in your agent's MCP configuration with the path to your own checkout.

## Customize

- Edit `GLOBAL.md` / `SKILL.md` for personal working style (language, OS, response format).
- Add a stack: create `reference/lang-<NAME>.md` following the same sections as the others
  (layout, errors, concurrency, data access, security, testing, tooling, common mistakes) and add a row to the
  language table in `SKILL.md`.

## Credits & Attribution

The Shadow Army suite integrates and respects the work of open-source authors:
- **Anti-Slop Suite** (`antislop`, `antislop-ui`, `antislop-layoutmobile`, `antislop-human`, `antislop-copywriting`, `antislop-code`): Created by [Miqdad Badjuber (`anti-slop`)](https://github.com/miqdadbadjuber/anti-slop) and Web Quality/Accessibility components by [Addy Osmani](https://github.com/addyosmani) (MIT License).
- **H5BP & OWASP Web Guidelines**: Integrated into `/shadow-ops` knowledge base from HTML5 Boilerplate and OWASP projects.
- **Product Design, UX Flows & PM Discovery (`T1_AUDITED_MARKDOWN` Packs in `/shadow-design`, `/shadow-discovery`, `/shadow-plan`, `/shadow-accessibility`, `/shadow-uat`)**:
  - `ai-product-designer-skill-pack`: Vendored reference modules (`01`–`11`) and `FEATURE-DESIGN.md` / `UX-REVIEW.md` templates.
  - [Design with Intent (`ghaida/intent`)](https://github.com/ghaida/intent) — CC0 1.0 Universal (Public Domain).
  - [UX Flow Skills (`jpoindexter/ux-flow-skills`)](https://github.com/jpoindexter/ux-flow-skills) — MIT License, © 2026 Jason Poindexter.
  - [PM Skills (`phuryn/pm-skills`)](https://github.com/phuryn/pm-skills) — MIT License, © 2026 Pawel Huryn.
  - [Designer Skills (`Owl-Listener/designer-skills`)](https://github.com/Owl-Listener/designer-skills) — MIT License, © 2026 MC Dean.
  - Tracked with full provenance, commit SHAs, and SHA-256 lockfiles in `shadow-design/UPSTREAM_PROVENANCE.json` and managed safely via `python shadow-quality/scripts/skill_vendor_sync.py` (`verify`, `check-remote-updates`, `update-remote`).

- Keep each reference file focused and under about 10k characters so loading stays cheap.

## License

MIT for original Shadow Army content: copy, fork and adapt freely. Vendored third-party files keep their own licenses and are not covered by the MIT grant. In particular, the OWASP cheat sheets in `shadow-ops/references/vendor` are CC BY-SA 4.0. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
