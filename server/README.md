# Shirmani Social API

Production-backend foundation for the Yatharth public-platform surfaces.

## Setup
1. Copy `.env.example` to `.env`.
2. Configure `DATABASE_URL` and a long random `JWT_SECRET`.
3. Apply `sql/schema.sql` to a disposable PostgreSQL 18 database first.
4. Apply migrations in this exact order: `sql/migrations/002_platform_hardening.sql`, `003_private_income_proof.sql`, `004_delivery_acceptance_evidence.sql`, `004_yatharth_genesis_account_registry.sql`, `005_yatharth_public_verification.sql`, `006_yatharth_identity_canonicalization.sql`. Do not sort by numeric prefix; the two `004_*` files have a defined order.
5. Deploy the matching API only after migration 006 succeeds; it reads the canonical Yatharth registry/event-log compatibility view. Never apply these migrations to production without a restorable backup, a successful disposable-database rehearsal, and explicit release approval.
6. Run `npm install` and `npm start`.

The schema provides the current API tables plus extensible primitives for social interactions, notifications, media metadata, learning, work fulfilment, disputes and independent-review records.

## Readiness
This repository contains an API foundation and database contract. It does **not** claim that payments, object storage, employment, dispute decisions, AI workers, or independent verification are live. Those require provider integration, deployment evidence and/or qualified independent review.

## Safety
Never place credentials, payment secrets, API keys or private user data in Git commits, issues or chat. High-impact moderation, financial, dispute and verification decisions require appropriate human oversight and appeal.
