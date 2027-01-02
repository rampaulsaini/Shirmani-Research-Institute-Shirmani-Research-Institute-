\set ON_ERROR_STOP on
begin;
insert into accounts(id,email,password_hash) values
 ('10000000-0000-4000-8000-000000000001','owner-a@test.invalid','test-hash'),
 ('10000000-0000-4000-8000-000000000002','viewer-a@test.invalid','test-hash'),
 ('20000000-0000-4000-8000-000000000001','owner-b@test.invalid','test-hash');
do $$
declare
  b1 uuid; b2 uuid; p1 uuid; p2 uuid;
  cash1 uuid; income1 uuid; cash2 uuid;
  entry1 uuid; reversal1 uuid; bad_entry uuid;
begin
  insert into businesses(legal_name,display_name,base_currency,created_by)
    values ('Test Business A','A','INR','10000000-0000-4000-8000-000000000001')
    returning id into b1;
  insert into businesses(legal_name,display_name,base_currency,created_by)
    values ('Test Business B','B','INR','20000000-0000-4000-8000-000000000001')
    returning id into b2;

  insert into business_members(business_id,account_id,role,status,joined_at) values
    (b1,'10000000-0000-4000-8000-000000000001','OWNER','ACTIVE',now()),
    (b1,'10000000-0000-4000-8000-000000000002','VIEWER','ACTIVE',now()),
    (b2,'20000000-0000-4000-8000-000000000001','OWNER','ACTIVE',now());

  insert into accounting_periods(business_id,period_code,starts_on,ends_on)
    values (b1,'FY27','2026-04-01','2027-03-31') returning id into p1;
  insert into accounting_periods(business_id,period_code,starts_on,ends_on)
    values (b2,'FY27','2026-04-01','2027-03-31') returning id into p2;

  insert into chart_of_accounts(business_id,account_code,account_name,account_type,currency)
    values (b1,'1000','Cash','ASSET','INR') returning id into cash1;
  insert into chart_of_accounts(business_id,account_code,account_name,account_type,currency)
    values (b1,'4000','Sales','INCOME','INR') returning id into income1;
  insert into chart_of_accounts(business_id,account_code,account_name,account_type,currency)
    values (b2,'1000','Cash B','ASSET','INR') returning id into cash2;

  -- Balanced journal posts; deferred database assertion is forced before continuing.
  insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
    idempotency_key,payload_hash,status,debit_total_minor,credit_total_minor,created_by)
  values (b1,p1,'JV-001','2026-12-31','INR','Test sale','idem-001',repeat('a',64),'DRAFT',10000,10000,
    '10000000-0000-4000-8000-000000000001') returning id into entry1;
  insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
  values (b1,entry1,1,cash1,'INR',10000,0),(b1,entry1,2,income1,'INR',0,10000);
  update journal_entries set status='POSTED',posted_by='10000000-0000-4000-8000-000000000001',posted_at=now()
    where business_id=b1 and id=entry1;
  set constraints all immediate;
  set constraints all deferred;

  -- One exact reversal is accepted; database uniqueness prevents a second reversal.
  insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
    reversal_of,idempotency_key,payload_hash,status,debit_total_minor,credit_total_minor,created_by)
  values (b1,p1,'JV-002','2026-12-31','INR','Reverse sale',entry1,'idem-002',repeat('b',64),'DRAFT',10000,10000,
    '10000000-0000-4000-8000-000000000001') returning id into reversal1;
  insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
  values (b1,reversal1,1,cash1,'INR',0,10000),(b1,reversal1,2,income1,'INR',10000,0);
  update journal_entries set status='POSTED',posted_by='10000000-0000-4000-8000-000000000001',posted_at=now()
    where business_id=b1 and id=reversal1;
  set constraints all immediate;
  set constraints all deferred;

  -- An unbalanced journal must fail at the deferred posting boundary.
  begin
    insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
      idempotency_key,payload_hash,status,debit_total_minor,credit_total_minor,created_by)
    values (b1,p1,'JV-BAD','2026-12-31','INR','Unbalanced','idem-bad',repeat('c',64),'DRAFT',10000,10000,
      '10000000-0000-4000-8000-000000000001') returning id into bad_entry;
    insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
      values (b1,bad_entry,1,cash1,'INR',10000,0),(b1,bad_entry,2,income1,'INR',0,9900);
    update journal_entries set status='POSTED',posted_by='10000000-0000-4000-8000-000000000001',posted_at=now()
      where id=bad_entry;
    set constraints all immediate;
    raise exception 'UNBALANCED_POST_WAS_ACCEPTED';
  exception when check_violation then
    null;
  end;
  set constraints all deferred;

  -- A viewer cannot post even when they are a member of the business.
  begin
    insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
      idempotency_key,payload_hash,status,debit_total_minor,credit_total_minor,created_by)
    values (b1,p1,'JV-VIEW','2026-12-31','INR','Viewer attempt','idem-view',repeat('d',64),'DRAFT',10000,10000,
      '10000000-0000-4000-8000-000000000002') returning id into bad_entry;
    insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
      values (b1,bad_entry,1,cash1,'INR',10000,0),(b1,bad_entry,2,income1,'INR',0,10000);
    update journal_entries set status='POSTED',posted_by='10000000-0000-4000-8000-000000000002',posted_at=now()
      where id=bad_entry;
    raise exception 'VIEWER_POST_WAS_ACCEPTED';
  exception when insufficient_privilege then
    null;
  end;

  -- A line cannot use another business's account.
  begin
    insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
      idempotency_key,payload_hash,status,created_by)
    values (b1,p1,'JV-CROSS','2026-12-31','INR','Cross-tenant attempt','idem-cross',repeat('e',64),'DRAFT',
      '10000000-0000-4000-8000-000000000001') returning id into bad_entry;
    insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
      values (b1,bad_entry,1,cash2,'INR',10000,0);
    raise exception 'CROSS_BUSINESS_ACCOUNT_WAS_ACCEPTED';
  exception when foreign_key_violation then
    null;
  end;

  -- Journal lines must use the journal header currency.
  begin
    insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
      idempotency_key,payload_hash,status,created_by)
    values (b1,p1,'JV-CURRENCY','2026-12-31','INR','Currency mismatch','idem-currency',repeat('1',64),'DRAFT',
      '10000000-0000-4000-8000-000000000001') returning id into bad_entry;
    insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
      values (b1,bad_entry,1,cash1,'USD',10000,0);
    raise exception 'CROSS_CURRENCY_LINE_WAS_ACCEPTED';
  exception when check_violation then
    null;
  end;

  -- Inactive accounts cannot receive new journal lines.
  update chart_of_accounts set is_active=false where id=cash1;
  begin
    insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
      idempotency_key,payload_hash,status,created_by)
    values (b1,p1,'JV-INACTIVE','2026-12-31','INR','Inactive account attempt','idem-inactive',repeat('2',64),'DRAFT',
      '10000000-0000-4000-8000-000000000001') returning id into bad_entry;
    insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
      values (b1,bad_entry,1,cash1,'INR',10000,0);
    raise exception 'INACTIVE_ACCOUNT_POST_WAS_ACCEPTED';
  exception when check_violation then
    null;
  end;
  update chart_of_accounts set is_active=true where id=cash1;

  -- A closed period rejects new postings.
  update accounting_periods set status='CLOSED',closed_at=now(),
    closed_by='10000000-0000-4000-8000-000000000001' where id=p1;
  begin
    insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,
      idempotency_key,payload_hash,status,debit_total_minor,credit_total_minor,created_by)
    values (b1,p1,'JV-CLOSED','2026-12-31','INR','Closed period attempt','idem-closed',repeat('f',64),'DRAFT',10000,10000,
      '10000000-0000-4000-8000-000000000001') returning id into bad_entry;
    insert into journal_lines(business_id,journal_entry_id,line_number,account_id,currency,debit_minor,credit_minor)
      values (b1,bad_entry,1,cash1,'INR',10000,0),(b1,bad_entry,2,income1,'INR',0,10000);
    update journal_entries set status='POSTED',posted_by='10000000-0000-4000-8000-000000000001',posted_at=now()
      where id=bad_entry;
    raise exception 'CLOSED_PERIOD_POST_WAS_ACCEPTED';
  exception when check_violation then
    null;
  end;

  -- Posted headers and their lines are immutable.
  begin
    update journal_entries set description='tampered' where id=entry1;
    raise exception 'POSTED_HEADER_MUTATION_WAS_ACCEPTED';
  exception when object_not_in_prerequisite_state then
    null;
  end;
  begin
    update journal_lines set narration='tampered' where journal_entry_id=entry1 and line_number=1;
    raise exception 'POSTED_LINE_MUTATION_WAS_ACCEPTED';
  exception when object_not_in_prerequisite_state then
    null;
  end;

  raise notice 'PASS: tenant composite FKs, membership role, currency match, active accounts, balanced posting, deferred totals, exact reversal, closed period and posted immutability';
end;
$$;
commit;
