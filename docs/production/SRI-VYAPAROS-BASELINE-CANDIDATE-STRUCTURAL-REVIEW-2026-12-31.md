# SRI VyaparOS — baseline candidate structural review

**Date:** 2026-12-31  
**Status:** STATIC REVIEW ONLY — PostgreSQL validity NOT VERIFIED  
**Source:** `server/sql/schema.sql` on `main`  
**Source Git blob:** `7243c1a1eccd00b784ab8f046e1969624e37207b`  
**Review candidate:** `server/sql/review-candidates/schema.review-candidate.sql`  
**Candidate Git blob:** `37efe301603b824f38aaf1e99049d4e7c869fc5b`

## 1. What the static comparison established

The 593-line source baseline contains 13 table names repeated three times each. For every repeated name, all extracted `CREATE TABLE` blocks were byte-for-byte identical after whitespace normalization:

| Table | Source line ranges |
|---|---|
| follows | 144–150; 291–297; 453–459 |
| comments | 152–158; 299–305; 461–467 |
| reactions | 160–166; 307–313; 469–475 |
| notifications | 168–178; 315–325; 477–487 |
| media_assets | 182–191; 329–338; 491–500 |
| ai_agents | 194–203; 341–350; 503–512 |
| ai_task_events | 204–211; 351–358; 513–520 |
| privacy_requests | 212–220; 359–367; 521–529 |
| verification_evidence | 221–230; 368–377; 530–539 |
| course_enrollments | 243–250; 390–397; 552–559 |
| work_orders | 252–260; 399–407; 561–569 |
| disputes | 262–272; 409–419; 571–581 |
| verification_reviews | 274–283; 421–430; 583–592 |

Two malformed orphan payment-proof fragments were also found:
- Lines 284–287: an unmatched close followed by payment columns and an unterminated private-locator check.
- Lines 431–448: another unmatched close followed by payment verification columns and indexes against `paid_orders`, with no enclosing table declaration.

The complete payment-proof table is separately defined in migration 003. The review candidate therefore excludes the orphan fragments and retains the first complete occurrence of each repeated table definition.

## 2. Candidate contents

The review candidate contains 24 unique `CREATE TABLE` names and no repeated table declarations. The static scan found no remaining standalone orphan `),` fragments.

It is a source-derived candidate, not an approved replacement. It does not modify `server/sql/schema.sql`, and no deployment workflow or runbook points to it.

## 3. What has NOT been tested

- No PostgreSQL parser or server accepted this candidate during this review.
- No clean-install or upgrade test was run.
- No replay, interrupted-migration recovery, backup, or restore test was run.
- No comparison against the unknown Render `DATABASE_URL` target was possible.
- No migration was applied to any Neon branch.

Thus the candidate's SQL validity remains **NOT VERIFIED**. A static duplicate/orphan scan is not a substitute for PostgreSQL execution.

## 4. Next gate

Use a disposable PostgreSQL instance only. First parse/execute the candidate in an empty database with fail-fast behavior, then apply migration 002, migration 003, and delivery/acceptance migration 004 in their explicitly documented dependency order. Test replay and failure recovery. Treat the other migration roots and the second migration numbered 004 as separate unresolved lineages until an owner/operator record establishes their intended dependency order.

No production, shared validation, or customer database changes are authorized by this review.
