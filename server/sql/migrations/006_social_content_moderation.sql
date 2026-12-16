-- Social publishing moderation gate.
-- Existing posts become pending review by default; only explicitly approved posts are public.
alter table posts
  add column if not exists visibility_status text not null default 'PENDING_REVIEW',
  add column if not exists reviewed_by uuid references accounts(id) on delete set null,
  add column if not exists reviewed_at timestamptz,
  add column if not exists moderation_note text not null default '';

alter table posts drop constraint if exists posts_visibility_status_check;
alter table posts add constraint posts_visibility_status_check
  check (visibility_status in ('PENDING_REVIEW','PUBLIC_APPROVED','REJECTED','ARCHIVED'));

create index if not exists posts_public_feed_idx
  on posts(created_at desc) where visibility_status='PUBLIC_APPROVED';
create index if not exists posts_pending_review_idx
  on posts(created_at asc) where visibility_status='PENDING_REVIEW';
