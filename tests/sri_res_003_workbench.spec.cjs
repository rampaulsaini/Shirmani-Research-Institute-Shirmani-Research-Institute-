const { chromium } = require('playwright');
const path = require('node:path');
const assert = require('node:assert/strict');

const file = path.resolve('showroom/research-summary-workbench.html');
const url = 'file://' + file;

(async () => {
  const browser = await chromium.launch({ headless: true });
  try {
    for (const viewport of [{ width: 1365, height: 900 }, { width: 390, height: 844 }]) {
      const context = await browser.newContext({ viewport, acceptDownloads: true });
      const page = await context.newPage();
      const errors = [];
      page.on('pageerror', error => errors.push(error.message));
      await page.goto(url);
      await page.locator('#topic').fill('Accessibility basics for small-business websites');
      await page.locator('#objective').fill('Summarize evidence-based accessibility basics and their limits.');
      await page.locator('#audience').fill('Small business owners');
      await page.locator('#addSource').click();
      const source = page.locator('.source').first();
      await source.locator('.url').fill('not-a-valid-url');
      await source.locator('.author').fill('W3C');
      await source.locator('.date').fill('2026-12-31');
      await source.locator('.supports').fill('WCAG accessibility principles');
      await source.locator('.status').selectOption('PRIMARY_REVIEWED');
      await page.locator('#addClaim').click();
      const claim = page.locator('.claim').first();
      await claim.locator('.claimtext').fill('Accessibility should consider perceivable, operable, understandable and robust content.');
      await claim.locator('.sourceids').fill('S1');
      await claim.locator('.evidence').fill('Reviewed source section describing the four principles.');
      await claim.locator('.counter').fill('A single source does not prove a website conforms.');
      await claim.locator('.uncertainty').fill('No individual website audit performed.');
      await claim.locator('.decision').selectOption('PARTIAL');
      await claim.locator('.reviewer').fill('Internal QA / 2026-12-31');
      await page.locator('#generate').click();
      assert.match(await page.locator('#output').innerText(), /URL केवल http/);
      await source.locator('.url').fill('https://www.w3.org/TR/WCAG22/');
      await page.locator('#generate').click();
      const output = await page.locator('#output').innerText();
      for (const expected of ['S1', 'C1', 'PRIMARY_REVIEWED', 'PARTIAL', 'Counter-evidence', 'Uncertainty', 'DRAFT WORK PACK ONLY']) {
        assert.ok(output.includes(expected), 'Missing generated output field: ' + expected);
      }
      const downloadPromise = page.waitForEvent('download');
      await page.locator('#download').click();
      const download = await downloadPromise;
      assert.equal(download.suggestedFilename(), 'sri-res-003-evidence-work-pack.txt');
      const dimensions = await page.evaluate(() => ({ width: document.documentElement.scrollWidth, client: document.documentElement.clientWidth }));
      assert.ok(dimensions.width <= dimensions.client + 1, 'Horizontal overflow at viewport ' + viewport.width);
      assert.deepEqual(errors, []);
      await context.close();
    }
    process.stdout.write('PASS: desktop + mobile workflow, URL validation, source/claim ledger, review status, output and TXT download.\\n');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exit(1); });
