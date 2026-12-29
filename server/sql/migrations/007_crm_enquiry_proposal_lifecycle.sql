-- CRM lifecycle foundation: owner-managed enquiry history and service proposals.
-- Apply only after the canonical baseline schema and migrations 002-005 are installed.
-- This migration does not send email/WhatsApp, create orders, verify payments, or schedule reminders.
begin;

do $$
begin
  if to_regclass('public.client_enquiries') is null then
    raise exception 'CRM migration requires public.client_enquiries; install the canonical baseline first';
  end if;
  if to_regclass('public.accounts') is null then
    raise exception 'CRM migration requires public.accounts; install the canonical baseline first';
  end if;
end $$;

create table if not exists client_enquiry_events (
  id uuid primary key default gen_random_uuid(),
  enquiry_id uuid not null references client_enquiries(id) on delete restrict,
  actor_id uuid references accounts(id) on delete set null,
  from_status text,
  to_status text not null check (to_status in ('new','reviewing','qualified','quote_sent','accepted','declined','closed')),
  note text not null default '' check (length(note) <= 2000),
  created_at timestamptz not null default now()
);
create index if not exists client_enquiry_events_enquiry_idx
  on client_enquiry_events(enquiry_id, created_at desc);

create table if not exists service_proposals (
  id uuid primary key default gen_random_uuid(),
  enquiry_id uuid not null references client_enquiries(id) on delete restrict,
  version integer not null check (version > 0),
  status text not null default 'DRAFT'
    check (status in ('DRAFT','READY_TO_SHARE','SHARED','ACCEPTED','DECLINED','WITHDRAWN')),
  currency char(3) not null default 'INR',
  amount_minor bigint not null check (amount_minor >= 0),
  scope text not null check (length(trim(scope)) between 1 and 10000),
  deliverables text not null check (length(trim(deliverables)) between 1 and 5000),
  deadline text not null default '' check (length(deadline) <= 300),
  revision_count integer not null default 1 check (revision_count between 0 and 20),
  payment_terms text not null check (length(trim(payment_terms)) between 1 and 2000),
  rights_terms text not null default '' check (length(rights_terms) <= 2000),
  created_by uuid references accounts(id) on delete set null,
  ready_to_share_at timestamptz,
  shared_at timestamptz,
  shared_evidence_reference text not null default '' check (length(shared_evidence_reference) <= 1000),
  accepted_at timestamptz,
  acceptance_evidence_reference text not null default ''
    check (length(acceptance_evidence_reference) <= 1000),
  customer_response_note text not null default '' check (length(customer_response_note) <= 2000),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique(enquiry_id, version),
  check ((status <> 'READY_TO_SHARE') or ready_to_share_at is not null),
  check ((status <> 'SHARED') or (shared_at is not null and length(trim(shared_evidence_reference)) > 0)),
  check ((status <> 'ACCEPTED') or (accepted_at is not null and length(trim(acceptance_evidence_reference)) > 0))
);
create index if not exists service_proposals_enquiry_idx
  on service_proposals(enquiry_id, version desc);
create index if not exists service_proposals_status_idx
  on service_proposals(status, updated_at desc);

create table if not exists service_proposal_events (
  id uuid primary key default gen_random_uuid(),
  proposal_id uuid not null references service_proposals(id) on delete restrict,
  actor_id uuid references accounts(id) on delete set null,
  from_status text,
  to_status text not null check (to_status in ('DRAFT','READY_TO_SHARE','SHARED','ACCEPTED','DECLINED','WITHDRAWN')),
  evidence_reference text not null default '' check (length(evidence_reference) <= 1000),
  note text not null default '' check (length(note) <= 2000),
  created_at timestamptz not null default now()
);
create index if not exists service_proposal_events_proposal_idx
  on service_proposal_events(proposal_id, created_at desc);

-- Enforce immutability of the audit trail at the database layer, not only by API convention.
create or replace function sri_reject_crm_audit_mutation()
returns trigger language plpgsql as $
begin
  raise exception 'CRM_AUDIT_EVENTS_IMMUTABLE';
end;
$;

drop trigger if exists client_enquiry_events_immutable on client_enquiry_events;
create trigger client_enquiry_events_immutable
before update or delete on client_enquiry_events
for each row execute function sri_reject_crm_audit_mutation();

drop trigger if exists service_proposal_events_immutable on service_proposal_events;
create trigger service_proposal_events_immutable
before update or delete on service_proposal_events
for each row execute function sri_reject_crm_audit_mutation();

commit;
