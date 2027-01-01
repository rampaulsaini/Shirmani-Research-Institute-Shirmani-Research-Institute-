import assert from "node:assert/strict";
import test from "node:test";
import { summarizeVerifiedIncome } from "../src/accounting/currency-report.js";

test("verified income totals are kept separate for each currency", () => {
  const result = summarizeVerifiedIncome([
    { currency: "INR", amount_minor: "10000" },
    { currency: "USD", amount_minor: "10000" },
    { currency: "INR", amount_minor: "250" },
    { currency: "usd", amount_minor: "5" }
  ]);

  assert.deepEqual(result, [
    { currency: "INR", verified_paid_orders: 2, total_minor_units: "10250" },
    { currency: "USD", verified_paid_orders: 2, total_minor_units: "10005" }
  ]);
});

test("verified income summaries preserve large exact integer minor-unit totals", () => {
  const result = summarizeVerifiedIncome([
    { currency: "INR", amount_minor: "900719925474099312345" },
    { currency: "INR", amount_minor: "7" }
  ]);

  assert.deepEqual(result, [
    { currency: "INR", verified_paid_orders: 2, total_minor_units: "900719925474099312352" }
  ]);
});

test("verified income summary handles empty records", () => {
  assert.deepEqual(summarizeVerifiedIncome([]), []);
});

test("verified income summary rejects invalid currency codes and amounts", () => {
  assert.throws(() => summarizeVerifiedIncome([{ currency: "RUPEES", amount_minor: "100" }]), /INVALID_CURRENCY_CODE/);
  assert.throws(() => summarizeVerifiedIncome([{ currency: "XYZ", amount_minor: "100" }]), /INVALID_CURRENCY_CODE/);
  assert.throws(() => summarizeVerifiedIncome([{ currency: "INR", amount_minor: "not-a-number" }]), /INVALID_MINOR_UNIT_AMOUNT/);
  assert.throws(() => summarizeVerifiedIncome([{ currency: "INR", amount_minor: "-1" }]), /NEGATIVE_MINOR_UNIT_AMOUNT/);
});

test("verified income rejects ambiguous or precision-unsafe minor-unit inputs", () => {
  for (const amount of ["", " ", "01", "1.5", "+1", "1e3", " 1", "1 "]) {
    assert.throws(
      () => summarizeVerifiedIncome([{ currency: "INR", amount_minor: amount }]),
      /INVALID_MINOR_UNIT_AMOUNT/
    );
  }
  assert.throws(
    () => summarizeVerifiedIncome([{ currency: "INR", amount_minor: true }]),
    /INVALID_MINOR_UNIT_AMOUNT/
  );
  assert.throws(
    () => summarizeVerifiedIncome([{ currency: "INR", amount_minor: 9007199254740992 }]),
    /INVALID_MINOR_UNIT_AMOUNT/
  );
});
