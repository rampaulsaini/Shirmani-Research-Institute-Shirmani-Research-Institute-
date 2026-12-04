# Yatharth Genesis Account 001

- Permanent platform identity: `YTH-0000000001`
- Account label: Shirmani Founder Account
- Registry state: `RESERVED`
- Account type: `GENESIS`
- Symbol association: YTH (proposed Yatharth Mudra)
- Blockchain network: not selected
- Wallet address: not created
- Token issuance / balance: none
- Fiat deposits, withdrawals, custody, or exchange execution: not enabled

## Meaning

The account number is a stable identifier in the Yatharth platform registry. It is designed to remain the same if the owner later binds one or more self-custody wallet addresses or uses different supported networks.

It is **not** a bank account number, payment account, blockchain address, private key, token balance, legal-tender claim, or proof that funds exist. No private key or recovery phrase is generated or stored by this registry.

## Design boundaries

1. The identity row is append-only at the application/database-trigger level; later lifecycle changes are recorded as new events.
2. A database owner can still alter database objects or restore/replace the database. Stronger tamper evidence requires external backups and/or a public blockchain anchor.
3. Wallets must be created under the account holder's own control. The platform must never ask the holder to disclose a seed phrase or private key.
4. Multi-currency display can show supported asset/network metadata. It does not mean every fiat currency can be deposited, withdrawn, or converted without payment partners.
5. A non-custodial peer-to-peer crypto exchange can reduce custody by the platform; it cannot guarantee immunity from applicable laws, chain-level restrictions, internet providers, counterparties, or fiat payment rails.
6. No public sale, minting, deposits, withdrawals, exchange execution, or income is enabled by this identity reservation.

## India launch gate

Before operating an exchange, custody, transfer, or fiat/virtual-asset conversion service, obtain jurisdiction-specific legal advice and complete applicable registration, AML/CFT, KYC, reporting, tax, consumer-protection, and security requirements. The registry alone does not authorize financial activity.

## Evidence distinction

`ACCOUNT_RESERVED` means only that this platform identity has been recorded. It does not mean `WALLET_CREATED`, `TOKEN_ISSUED`, `FUNDS_RECEIVED`, `EXCHANGE_LIVE`, or `INCOME_EARNED`.


## Canonical database verification

The canonical identity record is stored in `yatharth_account_registry`, and lifecycle state is derived from `yatharth_account_events`. The public `yatharth_accounts` relation is a read-only compatibility view over that canonical registry. The former verification table is preserved as `yatharth_accounts_legacy` for traceability; its fixed marker is historical compatibility data only.

The public lookup reports `reservation_recorded: true` only when the canonical database identity and event record exist. It deliberately returns `verified: false` because no cryptographic signature, wallet-ownership proof, independent audit, token proof, or funds verification is implemented. The historical fixed marker remains in `yatharth_accounts_legacy` only and is not exposed by the compatibility view as a proof field.
