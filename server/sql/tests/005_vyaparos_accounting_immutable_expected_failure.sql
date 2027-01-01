\set ON_ERROR_STOP on
update journal_entries
   set description='Tampered after posting'
 where id='50000000-0000-4000-8000-000000000001';
