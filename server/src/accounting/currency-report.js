/**
 * Exact minor-unit aggregation for verified payment exports.
 * Never sum amounts across currencies and never infer FX conversion.
 */
export function summarizeVerifiedIncome(rows) {
  const totals = new Map();

  for (const row of rows) {
    const currency = String(row.currency || "").trim().toUpperCase();
    if (!/^[A-Z]{3}$/.test(currency)) {
      throw new TypeError("INVALID_CURRENCY_CODE");
    }

    // PostgreSQL BIGINT values arrive as decimal strings. Reject JS numbers:
    // precision may already have been lost before this function receives them.
    const rawAmount = row.amount_minor;
    if (typeof rawAmount !== "string") {
      throw new TypeError("INVALID_MINOR_UNIT_AMOUNT");
    }
    if (/^-[0-9]+$/.test(rawAmount)) {
      throw new RangeError("NEGATIVE_MINOR_UNIT_AMOUNT");
    }
    if (!/^(0|[1-9][0-9]*)$/.test(rawAmount)) {
      throw new TypeError("INVALID_MINOR_UNIT_AMOUNT");
    }
    const amount = BigInt(rawAmount);

    const current = totals.get(currency) || { currency, verified_paid_orders: 0, total_minor_units: 0n };
    current.verified_paid_orders += 1;
    current.total_minor_units += amount;
    totals.set(currency, current);
  }

  return [...totals.values()]
    .sort((a, b) => a.currency.localeCompare(b.currency))
    .map(item => ({
      currency: item.currency,
      verified_paid_orders: item.verified_paid_orders,
      total_minor_units: item.total_minor_units.toString()
    }));
}
