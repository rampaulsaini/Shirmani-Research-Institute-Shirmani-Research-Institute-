import { normalizeCurrencyCode } from "../accounting/currency-code.js";

const ACCOUNT_TYPES = new Set(["ASSET", "LIABILITY", "EQUITY", "INCOME", "EXPENSE"]);

function inputError(message = "INVALID_BUSINESS_INPUT") {
  const error = new Error(message);
  error.code = message;
  return error;
}

function validateBusiness(input = {}) {
  const displayName = typeof input.display_name === "string" ? input.display_name.trim() : "";
  if (Object.hasOwn(input, "legal_name") && typeof input.legal_name !== "string") throw inputError("INVALID_BUSINESS_LEGAL_NAME");
  if (Object.hasOwn(input, "timezone") && typeof input.timezone !== "string") throw inputError("INVALID_BUSINESS_TIMEZONE");
  const legalName = typeof input.legal_name === "string" ? input.legal_name.trim() : null;
  const baseCurrency = input.base_currency;
  const timezone = typeof input.timezone === "string" && input.timezone.trim() ? input.timezone.trim() : "Asia/Kolkata";
  if (!displayName || displayName.length > 160) throw inputError("INVALID_BUSINESS_DISPLAY_NAME");
  if (legalName !== null && legalName.length > 240) throw inputError("INVALID_BUSINESS_LEGAL_NAME");
  let normalizedBaseCurrency;
  try { normalizedBaseCurrency = normalizeCurrencyCode(baseCurrency); }
  catch { throw inputError("INVALID_BASE_CURRENCY_CODE"); }
  try { new Intl.DateTimeFormat("en", { timeZone: timezone }); }
  catch { throw inputError("INVALID_BUSINESS_TIMEZONE"); }
  return { displayName, legalName, baseCurrency: normalizedBaseCurrency, timezone };
}

async function activeMembership(client, businessId, accountId, lock = false) {
  const suffix = lock ? " for share" : "";
  const { rows } = await client.query(
    `select role from business_memberships where business_id=$1 and account_id=$2 and status='ACTIVE'${suffix}`,
    [businessId, accountId]
  );
  if (!rows[0]) {
    const error = new Error("BUSINESS_ACCESS_DENIED");
    error.code = "BUSINESS_ACCESS_DENIED";
    throw error;
  }
  return rows[0].role;
}

export async function createBusiness(pool, accountId, input) {
  const value = validateBusiness(input);
  const client = await pool.connect();
  try {
    await client.query("begin");
    const { rows } = await client.query(
      "insert into businesses(display_name,legal_name,base_currency,timezone,created_by) values($1,$2,$3,$4,$5) returning id,display_name,legal_name,base_currency,timezone,status,created_at",
      [value.displayName, value.legalName, value.baseCurrency, value.timezone, accountId]
    );
    if (!rows[0]) throw new Error("BUSINESS_CREATE_RETURNED_NO_ROW");
    const membership = await client.query(
      "select role,status from business_memberships where business_id=$1 and account_id=$2",
      [rows[0].id, accountId]
    );
    if (membership.rows[0]?.role !== "OWNER" || membership.rows[0]?.status !== "ACTIVE") {
      throw new Error("OWNER_MEMBERSHIP_NOT_CREATED");
    }
    await client.query("commit");
    return { ...rows[0], role: "OWNER" };
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    throw error;
  } finally {
    client.release();
  }
}

export async function listBusinesses(pool, accountId) {
  const { rows } = await pool.query(
    "select b.id,b.display_name,b.legal_name,b.base_currency,b.timezone,b.status,b.created_at,m.role from businesses b join business_memberships m on m.business_id=b.id where m.account_id=$1 and m.status='ACTIVE' and b.status='ACTIVE' order by b.created_at asc,b.id asc",
    [accountId]
  );
  return rows;
}

export async function listChartOfAccounts(pool, accountId, businessId) {
  const client = await pool.connect();
  try {
    await client.query("begin");
    // Hold the membership row lock through the read so revocation cannot race this request.
    await activeMembership(client, businessId, accountId, true);
    const { rows } = await client.query(
      "select id,business_id,account_code,account_name,account_type,is_active,created_at from accounting_accounts where business_id=$1 order by account_code asc,id asc",
      [businessId]
    );
    await client.query("commit");
    return rows;
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    throw error;
  } finally {
    client.release();
  }
}

export async function createChartAccount(pool, accountId, businessId, input = {}) {
  const code = typeof input.account_code === "string" ? input.account_code.trim() : "";
  const name = typeof input.account_name === "string" ? input.account_name.trim() : "";
  const type = input.account_type;
  if (!code || code.length > 32) throw inputError("INVALID_ACCOUNT_CODE");
  if (!name || name.length > 160) throw inputError("INVALID_ACCOUNT_NAME");
  if (!ACCOUNT_TYPES.has(type)) throw inputError("INVALID_ACCOUNT_TYPE");

  const client = await pool.connect();
  try {
    await client.query("begin");
    const role = await activeMembership(client, businessId, accountId, true);
    if (!["OWNER", "ADMIN", "BOOKKEEPER"].includes(role)) {
      const error = new Error("BUSINESS_ROLE_FORBIDDEN");
      error.code = "BUSINESS_ROLE_FORBIDDEN";
      throw error;
    }
    const { rows } = await client.query(
      "insert into accounting_accounts(business_id,account_code,account_name,account_type) values($1,$2,$3,$4) returning id,business_id,account_code,account_name,account_type,is_active,created_at",
      [businessId, code, name, type]
    );
    await client.query("commit");
    return rows[0];
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    if (error?.code === "23505") {
      const duplicate = new Error("ACCOUNT_CODE_ALREADY_EXISTS");
      duplicate.code = "ACCOUNT_CODE_ALREADY_EXISTS";
      throw duplicate;
    }
    throw error;
  } finally {
    client.release();
  }
}
