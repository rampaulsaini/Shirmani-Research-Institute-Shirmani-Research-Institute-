# VyaparOS currency isolation — review checkpoint (2027-01-01)

**Review branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Code head:** `33374f1f26310c55164cc9bd4ac3b9d681d029f4`  
**PR:** #4076 — open, draft, unmerged.

## Finding

The in-memory accounting engine accepted journals without a currency field. Report builders echoed `options.currency` but did not filter entries by currency. A report could therefore aggregate INR and USD minor-unit amounts into one result while labelling it as one currency. This is an accounting correctness blocker; it was identified before any database integration.

## Review-branch correction

- Journal posting now requires a currency field and checks its three-letter uppercase code shape.
- Currency is included in the stable journal payload hash and returned journal object.
- Reversal generation preserves the original journal currency; posting rejects a reversal with a different currency.
- Trial Balance, Profit & Loss and Balance Sheet require an explicit report currency.
- Reports include only posted journals of the selected currency and reject in-scope legacy posted journals whose currency is missing or malformed rather than silently combining them.
- Four tests were added for required currency, mixed-currency report isolation, missing legacy currency and reversal currency integrity.

## Source identities

- `server/src/accounting/ledger.js` blob: `0f8421c0702d8abd26c3a7dd3c8374d45d559919`
- `server/test/accounting-ledger.test.js` blob: `0a4c1d712d22996041621109247f4c924993a606`
- Commits: `1498bbbda88e8295be9596c876dcd7671f43df9c`, then `33374f1f26310c55164cc9bd4ac3b9d681d029f4`.

## Verification state at checkpoint

- Node CI run [53090609201](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53090609201): QUEUED; no test result claimed.
- PostgreSQL 16 review gate [53090609092](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53090609092): QUEUED. This change is in-memory logic; no SQL migration was added.
- PostgreSQL 18 review [53090609035](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53090609035): IN PROGRESS at checkpoint.
- Security workflows were queued/in progress at checkpoint.

## Limits

A three-letter uppercase shape check does not prove that a code is a currently assigned ISO 4217 currency. No FX translation, currency exponent/decimal formatting, functional currency policy, exchange-rate source, or realized/unrealized FX accounting is implemented. Minor-unit values remain exact integers; presentation must not assume every currency has two decimal places.

This change does not add persistence, API routes, tenant authorization, accounting periods, concurrency-safe idempotency, or customer-facing screens. It is not statutory/GST compliance evidence and does not make VyaparOS commercial-ready.

No merge, deployment, shared database mutation, customer data import, customer contact, pricing, payment collection or publication occurred.
