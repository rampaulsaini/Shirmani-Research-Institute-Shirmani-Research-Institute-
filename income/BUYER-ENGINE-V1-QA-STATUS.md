# Buyer Engine v1 — QA and execution status

- Branch: `qa/sri-existing-buyer-engine-v1`
- Implementation: `leadgen-agent/buyer_engine.py`
- Unit tests authored: **8**
- Unit tests executed: **0** — not run in this turn. A container attempt to retrieve the branch files was blocked by unavailable network DNS; this is an environment limitation, not a test pass or test failure.
- Static source checks performed: exact category + exact use-case matching present; separate usage and purchase source URLs required; 730-day evidence freshness gate present; positive numeric price gate present; official contact-basis allowlist present; opt-out blocks qualification; proposal status is `DRAFT_ONLY`; no sender/network/email/WhatsApp implementation detected in this module.
- CSV templates contain headers only; no real product or buyer records imported.
- Qualified existing buyers: **0**.
- Proposal drafts generated: **0**.
- Messages sent: **0**.
- Revenue verified: **₹0**.

## Required before adoption
1. Run `python -m unittest discover -s tests -v` from `leadgen-agent/` in a Python 3.10+ environment.
2. Fix every failure and record the test output/commit SHA.
3. Test CSV imports against synthetic records, including invalid URLs, future/stale dates, duplicate IDs, mismatched use-case keys, non-positive price, and opt-outs.
4. Independently review the evidence grading and data minimisation.
5. Keep this branch unmerged until the tests and review pass.

No live prospect search, contact, proposal sending, public deployment, merge, or payment action was performed.
