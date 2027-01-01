/**
 * ISO 4217 currency-code validation using the Node.js ICU currency registry.
 * The runtime must provide Intl.supportedValuesOf("currency") (Node 22 in CI).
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
