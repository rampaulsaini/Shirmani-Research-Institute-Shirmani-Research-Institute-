# SRI External Agent Repositories — Compatibility Audit

**Date:** 2026-12-23  
**Status:** Desk review only. No repository has been installed, cloned, executed, connected, or deployed.  
**Purpose:** Evaluate seven public repositories for SRI's existing product QA, research, documentation, and safe delivery workflow.

## Executive decision

Do not install all seven. The staged shortlist is:

1. AgentMemory — first technical review for persistent project handoffs.
2. Scientific Agent Skills — inspect only selected research skills and their individual licenses.
3. Diagram Design — sample for process and architecture documentation.
4. Browser Use — later isolated browser QA pilot.
5. Cybersecurity Skills — defensive-only review.
6. Awesome Harness Engineering — reference material, not an executable orchestrator.
7. OpenViking — defer until SRI demonstrates a need for a separate context database.

A repository's size, skill count, stars, or description is not proof of correctness, security, or commercial readiness.

## SRI context and constraints

This review considers SRI's static GitHub Pages public interface, incomplete live login/sales/payment integration, existing Neon project, low-cost preference, and approval boundaries around spending, outreach, customer actions, payment changes, production deployment, and merges. A useful tool must improve testing of an actual SRI-owned product or the enquiry-to-acceptance delivery process.

## Repository assessments

### 1. Browser Use
- URL: https://github.com/browser-use/browser-use
- Project license: MIT. Current package metadata requires Python >=3.11 and includes browser-harness/CDP and agent dependencies.
- Potential SRI use: controlled browser QA of navigation, forms, product pages, and documented workflows.
- Concern: Android/Termux is not established as a turnkey local Chromium environment. Cloud browser use may need an account/key, incur cost, and transmit page data to an external service.
- Decision: **Later isolated pilot**, on a disposable test page; read-only and non-submitting first. No real customer accounts, payments, send/publish/delete, or production mutations.
- Sources: https://github.com/browser-use/browser-use/blob/main/pyproject.toml ; https://github.com/browser-use/docs/blob/main/quickstart.mdx ; https://github.com/browser-use/browser-use/blob/main/MIGRATING.md

### 2. AgentMemory
- URL: https://github.com/rohitg00/agentmemory
- Current package metadata reports Apache-2.0 and Node.js >=20. README describes a local memory server. Keyword/BM25 recall can work without an embedding provider; local semantic embeddings require an initial model download.
- Potential SRI use: preserve technical decisions, test results, failure causes, and handoff notes across supported coding-agent sessions.
- Concern: not automatically a universal memory layer for ChatGPT or every agent. Requires a supported client/plugin and persistent runtime. Storage location, backup/restore, deletion, access control, and secret exclusion need testing.
- Decision: **First technical review**, not installed. Verify Node 20, exact agent compatibility, storage path, backup/restore, and runtime reliability in the intended environment.
- Sources: https://github.com/rohitg00/agentmemory ; https://github.com/rohitg00/agentmemory/blob/main/package.json

### 3. Scientific Agent Skills
- URL: https://github.com/K-Dense-AI/scientific-agent-skills
- Current README advertises 165 skills and MIT for the repository, but says individual skills may carry different licenses in their SKILL.md metadata.
- Potential SRI use: research design, literature review, source evaluation, data analysis, and scientific visualization.
- Concern: individual skills may require packages, datasets, external databases, API keys, or specialist review. Skill instructions do not validate their own conclusions.
- Decision: **Selective review only**. Inspect each chosen skill's metadata, license, dependencies, provenance, and tests.
- Sources: https://github.com/K-Dense-AI/scientific-agent-skills ; https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/LICENSE.md

### 4. Diagram Design
- URL: https://github.com/cathrynlavery/diagram-design
- Root LICENSE reports MIT.
- Potential SRI use: product architecture, QA flow, data flow, delivery process, and training diagrams.
- Concern: diagrams cannot replace accurate source data or technical review. Verify chosen assets are editable and usable in SRI documentation.
- Decision: **Small documentation sample**; no runtime deployment needed.
- Sources: https://github.com/cathrynlavery/diagram-design ; https://github.com/cathrynlavery/diagram-design/blob/main/LICENSE

### 5. Anthropic Cybersecurity Skills (community project)
- URL: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- Citation metadata reports Apache-2.0; the repository advertises 800+ skills and broad offensive/defensive topics. It is independently maintained and must not be represented as an official Anthropic product or endorsement.
- Potential SRI use: defensive checklists for authentication, secret handling, dependencies, logging, API security, and incident response.
- Concern: dual-use skills can include exploitation, credential access, evasion, and scanning. Review each skill and command before execution.
- Decision: **Defensive-only**. Read-only checks on SRI-owned systems or explicitly authorized targets. Exclude exploit execution, credential attacks, persistence, evasion, and third-party scanning.
- Sources: https://github.com/mukul975/Anthropic-Cybersecurity-Skills ; https://github.com/mukul975/Anthropic-Cybersecurity-Skills/blob/main/LICENSE ; https://github.com/mukul975/Anthropic-Cybersecurity-Skills/blob/main/CITATION.cff

### 6. Awesome Harness Engineering
- URL: https://github.com/walkinglabs/awesome-harness-engineering
- Root LICENSE reports CC0 1.0. README describes a curated reference collection about context, memory, evaluation, observability, orchestration, safe autonomy, and architecture.
- Potential SRI use: learn patterns for reliable workflows, evaluation, and approval boundaries.
- Concern: it is a collection of links and guidance, not a runnable orchestrator. Linked resources have their own licenses, costs, and security posture.
- Decision: **Reference only**; evaluate linked resources separately.
- Sources: https://github.com/walkinglabs/awesome-harness-engineering ; https://github.com/walkinglabs/awesome-harness-engineering/blob/main/LICENSE

### 7. OpenViking
- URL: https://github.com/volcengine/OpenViking
- Component-specific licensing: core server/frontend/bot are AGPL-3.0; SDKs, CLI, RAGFS, plugins, examples, and integrations include Apache-2.0 or MIT components as documented in LICENSING.md.
- Potential SRI use: later context database for agent memory, knowledge retrieval, and skills.
- Concern: substantial service architecture and operational burden. Review the exact component license and AGPL obligations before incorporation or network-service use. Do not assume the whole repository is Apache-2.0.
- Decision: **Defer** until a demonstrated need and component-specific legal/technical review.
- Sources: https://github.com/volcengine/OpenViking ; https://github.com/volcengine/OpenViking/blob/main/LICENSING.md

## Compatibility matrix

| Repository | SRI value | Environment / cost concern | Decision |
|---|---|---|---|
| Browser Use | Real product QA | Python 3.11+, working browser; cloud option may cost | Later isolated pilot |
| AgentMemory | Durable project handoffs | Node 20+, supported agent integration, persistent storage | First technical review |
| Scientific Skills | Evidence-led research | Per-skill license and dependency checks | Selective review |
| Diagram Design | Process documentation | Verify output format/editability | Small sample |
| Cybersecurity Skills | Defensive security | Per-skill command and dual-use review | Defensive only |
| Harness Engineering | Workflow design | Reading/reference collection, not runtime | Reference only |
| OpenViking | Advanced context database | Service complexity; core AGPL-3.0 | Defer |

## Proposed evaluation sequence

### Stage 0 — no-install inspection
1. Record repository URL, branch, latest commit/release, and review date.
2. Read root and per-component/per-skill licenses.
3. Inspect dependencies, install scripts, telemetry, network calls, permissions, and secrets handling.
4. Verify supported OS, runtime, and exact agent integration.
5. Estimate storage, model/API, hosting, and maintenance costs.
6. Reject components with unclear provenance, license, or security implications.

### Stage 1 — documentation-only sample
- Diagram Design: one architecture or delivery-flow diagram using verified SRI facts.
- Harness Engineering: map selected principles to SRI's approval gates.
- Scientific Skills: inspect two or three individual skills, including their license metadata and source provenance.

### Stage 2 — isolated technical pilot
- AgentMemory: synthetic notes only; test restart persistence, search, export, deletion, backup, and restore.
- Browser Use: disposable staging page; navigation and non-submitting form validation only.
- Cybersecurity: read-only dependency/configuration review on an owned test copy.

### Acceptance criteria
No tool is accepted until it demonstrates repeatable tests, documented limitations, no secret leakage, recoverable state and deletion, known license/dependency provenance, no unapproved production/customer action, and measurable improvement over the current manual process.

## Explicit non-actions

This audit does not authorize installation/execution, dependency or secret changes, new accounts or paid services, customer/payment account access, third-party scanning, outreach, pricing/listing/payment changes, production deployment, or merge.

## Final assessment

For SRI's immediate goal—verified readiness of existing products and a repeatable safe delivery process—the practical sequence is:

**documented workflow and evidence rules → selective research skills → controlled memory pilot → isolated browser QA → defensive security review.**

OpenViking remains optional until SRI proves it needs a separate context database. These seven repositories are potential components, not a finished SRI system.
