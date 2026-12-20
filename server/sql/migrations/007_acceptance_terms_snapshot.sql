-- Bind each acceptance invitation to the exact order terms shown in preview.
-- Apply after 006_guest_customer_acceptance_tokens.sql.
alter table guest_service_acceptance_tokens
  add column if not exists terms_hash char(64);

-- Existing invitations cannot prove the customer reviewed the terms; revoke and reissue.
update guest_service_acceptance_tokens
set revoked_at = coalesce(revoked_at, now())
where terms_hash is null
  and consumed_at is null;
