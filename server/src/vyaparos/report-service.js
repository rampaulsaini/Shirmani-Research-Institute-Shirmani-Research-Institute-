import { normalizeCurrencyCode } from "../accounting/currency-code.js";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const DATE = /^\\d{4}-\\d{2}-\\d{2}$/;

function fail(code) {
  const error = new Error(code);
  error.code = code;
  throw error;
}

function validDate(value) {
  if (typeof value !== "string" || !DATE.test(value)) return false;
  const [y,m,d] = value.split("-").map(Number);
  const date = new Date(Date.UTC(y,m-1,d));
  return date.getUTCFullYear()===y && date.getUTCMonth()===m-1 && date.getUTCDate()===d;
}

export async function getTrialBalance(pool, accountId, businessId, asOfValue, currencyValue) {
  if (typeof accountId !== "string" || !UUID.test(accountId) ||
      typeof businessId !== "string" || !UUID.test(businessId)) fail("INVALID_REPORT_SCOPE");
  if (!validDate(asOfValue)) fail("INVALID_REPORT_DATE");
  let currency;
  try { currency = normalizeCurrencyCode(currencyValue); }
  catch { fail("INVALID_REPORT_CURRENCY"); }

  const client = await pool.connect();
  try {
    await client.query("begin");
    const membership = await client.query(
      "select role from business_memberships where business_id=$1 and account_id=$2 and status='ACTIVE' for share",
      [businessId.toLowerCase(), accountId.toLowerCase()]
    );
    if (!membership.rows[0]) fail("BUSINESS_ACCESS_DENIED");

    const result = await client.query(
      `select a.id as account_id,a.account_code,a.account_name,a.account_type,
              coalesce(sum(case when e.id is not null then l.debit_minor else 0 end),0)::text as total_debit_minor,
              coalesce(sum(case when e.id is not null then l.credit_minor else 0 end),0)::text as total_credit_minor
         from accounting_accounts a
         left join journal_lines l
           on l.business_id=a.business_id and l.account_id=a.id
         left join journal_entries e
           on e.business_id=l.business_id and e.id=l.journal_entry_id
          and e.status='POSTED' and e.currency=$2 and e.entry_date <= $3::date
        where a.business_id=$1
        group by a.id,a.account_code,a.account_name,a.account_type
        order by a.account_code asc,a.id asc`,
      [businessId.toLowerCase(), currency, asOfValue]
    );

    const accounts = result.rows.map(row => {
      const debit = BigInt(row.total_debit_minor);
      const credit = BigInt(row.total_credit_minor);
      const difference = debit - credit;
      return {
        account_id: row.account_id,
        account_code: row.account_code,
        account_name: row.account_name,
        account_type: row.account_type,
        total_debit_minor: debit.toString(),
        total_credit_minor: credit.toString(),
        debit_balance_minor: difference > 0n ? difference.toString() : "0",
        credit_balance_minor: difference < 0n ? (-difference).toString() : "0"
      };
    });
    const totals = accounts.reduce((sum,row) => ({
      total_debit_minor: (BigInt(sum.total_debit_minor)+BigInt(row.total_debit_minor)).toString(),
      total_credit_minor: (BigInt(sum.total_credit_minor)+BigInt(row.total_credit_minor)).toString(),
      debit_balance_minor: (BigInt(sum.debit_balance_minor)+BigInt(row.debit_balance_minor)).toString(),
      credit_balance_minor: (BigInt(sum.credit_balance_minor)+BigInt(row.credit_balance_minor)).toString()
    }), {total_debit_minor:"0",total_credit_minor:"0",debit_balance_minor:"0",credit_balance_minor:"0"});

    await client.query("commit");
    return {
      report: "TRIAL_BALANCE",
      business_id: businessId.toLowerCase(),
      as_of: asOfValue,
      currency,
      accounts,
      totals,
      balanced: totals.total_debit_minor === totals.total_credit_minor,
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
