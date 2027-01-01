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
  const [year, month, day] = value.split("-").map(Number);
  const date = new Date(Date.UTC(year, month - 1, day));
  return date.getUTCFullYear() === year && date.getUTCMonth() === month - 1 && date.getUTCDate() === day;
}

function scope(accountId, businessId, currencyValue) {
  if (typeof accountId !== "string" || !UUID.test(accountId) ||
      typeof businessId !== "string" || !UUID.test(businessId)) fail("INVALID_STATEMENT_SCOPE");
  let currency;
  try { currency = normalizeCurrencyCode(currencyValue); }
  catch { fail("INVALID_STATEMENT_CURRENCY"); }
  return { accountId: accountId.toLowerCase(), businessId: businessId.toLowerCase(), currency };
}

async function withMembership(pool, accountId, businessId, work) {
  const client = await pool.connect();
  try {
    await client.query("begin");
    const membership = await client.query(
      "select role from business_memberships where business_id=$1 and account_id=$2 and status='ACTIVE' for share",
      [businessId, accountId]
    );
    if (!membership.rows[0]) fail("BUSINESS_ACCESS_DENIED");
    const result = await work(client);
    await client.query("commit");
    return result;
  } catch (error) {
    try { await client.query("rollback"); } catch {}
    throw error;
  } finally {
    client.release();
  }
}

function signedBalances(rows, normalSide) {
  return rows.map(row => {
    const debit = BigInt(row.debit_minor);
    const credit = BigInt(row.credit_minor);
    const balance = normalSide === "DEBIT" ? debit - credit : credit - debit;
    return {
      account_id: row.account_id,
      account_code: row.account_code,
      account_name: row.account_name,
      account_type: row.account_type,
      balance_minor: balance.toString(),
      normal_side: normalSide
    };
  });
}

function sumBalances(rows) {
  return rows.reduce((sum, row) => sum + BigInt(row.balance_minor), 0n);
}

export async function getProfitAndLoss(pool, accountIdValue, businessIdValue, fromValue, toValue, currencyValue) {
  const { accountId, businessId, currency } = scope(accountIdValue, businessIdValue, currencyValue);
  if (!validDate(fromValue) || !validDate(toValue) || fromValue > toValue) fail("INVALID_STATEMENT_DATE_RANGE");

  return withMembership(pool, accountId, businessId, async client => {
    const { rows } = await client.query(
      `select a.id as account_id,a.account_code,a.account_name,a.account_type,
              coalesce(sum(l.debit_minor) filter (where e.id is not null),0)::text as debit_minor,
              coalesce(sum(l.credit_minor) filter (where e.id is not null),0)::text as credit_minor
         from accounting_accounts a
         left join journal_lines l on l.business_id=a.business_id and l.account_id=a.id
         left join journal_entries e on e.business_id=l.business_id and e.id=l.journal_entry_id
          and e.status='POSTED' and e.currency=$2 and e.entry_date >= $3::date and e.entry_date <= $4::date
        where a.business_id=$1 and a.account_type in ('INCOME','EXPENSE')
        group by a.id,a.account_code,a.account_name,a.account_type
        order by a.account_code asc,a.id asc`,
      [businessId, currency, fromValue, toValue]
    );
    const income = signedBalances(rows.filter(row => row.account_type === "INCOME"), "CREDIT");
    const expenses = signedBalances(rows.filter(row => row.account_type === "EXPENSE"), "DEBIT");
    const totalIncome = sumBalances(income);
    const totalExpenses = sumBalances(expenses);
    return {
      report: "PROFIT_AND_LOSS",
      business_id: businessId,
      from: fromValue,
      to: toValue,
      currency,
      income,
      expenses,
      totals: {
        income_minor: totalIncome.toString(),
        expenses_minor: totalExpenses.toString(),
        net_profit_minor: (totalIncome - totalExpenses).toString()
      },
      basis: "POSTED_JOURNALS_ONLY_SINGLE_CURRENCY",
      generated_at: new Date().toISOString()
    };
  });
}

export async function getBalanceSheet(pool, accountIdValue, businessIdValue, asOfValue, currencyValue) {
  const { accountId, businessId, currency } = scope(accountIdValue, businessIdValue, currencyValue);
  if (!validDate(asOfValue)) fail("INVALID_STATEMENT_DATE");

  return withMembership(pool, accountId, businessId, async client => {
    const { rows } = await client.query(
      `select a.id as account_id,a.account_code,a.account_name,a.account_type,
              coalesce(sum(l.debit_minor) filter (where e.id is not null),0)::text as debit_minor,
              coalesce(sum(l.credit_minor) filter (where e.id is not null),0)::text as credit_minor
         from accounting_accounts a
         left join journal_lines l on l.business_id=a.business_id and l.account_id=a.id
         left join journal_entries e on e.business_id=l.business_id and e.id=l.journal_entry_id
          and e.status='POSTED' and e.currency=$2 and e.entry_date <= $3::date
        where a.business_id=$1
        group by a.id,a.account_code,a.account_name,a.account_type
        order by a.account_code asc,a.id asc`,
      [businessId, currency, asOfValue]
    );
    const assets = signedBalances(rows.filter(row => row.account_type === "ASSET"), "DEBIT");
    const liabilities = signedBalances(rows.filter(row => row.account_type === "LIABILITY"), "CREDIT");
    const equity = signedBalances(rows.filter(row => row.account_type === "EQUITY"), "CREDIT");
    const income = sumBalances(signedBalances(rows.filter(row => row.account_type === "INCOME"), "CREDIT"));
    const expenses = sumBalances(signedBalances(rows.filter(row => row.account_type === "EXPENSE"), "DEBIT"));
    const currentEarnings = income - expenses;
    const totalAssets = sumBalances(assets);
    const totalLiabilities = sumBalances(liabilities);
    const totalEquity = sumBalances(equity);
    const totalLiabilitiesAndEquity = totalLiabilities + totalEquity + currentEarnings;
    return {
      report: "BALANCE_SHEET",
      business_id: businessId,
      as_of: asOfValue,
      currency,
      assets,
      liabilities,
      equity,
      current_earnings_minor: currentEarnings.toString(),
      totals: {
        assets_minor: totalAssets.toString(),
        liabilities_minor: totalLiabilities.toString(),
        equity_minor: totalEquity.toString(),
        liabilities_and_equity_including_current_earnings_minor: totalLiabilitiesAndEquity.toString()
      },
      balanced: totalAssets === totalLiabilitiesAndEquity,
      basis: "POSTED_JOURNALS_ONLY_SINGLE_CURRENCY; CURRENT_EARNINGS_INCLUDE_ALL_POSTED_HISTORY",
      generated_at: new Date().toISOString()
    };
  });
}
