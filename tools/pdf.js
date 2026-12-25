// Prints pages to PDF with Chromium: node tools/pdf.js PAGE.html OUT.pdf [PAGE.html OUT.pdf ...]
const { chromium } = require('playwright');
const { pathToFileURL } = require('url');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (let i = 2; i + 1 < process.argv.length; i += 2) {
    await page.goto(pathToFileURL(process.argv[i]).href);
    await page.evaluate(() => { document.querySelectorAll('details').forEach(d => { d.open = true; }); return document.fonts.ready; });
    const title = (await page.title()).replace(/[&<>]/g, c => `&#${c.charCodeAt(0)};`);
    await page.pdf({
      path: process.argv[i + 1], format: 'Letter', printBackground: true, displayHeaderFooter: true, tagged: true,
      margin: { top: '12mm', bottom: '14mm', left: '16mm', right: '16mm' }, headerTemplate: '<span></span>',
      footerTemplate: `<div style="font:9px sans-serif;width:100%;padding:0 16mm;display:flex;justify-content:space-between">
        <span>${title}</span><span class="pageNumber"></span></div>`,
    });
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
