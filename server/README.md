# Shirmani Social API

Production-backend foundation for the Yatharth public-platform surfaces.

## Setup
1. Copy `.env.example` to `.env`.
2. Configure `DATABASE_URL` and a long random `JWT_SECRET`.
3. Apply `sql/schema.sql` to PostgreSQL for a fresh database.
4. For an existing database created before social moderation, apply `sql/migrations/006_social_content_moderation.sql` once after taking a verified backup. The migration defaults existing posts to `PENDING_REVIEW`; review them before any public exposure.
5. Configure `OWNER_ACCOUNT_ID` (preferred) or `OWNER_EMAIL` on the API service before using the owner moderation inbox. If neither is configured, owner routes fail closed.
6. Run `npm install` and `npm start`.

The schema provides the current API tables plus extensible primitives for social interactions, notifications, media metadata, learning, work fulfilment, disputes and independent-review records.

## Readiness
This repository contains an API foundation and database contract. It does **not** claim that payments, object storage, employment, dispute decisions, AI workers, or independent verification are live. Those require provider integration, deployment evidence and/or qualified independent review.

## Safety
Never place credentials, payment secrets, API keys or private user data in Git commits, issues or chat. High-impact moderation, financial, dispute and verification decisions require appropriate human oversight and appeal.
