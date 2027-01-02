import test from "node:test";
import assert from "node:assert/strict";
import { LedgerEngine } from "../src/vyaparos-ledger.js";

function seededLedger() {
  const ledger = new LedgerEngine({ currency: "INR" });
  ledger.createAccount({ accountId: "cash", name: "Cash", type: "ASSET" });
  ledger.createAccount({ accountId: "capital", name: "Owner Capital", type: "EQUITY" });
  ledger.createAccount({ accountId: "sales", name: "Sales", type: "INCOME" });
  ledger.createAccount({ accountId: "expense", name: "Office Expense", type: "EXPENSE" });
  return ledger;
}

test("rejects unsupported three-letter currency codes", () => {
  assert.throws(() => new LedgerEngine({ currency: "XYZ" }), /INVALID_CURRENCY_CODE/);
});

test("posts a balanced journal and produces a balanced trial balance", () => {
  const ledger = seededLedger();
  const posted = ledger.postJournal({
    entryId: "J-001", idempotencyKey: "idem-001", date: "2026-12-31",
    description: "Opening capital", lines: [
      { accountId: "cash", debitMinor: 100000 },
      { accountId: "capital", creditMinor: 100000 }
    ]
  });
  assert.equal(posted.status, "POSTED");
  assert.equal(posted.debitTotalMinor, 100000);
  assert.equal(posted.creditTotalMinor, 100000);
  assert.equal(ledger.trialBalance().balanced, true);
  assert.equal(ledger.trialBalance().debitMinor, 100000);
});

test("rejects an unbalanced journal without creating a partial entry", () => {
  const ledger = seededLedger();
  assert.throws(() => ledger.postJournal({
    entryId: "J-BAD", idempotencyKey: "idem-bad", date: "2026-12-31",
    description: "Unbalanced", lines: [
      { accountId: "cash", debitMinor: 10000 },
      { accountId: "capital", creditMinor: 9999 }
    ]
  }), /equal, non-zero/);
  assert.equal(ledger.getJournal("J-BAD"), null);
  assert.equal(ledger.trialBalance().debitMinor, 0);
});

test("rejects invalid amounts, unknown accounts, malformed dates and currency mismatch", () => {
  const ledger = seededLedger();
  const base = {
    entryId: "J-002", idempotencyKey: "idem-002", date: "2026-12-31",
    description: "Test", lines: [
      { accountId: "cash", debitMinor: 100 },
      { accountId: "capital", creditMinor: 100 }
    ]
  };
  assert.throws(() => ledger.postJournal({ ...base, entryId: "J-003", idempotencyKey: "idem-003", date: "2026-02-30" }), /real calendar date/);
  assert.throws(() => ledger.postJournal({ ...base, entryId: "J-004", idempotencyKey: "idem-004", currency: "USD" }), /currency/);
  assert.throws(() => ledger.postJournal({ ...base, entryId: "J-005", idempotencyKey: "idem-005", lines: [
    { accountId: "cash", debitMinor: -1 }, { accountId: "capital", creditMinor: 1 }
  ] }), /non-negative safe integer/);
  assert.throws(() => ledger.postJournal({ ...base, entryId: "J-006", idempotencyKey: "idem-006", lines: [
    { accountId: "missing", debitMinor: 1 }, { accountId: "capital", creditMinor: 1 }
  ] }), /Unknown account/);
});

test("idempotent retry returns the original posting and never duplicates totals", () => {
  const ledger = seededLedger();
  const payload = {
    entryId: "J-007", idempotencyKey: "idem-007", date: "2026-12-31",
    description: "Capital", lines: [
      { accountId: "cash", debitMinor: 500 }, { accountId: "capital", creditMinor: 500 }
    ]
  };
  assert.equal(ledger.postJournal(payload).duplicate, false);
  assert.equal(ledger.postJournal(payload).duplicate, true);
  assert.equal(ledger.trialBalance().debitMinor, 500);
  assert.throws(() => ledger.postJournal({ ...payload, description: "Changed" }), /different journal/);
});

test("reversal creates an equal opposite journal while preserving original", () => {
  const ledger = seededLedger();
  ledger.postJournal({
    entryId: "J-008", idempotencyKey: "idem-008", date: "2026-12-31",
    description: "Capital", lines: [
      { accountId: "cash", debitMinor: 750 }, { accountId: "capital", creditMinor: 750 }
    ]
  });
  const reversal = ledger.reverseJournal({
    reversalEntryId: "J-009", idempotencyKey: "idem-009",
    originalEntryId: "J-008", date: "2026-12-31", reason: "Correction"
  });
  assert.equal(reversal.status, "POSTED");
  const retry = ledger.reverseJournal({
    reversalEntryId: "J-009", idempotencyKey: "idem-009",
    originalEntryId: "J-008", date: "2026-12-31", reason: "Correction"
  });
  assert.equal(retry.duplicate, true);
  assert.equal(ledger.getJournal("J-008").lines[0].debitMinor, 750);
  assert.equal(ledger.getJournal("J-009").reversesEntryId, "J-008");
  assert.equal(ledger.trialBalance().balanced, true);
  assert.equal(ledger.trialBalance().debitMinor, 1500);
  assert.equal(ledger.trialBalance().creditMinor, 1500);
  assert.throws(() => ledger.reverseJournal({
    reversalEntryId: "J-010", idempotencyKey: "idem-010",
    originalEntryId: "J-008", date: "2026-12-31", reason: "Second reversal"
  }), /already been reversed/);
});

test("requires exactly one positive side per line and rejects duplicate account IDs", () => {
  const ledger = seededLedger();
  assert.throws(() => ledger.createAccount({ accountId: "cash", name: "Duplicate", type: "ASSET" }), /already exists/);
  assert.throws(() => ledger.postJournal({
    entryId: "J-011", idempotencyKey: "idem-011", date: "2026-12-31",
    description: "Invalid line", lines: [
      { accountId: "cash", debitMinor: 10, creditMinor: 10 },
      { accountId: "capital", creditMinor: 20 }
    ]
  }), /either debit or credit/);
});
