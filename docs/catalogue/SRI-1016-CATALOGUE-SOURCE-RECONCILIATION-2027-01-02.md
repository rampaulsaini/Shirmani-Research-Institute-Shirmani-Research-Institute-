# SRI 1,016 Mission — Catalogue Source Reconciliation

Date: 2027-01-02
Scope: read-only comparison of the two existing catalogue sources. No product was added, renamed, tested, published, priced, or dispatched.

## Sources compared

1. `generated/product-production-assets.json`
   - SHA: `4a9643086a5a15440f5900b45d7f4d99ced41aaf`
   - Generated: `2026-10-06T12:42:23.756250+00:00`
   - Declared products: 1,016
2. `generated/1000-digital-products.json`
   - SHA: `3840fae7b00f8bf19d413ab82a705d9462c60892`
   - Generated: `2026-12-28T02:33:14.163551+00:00`
   - Declared products: 5,000

## Exact comparison result

- All 1,016 IDs from the 1,016 source are present in the 5,000 source.
- All 1,016 product names match exactly.
- All 1,016 engine assignments match exactly.
- The 5,000 source contains 3,984 additional IDs, from SP-1017 through SP-5000.
- No missing ID, name difference, or engine difference was found in the 1,016-record overlap.

## Scope decision

The current owner-directed mission remains exactly the original 1,016 products, SP-0001 through SP-1016. The 3,984 additional catalogue rows are not silently added to this mission and are not treated as newly approved products. They are outside this scope unless the owner explicitly changes it.

This resolves a source-count ambiguity: the 1,016 records are not a separate competing identity set; they are an exact matching subset of the later 5,000-record catalogue.

## Important distinction

Matching identity/name/engine across two catalogue files proves catalogue continuity only. It does not prove that any product function works, that a customer can use it successfully, that price/terms are approved, or that it is BUY-READY.

## Next work that avoids repeated effort

Keep one canonical 1,016-ID scope and map each ID to its shared engine. Review the shared engine once per distinct behaviour, then assess only meaningful product-specific differences. Do not run 1,016 duplicate tests or expand scope to the additional 3,984 rows.
