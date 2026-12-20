# SRI Product Source Audit — SP-0901 to SP-0950

Date: 2026-12-20  
Scope: read-only static inspection of 50 production HTML files on `main`.  
Decision: **0/50 independently certified READY_FOR_SALE**. No production assets changed; no deployment, publication, dispatch, or buyer contact.

## Findings

- 50/50 files exist and are readable.
- 50/50 contain the same ten generic handlers: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`; the simple game also uses `move`.
- All 50 load QRCode.js from `cdnjs.cloudflare.com`.
- No `fetch()`, XMLHttpRequest, WebSocket, `eval()`, or `new Function` detected.
- SP-0901 sample inspection confirms the shared production-page template and dispatch metadata `NO`; generic handler names and product passport labels are not proof of specialist functionality or independent QC.
- Static source inspection is not browser/device acceptance, accessibility testing, security certification, rights/provenance clearance, customer acceptance, or proof of revenue.

## Coverage

Source inspection through SP-0950: 950/5,000 = **19%**. This is source-inspection coverage only—not product completion or sale readiness.

## File inventory (Git blob SHAs)

| Product | Bytes | Git blob SHA |
|---|---:|---|
| SP-901 | 7059 | `7ce6833232ea0ea7661add038a5aa56d45df3c37` |
| SP-902 | 6941 | `0fc797c6abc6280d65e994f5904de374768a9dfa` |
| SP-903 | 6881 | `750d25bdbc3aa276a826e74ae14ce952b0976c59` |
| SP-904 | 6817 | `8cc857076fcb44aae195ae292d448d0a3bb5ea92` |
| SP-905 | 6952 | `8411d3d615469622dcb17ec07cc8d3a21f2fadec` |
| SP-906 | 7002 | `35503817d50cd69dd5e5a3b7e021ecccda3d7f15` |
| SP-907 | 6778 | `f33040531e4ee57947305f3d76305bd84a2d3619` |
| SP-908 | 6811 | `30ed74e07d6b5fa14795e22ebee848652a9ee5eb` |
| SP-909 | 6918 | `8541ad299d2a8e21f7e94955f498248f4c9b3b16` |
| SP-910 | 6891 | `f5d8f9274ff776454f6d10fba1c29357ad8b225e` |
| SP-911 | 6910 | `7a32b1403bdf03e9c4d7bbe9f4ce13f5e64e4cd1` |
| SP-912 | 6824 | `db3decb19396e6d789b59a2a3499c2f8b6ee624b` |
| SP-913 | 6870 | `36c71c659f53a9dcdea4477783f0c218f887e53d` |
| SP-914 | 6867 | `1222ecf1a08bf81bfb3c6b57da07c95730720c30` |
| SP-915 | 7082 | `59b142b1f9a52f6879de46bb0cd7536faaf378b3` |
| SP-916 | 6896 | `584ecf032881476fed06a48f568ef9437ae7fbd1` |
| SP-917 | 6871 | `190c10c797631f1868ac2171f8d6ba3c68cf7185` |
| SP-918 | 6965 | `d42bff123eaa1e92262d88b39fa73a342acf8b03` |
| SP-919 | 6973 | `5dfb5ae4b2c30b1fd5a36f701a81951203db7d99` |
| SP-920 | 6847 | `af3994499ac372ec6a7fc37c9deab0ccca470300` |
| SP-921 | 6929 | `37495a0e70535c26d0bdaedfecfbab614faa43ab` |
| SP-922 | 6897 | `40cdfd65ac67c0434ec69df340f71b507a9a489b` |
| SP-923 | 6826 | `0f632f79de6b49de3d228f5b4860545554fc3a4c` |
| SP-924 | 6875 | `ec0b4ca04daec3c672e2194e053db979efc2f0a1` |
| SP-925 | 6903 | `44112ada5532d79397c7fe63ada8893d2b61e19f` |
| SP-926 | 7052 | `be6d32feab16b26f67be10f0142a2de6608c7e54` |
| SP-927 | 6913 | `e54b9b9d6134d8b5e279a90bf033f86f7b411d48` |
| SP-928 | 6874 | `8a84e14b14fb27030eb38dae0b7c8a702c21cab5` |
| SP-929 | 6817 | `72f055f46d481b9d6efff48dd78bdff8bb3ee1cd` |
| SP-930 | 6945 | `7aba402849c5560021444fa4a9829a44d6383180` |
| SP-931 | 7002 | `b6b2fc48fae75a2d5f1cf984a73136d38f4d362c` |
| SP-932 | 6764 | `79d7eb0f479dfa363b08d27e6e8b92f03a50ec75` |
| SP-933 | 6818 | `c3e18cce224751323e4a7440bbb6fcdfc3c42fe8` |
| SP-934 | 6904 | `d0457f6af2e70c46cf318224be69da896d0f239a` |
| SP-935 | 6877 | `243d1bdc4c4f19d812179bf744de61a09178d548` |
| SP-936 | 6910 | `b62be67dcf584b84c749731e739c7e51860fccc1` |
| SP-937 | 6838 | `8d9d8384e752fafc45f200113b9480b29bd8790b` |
| SP-938 | 6884 | `6a9fc9be112a0f119eef390c5c0475a34394aaeb` |
| SP-939 | 6874 | `8a99857320c95e69a2a21751d8eed60797a3f4ec` |
| SP-940 | 7040 | `5eebc1eb3a5e830b49662b91c718c1121c28017f` |
| SP-941 | 6910 | `ce9ac13d913c3494087e52da228cb1d31bdd5644` |
| SP-942 | 6871 | `d8f79ef1b966bb9a44cbab031b2e8c894ca7ad97` |
| SP-943 | 6972 | `54c7499776c91e1a0dda4b4120c3928e88beb23f` |
| SP-944 | 6973 | `4ac89b3f3082c6410ba6d0cfe7267c8899f33798` |
| SP-945 | 6847 | `74230814a1593c5546cf98d6d0116b6443a380c0` |
| SP-946 | 6943 | `b3f635203f6f48a8222df14b9a39e802a6a53cc1` |
| SP-947 | 6918 | `aa9718eaed5ddd6a21b6d450e502d93f73b58505` |
| SP-948 | 6840 | `eb0a7e9ea9e4ab90347e548d006300ab22ff9817` |
| SP-949 | 6882 | `80477c0ed0392c9cec000a3243b88ed8dfce7411` |
| SP-950 | 6938 | `67930363b735589485890f3cb5d56f7bed617711` |

## Gate result

- Source presence: PASS 50/50.
- Shared handler and CDN dependency findings: recorded.
- Network API / dynamic-code scan: no matches in this batch.
- Product-specific independent functional/browser QA: NOT RUN.
- Rights, support, owner-approved commercial terms, payment and fulfilment: NOT ESTABLISHED.
- **READY_FOR_SALE: 0/50.**

Continue prioritising product-specific validation and remediation over treating catalogue page count as commercial progress. Do not match this batch to existing buyers until a product-specific implementation passes functional, rights, commercial and fulfilment release gates.
