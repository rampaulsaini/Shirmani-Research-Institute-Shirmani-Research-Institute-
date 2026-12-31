const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const ID = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,79}$/;

function fail(message) {
  throw new TypeError(message);
}

function validId(value, label) {
  if (typeof value !== "string" || !ID.test(value)) fail(`${label} must be a non-empty safe identifier`);
}

function validDate(value) {
  if (typeof value !== "string" || !ISO_DATE.test(value)) return false;
  const date = new Date(`${value}T00:00:00.000Z`);
  return Number.isFinite(date.getTime()) && date.toISOString().slice(0, 10) === value;
}

function normalizeLines(lines) {
  if (!Array.isArray(lines) || lines.length < 2) fail("A journal needs at least two lines");
  return lines.map((line, index) => {
    if (!line || typeof line !== "object" || Array.isArray(line)) fail(`Line ${index + 1} must be an object`);
    validId(line.accountId, `Line ${index + 1} accountId`);
    const debitMinor = line.debitMinor ?? 0;
    const creditMinor = line.creditMinor ?? 0;
    if (!Number.isSafeInteger(debitMinor) || debitMinor < 0) fail(`Line ${index + 1} debitMinor must be a non-negative safe integer`);
    if (!Number.isSafeInteger(creditMinor) || creditMinor < 0) fail(`Line ${index + 1} creditMinor must be a non-negative safe integer`);
    if ((debitMinor > 0) === (creditMinor > 0)) fail(`Line ${index + 1} must have either debit or credit, not both or neither`);
    return Object.freeze({ accountId: line.accountId, debitMinor, creditMinor, memo: String(line.memo ?? "").slice(0, 240) });
  });
}

function canonicalPayload(entry) {
  return JSON.stringify({
    entryId: entry.entryId,
    idempotencyKey: entry.idempotencyKey,
    date: entry.date,
    description: entry.description,
    currency: entry.currency,
    lines: entry.lines,
    reversesEntryId: entry.reversesEntryId
  });
}

/**
 * In-memory accounting core for deterministic testing and prototypes.
 * It is NOT a database, multi-user ledger, statutory accounting product or
 * durable store. All amounts are integer minor units (e.g. paise for INR).
 */
export class LedgerEngine {
  #accounts = new Map();
  #entries = new Map();
  #idempotency = new Map();

  constructor({ currency = "INR" } = {}) {
    if (typeof currency !== "string" || !/^[A-Z]{3}$/.test(currency)) fail("currency must be a three-letter uppercase code");
    this.currency = currency;
  }

  createAccount({ accountId, name, type }) {
    validId(accountId, "accountId");
    if (this.#accounts.has(accountId)) fail("Account already exists");
    if (typeof name !== "string" || !name.trim() || name.length > 120) fail("Account name is required and must be at most 120 characters");
    if (!["ASSET", "LIABILITY", "EQUITY", "INCOME", "EXPENSE"].includes(type)) fail("Unsupported account type");
    const account = Object.freeze({ accountId, name: name.trim(), type });
    this.#accounts.set(accountId, account);
    return { ...account };
  }

  postJournal({ entryId, idempotencyKey, date, description, currency = this.currency, lines, reversesEntryId = null }) {
    validId(entryId, "entryId");
    validId(idempotencyKey, "idempotencyKey");
    if (!validDate(date)) fail("date must be a real calendar date in YYYY-MM-DD format");
    if (typeof description !== "string" || !description.trim() || description.length > 500) fail("description is required and must be at most 500 characters");
    if (currency !== this.currency) fail("Journal currency must match ledger currency");
    const normalizedLines = normalizeLines(lines);
    let debitTotal = 0;
    let creditTotal = 0;
    for (const line of normalizedLines) {
      if (!this.#accounts.has(line.accountId)) fail(`Unknown account: ${line.accountId}`);
      debitTotal += line.debitMinor;
      creditTotal += line.creditMinor;
      if (!Number.isSafeInteger(debitTotal) || !Number.isSafeInteger(creditTotal)) fail("Journal total exceeds safe integer range");
    }
    if (debitTotal <= 0 || debitTotal !== creditTotal) fail("Journal must have equal, non-zero debit and credit totals");
    const entry = Object.freeze({
      entryId, idempotencyKey, date, description: description.trim(), currency,
      lines: Object.freeze(normalizedLines),
      debitTotalMinor: debitTotal, creditTotalMinor: creditTotal,
      status: "POSTED", postedAt: null, reversesEntryId
    });
    const payload = canonicalPayload(entry);
    const prior = this.#idempotency.get(idempotencyKey);
    if (prior) {
      if (prior.payload !== payload) fail("Idempotency key was already used for a different journal");
      return { ...prior.entry, lines: prior.entry.lines.map(line => ({ ...line })), duplicate: true };
    }
    if (this.#entries.has(entryId)) fail("Entry ID already exists");
    this.#entries.set(entryId, entry);
    this.#idempotency.set(idempotencyKey, { payload, entry });
    return { ...entry, lines: entry.lines.map(line => ({ ...line })), duplicate: false };
  }

  reverseJournal({ reversalEntryId, idempotencyKey, originalEntryId, date, reason }) {
    validId(originalEntryId, "originalEntryId");
    validId(reversalEntryId, "reversalEntryId");
    validId(idempotencyKey, "idempotencyKey");
    if (typeof reason !== "string" || !reason.trim() || reason.length > 500) fail("A reversal reason is required");
    const reversalDescription = `Reversal of ${originalEntryId}: ${reason.trim()}`;
    const prior = this.#idempotency.get(idempotencyKey);
    if (prior) {
      const priorEntry = prior.entry;
      if (priorEntry.entryId !== reversalEntryId || priorEntry.reversesEntryId !== originalEntryId ||
          priorEntry.date !== date || priorEntry.description !== reversalDescription) {
        fail("Idempotency key was already used for a different reversal");
      }
      return { ...priorEntry, lines: priorEntry.lines.map(line => ({ ...line })), duplicate: true };
    }
    const original = this.#entries.get(originalEntryId);
    if (!original) fail("Original journal does not exist");
    if ([...this.#entries.values()].some(entry => entry.reversesEntryId === originalEntryId)) fail("Journal has already been reversed");
    return this.postJournal({
      entryId: reversalEntryId,
      idempotencyKey,
      date,
      description: reversalDescription,
      currency: original.currency,
      reversesEntryId: originalEntryId,
      lines: original.lines.map(line => ({
        accountId: line.accountId,
        debitMinor: line.creditMinor,
        creditMinor: line.debitMinor,
        memo: `Reversal: ${line.memo}`
      }))
    });
  }

  getJournal(entryId) {
    const entry = this.#entries.get(entryId);
    return entry ? { ...entry, lines: entry.lines.map(line => ({ ...line })) } : null;
  }

  trialBalance() {
    const totals = new Map([...this.#accounts.keys()].map(id => [id, { debitMinor: 0, creditMinor: 0 }]));
    for (const entry of this.#entries.values()) {
      for (const line of entry.lines) {
        const total = totals.get(line.accountId);
        total.debitMinor += line.debitMinor;
        total.creditMinor += line.creditMinor;
      }
    }
    const rows = [...this.#accounts.values()].map(account => {
      const total = totals.get(account.accountId);
      return { ...account, ...total, netDebitMinor: total.debitMinor - total.creditMinor };
    });
    const debitMinor = rows.reduce((sum, row) => sum + row.debitMinor, 0);
    const creditMinor = rows.reduce((sum, row) => sum + row.creditMinor, 0);
    return { currency: this.currency, rows, debitMinor, creditMinor, balanced: debitMinor === creditMinor };
  }
}
