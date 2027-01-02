import { normalizeCurrencyCode } from "./currency-code.js";
import { createHash } from "node:crypto";

export const ACCOUNT_TYPES = Object.freeze(["ASSET", "LIABILITY", "EQUITY", "INCOME", "EXPENSE"]);

export class LedgerError extends Error {
  constructor(code, message) {
    super(message);
    this.name = "LedgerError";
    this.code = code;
  }
}

function fail(code, message) {
  throw new LedgerError(code, message);
}

function requiredText(value, field) {
  if (typeof value !== "string" || !value.trim()) {
    fail("INVALID_FIELD", field + " is required.");
  }
  return value.trim();
}

function requiredCurrency(value) {
  if (value === undefined) fail("INVALID_FIELD", "currency is required.");
  try {
    return normalizeCurrencyCode(value);
  } catch {
    fail("INVALID_CURRENCY", "currency must be a supported ISO 4217 currency code.");
  }
}

function validIsoDate(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const [year, month, day] = value.split("-").map(Number);
  const date = new Date(Date.UTC(year, month - 1, day));
  return date.getUTCFullYear() === year && date.getUTCMonth() === month - 1 && date.getUTCDate() === day;
}

function validIsoTimestamp(value) {
  if (typeof value !== "string") return false;
  const match = /^(\d{4}-\d{2}-\d{2})T(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d(?:\.\d{1,3})?(Z|[+-](?:0\d|1[0-4]):[0-5]\d)$/.exec(value);
  if (!match || !validIsoDate(match[1])) return false;
  if (match[2] !== "Z" && /^([+-])14:(?!00$)/.test(match[2])) return false;
  return Number.isFinite(Date.parse(value));
}
function safeMinor(value, field) {
  if (!Number.isSafeInteger(value) || value < 0) {
    fail("INVALID_AMOUNT", field + " must be a non-negative safe integer in minor currency units.");
  }
  return value;
}

function safeSum(values, field) {
  let total = 0;
  for (const value of values) {
    total += value;
    if (!Number.isSafeInteger(total)) {
      fail("AMOUNT_OVERFLOW", field + " exceeds the safe integer range.");
    }
  }
  return total;
}

function validateReportOptions(options) {
  if (!options || typeof options !== "object" || Array.isArray(options)) {
    fail("INVALID_REPORT_OPTIONS", "Report options must be an object.");
  }
  if (options.startDate != null && !validIsoDate(options.startDate)) {
    fail("INVALID_REPORT_DATE", "startDate must be a real ISO calendar date.");
  }
  if (options.endDate != null && !validIsoDate(options.endDate)) {
    fail("INVALID_REPORT_DATE", "endDate must be a real ISO calendar date.");
  }
  if (options.startDate && options.endDate && options.startDate > options.endDate) {
    fail("INVALID_REPORT_RANGE", "startDate must not be after endDate.");
  }
}

function stablePayload(input, lines) {
  return {
    businessId: input.businessId,
    currency: input.currency,
    entryDate: input.entryDate,
    description: input.description.trim(),
    sourceType: input.sourceType ?? null,
    sourceId: input.sourceId ?? null,
    reversalOf: input.reversalOf ?? null,
    lines: lines.map(line => ({
      accountId: line.accountId,
      debitMinor: line.debitMinor,
      creditMinor: line.creditMinor,
      narration: line.narration ?? null
    }))
  };
}

function hashPayload(payload) {
  return createHash("sha256").update(JSON.stringify(payload)).digest("hex");
}

function accountIndex(accounts, businessId) {
  if (!Array.isArray(accounts)) fail("INVALID_ACCOUNTS", "accounts must be an array.");
  const index = new Map();
  const accountCodes = new Set();
  for (const account of accounts) {
    const accountId = requiredText(account?.accountId, "account.accountId");
    if (index.has(accountId)) fail("DUPLICATE_ACCOUNT", "Duplicate accountId: " + accountId);
    if (!ACCOUNT_TYPES.includes(account.type)) fail("INVALID_ACCOUNT_TYPE", "Unsupported account type.");
    if (account.businessId === businessId && account.code != null) {
      const code = requiredText(account.code, "account.code");
      if (accountCodes.has(code)) fail("DUPLICATE_ACCOUNT_CODE", "Duplicate account code within business: " + code);
      accountCodes.add(code);
    }
    index.set(accountId, account);
  }
  return index;
}

function normalizeLines(lines, accountsById, businessId) {
  if (!Array.isArray(lines) || lines.length < 2) {
    fail("INVALID_LINES", "A journal entry must contain at least two lines.");
  }
  let debitTotal = 0;
  let creditTotal = 0;
  const normalized = lines.map((line, index) => {
    const accountId = requiredText(line?.accountId, "lines[" + index + "].accountId");
    if (!accountsById.has(accountId)) fail("UNKNOWN_ACCOUNT", "Unknown account: " + accountId);
    if (accountsById.get(accountId).isActive === false) {
      fail("INACTIVE_ACCOUNT", "Inactive accounts cannot receive postings.");
    }
    if (accountsById.get(accountId).businessId !== businessId) {
      fail("CROSS_BUSINESS_ACCOUNT", "Journal line references an account belonging to another business.");
    }
    const debitMinor = safeMinor(line.debitMinor, "debitMinor");
    const creditMinor = safeMinor(line.creditMinor, "creditMinor");
    if ((debitMinor > 0) === (creditMinor > 0)) {
      fail("INVALID_LINE_SIDE", "Each line must have exactly one positive debit or credit amount.");
    }
    debitTotal += debitMinor;
    creditTotal += creditMinor;
    if (!Number.isSafeInteger(debitTotal) || !Number.isSafeInteger(creditTotal)) {
      fail("AMOUNT_OVERFLOW", "Journal totals exceed the safe integer range.");
    }
    return {
      accountId,
      debitMinor,
      creditMinor,
      narration: line.narration == null ? null : String(line.narration).slice(0, 500)
    };
  });
  if (debitTotal !== creditTotal) fail("UNBALANCED_ENTRY", "Total debits must equal total credits.");
  return { lines: normalized, debitTotal, creditTotal };
}

/**
 * Pure domain operation. It validates and returns a posted journal object;
 * it does not persist data or provide database atomicity.
 */
export function postJournal(input, { accounts, existingEntries = [] } = {}) {
  const businessId = requiredText(input?.businessId, "businessId");
  const currency = requiredCurrency(input?.currency);
  const entryId = requiredText(input?.entryId, "entryId");
  const entryNumber = requiredText(input?.entryNumber, "entryNumber");
  const entryDate = input?.entryDate;
  if (!validIsoDate(entryDate)) fail("INVALID_DATE", "entryDate must be a real ISO calendar date (YYYY-MM-DD).");
  const description = requiredText(input?.description, "description");
  const idempotencyKey = requiredText(input?.idempotencyKey, "idempotencyKey");
  const postedBy = requiredText(input?.postedBy, "postedBy");
  const postedAt = requiredText(input?.postedAt, "postedAt");
  if (!validIsoTimestamp(postedAt)) fail("INVALID_TIMESTAMP", "postedAt must be a real ISO-8601 timestamp with an explicit timezone.");

  const accountsById = accountIndex(accounts, businessId);
  const normalized = normalizeLines(input.lines, accountsById, businessId);
  const payload = stablePayload({ ...input, businessId, currency, entryDate, description }, normalized.lines);
  const payloadHash = hashPayload(payload);

  const prior = existingEntries.find(entry =>
    entry.businessId === businessId && entry.idempotencyKey === idempotencyKey
  );
  if (prior) {
    if (prior.payloadHash !== payloadHash) {
      fail("IDEMPOTENCY_CONFLICT", "The idempotency key was already used with a different payload.");
    }
    return { entry: prior, duplicate: true };
  }
  if (existingEntries.some(entry => entry.businessId === businessId && entry.entryId === entryId)) {
    fail("DUPLICATE_ENTRY_ID", "entryId already exists in this business.");
  }
  if (existingEntries.some(entry => entry.businessId === businessId && entry.entryNumber === entryNumber)) {
    fail("DUPLICATE_ENTRY_NUMBER", "entryNumber already exists in this business.");
  }

  if (input.reversalOf) {
    const original = existingEntries.find(entry =>
      entry.businessId === businessId && entry.entryId === input.reversalOf && entry.status === "POSTED"
    );
    if (!original) fail("INVALID_REVERSAL_TARGET", "A reversal must reference an existing posted entry.");
    if (original.currency !== currency) fail("REVERSAL_CURRENCY_MISMATCH", "A reversal must use the original journal currency.");
    if (existingEntries.some(entry => entry.businessId === businessId && entry.reversalOf === input.reversalOf)) {
      fail("ALREADY_REVERSED", "This entry already has a recorded reversal.");
    }
    const isExactOpposite = Array.isArray(original.lines)
      && normalized.lines.length === original.lines.length
      && normalized.lines.every((line, index) => {
        const originalLine = original.lines[index];
        return line.accountId === originalLine.accountId
          && line.debitMinor === originalLine.creditMinor
          && line.creditMinor === originalLine.debitMinor;
      });
    if (!isExactOpposite) {
      fail("INVALID_REVERSAL_LINES", "A reversal must exactly invert every account and amount line of its original entry.");
    }
  }

  const entry = Object.freeze({
    entryId,
    businessId,
    currency,
    entryNumber,
    entryDate,
    description,
    sourceType: input.sourceType ?? null,
    sourceId: input.sourceId ?? null,
    reversalOf: input.reversalOf ?? null,
    idempotencyKey,
    payloadHash,
    status: "POSTED",
    postedBy,
    postedAt,
    debitTotalMinor: normalized.debitTotal,
    creditTotalMinor: normalized.creditTotal,
    lines: Object.freeze(normalized.lines.map(line => Object.freeze(line)))
  });
  return { entry, duplicate: false };
}

/** Build a new equal-and-opposite entry; the original posted entry is untouched. */
export function createReversal(original, metadata) {
  if (!original || original.status !== "POSTED") {
    fail("INVALID_REVERSAL_TARGET", "Only a posted journal entry can be reversed.");
  }
  return {
    ...metadata,
    businessId: original.businessId,
    currency: original.currency,
    entryDate: metadata?.entryDate,
    description: metadata?.description ?? ("Reversal of " + original.entryNumber),
    sourceType: "REVERSAL",
    sourceId: original.entryId,
    reversalOf: original.entryId,
    lines: original.lines.map(line => ({
      accountId: line.accountId,
      debitMinor: line.creditMinor,
      creditMinor: line.debitMinor,
      narration: "Reversal: " + (line.narration ?? original.description)
    }))
  };
}

function inRange(entry, options) {
  if (entry.status !== "POSTED") return false;
  if (options.businessId && entry.businessId !== options.businessId) return false;
  if (options.startDate && entry.entryDate < options.startDate) return false;
  if (options.endDate && entry.entryDate > options.endDate) return false;
  return true;
}

export function buildTrialBalance(entries, accounts, options = {}) {
  validateReportOptions(options);
  const businessId = requiredText(options.businessId, "options.businessId");
  const currency = requiredCurrency(options.currency);
  if (!Array.isArray(entries)) fail("INVALID_ENTRIES", "entries must be an array.");
  if (!Array.isArray(accounts)) fail("INVALID_ACCOUNTS", "accounts must be an array.");
  const accountList = accounts.filter(account => account?.businessId === businessId);
  const accountIds = new Set();
  const accountCodes = new Set();
  for (const account of accountList) {
    const accountId = requiredText(account?.accountId, "account.accountId");
    if (accountIds.has(accountId)) fail("DUPLICATE_ACCOUNT", "Duplicate accountId in report scope: " + accountId);
    accountIds.add(accountId);
    if (!ACCOUNT_TYPES.includes(account.type)) fail("INVALID_ACCOUNT_TYPE", "Unsupported account type in report scope.");
    if (account.code != null) {
      const code = requiredText(account.code, "account.code");
      if (accountCodes.has(code)) fail("DUPLICATE_ACCOUNT_CODE", "Duplicate account code within report scope: " + code);
      accountCodes.add(code);
    }
  }
  const balances = new Map(accountList.map(account => [account.accountId, { debit: 0, credit: 0 }]));
  for (const entry of entries.filter(entry => inRange(entry, options))) {
    if (typeof entry.currency !== "string" || !/^[A-Z]{3}$/.test(entry.currency)) {
      fail("ENTRY_CURRENCY_REQUIRED", "Every posted journal in the report scope must carry a valid currency.");
    }
    if (entry.currency !== currency) continue;
    for (const line of entry.lines) {
      const balance = balances.get(line.accountId);
      if (!balance) fail("UNKNOWN_ACCOUNT", "Posted entry references an account outside the report scope.");
      balance.debit += line.debitMinor;
      balance.credit += line.creditMinor;
      if (!Number.isSafeInteger(balance.debit) || !Number.isSafeInteger(balance.credit)) {
        fail("AMOUNT_OVERFLOW", "Report balance exceeds the safe integer range.");
      }
    }
  }
  const rows = accountList.map(account => {
    const movement = balances.get(account.accountId);
    const net = movement.debit - movement.credit;
    return {
      accountId: account.accountId,
      code: account.code ?? null,
      name: account.name ?? account.accountId,
      type: account.type,
      debitBalanceMinor: Math.max(net, 0),
      creditBalanceMinor: Math.max(-net, 0)
    };
  });
  const debitTotalMinor = safeSum(rows.map(row => row.debitBalanceMinor), "Trial balance debit total");
  const creditTotalMinor = safeSum(rows.map(row => row.creditBalanceMinor), "Trial balance credit total");
  return {
    currency,
    startDate: options.startDate ?? null,
    endDate: options.endDate ?? null,
    basis: "POSTED_ENTRIES_ONLY",
    rows,
    debitTotalMinor,
    creditTotalMinor,
    balanced: debitTotalMinor === creditTotalMinor
  };
}

export function buildProfitAndLoss(entries, accounts, options = {}) {
  const trialBalance = buildTrialBalance(entries, accounts, options);
  const incomeMinor = safeSum(
    trialBalance.rows.filter(row => row.type === "INCOME")
      .map(row => row.creditBalanceMinor - row.debitBalanceMinor),
    "Profit and loss income total"
  );
  const expenseMinor = safeSum(
    trialBalance.rows.filter(row => row.type === "EXPENSE")
      .map(row => row.debitBalanceMinor - row.creditBalanceMinor),
    "Profit and loss expense total"
  );
  const netResultMinor = safeSum([incomeMinor, -expenseMinor], "Profit and loss net result");
  return {
    currency: trialBalance.currency,
    startDate: trialBalance.startDate,
    endDate: trialBalance.endDate,
    basis: trialBalance.basis,
    incomeMinor,
    expenseMinor,
    netResultMinor
  };
}

export function buildBalanceSheet(entries, accounts, options = {}) {
  // A balance sheet is a point-in-time cumulative position, not a period movement report.
  // Carry forward all posted entries from inception through endDate.
  const asOfOptions = { ...options, startDate: null };
  const trialBalance = buildTrialBalance(entries, accounts, asOfOptions);
  const assetsMinor = safeSum(
    trialBalance.rows.filter(row => row.type === "ASSET")
      .map(row => row.debitBalanceMinor - row.creditBalanceMinor),
    "Balance sheet assets"
  );
  const liabilitiesMinor = safeSum(
    trialBalance.rows.filter(row => row.type === "LIABILITY")
      .map(row => row.creditBalanceMinor - row.debitBalanceMinor),
    "Balance sheet liabilities"
  );
  const equityMinor = safeSum(
    trialBalance.rows.filter(row => row.type === "EQUITY")
      .map(row => row.creditBalanceMinor - row.debitBalanceMinor),
    "Balance sheet equity"
  );
  const profitAndLoss = buildProfitAndLoss(entries, accounts, asOfOptions);
  const equityWithCurrentResultMinor = safeSum(
    [equityMinor, profitAndLoss.netResultMinor],
    "Balance sheet equity including current result"
  );
  const rightSideMinor = safeSum(
    [liabilitiesMinor, equityWithCurrentResultMinor],
    "Balance sheet liabilities and equity"
  );
  return {
    currency: trialBalance.currency,
    startDate: null,
    endDate: trialBalance.endDate,
    basis: "CUMULATIVE_POSTED_ENTRIES_TO_DATE",
    assetsMinor,
    liabilitiesMinor,
    equityMinor,
    cumulativeNetResultMinor: profitAndLoss.netResultMinor,
    liabilitiesAndEquityMinor: rightSideMinor,
    balanced: assetsMinor === rightSideMinor
  };
}
