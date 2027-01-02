import test from "node:test";
import assert from "node:assert/strict";
import {
  LedgerError,
  postJournal,
  createReversal,
  buildTrialBalance,
  buildProfitAndLoss,
  buildBalanceSheet
} from "../src/accounting/ledger.js";

const businessId = "demo-business";
const accounts = [
  { accountId: "cash", businessId, code: "1000", name: "Cash", type: "ASSET" },
  { accountId: "ar", businessId, code: "1100", name: "Accounts Receivable", type: "ASSET" },
  { accountId: "ap", businessId, code: "2000", name: "Accounts Payable", type: "LIABILITY" },
  { accountId: "capital", businessId, code: "3000", name: "Owner Capital", type: "EQUITY" },
  { accountId: "sales", businessId, code: "4000", name: "Sales Revenue", type: "INCOME" },
  { accountId: "expense", businessId, code: "5000", name: "Operating Expense", type: "EXPENSE" }
];

const base = (entryId, entryNumber, idempotencyKey, lines, extra = {}) => ({
  entryId,
  entryNumber,
  businessId,
  currency: "INR",
  entryDate: "2026-12-01",
  description: entryNumber,
  idempotencyKey,
  postedBy: "test-owner",
  postedAt: "2026-12-01T10:00:00.000Z",
  lines,
  ...extra
});

function post(input, existingEntries = []) {
  return postJournal(input, { accounts, existingEntries });
}

function mustFail(code, fn) {
  assert.throws(fn, error => error instanceof LedgerError && error.code === code);
}

test("posts six balanced sample journals and reproduces the deterministic test vector", () => {
  const inputs = [
    base("e1", "JE-001", "key-1", [
      { accountId: "cash", debitMinor: 1_000_000, creditMinor: 0 },
      { accountId: "capital", debitMinor: 0, creditMinor: 1_000_000 }
    ]),
    base("e2", "JE-002", "key-2", [
      { accountId: "cash", debitMinor: 100_000, creditMinor: 0 },
      { accountId: "sales", debitMinor: 0, creditMinor: 100_000 }
    ]),
    base("e3", "JE-003", "key-3", [
      { accountId: "ar", debitMinor: 250_000, creditMinor: 0 },
      { accountId: "sales", debitMinor: 0, creditMinor: 250_000 }
    ]),
    base("e4", "JE-004", "key-4", [
      { accountId: "expense", debitMinor: 75_000, creditMinor: 0 },
      { accountId: "ap", debitMinor: 0, creditMinor: 75_000 }
    ]),
    base("e5", "JE-005", "key-5", [
      { accountId: "cash", debitMinor: 100_000, creditMinor: 0 },
      { accountId: "ar", debitMinor: 0, creditMinor: 100_000 }
    ]),
    base("e6", "JE-006", "key-6", [
      { accountId: "ap", debitMinor: 30_000, creditMinor: 0 },
      { accountId: "cash", debitMinor: 0, creditMinor: 30_000 }
    ])
  ];
  const entries = [];
  for (const input of inputs) entries.push(post(input, entries).entry);

  const tb = buildTrialBalance(entries, accounts, { businessId, currency: "INR" });
  assert.equal(tb.balanced, true);
  assert.equal(tb.debitTotalMinor, 1_395_000);
  assert.equal(tb.creditTotalMinor, 1_395_000);
  const byId = Object.fromEntries(tb.rows.map(row => [row.accountId, row]));
  assert.equal(byId.cash.debitBalanceMinor, 1_170_000);
  assert.equal(byId.ar.debitBalanceMinor, 150_000);
  assert.equal(byId.ap.creditBalanceMinor, 45_000);
  assert.equal(byId.capital.creditBalanceMinor, 1_000_000);
  assert.equal(byId.sales.creditBalanceMinor, 350_000);
  assert.equal(byId.expense.debitBalanceMinor, 75_000);

  const pnl = buildProfitAndLoss(entries, accounts, { businessId, currency: "INR" });
  assert.equal(pnl.incomeMinor, 350_000);
  assert.equal(pnl.expenseMinor, 75_000);
  assert.equal(pnl.netResultMinor, 275_000);

  const bs = buildBalanceSheet(entries, accounts, { businessId, currency: "INR" });
  assert.equal(bs.assetsMinor, 1_320_000);
  assert.equal(bs.liabilitiesMinor, 45_000);
  assert.equal(bs.equityMinor, 1_000_000);
  assert.equal(bs.cumulativeNetResultMinor, 275_000);
  assert.equal(bs.balanced, true);
});

test("rejects a one-line journal", () => {
  mustFail("INVALID_LINES", () => post(base("bad1", "BAD-1", "bad-key-1", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 }
  ])));
});

test("rejects an unbalanced journal even when difference is one paisa", () => {
  mustFail("UNBALANCED_ENTRY", () => post(base("bad2", "BAD-2", "bad-key-2", [
    { accountId: "cash", debitMinor: 101, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])));
});

test("rejects a line with both debit and credit positive", () => {
  mustFail("INVALID_LINE_SIDE", () => post(base("bad3", "BAD-3", "bad-key-3", [
    { accountId: "cash", debitMinor: 10, creditMinor: 10 },
    { accountId: "sales", debitMinor: 0, creditMinor: 20 }
  ])));
});

test("rejects negative, fractional and unsafe monetary amounts", () => {
  for (const amount of [-1, 1.5, Number.NaN, Number.POSITIVE_INFINITY, Number.MAX_SAFE_INTEGER + 1]) {
    mustFail("INVALID_AMOUNT", () => post(base("bad4", "BAD-4", "bad-key-4-" + String(amount), [
      { accountId: "cash", debitMinor: amount, creditMinor: 0 },
      { accountId: "sales", debitMinor: 0, creditMinor: amount }
    ])));
  }
});

test("requires a real ISO timestamp with an explicit timezone for posting", () => {
  for (const postedAt of [
    "2026-12-01",
    "2026-12-01T10:00:00",
    "2026-02-30T10:00:00.000Z",
    "2026-12-01T25:00:00.000Z",
    "2026-12-01T10:00:00+14:30"
  ]) {
    mustFail("INVALID_TIMESTAMP", () => post(base("bad-time-" + postedAt, "JE-BAD-TIME", "key-bad-time-" + postedAt, [
      { accountId: "cash", debitMinor: 100, creditMinor: 0 },
      { accountId: "sales", debitMinor: 0, creditMinor: 100 }
    ], { postedAt })));
  }
  const accepted = post(base("valid-offset-time", "JE-VALID-TIME", "key-valid-time", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ], { postedAt: "2026-12-01T10:00:00+05:30" }));
  assert.equal(accepted.duplicate, false);
});

test("rejects unsupported three-letter currency codes", () => {
  mustFail("INVALID_CURRENCY", () => post(base("bad-currency", "BAD-CURRENCY", "bad-currency-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ], { currency: "XYZ" })));
});

test("rejects invalid calendar dates", () => {
  mustFail("INVALID_DATE", () => post(base("bad5", "BAD-5", "bad-key-5", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ], { entryDate: "2026-02-30" })));
});

test("rejects unknown and inactive accounts", () => {
  mustFail("UNKNOWN_ACCOUNT", () => post(base("bad6", "BAD-6", "bad-key-6", [
    { accountId: "missing", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])));
  const inactive = accounts.map(a => a.accountId === "cash" ? { ...a, isActive: false } : a);
  assert.throws(() => postJournal(base("bad7", "BAD-7", "bad-key-7", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ]), { accounts: inactive }), error => error.code === "INACTIVE_ACCOUNT");
});

test("allows posting to active accounts when the chart also contains unused inactive accounts", () => {
  const chart = [
    ...accounts,
    { accountId: "retired", businessId, code: "9999", name: "Retired Account", type: "ASSET", isActive: false }
  ];
  const result = postJournal(base("active-with-retired", "JE-ACTIVE-RETIRED", "key-active-retired", [
    { accountId: "cash", debitMinor: 250, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 250 }
  ]), { accounts: chart, existingEntries: [] });
  assert.equal(result.duplicate, false);
  assert.equal(result.entry.debitTotalMinor, 250);
});

test("rejects cross-business account references", () => {
  const mixed = accounts.map(a => a.accountId === "cash" ? { ...a, businessId: "other-business" } : a);
  assert.throws(() => postJournal(base("bad8", "BAD-8", "bad-key-8", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ]), { accounts: mixed }), error => error.code === "CROSS_BUSINESS_ACCOUNT");
});

test("same idempotency key and payload returns the original entry", () => {
  const input = base("idem1", "JE-IDEM", "idem-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ]);
  const first = post(input);
  const retry = post(input, [first.entry]);
  assert.equal(retry.duplicate, true);
  assert.equal(retry.entry.entryId, first.entry.entryId);
});

test("same idempotency key with changed payload is rejected", () => {
  const first = post(base("idem2", "JE-IDEM-2", "idem-key-2", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ]));
  const changed = base("idem3", "JE-IDEM-3", "idem-key-2", [
    { accountId: "cash", debitMinor: 200, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 200 }
  ]);
  mustFail("IDEMPOTENCY_CONFLICT", () => post(changed, [first.entry]));
});

test("draft and other-business entries do not affect scoped reports", () => {
  const posted = post(base("scope1", "JE-SCOPE", "scope-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])).entry;
  const entries = [
    posted,
    { ...posted, entryId: "draft", status: "DRAFT", lines: posted.lines },
    { ...posted, entryId: "other", businessId: "other-business" }
  ];
  const tb = buildTrialBalance(entries, accounts, { businessId, currency: "INR", startDate: "2026-12-01", endDate: "2026-12-31" });
  assert.equal(tb.debitTotalMinor, 100);
  assert.equal(tb.creditTotalMinor, 100);
});

test("reversal creates an equal-and-opposite posted journal without mutating original", () => {
  const original = post(base("orig1", "JE-ORIG", "orig-key", [
    { accountId: "cash", debitMinor: 2500, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 2500 }
  ])).entry;
  const reversalInput = createReversal(original, {
    entryId: "rev1",
    entryNumber: "JE-REV",
    idempotencyKey: "rev-key",
    entryDate: "2026-12-02",
    postedBy: "test-owner",
    postedAt: "2026-12-02T10:00:00.000Z"
  });
  const reversal = post(reversalInput, [original]).entry;
  assert.equal(original.status, "POSTED");
  assert.equal(reversal.reversalOf, original.entryId);
  assert.equal(reversal.currency, "INR");
  assert.equal(reversal.lines[0].debitMinor, 0);
  assert.equal(reversal.lines[0].creditMinor, 2500);
  assert.equal(reversal.lines[1].debitMinor, 2500);
  assert.equal(reversal.lines[1].creditMinor, 0);
});

test("rejects a reversal that does not exactly invert the original account lines and amounts", () => {
  const original = post(base("orig-exact", "JE-ORIG-EXACT", "orig-exact-key", [
    { accountId: "cash", debitMinor: 2500, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 2500 }
  ])).entry;
  const tamperedReversal = createReversal(original, {
    entryId: "rev-tampered",
    entryNumber: "JE-REV-TAMPERED",
    idempotencyKey: "rev-tampered-key",
    entryDate: "2026-12-02",
    postedBy: "test-owner",
    postedAt: "2026-12-02T10:00:00.000Z"
  });
  tamperedReversal.lines[0].creditMinor = 2400;
  tamperedReversal.lines[1].debitMinor = 2400;
  mustFail("INVALID_REVERSAL_LINES", () => post(tamperedReversal, [original]));
});

test("does not permit a second reversal of the same original", () => {
  const original = post(base("orig2", "JE-ORIG-2", "orig-key-2", [
    { accountId: "cash", debitMinor: 2500, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 2500 }
  ])).entry;
  const reversalInput = createReversal(original, {
    entryId: "rev2",
    entryNumber: "JE-REV-2",
    idempotencyKey: "rev-key-2",
    entryDate: "2026-12-02",
    postedBy: "test-owner",
    postedAt: "2026-12-02T10:00:00.000Z"
  });
  const firstReversal = post(reversalInput, [original]).entry;
  const secondInput = { ...reversalInput, entryId: "rev3", entryNumber: "JE-REV-3", idempotencyKey: "rev-key-3" };
  mustFail("ALREADY_REVERSED", () => post(secondInput, [original, firstReversal]));
});

test("posted entry and its line collection are immutable", () => {
  const entry = post(base("freeze1", "JE-FREEZE", "freeze-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])).entry;
  assert.equal(Object.isFrozen(entry), true);
  assert.equal(Object.isFrozen(entry.lines), true);
  assert.equal(Object.isFrozen(entry.lines[0]), true);
});

test("reports include explicit posted-only basis and do not call draft activity sales", () => {
  const tb = buildTrialBalance([], accounts, { businessId, currency: "INR" });
  assert.equal(tb.basis, "POSTED_ENTRIES_ONLY");
  assert.equal(tb.debitTotalMinor, 0);
  assert.equal(tb.creditTotalMinor, 0);
  assert.equal(tb.balanced, true);
});


test("balance sheet carries forward opening balances and prior-period result", () => {
  const opening = post(base("open1", "JE-OPEN", "open-key", [
    { accountId: "cash", debitMinor: 1_000_000, creditMinor: 0 },
    { accountId: "capital", debitMinor: 0, creditMinor: 1_000_000 }
  ], { entryDate: "2026-11-01" })).entry;
  const priorSale = post(base("prior-sale", "JE-PRIOR-SALE", "prior-sale-key", [
    { accountId: "cash", debitMinor: 50_000, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 50_000 }
  ], { entryDate: "2026-11-15" }), [opening]).entry;
  const priorExpense = post(base("prior-expense", "JE-PRIOR-EXP", "prior-expense-key", [
    { accountId: "expense", debitMinor: 10_000, creditMinor: 0 },
    { accountId: "cash", debitMinor: 0, creditMinor: 10_000 }
  ], { entryDate: "2026-11-20" }), [opening, priorSale]).entry;
  const sale = post(base("sale1", "JE-SALE", "sale-key", [
    { accountId: "cash", debitMinor: 100_000, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100_000 }
  ], { entryDate: "2026-12-01" }), [opening, priorSale, priorExpense]).entry;
  const expense = post(base("expense1", "JE-EXP", "expense-key", [
    { accountId: "expense", debitMinor: 20_000, creditMinor: 0 },
    { accountId: "cash", debitMinor: 0, creditMinor: 20_000 }
  ], { entryDate: "2026-12-02" }), [opening, priorSale, priorExpense, sale]).entry;

  const entries = [opening, priorSale, priorExpense, sale, expense];
  const periodPnl = buildProfitAndLoss(entries, accounts, {
    businessId, startDate: "2026-12-01", endDate: "2026-12-31", currency: "INR"
  });
  assert.equal(periodPnl.netResultMinor, 80_000);

  const bs = buildBalanceSheet(entries, accounts, {
    businessId, startDate: "2026-12-01", endDate: "2026-12-31", currency: "INR"
  });
  assert.equal(bs.assetsMinor, 1_120_000);
  assert.equal(bs.equityMinor, 1_000_000);
  assert.equal(bs.cumulativeNetResultMinor, 120_000);
  assert.equal(bs.balanced, true);
  assert.equal(bs.basis, "CUMULATIVE_POSTED_ENTRIES_TO_DATE");
});

test("supports a net loss and carries the negative result into balance-sheet equity", () => {
  const capital = post(base("loss-capital", "JE-LOSS-CAPITAL", "loss-capital-key", [
    { accountId: "cash", debitMinor: 100_000, creditMinor: 0 },
    { accountId: "capital", debitMinor: 0, creditMinor: 100_000 }
  ])).entry;
  const expense = post(base("loss-expense", "JE-LOSS-EXPENSE", "loss-expense-key", [
    { accountId: "expense", debitMinor: 150_000, creditMinor: 0 },
    { accountId: "ap", debitMinor: 0, creditMinor: 150_000 }
  ]), [capital]).entry;
  const entries = [capital, expense];

  const pnl = buildProfitAndLoss(entries, accounts, { businessId, currency: "INR" });
  assert.equal(pnl.incomeMinor, 0);
  assert.equal(pnl.expenseMinor, 150_000);
  assert.equal(pnl.netResultMinor, -150_000);

  const bs = buildBalanceSheet(entries, accounts, { businessId, currency: "INR" });
  assert.equal(bs.assetsMinor, 100_000);
  assert.equal(bs.liabilitiesMinor, 150_000);
  assert.equal(bs.equityMinor, 100_000);
  assert.equal(bs.cumulativeNetResultMinor, -150_000);
  assert.equal(bs.liabilitiesAndEquityMinor, 100_000);
  assert.equal(bs.balanced, true);
});

test("reports reject invalid dates and reversed date ranges", () => {
  for (const options of [
    { businessId, currency: "INR", startDate: "2026-02-30" },
    { businessId, currency: "INR", endDate: "2026-13-01" },
    { businessId, currency: "INR", startDate: "2026-12-31", endDate: "2026-12-01" }
  ]) {
    assert.throws(
      () => buildTrialBalance([], accounts, options),
      error => error instanceof LedgerError
        && ["INVALID_REPORT_DATE", "INVALID_REPORT_RANGE"].includes(error.code)
    );
  }
});

test("reports reject aggregate totals beyond safe integer precision", () => {
  const amount = Number.MAX_SAFE_INTEGER;
  const entries = [
    post(base("max1", "MAX-1", "max-key-1", [
      { accountId: "cash", debitMinor: amount, creditMinor: 0 },
      { accountId: "capital", debitMinor: 0, creditMinor: amount }
    ])).entry,
    post(base("max2", "MAX-2", "max-key-2", [
      { accountId: "ar", debitMinor: amount, creditMinor: 0 },
      { accountId: "ap", debitMinor: 0, creditMinor: amount }
    ])).entry
  ];
  assert.throws(
    () => buildTrialBalance(entries, accounts, { businessId, currency: "INR" }),
    error => error instanceof LedgerError && error.code === "AMOUNT_OVERFLOW"
  );
});

test("reports require an explicit business scope", () => {
  assert.throws(
    () => buildTrialBalance([], accounts, { currency: "INR" }),
    error => error instanceof LedgerError && error.code === "INVALID_FIELD"
  );
});


test("rejects duplicate account codes within one business before posting", () => {
  const duplicateCodeAccounts = [
    ...accounts,
    { accountId: "cash-alias", businessId, code: "1000", name: "Cash Alias", type: "ASSET" }
  ];
  mustFail("DUPLICATE_ACCOUNT_CODE", () => postJournal(
    base("dup-code", "JE-DUP-CODE", "key-dup-code", [
      { accountId: "cash", debitMinor: 100, creditMinor: 0 },
      { accountId: "sales", debitMinor: 0, creditMinor: 100 }
    ]),
    { accounts: duplicateCodeAccounts, existingEntries: [] }
  ));
});

test("reports reject duplicate account IDs inside the requested business", () => {
  const duplicateIdAccounts = [...accounts, { ...accounts[0], name: "Duplicate Cash Row" }];
  mustFail("DUPLICATE_ACCOUNT", () => buildTrialBalance(
    [],
    duplicateIdAccounts,
    { businessId, currency: "INR" }
  ));
});


test("journal posting requires a valid explicit currency code", () => {
  const input = base("currency-required", "JE-CURRENCY", "currency-required-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ]);
  const missing = { ...input };
  delete missing.currency;
  mustFail("INVALID_FIELD", () => post(missing));
  mustFail("INVALID_CURRENCY", () => post({ ...input, currency: "RUPEES" }));
});

test("trial balance isolates posted entries by currency", () => {
  const inr = post(base("currency-inr", "JE-INR", "currency-inr-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])).entry;
  const usd = post(base("currency-usd", "JE-USD", "currency-usd-key", [
    { accountId: "cash", debitMinor: 900, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 900 }
  ], { currency: "USD" }), [inr]).entry;

  const inrReport = buildTrialBalance([inr, usd], accounts, { businessId, currency: "INR" });
  const usdReport = buildTrialBalance([inr, usd], accounts, { businessId, currency: "USD" });
  assert.equal(inrReport.debitTotalMinor, 100);
  assert.equal(inrReport.creditTotalMinor, 100);
  assert.equal(usdReport.debitTotalMinor, 900);
  assert.equal(usdReport.creditTotalMinor, 900);
});

test("reports reject legacy posted entries without a currency instead of silently combining them", () => {
  const entry = post(base("legacy-currency", "JE-LEGACY", "legacy-currency-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])).entry;
  const legacy = { ...entry };
  delete legacy.currency;
  mustFail("ENTRY_CURRENCY_REQUIRED", () =>
    buildTrialBalance([legacy], accounts, { businessId, currency: "INR" })
  );
});

test("reversal cannot change the original journal currency", () => {
  const original = post(base("currency-original", "JE-CURRENCY-ORIGINAL", "currency-original-key", [
    { accountId: "cash", debitMinor: 100, creditMinor: 0 },
    { accountId: "sales", debitMinor: 0, creditMinor: 100 }
  ])).entry;
  const reversal = createReversal(original, {
    entryId: "currency-reversal",
    entryNumber: "JE-CURRENCY-REVERSAL",
    idempotencyKey: "currency-reversal-key",
    entryDate: "2026-12-02",
    postedBy: "test-owner",
    postedAt: "2026-12-02T10:00:00.000Z"
  });
  mustFail("REVERSAL_CURRENCY_MISMATCH", () =>
    post({ ...reversal, currency: "USD" }, [original])
  );
});
