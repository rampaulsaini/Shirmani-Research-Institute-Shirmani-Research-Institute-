DO $$
DECLARE
  required_tables text[] := ARRAY[
    'accounts', 'profiles', 'posts', 'client_enquiries', 'self_interviews',
    'marketplace_listings', 'ai_tasks', 'reports', 'audit_events', 'transactions',
    'orders', 'follows', 'comments', 'reactions', 'notifications', 'media_assets',
    'ai_agents', 'ai_task_events', 'privacy_requests', 'verification_evidence',
    'course_enrollments', 'work_orders', 'disputes', 'verification_reviews',
    'paid_orders', 'yatharth_account_registry', 'yatharth_account_events', 'yatharth_accounts'
  ];
  missing_tables text[];
BEGIN
  SELECT array_agg(t.table_name ORDER BY t.table_name)
    INTO missing_tables
  FROM unnest(required_tables) AS t(table_name)
  WHERE to_regclass(format('public.%I', t.table_name)) IS NULL;

  IF missing_tables IS NOT NULL THEN
    RAISE EXCEPTION 'Required schema tables are missing: %', missing_tables;
  END IF;

  IF to_regclass('public.yatharth_account_current_state') IS NULL THEN
    RAISE EXCEPTION 'Yatharth current-state view is missing';
  END IF;

  IF (SELECT relkind FROM pg_class WHERE oid = to_regclass('public.yatharth_accounts')) <> 'v' THEN
    RAISE EXCEPTION 'Public Yatharth compatibility relation must be a view';
  END IF;

  IF (SELECT relkind FROM pg_class WHERE oid = to_regclass('public.yatharth_accounts_legacy')) <> 'r' THEN
    RAISE EXCEPTION 'Preserved Yatharth legacy evidence must remain in its archive table';
  END IF;

  IF to_regclass('public.yatharth_one_account_reserved_event_idx') IS NULL THEN
    RAISE EXCEPTION 'Unique Genesis reservation-event index is missing';
  END IF;

  IF NOT EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_schema = 'public' AND table_name = 'orders'
      AND column_name = 'delivery_reference'
  ) OR NOT EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_schema = 'public' AND table_name = 'orders'
      AND column_name = 'customer_acceptance_reference'
  ) THEN
    RAISE EXCEPTION 'Delivery/acceptance evidence columns are missing';
  END IF;

  IF (SELECT count(*) FROM yatharth_account_registry
      WHERE account_number = 'YTH-0000000001' AND account_type = 'GENESIS') <> 1 THEN
    RAISE EXCEPTION 'Expected exactly one canonical Genesis identity row';
  END IF;

  IF (SELECT count(*) FROM yatharth_account_events
      WHERE account_number = 'YTH-0000000001' AND event_type = 'ACCOUNT_RESERVED') <> 1 THEN
    RAISE EXCEPTION 'Expected exactly one Genesis reservation event';
  END IF;

  IF NOT EXISTS (
    SELECT 1 FROM yatharth_accounts
    WHERE account_id = 'YTH-0000000001'
      AND status = 'RESERVED_PERMANENT'
      AND latest_event = 'ACCOUNT_RESERVED'
  ) THEN
    RAISE EXCEPTION 'Canonical public verification view is missing the Genesis reservation state';
  END IF;

  IF NOT EXISTS (
    SELECT 1 FROM yatharth_accounts_legacy
    WHERE account_id = 'YTH-0000000001'
      AND status = 'RESERVED_PERMANENT'
      AND legacy_proof_marker = 'GENESIS-2026-11-06-001'
  ) THEN
    RAISE EXCEPTION 'Preserved legacy marker record is missing or inconsistent';
  END IF;
END;
$$;

SELECT 'SRI PostgreSQL schema assertions passed' AS result;

DO $$
BEGIN
  BEGIN
    INSERT INTO public.yatharth_account_events(account_number, event_type, event_data)
    VALUES (
      'YTH-0000000001',
      'ACCOUNT_RESERVED',
      '{"state":"RESERVED","funds":"NONE"}'::jsonb
    );
    RAISE EXCEPTION 'Duplicate ACCOUNT_RESERVED event was unexpectedly accepted';
  EXCEPTION
    WHEN unique_violation THEN
      NULL;
  END;
END;
$$;

SELECT 'SRI PostgreSQL identity reconciliation assertions passed' AS result;
