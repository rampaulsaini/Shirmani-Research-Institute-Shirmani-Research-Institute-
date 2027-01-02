\set ON_ERROR_STOP on
begin;

insert into accounts(id,email,password_hash)
values
 ('10000000-0000-4000-8000-000000000001','vyaparos-owner@example.invalid','test-only-hash'),
 ('10000000-0000-4000-8000-000000000002','vyaparos-other@example.invalid','test-only-hash');

insert into businesses(id,display_name,base_currency,created_by)
values ('20000000-0000-4000-8000-000000000001','SRI Test Business','INR','10000000-0000-4000-8000-000000000001');

insert into accounting_periods(id,business_id,period_name,start_date,end_date,created_by)
values ('30000000-0000-4000-8000-000000000001','20000000-0000-4000-8000-000000000001','FY 2026-27','2026-04-01','2027-03-31','10000000-0000-4000-8000-000000000001');

insert into accounting_accounts(id,business_id,account_code,account_name,account_type)
values
 ('40000000-0000-4000-8000-000000000001','20000000-0000-4000-8000-000000000001','1000','Cash','ASSET'),
 ('40000000-0000-4000-8000-000000000002','20000000-0000-4000-8000-000000000001','4000','Service Income','INCOME');

insert into journal_entries(
 id,business_id,period_id,entry_number,entry_date,currency,description,
 idempotency_key,payload_hash,status,created_by
) values (
 '50000000-0000-4000-8000-000000000001',
 '20000000-0000-4000-8000-000000000001',
 '30000000-0000-4000-8000-000000000001',
 'JV-0001','2026-12-31','INR','Synthetic balanced journal',
 'test-idempotency-0001',repeat('a',64),'DRAFT',
 '10000000-0000-4000-8000-000000000001'
);

insert into journal_lines(business_id,journal_entry_id,line_number,account_id,debit_minor,credit_minor)
values
 ('20000000-0000-4000-8000-000000000001','50000000-0000-4000-8000-000000000001',1,'40000000-0000-4000-8000-000000000001',10000,0),
 ('20000000-0000-4000-8000-000000000001','50000000-0000-4000-8000-000000000001',2,'40000000-0000-4000-8000-000000000002',0,10000);

update journal_entries
   set status='POSTED', posted_by='10000000-0000-4000-8000-000000000001', posted_at=now()
 where id='50000000-0000-4000-8000-000000000001';

commit;

do $$
begin
  if not exists (
    select 1 from business_memberships
     where business_id='20000000-0000-4000-8000-000000000001'
       and account_id='10000000-0000-4000-8000-000000000001'
       and role='OWNER' and status='ACTIVE'
  ) then raise exception 'OWNER_MEMBERSHIP_NOT_CREATED'; end if;

  if (select count(*) from journal_lines
       where journal_entry_id='50000000-0000-4000-8000-000000000001') <> 2 then
    raise exception 'JOURNAL_LINE_COUNT_MISMATCH';
  end if;

  if (select sum(debit_minor) from journal_lines
       where journal_entry_id='50000000-0000-4000-8000-000000000001') <>
     (select sum(credit_minor) from journal_lines
       where journal_entry_id='50000000-0000-4000-8000-000000000001') then
    raise exception 'JOURNAL_TOTALS_UNBALANCED';
  end if;
end;
$$;

select 'PASS: business owner membership, tenant-scoped accounts, atomic balanced journal post' as result;
