-- Canonicalize Yatharth public verification on the append-only identity registry.
-- Apply after migrations 004_yatharth_genesis_account_registry.sql and
-- 005_yatharth_public_verification.sql.
-- The legacy marker is retained only for compatibility; it is not cryptographic proof.

BEGIN;

DO $$
DECLARE
  public_relation_kind "char";
BEGIN
  IF to_regclass('public.yatharth_account_registry') IS NULL
     OR to_regclass('public.yatharth_account_events') IS NULL
     OR to_regclass('public.yatharth_account_current_state') IS NULL THEN
    RAISE EXCEPTION 'Canonical Yatharth registry is incomplete; refusing identity reconciliation';
  END IF;

  IF (
    SELECT count(*)
    FROM public.yatharth_account_registry
    WHERE account_type = 'GENESIS'
  ) <> 1 THEN
    RAISE EXCEPTION 'Expected exactly one Genesis identity before reconciliation';
  END IF;

  IF NOT EXISTS (
    SELECT 1
    FROM public.yatharth_account_registry
    WHERE account_number = 'YTH-0000000001'
      AND account_type = 'GENESIS'
      AND owner_label = 'Shirmani Founder Account'
      AND metadata->>'purpose' = 'Permanent platform identity reservation'
      AND metadata->>'not_a_wallet' = 'true'
      AND metadata->>'not_a_bank_account' = 'true'
      AND metadata->>'no_balance' = 'true'
      AND metadata->>'no_token_issued' = 'true'
      AND metadata->>'not_legal_tender' = 'true'
  ) THEN
    RAISE EXCEPTION 'Genesis identity row is missing or inconsistent; refusing reconciliation';
  END IF;

  IF (
    SELECT count(*)
    FROM public.yatharth_account_events
    WHERE account_number = 'YTH-0000000001'
      AND event_type = 'ACCOUNT_RESERVED'
      AND event_data->>'state' = 'RESERVED'
      AND event_data->>'funds' = 'NONE'
  ) <> 1 THEN
    RAISE EXCEPTION 'Genesis reservation event is missing, duplicated, or inconsistent';
  END IF;

  IF to_regclass('public.yatharth_accounts_legacy') IS NULL THEN
    SELECT c.relkind INTO public_relation_kind
    FROM pg_class c
    JOIN pg_namespace n ON n.oid = c.relnamespace
    WHERE n.nspname = 'public' AND c.relname = 'yatharth_accounts';

    IF public_relation_kind IS DISTINCT FROM 'r' THEN
      RAISE EXCEPTION 'Expected the legacy yatharth_accounts table before reconciliation';
    END IF;

    IF NOT EXISTS (
      SELECT 1
      FROM public.yatharth_accounts
      WHERE account_id = 'YTH-0000000001'
        AND status = 'RESERVED_PERMANENT'
        AND proof_hash = 'GENESIS-2026-11-06-001'
    ) THEN
      RAISE EXCEPTION 'Legacy public verification row is missing or inconsistent';
    END IF;

    IF EXISTS (
      SELECT 1
      FROM public.yatharth_accounts legacy
      LEFT JOIN public.yatharth_account_registry registry
        ON registry.account_number = legacy.account_id
      WHERE registry.account_number IS NULL
    ) THEN
      RAISE EXCEPTION 'Legacy verification contains an identity absent from the canonical registry';
    END IF;

    ALTER TABLE public.yatharth_accounts RENAME TO yatharth_accounts_legacy;
  END IF;

  IF EXISTS (
    SELECT 1
    FROM information_schema.columns
    WHERE table_schema = 'public'
      AND table_name = 'yatharth_accounts_legacy'
      AND column_name = 'proof_hash'
  ) THEN
    ALTER TABLE public.yatharth_accounts_legacy
      RENAME COLUMN proof_hash TO legacy_proof_marker;
  END IF;

  IF NOT EXISTS (
    SELECT 1
    FROM information_schema.columns
    WHERE table_schema = 'public'
      AND table_name = 'yatharth_accounts_legacy'
      AND column_name = 'legacy_proof_marker'
  ) THEN
    RAISE EXCEPTION 'Legacy marker column missing after identity-table preservation';
  END IF;

  IF NOT EXISTS (
    SELECT 1
    FROM public.yatharth_accounts_legacy
    WHERE account_id = 'YTH-0000000001'
      AND status = 'RESERVED_PERMANENT'
      AND legacy_proof_marker = 'GENESIS-2026-11-06-001'
  ) THEN
    RAISE EXCEPTION 'Preserved legacy Genesis marker is inconsistent';
  END IF;

  IF EXISTS (
    SELECT 1
    FROM public.yatharth_accounts_legacy legacy
    LEFT JOIN public.yatharth_account_registry registry
      ON registry.account_number = legacy.account_id
    WHERE registry.account_number IS NULL
  ) THEN
    RAISE EXCEPTION 'Preserved legacy table contains orphan identities';
  END IF;
END;
$$;

CREATE UNIQUE INDEX IF NOT EXISTS yatharth_one_account_reserved_event_idx
  ON public.yatharth_account_events(account_number)
  WHERE event_type = 'ACCOUNT_RESERVED';

COMMENT ON TABLE public.yatharth_accounts_legacy IS
  'Preserved compatibility snapshot from the former public verification table. Canonical identity state is yatharth_account_registry plus yatharth_account_events.';
COMMENT ON COLUMN public.yatharth_accounts_legacy.legacy_proof_marker IS
  'Legacy fixed database marker only; not a cryptographic hash, signature, wallet-ownership proof, token proof, or proof of funds.';

CREATE OR REPLACE VIEW public.yatharth_accounts AS
SELECT
  current_state.account_number AS account_id,
  current_state.created_at,
  CASE current_state.latest_event
    WHEN 'ACCOUNT_RESERVED' THEN 'RESERVED_PERMANENT'
    WHEN 'ACCOUNT_ACTIVATED' THEN 'ACTIVE'
    WHEN 'WALLET_BOUND' THEN 'WALLET_BOUND'
    WHEN 'ACCOUNT_SUSPENDED' THEN 'SUSPENDED'
    WHEN 'ACCOUNT_REVIEWED' THEN 'REVIEWED'
    ELSE current_state.latest_event
  END AS status,
  legacy.legacy_proof_marker AS proof_hash,
  current_state.latest_event
FROM public.yatharth_account_current_state current_state
LEFT JOIN public.yatharth_accounts_legacy legacy
  ON legacy.account_id = current_state.account_number;

COMMENT ON VIEW public.yatharth_accounts IS
  'Read-only compatibility view. Canonical identity and lifecycle state come from yatharth_account_registry and yatharth_account_events; proof_hash is a legacy marker only.';

COMMIT;
