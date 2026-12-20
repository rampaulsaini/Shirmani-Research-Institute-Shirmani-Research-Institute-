# SRI Product Source Audit — SP-0501–SP-0550

- Audit date: 2026-12-20
- Repository: `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`
- Source ref: `main`
- Scope: read-only source-level inspection of 50 catalogue records, 50 production HTML assets, shared handler fingerprints, and declared module paths.
- No production files changed. No browser/device runtime test, independent QA, rights review, customer acceptance, dispatch, or sales test was performed.

## Results

1. **Production HTML assets:** 50/50 fetched successfully from `products/production/sp-0501.html` through `sp-0550.html`.
2. **Handler fingerprints:** all 50 pages contain the same nine shared function definitions: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`. This is evidence of a shared generic handler set, not 50 distinct specialized implementations.
3. **Declared module paths:** all 25 distinct paths declared by these 50 catalogue records returned GitHub 404 when checked under `products/modules/`: calculator, text, seo, data, draw, pixel, game, quiz, research, productivity, media, commerce, access, visual, quality, ai, nlp, quantum, engineering, knowledge, time, files, marketing, creator, nature.
4. **Interpretation of module-path gap:** missing module files indicate a catalogue/generator path inconsistency. They do not by themselves prove the production HTML pages cannot execute, because the inspected pages embed their handlers inline.
5. **Commercial readiness:** no product in this batch is promoted to READY_FOR_SALE by this audit. Catalogue labels, price fields, QR payloads, QC identifiers, and `PRODUCED` state are metadata, not independent QA, rights clearance, buyer acceptance, dispatch, or settled revenue.
6. **Required next tests:** inspect representative HTML for each shared handler; execute browser tests across mobile/desktop; verify outputs and edge cases; confirm rights/dependencies; repair or formally retire stale module references; record independent QA and owner approval before any listing or sale.

## Production asset blob SHAs

| Product | Blob SHA |
|---|---|
| SP-0501 | `e3c135592499a441d62b4b61521ab1e682aad521` |
| SP-0502 | `04ecc7984642d2cadfb64e19c3afa3168387f079` |
| SP-0503 | `aaafd54b87e69a77f286af6e208577737f78fc3d` |
| SP-0504 | `6b3d33bd520e105dd930f1d8d90318b368a207fa` |
| SP-0505 | `69bc2d5b0bc704533c736c88dc3d6add80d7a3fa` |
| SP-0506 | `b69ae197d4fd973b3317e4fadafe4bd09fff602f` |
| SP-0507 | `1edd5de2cd3e92e6cb5686cbddb4f26931b8603c` |
| SP-0508 | `91b70467881b8b691e0d6c1788c95a3d130bacae` |
| SP-0509 | `aebc0d4a5b56cea408800ad5dc1551cc3c1be20e` |
| SP-0510 | `6601a768af7e7e9cce3ea0bfb19588b02f8dcb70` |
| SP-0511 | `bc46eec57cc15399ff6cca5665175c26ac567751` |
| SP-0512 | `022d41e9b0d3e1eef837200cec23574b3a3cf6c3` |
| SP-0513 | `85481b64dd72e7f3567b4b39d385cbb2bd3392c1` |
| SP-0514 | `2d18cee8b611a93ccad0f329ed2fb119a66dbeef` |
| SP-0515 | `09213cd4bb0f9d63c7af1cf426b42ecffc10db33` |
| SP-0516 | `fa8df23c079d7a0e4b452ebb425d55aa1b5250ee` |
| SP-0517 | `ad61763d1d6ac6daacea9d8568a6a362a99ac111` |
| SP-0518 | `301c3df90bbe2dc94a071b34023bfeef35dc8c5b` |
| SP-0519 | `e7cafc9a2c679300422bf38d9ebb0540130b6382` |
| SP-0520 | `dc036c5328f25ea4dd5bc2489abb0cd7fd1c1ff1` |
| SP-0521 | `51b01a0254f5e80aa053ebd289528967bf8d04f4` |
| SP-0522 | `564004992f65252167caf03019aaf5eb4252e99b` |
| SP-0523 | `1dec964559a201cb4e341b3b20e390b0d6fc6f14` |
| SP-0524 | `061ec193c9b5a0dede64a8e9b050d81f0ab9cc78` |
| SP-0525 | `b84aa5db4fabfca1819cb07075256d978bb6905e` |
| SP-0526 | `cdd12dce4426232b705bac26f1eb0f6e3adf908a` |
| SP-0527 | `525798f36ab2a8b87e2a3b84aee81f479454bed2` |
| SP-0528 | `c6c5878a2a561ecb572a4fb9cb7d69bb01b8a333` |
| SP-0529 | `d3b90419b998434d0770649b5e87851ae7457d2d` |
| SP-0530 | `6438c50ff38f18f94070fd0d73fb58e824b7600f` |
| SP-0531 | `af6b8c4b3d4cb41e5977eed6e0b9cedfa3bb6c20` |
| SP-0532 | `319e3c60535b68b326bc1fa348ae5d05aeabcb47` |
| SP-0533 | `3adf738426baa5f7fde8cac7476ebd2f8a980c45` |
| SP-0534 | `37a8218e92a2f29b047b3b6520ffe0ece2be3c78` |
| SP-0535 | `158654b8a9d72614cf3ae1d716b4312767805580` |
| SP-0536 | `c79d389c3102d68e1089120abb9d320a883f926b` |
| SP-0537 | `42e26d510148a46e050c175eae1f544feeb7d049` |
| SP-0538 | `e4e9c65bcfd8628e026ceff28d9fd4e3cfd3ad6e` |
| SP-0539 | `76a00e71067d1f25d8515f1182af0d0175626981` |
| SP-0540 | `5581b301604cda45e04d6c526f037aa422f1cf6e` |
| SP-0541 | `9cec94c18d5ddeb3ec8048f1ae1ef105fb516ec7` |
| SP-0542 | `4b7c211df6385714fcb197e7669c905b8c063de0` |
| SP-0543 | `4abbbd4ae79ba4499723f22b195f652af3ca4ebf` |
| SP-0544 | `f21f1b48524acb14cf6a302a290f43cca9a31861` |
| SP-0545 | `95c3339991ab7b23eea615df0d51b0c641b9fd18` |
| SP-0546 | `3fba21c4871e6630fb140f8c799c58b2be2fbc55` |
| SP-0547 | `95706657a33c7fd601fd8bf72081841cfed5c5fb` |
| SP-0548 | `9b97bbf180da1ad3c538b198abcce00a2d8ac77c` |
| SP-0549 | `451a7917c882a47d9808717626ca817133166873` |
| SP-0550 | `5de9eb30ea897b7ae4569b85a6a56a7011363f64` |

## Module-path check

All 25 declared `products/modules/*.html` paths listed above returned 404 on `main` at audit time. Recheck after any generator/path correction.

## Audit conclusion

- Production HTML existence: **50/50**
- Distinct handler families present in each page: **same shared nine-handler set**
- Declared module paths found: **0/25**
- Browser/device execution: **NOT TESTED**
- Independent READY_FOR_SALE: **0 established by this audit**
- Dispatch / customer acceptance / settled income: **no evidence established**

This report is a source audit only; it does not certify functionality, safety, legal rights, product quality, or commercial readiness.
