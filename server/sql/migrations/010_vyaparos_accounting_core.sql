-- SRI VyaparOS accounting persistence core.
-- Review-only candidate. Apply only in disposable CI until owner-approved.
-- Requires the platform review baseline and delivery/payment migrations.
-- This schema does not expose accounting through the API or authorize users by itself.

create table if not exists businesses (
  id uuid primary key default gen_random_uuid(),
  legal_name text not null check (length(btrim(legal_name)) between 1 and 240),
  display_name text not null default '' check (length(display_name) <= 240),
  base_currency text not null check (base_currency ~ '^[A-Z]{3}$'),
  timezone text not null default 'UTC',
  created_by uuid not null references accounts(id) on delete restrict,
  created_at timestamptz not null default now(),
  unique (id)
);

create table if not exists business_members (
  business_id uuid not null references businesses(id) on delete restrict,
  account_id uuid not null references accounts(id) on delete restrict,
  role text not null check (role in ('OWNER','ADMIN','BOOKKEEPER','VIEWER')),
  status text not null default 'ACTIVE' check (status in ('INVITED','ACTIVE','SUSPENDED')),
  joined_at timestamptz,
  created_at timestamptz not null default now(),
  primary key (business_id, account_id),
  check ((status = 'ACTIVE' and joined_at is not null) or status <> 'ACTIVE')
);
create index if not exists business_members_account_idx
  on business_members(account_id, status, business_id);

create table if not exists accounting_periods (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete restrict,
  period_code text not null check (length(btrim(period_code)) between 1 and 40),
  starts_on date not null,
  ends_on date not null,
  status text not null default 'OPEN' check (status in ('OPEN','CLOSED')),
  closed_at timestamptz,
  closed_by uuid references accounts(id) on delete restrict,
  created_at timestamptz not null default now(),
  unique (business_id, id),
  unique (business_id, period_code),
  check (starts_on <= ends_on),
  check ((status = 'OPEN' and closed_at is null and closed_by is null)
      or (status = 'CLOSED' and closed_at is not null and closed_by is not null))
);
create index if not exists accounting_periods_date_idx
  on accounting_periods(business_id, starts_on, ends_on);

create table if not exists chart_of_accounts (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete restrict,
  account_code text not null check (length(btrim(account_code)) between 1 and 40),
  account_name text not null check (length(btrim(account_name)) between 1 and 160),
  account_type text not null check (account_type in ('ASSET','LIABILITY','EQUITY','INCOME','EXPENSE')),
  currency text not null check (currency ~ '^[A-Z]{3}$'),
  is_active boolean not null default true,
  is_system_account boolean not null default false,
  created_at timestamptz not null default now(),
  unique (business_id, id),
  unique (business_id, account_code),
  unique (business_id, id, currency)
);
create index if not exists chart_of_accounts_business_type_idx
  on chart_of_accounts(business_id, account_type, is_active);

create table if not exists journal_entries (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete restrict,
  period_id uuid not null,
  entry_number text not null check (length(btrim(entry_number)) between 1 and 64),
  entry_date date not null,
  currency text not null check (currency ~ '^[A-Z]{3}$'),
  description text not null check (length(btrim(description)) between 1 and 1000),
  source_type text,
  source_id text,
  reversal_of uuid,
  idempotency_key text not null check (length(btrim(idempotency_key)) between 1 and 200),
  payload_hash text not null check (payload_hash ~ '^[0-9a-f]{64}$'),
  status text not null default 'DRAFT' check (status in ('DRAFT','POSTED')),
  debit_total_minor bigint not null default 0 check (debit_total_minor >= 0),
  credit_total_minor bigint not null default 0 check (credit_total_minor >= 0),
  created_by uuid not null references accounts(id) on delete restrict,
  posted_by uuid references accounts(id) on delete restrict,
  posted_at timestamptz,
  created_at timestamptz not null default now(),
  unique (business_id, id),
  unique (business_id, entry_number),
  unique (business_id, idempotency_key),
  foreign key (business_id, period_id)
    references accounting_periods(business_id, id) on delete restrict,
  foreign key (business_id, reversal_of)
    references journal_entries(business_id, id) on delete restrict,
  check ((status = 'DRAFT' and posted_by is null and posted_at is null)
      or (status = 'POSTED' and posted_by is not null and posted_at is not null))
);
create unique index if not exists journal_entries_one_reversal_idx
  on journal_entries(business_id, reversal_of) where reversal_of is not null;
create index if not exists journal_entries_business_date_idx
  on journal_entries(business_id, currency, entry_date, status);

create table if not exists journal_lines (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null,
  journal_entry_id uuid not null,
  line_number integer not null check (line_number > 0),
  account_id uuid not null,
  currency text not null check (currency ~ '^[A-Z]{3}$'),
  debit_minor bigint not null default 0 check (debit_minor >= 0),
  credit_minor bigint not null default 0 check (credit_minor >= 0),
  narration text,
  created_at timestamptz not null default now(),
  foreign key (business_id, journal_entry_id)
    references journal_entries(business_id, id) on delete restrict,
  foreign key (business_id, account_id, currency)
    references chart_of_accounts(business_id, id, currency) on delete restrict,
  unique (journal_entry_id, line_number),
  check ((debit_minor > 0 and credit_minor = 0)
      or (credit_minor > 0 and debit_minor = 0))
);
create index if not exists journal_lines_entry_idx
  on journal_lines(business_id, journal_entry_id);
create index if not exists journal_lines_account_idx
  on journal_lines(business_id, account_id, currency);

create or replace function sri_vyaparos_guard_period_update()
returns trigger language plpgsql as $$
begin
  if old.status = 'CLOSED' and new.status <> 'CLOSED' then
    raise exception 'CLOSED_ACCOUNTING_PERIOD_IS_IMMUTABLE' using errcode = '23514';
  end if;
  if new.status = 'CLOSED' and old.status <> 'CLOSED' then
    if new.closed_at is null or new.closed_by is null then
      raise exception 'PERIOD_CLOSE_AUDIT_REQUIRED' using errcode = '23514';
    end if;
  end if;
  return new;
end;
$$;
drop trigger if exists sri_vyaparos_period_guard on accounting_periods;
create trigger sri_vyaparos_period_guard
before update on accounting_periods
for each row execute function sri_vyaparos_guard_period_update();

create or replace function sri_vyaparos_guard_journal_entry()
returns trigger language plpgsql as $$
declare
  period_state text;
  period_start date;
  period_end date;
  member_role text;
begin
  if tg_op = 'UPDATE' and old.status = 'POSTED' then
    raise exception 'POSTED_JOURNAL_IS_IMMUTABLE' using errcode = '55000';
  end if;
  if tg_op = 'DELETE' then
    if old.status = 'POSTED' then
      raise exception 'POSTED_JOURNAL_IS_IMMUTABLE' using errcode = '55000';
    end if;
    return old;
  end if;
  if new.status = 'POSTED' then
    if new.posted_by is null or new.posted_at is null then
      raise exception 'POSTING_AUDIT_REQUIRED' using errcode = '23514';
    end if;
    select status, starts_on, ends_on into period_state, period_start, period_end
      from accounting_periods
      where business_id = new.business_id and id = new.period_id
      for share;
    if not found or period_state <> 'OPEN'
       or new.entry_date < period_start or new.entry_date > period_end then
      raise exception 'ACCOUNTING_PERIOD_NOT_OPEN_OR_DATE_OUTSIDE_PERIOD' using errcode = '23514';
    end if;
    select role into member_role
      from business_members
      where business_id = new.business_id
        and account_id = new.posted_by
        and status = 'ACTIVE'
        and role in ('OWNER','ADMIN','BOOKKEEPER')
      for share;
    if not found then
      raise exception 'POSTING_ACTOR_NOT_AUTHORIZED_FOR_BUSINESS' using errcode = '42501';
    end if;
  end if;
  return new;
end;
$$;
drop trigger if exists sri_vyaparos_journal_entry_guard on journal_entries;
create trigger sri_vyaparos_journal_entry_guard
before insert or update or delete on journal_entries
for each row execute function sri_vyaparos_guard_journal_entry();

create or replace function sri_vyaparos_guard_journal_line()
returns trigger language plpgsql as $$
declare
  v_business_id uuid;
  v_entry_id uuid;
  v_status text;
  v_entry_currency text;
  v_account_active boolean;
begin
  if tg_op = 'DELETE' then
    v_business_id := old.business_id;
    v_entry_id := old.journal_entry_id;
  else
    v_business_id := new.business_id;
    v_entry_id := new.journal_entry_id;
  end if;
  select status, currency into v_status, v_entry_currency
    from journal_entries
    where business_id = v_business_id and id = v_entry_id
    for update;
  if v_status = 'POSTED' then
    raise exception 'POSTED_JOURNAL_LINES_ARE_IMMUTABLE' using errcode = '55000';
  end if;
  if tg_op = 'UPDATE' and
     (old.business_id <> new.business_id or old.journal_entry_id <> new.journal_entry_id) then
    select status into v_status
      from journal_entries
      where business_id = old.business_id and id = old.journal_entry_id
      for update;
    if v_status = 'POSTED' then
      raise exception 'POSTED_JOURNAL_LINES_ARE_IMMUTABLE' using errcode = '55000';
    end if;
  end if;
  if tg_op <> 'DELETE' then
    if new.currency <> v_entry_currency then
      raise exception 'JOURNAL_LINE_CURRENCY_MUST_MATCH_HEADER' using errcode = '23514';
    end if;
    select is_active into v_account_active
      from chart_of_accounts
      where business_id = new.business_id and id = new.account_id
      for share;
    if found and not v_account_active then
      raise exception 'POSTING_TO_INACTIVE_ACCOUNT' using errcode = '23514';
    end if;
    -- Unknown, cross-business or wrong-currency account references are rejected
    -- by the composite foreign key after this BEFORE trigger returns.
  end if;
  if tg_op = 'DELETE' then return old; end if;
  return new;
end;
$$;
drop trigger if exists sri_vyaparos_journal_line_guard on journal_lines;
create trigger sri_vyaparos_journal_line_guard
before insert or update or delete on journal_lines
for each row execute function sri_vyaparos_guard_journal_line();

create or replace function sri_vyaparos_check_posted_journal()
returns trigger language plpgsql as $$
declare
  v_business_id uuid;
  v_entry_id uuid;
  v_status text;
  v_debit_header bigint;
  v_credit_header bigint;
  v_debit_lines numeric;
  v_credit_lines numeric;
  v_line_count bigint;
  v_reversal_of uuid;
  v_currency text;
  v_original_currency text;
  v_original_status text;
begin
  if tg_table_name = 'journal_entries' then
    if tg_op = 'DELETE' then
      v_business_id := old.business_id; v_entry_id := old.id;
    else
      v_business_id := new.business_id; v_entry_id := new.id;
    end if;
  else
    if tg_op = 'DELETE' then
      v_business_id := old.business_id; v_entry_id := old.journal_entry_id;
    else
      v_business_id := new.business_id; v_entry_id := new.journal_entry_id;
    end if;
  end if;

  select status, debit_total_minor, credit_total_minor, reversal_of, currency
    into v_status, v_debit_header, v_credit_header, v_reversal_of, v_currency
    from journal_entries
    where business_id = v_business_id and id = v_entry_id;
  if not found or v_status <> 'POSTED' then return null; end if;

  select count(*), coalesce(sum(debit_minor), 0), coalesce(sum(credit_minor), 0)
    into v_line_count, v_debit_lines, v_credit_lines
    from journal_lines
    where business_id = v_business_id and journal_entry_id = v_entry_id;
  if v_line_count < 2 or v_debit_lines <= 0 or v_debit_lines <> v_credit_lines
     or v_debit_lines <> v_debit_header or v_credit_lines <> v_credit_header then
    raise exception 'POSTED_JOURNAL_MUST_HAVE_BALANCED_LINES_MATCHING_HEADER' using errcode = '23514';
  end if;

  if v_reversal_of is not null then
    select status, currency into v_original_status, v_original_currency
      from journal_entries
      where business_id = v_business_id and id = v_reversal_of;
    if not found or v_original_status <> 'POSTED' or v_original_currency <> v_currency then
      raise exception 'INVALID_POSTED_JOURNAL_REVERSAL_TARGET' using errcode = '23514';
    end if;
    if (select count(*) from journal_lines where business_id=v_business_id and journal_entry_id=v_entry_id)
       <> (select count(*) from journal_lines where business_id=v_business_id and journal_entry_id=v_reversal_of) then
      raise exception 'INVALID_REVERSAL_LINE_COUNT' using errcode = '23514';
    end if;
    if exists (
      select 1 from journal_lines r
      left join journal_lines o
        on o.business_id = r.business_id
       and o.journal_entry_id = v_reversal_of
       and o.line_number = r.line_number
      where r.business_id = v_business_id
        and r.journal_entry_id = v_entry_id
        and (o.id is null or r.account_id <> o.account_id
          or r.debit_minor <> o.credit_minor or r.credit_minor <> o.debit_minor)
    ) then
      raise exception 'INVALID_REVERSAL_LINES' using errcode = '23514';
    end if;
  end if;
  return null;
end;
$$;
drop trigger if exists sri_vyaparos_posted_journal_check_header on journal_entries;
create constraint trigger sri_vyaparos_posted_journal_check_header
after insert or update on journal_entries
deferrable initially deferred
for each row execute function sri_vyaparos_check_posted_journal();
drop trigger if exists sri_vyaparos_posted_journal_check_lines on journal_lines;
create constraint trigger sri_vyaparos_posted_journal_check_lines
after insert or update or delete on journal_lines
deferrable initially deferred
for each row execute function sri_vyaparos_check_posted_journal();

comment on table businesses is 'Tenant/business boundary for SRI VyaparOS; API authorization is still required.';
comment on table business_members is 'Business membership and role records; never infer membership from login alone.';
comment on table accounting_periods is 'Business-specific accounting date windows; CLOSED periods cannot be reopened by this schema.';
comment on table chart_of_accounts is 'Business-scoped chart of accounts with one currency per account.';
comment on table journal_entries is 'Append-only after POSTED; use a separate exact reversal journal, never edit posted history.';
comment on table journal_lines is 'Double-entry lines; deferred database checks require balanced posted totals.';
