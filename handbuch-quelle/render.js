// HTML-Datei mit Chromium als A4-PDF drucken. Aufruf: node render.js seite.html ziel.pdf <1|0 Fusszeile> "<Fusszeilen-Text>" "<Wort für Seite>"
const { chromium } = require('playwright');
const [, , html, pdf, footer, label = 'RC-Hangar', page = 'Seite'] = process.argv;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const FOOTER = `<div style="width:100%;font:8px Inter,sans-serif;color:#7b8794;padding:0 16mm;display:flex;justify-content:space-between"><span>${esc(label)}</span><span>${esc(page)} <span class="pageNumber"></span></span></div>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + html);
  await p.waitForLoadState('networkidle');
  const f = footer === '1';
  await p.pdf({
    path: pdf, format: 'A4', printBackground: true, displayHeaderFooter: f,
    headerTemplate: '<div></div>', footerTemplate: f ? FOOTER : '<div></div>',
    margin: f ? { top: '16mm', bottom: '18mm', left: '16mm', right: '16mm' } : { top: '0', bottom: '0', left: '0', right: '0' },
  });
  await b.close();
})();
