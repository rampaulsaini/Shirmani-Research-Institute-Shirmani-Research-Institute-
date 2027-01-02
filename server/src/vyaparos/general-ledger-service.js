import { normalizeCurrencyCode } from "../accounting/currency-code.js";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const DATE = /^\d{4}-\d{2}-\d{2}$/;

function fail(code) {
  const error = new Error(code);
  error.code = code;
  throw error;
}

function validDate(value) {
  if (typeof value !== "string" || !DATE.test(value)) return false;
  const [year, month, day] = value.split("-").map(Number);
  const date = new Date(Date.UTC(year, month - 1, day));
  return date.getUTCFullYear() === year &&
    date.getUTCMonth() === month - 1 &&
    date.getUTCDate() === day;
}

export async function getGeneralLedger(pool, accountId, businessId, ledgerAccountId, fromValue, toValue, currencyValue) {
  if (typeof accountId !== "string" || !UUID.test(accountId) ||
      typeof businessId !== "string" || !UUID.test(businessId) ||
      typeof ledgerAccountId !== "string" || !UUID.test(ledgerAccountId)) {
    fail("INVALID_LEDGER_SCOPE");
  }
  if (!validDate(fromValue) || !validDate(toValue) || fromValue > toValue) {
    fail("INVALID_LEDGER_DATE_RANGE");
  }
  let currency;
  try { currency = normalizeCurrencyCode(currencyValue); }
  catch { fail("INVALID_LEDGER_CURRENCY"); }

  const client = await pool.connect();
  try {
    await client.query("begin");
    const membership = await client.query(
      "select role from business_memberships where business_id=$1 and account_id=$2 and status='ACTIVE' for share",
      [businessId.toLowerCase(), accountId.toLowerCase()]
    );
    if (!membership.rows[0]) fail("BUSINESS_ACCESS_DENIED");

    const accountResult = await client.query(
      "select id as account_id,account_code,account_name,account_type,is_active from accounting_accounts where business_id=$1 and id=$2",
      [businessId.toLowerCase(), ledgerAccountId.toLowerCase()]
    );
    const account = accountResult.rows[0];
    if (!account) fail("LEDGER_ACCOUNT_NOT_FOUND");

    const openingResult = await client.query(
      `select coalesce(sum(l.debit_minor),0)::text as debit_minor,
              coalesce(sum(l.credit_minor),0)::text as credit_minor
         from journal_lines l
         join journal_entries e on e.business_id=l.business_id and e.id=l.journal_entry_id
        where l.business_id=$1 and l.account_id=$2 and e.status='POSTED'
          and e.currency=$3 and e.entry_date < $4::date`,
      [businessId.toLowerCase(), ledgerAccountId.toLowerCase(), currency, fromValue]
    );
    const openingDebit = BigInt(openingResult.rows[0]?.debit_minor || "0");
    const openingCredit = BigInt(openingResult.rows[0]?.credit_minor || "0");
    let running = openingDebit - openingCredit;
    const opening = {
      debit_minor: openingDebit.toString(),
      credit_minor: openingCredit.toString(),
      debit_balance_minor: running > 0n ? running.toString() : "0",
      credit_balance_minor: running < 0n ? (-running).toString() : "0"
    };

    const result = await client.query(
      `select e.id as journal_entry_id,e.entry_number,e.entry_date,e.currency,
              e.description,l.line_number,l.debit_minor::text,l.credit_minor::text,l.narration
         from journal_lines l
         join journal_entries e on e.business_id=l.business_id and e.id=l.journal_entry_id
        where l.business_id=$1 and l.account_id=$2 and e.status='POSTED'
          and e.currency=$3 and e.entry_date >= $4::date and e.entry_date <= $5::date
        order by e.entry_date asc,e.entry_number asc,l.line_number asc,e.id asc`,
      [businessId.toLowerCase(), ledgerAccountId.toLowerCase(), currency, fromValue, toValue]
    );

    let periodDebit = 0n;
    let periodCredit = 0n;
    const entries = result.rows.map(row => {
      const debit = BigInt(row.debit_minor);
      const credit = BigInt(row.credit_minor);
      periodDebit += debit;
      periodCredit += credit;
      running += debit - credit;
      return {
        journal_entry_id: row.journal_entry_id,
        entry_number: row.entry_number,
        entry_date: row.entry_date,
        currency: row.currency,
        description: row.description,
        line_number: row.line_number,
        debit_minor: debit.toString(),
        credit_minor: credit.toString(),
        narration: row.narration,
        debit_balance_minor: running > 0n ? running.toString() : "0",
        credit_balance_minor: running < 0n ? (-running).toString() : "0"
      };
    });

    await client.query("commit");
    return {
      report: "GENERAL_LEDGER",
      business_id: businessId.toLowerCase(),
      account,
      from: fromValue,
      to: toValue,
      currency,
      opening,
      entries,
      totals: {
        debit_minor: periodDebit.toString(),
        credit_minor: periodCredit.toString(),
        closing_debit_balance_minor: running > 0n ? running.toString() : "0",
        closing_credit_balance_minor: running < 0n ? (-running).toString() : "0"
      },
      basis: "POSTED_JOURNALS_ONLY_SINGLE_CURRENCY",
      generated_at: new Date().toISOString()
    };
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    throw error;
  } finally {
    client.release();
  }
}
