import { createHash } from "node:crypto";
import { normalizeCurrencyCode } from "../accounting/currency-code.js";

const POST_ROLES = new Set(["OWNER", "ADMIN", "BOOKKEEPER"]);
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;

function fail(code) {
  const error = new Error(code);
  error.code = code;
  throw error;
}

function text(value, code, max) {
  if (typeof value !== "string" || !value.trim() || value.trim().length > max) fail(code);
  return value.trim();
}

function uuid(value, code) {
  if (typeof value !== "string" || !UUID.test(value)) fail(code);
  return value.toLowerCase();
}

function isoDate(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const [year, month, day] = value.split("-").map(Number);
  const date = new Date(Date.UTC(year, month - 1, day));
  return date.getUTCFullYear() === year && date.getUTCMonth() === month - 1 && date.getUTCDate() === day;
}

function normalizeInput(businessId, accountId, input = {}) {
  if (!input || typeof input !== "object" || Array.isArray(input)) fail("INVALID_JOURNAL_INPUT");
  const currency = (() => {
    try { return normalizeCurrencyCode(input.currency); }
    catch { return fail("INVALID_JOURNAL_CURRENCY"); }
  })();
  const entryDate = input.entry_date;
  if (!isoDate(entryDate)) fail("INVALID_JOURNAL_DATE");
  const periodId = uuid(input.period_id, "INVALID_ACCOUNTING_PERIOD_ID");
  const entryNumber = text(input.entry_number, "INVALID_ENTRY_NUMBER", 64);
  const description = text(input.description, "INVALID_JOURNAL_DESCRIPTION", 1000);
  const idempotencyKey = text(input.idempotency_key, "INVALID_IDEMPOTENCY_KEY", 200);
  const sourceType = input.source_type == null ? null : text(input.source_type, "INVALID_SOURCE_TYPE", 80);
  const sourceId = input.source_id == null ? null : text(input.source_id, "INVALID_SOURCE_ID", 200);
  const reversalOf = input.reversal_of == null ? null : uuid(input.reversal_of, "INVALID_REVERSAL_TARGET");
  if (!Array.isArray(input.lines) || input.lines.length < 2 || input.lines.length > 500) fail("INVALID_JOURNAL_LINES");

  let debitTotal = 0;
  let creditTotal = 0;
  const lines = input.lines.map((line, index) => {
    if (!line || typeof line !== "object" || Array.isArray(line)) fail("INVALID_JOURNAL_LINE");
    const accountId = uuid(line.account_id, "INVALID_JOURNAL_ACCOUNT_ID");
    const debitMinor = line?.debit_minor;
    const creditMinor = line?.credit_minor;
    if (!Number.isSafeInteger(debitMinor) || debitMinor < 0 ||
        !Number.isSafeInteger(creditMinor) || creditMinor < 0 ||
        ((debitMinor > 0) === (creditMinor > 0))) fail("INVALID_JOURNAL_LINE_AMOUNT");
    debitTotal += debitMinor;
    creditTotal += creditMinor;
    if (!Number.isSafeInteger(debitTotal) || !Number.isSafeInteger(creditTotal)) fail("JOURNAL_AMOUNT_OVERFLOW");
    const narration = line.narration == null ? null : text(line.narration, "INVALID_JOURNAL_NARRATION", 500);
    return { accountId, lineNumber: index + 1, debitMinor, creditMinor, narration };
  });
  if (debitTotal <= 0 || debitTotal !== creditTotal) fail("UNBALANCED_JOURNAL");

  const payload = {
    businessId, currency, periodId, entryDate, entryNumber, description,
    sourceType, sourceId, reversalOf,
    lines: lines.map(({ accountId, debitMinor, creditMinor, narration }) =>
      ({ accountId, debitMinor, creditMinor, narration }))
  };
  const payloadHash = createHash("sha256").update(JSON.stringify(payload)).digest("hex");
  return {
    businessId, accountId, currency, periodId, entryDate, entryNumber, description,
    idempotencyKey, sourceType, sourceId, reversalOf, lines, debitTotal, creditTotal,
    payloadHash
  };
}

async function findExisting(client, businessId, idempotencyKey) {
  const { rows } = await client.query(
    "select id,business_id,period_id,entry_number,entry_date,currency,description,source_type,source_id,reversal_of,idempotency_key,payload_hash,status,created_by,posted_by,created_at,posted_at from journal_entries where business_id=$1 and idempotency_key=$2",
    [businessId, idempotencyKey]
  );
  return rows[0] || null;
}

async function loadLines(client, businessId, entryId) {
  const { rows } = await client.query(
    "select line_number,account_id,debit_minor,credit_minor,narration from journal_lines where business_id=$1 and journal_entry_id=$2 order by line_number asc",
    [businessId, entryId]
  );
  return rows;
}

async function existingResult(client, row, payloadHash) {
  if (row.payload_hash !== payloadHash) fail("IDEMPOTENCY_CONFLICT");
  if (row.status !== "POSTED") fail("IDEMPOTENCY_INCOMPLETE_RECORD");
  return { entry: { ...row, lines: await loadLines(client, row.business_id, row.id) }, duplicate: true };
}

export async function postJournal(pool, businessIdValue, accountIdValue, input) {
  const businessId = uuid(businessIdValue, "INVALID_BUSINESS_ID");
  const accountId = uuid(accountIdValue, "INVALID_ACCOUNT_ID");
  const value = normalizeInput(businessId, accountId, input);
  const client = await pool.connect();

  try {
    await client.query("begin");

    const membership = await client.query(
      "select role from business_memberships where business_id=$1 and account_id=$2 and status='ACTIVE' for share",
      [businessId, accountId]
    );
    if (!membership.rows[0]) fail("BUSINESS_ACCESS_DENIED");
    if (!POST_ROLES.has(membership.rows[0].role)) fail("BUSINESS_ROLE_FORBIDDEN");

    const prior = await findExisting(client, businessId, value.idempotencyKey);
    if (prior) {
      const result = await existingResult(client, prior, value.payloadHash);
      await client.query("commit");
      return result;
    }

    const period = await client.query(
      "select to_char(start_date,'YYYY-MM-DD') as start_date,to_char(end_date,'YYYY-MM-DD') as end_date,status from accounting_periods where business_id=$1 and id=$2 for share",
      [businessId, value.periodId]
    );
    const p = period.rows[0];
    if (!p || p.status !== "OPEN" || value.entryDate < String(p.start_date).slice(0, 10) ||
        value.entryDate > String(p.end_date).slice(0, 10)) fail("ACCOUNTING_PERIOD_NOT_OPEN");

    const accountIds = [...new Set(value.lines.map(line => line.accountId))];
    const accounts = await client.query(
      "select id from accounting_accounts where business_id=$1 and id=any($2::uuid[]) and is_active=true for share",
      [businessId, accountIds]
    );
    const available = new Set(accounts.rows.map(row => row.id));
    if (available.size !== accountIds.length) fail("JOURNAL_ACCOUNT_UNAVAILABLE");

    if (value.reversalOf) {
      const original = await client.query(
        "select id,currency,description,entry_number from journal_entries where business_id=$1 and id=$2 and status='POSTED' for share",
        [businessId, value.reversalOf]
      );
      if (!original.rows[0]) fail("INVALID_REVERSAL_TARGET");
      if (original.rows[0].currency !== value.currency) fail("REVERSAL_CURRENCY_MISMATCH");
      const originalLines = await loadLines(client, businessId, value.reversalOf);
      const exactOpposite = originalLines.length === value.lines.length &&
        originalLines.every((line, index) => {
          const candidate = value.lines[index];
          return candidate.accountId === line.account_id &&
            BigInt(candidate.debitMinor) === BigInt(line.credit_minor) &&
            BigInt(candidate.creditMinor) === BigInt(line.debit_minor);
        });
      if (!exactOpposite) fail("INVALID_REVERSAL_LINES");
    }

    const inserted = await client.query(
      "insert into journal_entries(business_id,period_id,entry_number,entry_date,currency,description,source_type,source_id,reversal_of,idempotency_key,payload_hash,status,created_by) values($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,'DRAFT',$12) on conflict (business_id,idempotency_key) do nothing returning id",
      [businessId,value.periodId,value.entryNumber,value.entryDate,value.currency,value.description,value.sourceType,value.sourceId,value.reversalOf,value.idempotencyKey,value.payloadHash,accountId]
    );

    if (!inserted.rows[0]) {
      const concurrent = await findExisting(client, businessId, value.idempotencyKey);
      if (!concurrent) fail("JOURNAL_IDEMPOTENCY_RETRY_REQUIRED");
      const result = await existingResult(client, concurrent, value.payloadHash);
      await client.query("commit");
      return result;
    }

    const entryId = inserted.rows[0].id;
    for (const line of value.lines) {
      await client.query(
        "insert into journal_lines(business_id,journal_entry_id,line_number,account_id,debit_minor,credit_minor,narration) values($1,$2,$3,$4,$5,$6,$7)",
        [businessId,entryId,line.lineNumber,line.accountId,line.debitMinor,line.creditMinor,line.narration]
      );
    }

    const posted = await client.query(
      "update journal_entries set status='POSTED',posted_by=$3,posted_at=now() where business_id=$1 and id=$2 and status='DRAFT'",
      [businessId,entryId,accountId]
    );
    if (posted.rowCount !== 1) fail("JOURNAL_POST_TRANSITION_FAILED");
    const header = await client.query(
      "select id,business_id,period_id,entry_number,entry_date,currency,description,source_type,source_id,reversal_of,idempotency_key,payload_hash,status,created_by,posted_by,created_at,posted_at from journal_entries where business_id=$1 and id=$2",
      [businessId,entryId]
    );
    const lines = await loadLines(client,businessId,entryId);
    await client.query("commit");
    return { entry: { ...header.rows[0], lines }, duplicate: false };
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    if (error?.code === "23505") {
      const conflict = new Error("JOURNAL_CONFLICT");
      conflict.code = "JOURNAL_CONFLICT";
      throw conflict;
    }
    throw error;
  } finally {
    client.release();
  }
}
