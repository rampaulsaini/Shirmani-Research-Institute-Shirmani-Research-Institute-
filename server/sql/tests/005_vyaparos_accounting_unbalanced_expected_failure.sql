\set ON_ERROR_STOP on
begin;
insert into journal_entries(
 id,business_id,period_id,entry_number,entry_date,currency,description,
 idempotency_key,payload_hash,status,created_by
) values (
 '50000000-0000-4000-8000-000000000002',
 '20000000-0000-4000-8000-000000000001',
 '30000000-0000-4000-8000-000000000001',
 'JV-UNBALANCED','2026-12-31','INR','Expected failure: unbalanced journal',
 'test-idempotency-unbalanced',repeat('b',64),'DRAFT',
 '10000000-0000-4000-8000-000000000001'
);
insert into journal_lines(business_id,journal_entry_id,line_number,account_id,debit_minor,credit_minor)
values
 ('20000000-0000-4000-8000-000000000001','50000000-0000-4000-8000-000000000002',1,'40000000-0000-4000-8000-000000000001',10000,0),
 ('20000000-0000-4000-8000-000000000001','50000000-0000-4000-8000-000000000002',2,'40000000-0000-4000-8000-000000000002',0,9999);
update journal_entries
   set status='POSTED', posted_by='10000000-0000-4000-8000-000000000001', posted_at=now()
 where id='50000000-0000-4000-8000-000000000002';
commit;
