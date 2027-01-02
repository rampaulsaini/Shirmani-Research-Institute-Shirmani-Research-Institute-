/**
 * Reject currency codes not recognized by the Node.js ICU/CLDR currency registry.
 * This is a runtime-maintained allowlist, not a guarantee of full ISO 4217 coverage.
 * CI uses Node 22, which provides Intl.supportedValuesOf("currency").
 */
const SUPPORTED_CURRENCIES = new Set(Intl.supportedValuesOf("currency"));

export function normalizeCurrencyCode(value) {
  if (typeof value !== "string") {
    throw new TypeError("INVALID_CURRENCY_CODE");
  }
  const currency = value.trim().toUpperCase();
  if (!/^[A-Z]{3}$/.test(currency) || !SUPPORTED_CURRENCIES.has(currency)) {
    throw new TypeError("INVALID_CURRENCY_CODE");
  }
  return currency;
}
