-- SRI VyaparOS accounting core v1.
-- Review-only migration. Apply only after explicit owner approval and target/history reconciliation.
-- Requires platform baseline tables: accounts.
-- No tax/GST/statutory compliance is implied by this schema.

create table if not exists businesses (
  id uuid primary key default gen_random_uuid(),
  display_name text not null check (length(btrim(display_name)) between 1 and 160),
  legal_name text,
  base_currency char(3) not null check (base_currency ~ '^[A-Z]{3}$'),
  timezone text not null default 'Asia/Kolkata',
  status text not null default 'ACTIVE' check (status in ('ACTIVE','ARCHIVED')),
  created_by uuid not null references accounts(id) on delete restrict,
  created_at timestamptz not null default now(),
  unique (id, created_by)
);

create table if not exists business_memberships (
  business_id uuid not null references businesses(id) on delete restrict,
  account_id uuid not null references accounts(id) on delete restrict,
  role text not null check (role in ('OWNER','ADMIN','BOOKKEEPER','VIEWER')),
  status text not null default 'ACTIVE' check (status in ('ACTIVE','SUSPENDED','REMOVED')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  primary key (business_id, account_id)
);

create index if not exists business_memberships_account_idx
  on business_memberships(account_id, status, business_id);

create or replace function sri_vyaparos_add_business_owner()
returns trigger language plpgsql as $$
begin
  insert into business_memberships(business_id, account_id, role, status)
  values (new.id, new.created_by, 'OWNER', 'ACTIVE')
  on conflict (business_id, account_id) do nothing;
  return new;
end;
$$;

drop trigger if exists businesses_add_owner on businesses;
create trigger businesses_add_owner
after insert on businesses
for each row execute function sri_vyaparos_add_business_owner();

create table if not exists accounting_periods (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete restrict,
  period_name text not null check (length(btrim(period_name)) between 1 and 80),
  start_date date not null,
  end_date date not null,
  status text not null default 'OPEN' check (status in ('OPEN','CLOSED')),
  created_by uuid not null references accounts(id) on delete restrict,
  created_at timestamptz not null default now(),
  check (start_date <= end_date),
  unique (business_id, id),
  unique (business_id, period_name)
);

create index if not exists accounting_periods_business_dates_idx
  on accounting_periods(business_id, start_date, end_date);

create table if not exists accounting_accounts (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete restrict,
  account_code text not null check (length(btrim(account_code)) between 1 and 32),
  account_name text not null check (length(btrim(account_name)) between 1 and 160),
  account_type text not null check (account_type in ('ASSET','LIABILITY','EQUITY','INCOME','EXPENSE')),
  is_active boolean not null default true,
  created_at timestamptz not null default now(),
  unique (business_id, id),
  unique (business_id, account_code)
);

create index if not exists accounting_accounts_business_type_idx
  on accounting_accounts(business_id, account_type, is_active);

create table if not exists journal_entries (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete restrict,
  period_id uuid not null,
  entry_number text not null check (length(btrim(entry_number)) between 1 and 64),
  entry_date date not null,
  currency char(3) not null check (currency ~ '^[A-Z]{3}$'),
  description text not null check (length(btrim(description)) between 1 and 1000),
  source_type text,
  source_id text,
  reversal_of uuid,
  idempotency_key text not null check (length(btrim(idempotency_key)) between 1 and 200),
  payload_hash char(64) not null check (payload_hash ~ '^[0-9a-f]{64}$'),
  status text not null default 'DRAFT' check (status in ('DRAFT','POSTED')),
  created_by uuid not null references accounts(id) on delete restrict,
  posted_by uuid references accounts(id) on delete restrict,
  created_at timestamptz not null default now(),
  posted_at timestamptz,
  check ((status = 'DRAFT' and posted_by is null and posted_at is null)
      or (status = 'POSTED' and posted_by is not null and posted_at is not null)),
  foreign key (business_id, period_id) references accounting_periods(business_id, id) on delete restrict,
  foreign key (business_id, reversal_of) references journal_entries(business_id, id) on delete restrict,
  unique (business_id, id),
  unique (business_id, entry_number),
  unique (business_id, idempotency_key)
);

create unique index if not exists journal_entries_one_reversal_per_original_idx
  on journal_entries(business_id, reversal_of) where reversal_of is not null;

create index if not exists journal_entries_business_date_idx
  on journal_entries(business_id, currency, entry_date, status);

create table if not exists journal_lines (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null,
  journal_entry_id uuid not null,
  line_number integer not null check (line_number > 0),
  account_id uuid not null,
  debit_minor bigint not null default 0 check (debit_minor >= 0),
  credit_minor bigint not null default 0 check (credit_minor >= 0),
  narration text,
  created_at timestamptz not null default now(),
  check ((debit_minor > 0 and credit_minor = 0) or (credit_minor > 0 and debit_minor = 0)),
  foreign key (business_id, journal_entry_id) references journal_entries(business_id, id) on delete restrict,
  foreign key (business_id, account_id) references accounting_accounts(business_id, id) on delete restrict,
  unique (business_id, journal_entry_id, line_number)
);

create index if not exists journal_lines_business_account_idx
  on journal_lines(business_id, account_id, journal_entry_id);

create or replace function sri_vyaparos_guard_posted_journal()
returns trigger language plpgsql as $$
begin
  if tg_table_name = 'journal_entries' then
    if tg_op = 'DELETE' then
      if old.status = 'POSTED' then
        raise exception 'POSTED_JOURNAL_IMMUTABLE';
      end if;
      return old;
    end if;
    if old.status = 'POSTED' then
      raise exception 'POSTED_JOURNAL_IMMUTABLE';
    end if;
    if new.status = 'POSTED' and old.status <> 'DRAFT' then
      raise exception 'INVALID_JOURNAL_STATE_TRANSITION';
    end if;
    return new;
  end if;

  if tg_op = 'DELETE' then
    if exists (select 1 from journal_entries e
               where e.business_id = old.business_id and e.id = old.journal_entry_id and e.status = 'POSTED') then
      raise exception 'POSTED_JOURNAL_LINES_IMMUTABLE';
    end if;
    return old;
  end if;

  if exists (select 1 from journal_entries e
             where e.business_id = new.business_id and e.id = new.journal_entry_id and e.status = 'POSTED')
     or (tg_op = 'UPDATE' and exists (
       select 1 from journal_entries e
        where e.business_id = old.business_id and e.id = old.journal_entry_id and e.status = 'POSTED'
     )) then
    raise exception 'POSTED_JOURNAL_LINES_IMMUTABLE';
  end if;
  return new;
end;
$$;

drop trigger if exists journal_entries_guard_posted on journal_entries;
create trigger journal_entries_guard_posted
before update or delete on journal_entries
for each row execute function sri_vyaparos_guard_posted_journal();

drop trigger if exists journal_lines_guard_posted on journal_lines;
create trigger journal_lines_guard_posted
before insert or update or delete on journal_lines
for each row execute function sri_vyaparos_guard_posted_journal();

create or replace function sri_vyaparos_assert_posted_journal_balanced()
returns trigger language plpgsql as $$
declare
  v_business_id uuid;
  v_entry_id uuid;
  v_status text;
  v_period_id uuid;
  v_entry_date date;
  v_period_start date;
  v_period_end date;
  v_period_status text;
  v_line_count bigint;
  v_debits numeric;
  v_credits numeric;
  v_posted_by uuid;
begin
  if tg_table_name = 'journal_entries' then
    if tg_op = 'DELETE' then
      v_business_id := old.business_id;
      v_entry_id := old.id;
    else
      v_business_id := new.business_id;
      v_entry_id := new.id;
    end if;
  else
    if tg_op = 'DELETE' then
      v_business_id := old.business_id;
      v_entry_id := old.journal_entry_id;
    else
      v_business_id := new.business_id;
      v_entry_id := new.journal_entry_id;
    end if;
  end if;

  select e.status, e.period_id, e.entry_date, e.posted_by
    into v_status, v_period_id, v_entry_date, v_posted_by
    from journal_entries e
   where e.business_id = v_business_id and e.id = v_entry_id;

  if not found or v_status <> 'POSTED' then
    return null;
  end if;

  select p.start_date, p.end_date, p.status
    into v_period_start, v_period_end, v_period_status
    from accounting_periods p
   where p.business_id = v_business_id and p.id = v_period_id;

  if not found or v_period_status <> 'OPEN'
     or v_entry_date < v_period_start or v_entry_date > v_period_end then
    raise exception 'JOURNAL_PERIOD_NOT_OPEN_OR_DATE_OUTSIDE_PERIOD';
  end if;

  if not exists (
    select 1 from business_memberships m
     where m.business_id = v_business_id
       and m.account_id = v_posted_by
       and m.status = 'ACTIVE'
       and m.role in ('OWNER','ADMIN','BOOKKEEPER')
  ) then
    raise exception 'JOURNAL_POSTER_NOT_AUTHORIZED';
  end if;

  select count(*), coalesce(sum(l.debit_minor),0), coalesce(sum(l.credit_minor),0)
    into v_line_count, v_debits, v_credits
    from journal_lines l
   where l.business_id = v_business_id and l.journal_entry_id = v_entry_id;

  if v_line_count < 2 or v_debits <= 0 or v_debits <> v_credits then
    raise exception 'POSTED_JOURNAL_NOT_BALANCED';
  end if;

  if exists (
    select 1 from journal_lines l
    join accounting_accounts a
      on a.business_id = l.business_id and a.id = l.account_id
   where l.business_id = v_business_id and l.journal_entry_id = v_entry_id
     and a.is_active = false
  ) then
    raise exception 'POSTED_JOURNAL_USES_INACTIVE_ACCOUNT';
  end if;

  return null;
end;
$$;

drop trigger if exists journal_entries_deferred_balance on journal_entries;
create constraint trigger journal_entries_deferred_balance
after insert or update on journal_entries
deferrable initially deferred
for each row execute function sri_vyaparos_assert_posted_journal_balanced();

drop trigger if exists journal_lines_deferred_balance on journal_lines;
create constraint trigger journal_lines_deferred_balance
after insert or update or delete on journal_lines
deferrable initially deferred
for each row execute function sri_vyaparos_assert_posted_journal_balanced();

comment on table businesses is 'Tenant boundary for SRI VyaparOS accounting data.';
comment on table business_memberships is 'Business-scoped membership roles; API must check active membership on every request.';
comment on table accounting_periods is 'Open/closed accounting periods. Posting is accepted only in an open period.';
comment on table accounting_accounts is 'Business-scoped chart of accounts; account codes are unique within each business.';
comment on table journal_entries is 'Append-only after POSTED. Insert DRAFT, add lines, then transition to POSTED inside one database transaction.';
comment on table journal_lines is 'Double-entry journal lines, stored as integer minor currency units and immutable after parent is POSTED.';
