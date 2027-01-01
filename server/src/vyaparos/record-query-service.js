const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const DATE = /^\d{4}-\d{2}-\d{2}$/;
const WRITE_ROLES = new Set(["OWNER", "ADMIN", "BOOKKEEPER"]);

function fail(code) { const error = new Error(code); error.code = code; throw error; }
function validDate(value) {
  if (typeof value !== "string" || !DATE.test(value)) return false;
  const [y,m,d] = value.split("-").map(Number);
  const date = new Date(Date.UTC(y,m-1,d));
  return date.getUTCFullYear() === y && date.getUTCMonth() === m-1 && date.getUTCDate() === d;
}
function scopeUuid(value, code) { if (typeof value !== "string" || !UUID.test(value)) fail(code); return value.toLowerCase(); }

async function withMember(pool, accountId, businessId, fn) {
  const client = await pool.connect();
  try {
    await client.query("begin");
    const member = await client.query(
      "select role from business_memberships where business_id=$1 and account_id=$2 and status='ACTIVE' for share",
      [businessId, accountId]
    );
    if (!member.rows[0]) fail("BUSINESS_ACCESS_DENIED");
    const result = await fn(client, member.rows[0].role);
    await client.query("commit");
    return result;
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    throw error;
  } finally { client.release(); }
}

export async function listAccountingPeriods(pool, accountIdValue, businessIdValue) {
  const accountId = scopeUuid(accountIdValue, "INVALID_ACCOUNT_ID");
  const businessId = scopeUuid(businessIdValue, "INVALID_BUSINESS_ID");
  return withMember(pool, accountId, businessId, async client => {
    const { rows } = await client.query(
      "select id,business_id,period_name,to_char(start_date,'YYYY-MM-DD') as start_date,to_char(end_date,'YYYY-MM-DD') as end_date,status,created_at from accounting_periods where business_id=$1 order by start_date desc,id",
      [businessId]
    );
    return { items: rows, count: rows.length, business_id: businessId };
  });
}

export async function createAccountingPeriod(pool, accountIdValue, businessIdValue, input = {}) {
  const accountId = scopeUuid(accountIdValue, "INVALID_ACCOUNT_ID");
  const businessId = scopeUuid(businessIdValue, "INVALID_BUSINESS_ID");
  if (!input || typeof input !== "object" || Array.isArray(input)) fail("INVALID_ACCOUNTING_PERIOD_INPUT");
  const periodName = typeof input.period_name === "string" ? input.period_name.trim() : "";
  const startDate = input.start_date;
  const endDate = input.end_date;
  if (!periodName || periodName.length > 80) fail("INVALID_ACCOUNTING_PERIOD_NAME");
  if (!validDate(startDate) || !validDate(endDate) || startDate > endDate) fail("INVALID_ACCOUNTING_PERIOD_DATES");

  return withMember(pool, accountId, businessId, async (client, role) => {
    if (!WRITE_ROLES.has(role)) fail("BUSINESS_ROLE_FORBIDDEN");
    // Serialize period creation per business so two concurrent requests cannot create overlaps.
    await client.query("select pg_advisory_xact_lock(hashtextextended($1,0))", [businessId]);
    const overlap = await client.query(
      "select id from accounting_periods where business_id=$1 and daterange(start_date,end_date,'[]') && daterange($2::date,$3::date,'[]') limit 1",
      [businessId, startDate, endDate]
    );
    if (overlap.rows[0]) fail("ACCOUNTING_PERIOD_OVERLAP");
    const inserted = await client.query(
      "insert into accounting_periods(business_id,period_name,start_date,end_date,status,created_by) values($1,$2,$3,$4,'OPEN',$5) returning id,business_id,period_name,to_char(start_date,'YYYY-MM-DD') as start_date,to_char(end_date,'YYYY-MM-DD') as end_date,status,created_at",
      [businessId, periodName, startDate, endDate, accountId]
    );
    if (!inserted.rows[0]) fail("ACCOUNTING_PERIOD_CREATE_FAILED");
    return { period: inserted.rows[0] };
  });
}

export async function listPostedJournals(pool, accountIdValue, businessIdValue, options = {}) {
  const accountId = scopeUuid(accountIdValue, "INVALID_ACCOUNT_ID");
  const businessId = scopeUuid(businessIdValue, "INVALID_BUSINESS_ID");
  const limit = options.limit === undefined ? 50 : Number(options.limit);
  const offset = options.offset === undefined ? 0 : Number(options.offset);
  if (!Number.isInteger(limit) || limit < 1 || limit > 100 || !Number.isInteger(offset) || offset < 0 || offset > 1000000) fail("INVALID_JOURNAL_PAGINATION");
  if (options.from && !validDate(options.from) || options.to && !validDate(options.to) ||
      options.from && options.to && options.from > options.to) fail("INVALID_JOURNAL_DATE_FILTER");
  if (options.currency && (typeof options.currency !== "string" || !/^[A-Za-z]{3}$/.test(options.currency))) fail("INVALID_JOURNAL_CURRENCY_FILTER");
  return withMember(pool, accountId, businessId, async client => {
    const values = [businessId];
    const where = ["e.business_id=$1", "e.status='POSTED'"];
    if (options.from) { values.push(options.from); where.push(`e.entry_date >= $${values.length}::date`); }
    if (options.to) { values.push(options.to); where.push(`e.entry_date <= $${values.length}::date`); }
    if (options.currency) { values.push(options.currency.toUpperCase()); where.push(`e.currency = $${values.length}`); }
    values.push(limit, offset);
    const { rows } = await client.query(
      `select e.id,e.business_id,e.period_id,e.entry_number,to_char(e.entry_date,'YYYY-MM-DD') as entry_date,e.currency,e.description,e.source_type,e.source_id,e.reversal_of,e.status,e.created_by,e.posted_by,e.created_at,e.posted_at,count(l.id)::int as line_count,coalesce(sum(l.debit_minor),0)::text as debit_total_minor,coalesce(sum(l.credit_minor),0)::text as credit_total_minor from journal_entries e left join journal_lines l on l.business_id=e.business_id and l.journal_entry_id=e.id where ${where.join(" and ")} group by e.id order by e.entry_date desc,e.created_at desc,e.id limit $${values.length-1} offset $${values.length}`,
      values
    );
    const countResult = await client.query(`select count(*)::int as count from journal_entries e where ${where.join(" and ")}`, values.slice(0,-2));
    return { items: rows, count: countResult.rows[0]?.count ?? 0, limit, offset, business_id: businessId, basis: "POSTED_JOURNALS_ONLY" };
  });
}

export async function getPostedJournal(pool, accountIdValue, businessIdValue, journalIdValue) {
  const accountId = scopeUuid(accountIdValue, "INVALID_ACCOUNT_ID");
  const businessId = scopeUuid(businessIdValue, "INVALID_BUSINESS_ID");
  const journalId = scopeUuid(journalIdValue, "INVALID_JOURNAL_ID");
  return withMember(pool, accountId, businessId, async client => {
    const header = await client.query(
      "select id,business_id,period_id,entry_number,to_char(entry_date,'YYYY-MM-DD') as entry_date,currency,description,source_type,source_id,reversal_of,status,created_by,posted_by,created_at,posted_at from journal_entries where business_id=$1 and id=$2 and status='POSTED'",
      [businessId, journalId]
    );
    if (!header.rows[0]) fail("JOURNAL_NOT_FOUND");
    const lines = await client.query(
      "select line_number,account_id,debit_minor::text,credit_minor::text,narration from journal_lines where business_id=$1 and journal_entry_id=$2 order by line_number",
      [businessId, journalId]
    );
    return { entry: { ...header.rows[0], lines: lines.rows } };
  });
}
