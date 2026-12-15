-- Fresh PostgreSQL migration contract checks.
-- This validates schema creation and safe replay, not production data or API behavior.
DO $$
DECLARE
  required_table text;
BEGIN
  FOREACH required_table IN ARRAY ARRAY[
    'accounts','profiles','posts','client_enquiries','self_interviews',
    'marketplace_listings','ai_tasks','reports','audit_events','transactions',
    'orders','follows','comments','reactions','notifications','media_assets',
    'ai_agents','ai_task_events','privacy_requests','verification_evidence',
    'course_enrollments','work_orders','disputes','verification_reviews',
    'paid_orders','yatharth_account_registry','yatharth_account_events',
    'yatharth_accounts'
  ]
  LOOP
    IF to_regclass('public.' || required_table) IS NULL THEN
      RAISE EXCEPTION 'Required table missing after migrations: %', required_table;
    END IF;
  END LOOP;

  IF to_regclass('public.yatharth_account_current_state') IS NULL THEN
    RAISE EXCEPTION 'Yatharth current-state view is missing';
  END IF;

  IF to_regclass('public.media_assets_owner_idx') IS NULL THEN
    RAISE EXCEPTION 'Migration 002 additive media owner index is missing';
  END IF;

  IF (SELECT count(*) FROM ai_agents) <> 4 THEN
    RAISE EXCEPTION 'Expected exactly four seeded AI agents';
  END IF;

  IF (SELECT count(*) FROM yatharth_account_registry
      WHERE account_number = 'YTH-0000000001' AND account_type = 'GENESIS') <> 1 THEN
    RAISE EXCEPTION 'Genesis identity registry row is missing or duplicated';
  END IF;

  IF (SELECT count(*) FROM yatharth_account_events
      WHERE account_number = 'YTH-0000000001' AND event_type = 'ACCOUNT_RESERVED') <> 1 THEN
    RAISE EXCEPTION 'Genesis reservation event is missing or duplicated';
  END IF;

  IF (SELECT count(*) FROM yatharth_accounts
      WHERE account_id = 'YTH-0000000001'
        AND status = 'RESERVED_PERMANENT'
        AND proof_hash = 'GENESIS-2026-11-06-001') <> 1 THEN
    RAISE EXCEPTION 'Legacy public verification reservation row is missing';
  END IF;

  IF NOT EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_schema='public' AND information_schema.columns.table_name='orders' AND column_name='customer_accepted_at'
  ) THEN
    RAISE EXCEPTION 'Delivery/acceptance migration columns are missing';
  END IF;
END;
$$;
