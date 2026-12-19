# SRI Rights & Product Preflight — First Evidence Pass

**Date:** 2026-12-19  
**Branch:** `governance/sri-licence-certificate-optimization-v1`  
**Parent engine:** `docs/income/SRI-LICENCE-CERTIFICATE-AND-OPTIMIZATION-ENGINE-v1.md`  
**Internal IP reference:** `SRI-COPYRIGHT-2026-0001`  
**Status:** Initial evidence inventory only; not legal advice, ownership adjudication, product certification, or release approval.

## 1. Files inspected on main

| Path | Blob SHA | What was observed |
|---|---|---|
| `LICENSE` | `b76101c80c1ac2eca7c219303e874854129c121e` | MIT License text; copyright line names `Rampaulsaini` (2026); grants broad use/copy/modify/merge/publish/distribute/sublicense/sell rights subject to notice and permission conditions. |
| `products/production/sp-0001.html` | `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a` | Product page includes calculator controls, price ₹79, offer metadata, QC/gate labels and a demo route. Source audit of this product's handler previously found unary numeric coercion, no robust blank/non-numeric validation, divide-by-zero sentinel, and modulo-by-zero risk. Browser/device test evidence remains absent. |
| `products/live/sp-0001/index.html` | `a11a07b043bbf1a881760f8cdba13fc8936c6d3c` | Public catalogue page says confirm demo, scope, price, delivery, support and payment terms before purchase; page itself is not sale/delivery evidence. |
| `free-tier-ai-services.html` | `c8d1c3388cf794d1a6312bc9e4efe27e6122052b` | Lists service concepts using third-party providers/tools (e.g. Claude, Gemini, HubSpot, Microsoft Designer, Azure Speech, Anthropic Skills, Superpowers). Page itself says provider limits, data policies and commercial-use terms must be checked. These services cannot be certified as SRI-owned software merely because SRI offers setup/workflow services around them. |
| `README.md` | `a4bbcf37dc19bbdf130204cfb1ee9a7f2c94aa2c` | Explicitly labels several tools as browser-local scaffolds/prototypes and says connected AI, independent fact-checking, outreach, payment processing, live integrations or sales are not claimed where not implemented. |

## 2. What can and cannot be concluded

### Established from inspected text
- The repository's root `LICENSE` is MIT and names `Rampaulsaini` in its copyright line.
- The inspected SP-0001 page shows a concrete basic calculator interface and public price display.
- SP-0001 live listing explicitly cautions that demo, scope, delivery, support and payment terms must be confirmed before purchase.
- The AI services page references third-party providers and tools, and cautions that their individual terms and limits must be checked.
- The README distinguishes browser-local drafting/prototype tools from connected AI or production integrations.

### Not established
- The exact historical commit/file scope to which the root MIT licence was intended to apply.
- Whether every file in the repository was authored by SRI, the repository owner, a contributor, or copied/adapted from another source.
- Whether every image, icon, font, video, dataset, model, dependency, prompt, workflow or documentation asset has commercial redistribution rights.
- Legal ownership assignment from individual contributors to a legal SRI entity (and the exact legal identity of the licensor).
- That SP-0001 passes functional, browser, mobile, security, accessibility or customer acceptance testing.
- That any item in the 5,000 catalogue is presently certified READY_FOR_SALE.
- That SRI has issued a valid third-party licence or a certificate.

## 3. Immediate rights classification

| Asset group | Preliminary class | Required action |
|---|---|---|
| Original SRI-authored code and text | SRI-OWNER-ASSERTED / UNVERIFIED until provenance and authority evidence assembled | Preserve dated commits, author/contributor records, original drafts and assignments/permissions. |
| Root MIT-covered material | MIT-licensed public grant; exact file scope requires legal review | Do not issue exclusive SRI-only licence for material already covered by MIT. Preserve required notice. |
| Third-party models/providers (Claude, Gemini, Azure Speech, etc.) | THIRD-PARTY terms | Record provider, model/version, applicable terms, commercial use, data handling and restrictions per service. |
| Open-source tools/methodologies (e.g. Superpowers, libraries) | OPEN-SOURCE / licence-specific | Inspect each exact upstream repository and version; preserve notices and assess redistribution/copyleft. |
| Customer inputs/documents | CUSTOMER-SUPPLIED / CUSTOMER-OWNED unless agreement says otherwise | Process only with authority and agreed purpose; no reuse for training/portfolio absent permission. |
| Unknown assets | UNKNOWN / BLOCKED | Quarantine until source and rights are established. |

## 4. SP-0001 preliminary product gate

- Identity: present — `SP-0001`.
- Displayed price: present — ₹79; not proof of an approved final quote or sale.
- Concrete function: basic browser calculator is present.
- Source QA: known validation weaknesses remain; isolated QA candidate exists separately, not released.
- Browser/device QA: NOT RUN / NOT EVIDENCED in this record.
- Security/privacy: local calculation appears simple, but full dependency and page-level checks remain pending.
- Rights: unresolved at file/dependency/contributor scope.
- Delivery and acceptance: dispatch shown as `NO`; no customer acceptance evidence.
- Certificate: NOT ELIGIBLE.
- Licence: NOT ELIGIBLE.
- Commercial status: CATALOGUE LISTING / QA HOLD, not READY_FOR_SALE.

## 5. AI and optimization service boundary

SRI may potentially sell its own human-delivered assessment, configuration, workflow design, QA, documentation or optimization work if the deliverables are complete, scoped, tested, and rights-cleared. It must not claim ownership of third-party AI models or software, promise provider functionality outside the provider's terms, or issue an SRI certificate that purports to license third-party IP.

For each AI service, record model/provider/version, input/output data path, retention/training terms, region, subprocessors, cost/quota, customer consent, human review, evaluation cases and known failure modes.

For each SEO/website optimization service, record customer-authorized access, baseline tool/environment, exact URLs sampled, findings, changes actually made, before/after metrics, limitations and acceptance evidence. No guaranteed ranking, traffic or conversion claim.

## 6. Next execution tasks

1. Build a file/path-level provenance inventory for the actual candidate files and their upstream dependencies.
2. Locate the commit that introduced the root `LICENSE` and determine the intended scope; seek qualified IP counsel before any licence-policy change.
3. Inspect SP-0001's isolated QA candidate and execute its acceptance matrix in a real browser/device environment when available; do not substitute source inspection for browser testing.
4. Select a rights-clean, testable service deliverable (for example, a bounded human-reviewed SEO audit pack) and build a sample output plus test evidence before offering it.
5. Create draft licence terms and a certificate only after rights and release gates pass.
6. Only then qualify existing buyers using official public purchase/procurement/use evidence. No proposal is sent without owner approval.

## 7. Safety / change log

- This report was added only to the isolated governance branch.
- No production file, main branch, root `LICENSE`, public listing, payment account or deployment was changed.
- No licence or certificate was issued.
- No customer proposal was sent.
- No revenue is claimed.
