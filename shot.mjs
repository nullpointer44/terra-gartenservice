// Screenshot-Skript zur Verifikation der Website (Desktop + Mobil).
// Nutzt das Playwright aus dem Flyer-Projekt (kein eigener Install nötig).
import { chromium } from '/Users/philippawwad/Documents/claude/Gartenlandschaft_Flyer/node_modules/playwright/index.mjs';

const URL = 'http://127.0.0.1:8600/index.html';
const errors = [];

const browser = await chromium.launch();

// Desktop
const desk = await browser.newPage({ viewport: { width: 1280, height: 900 } });
desk.on('console', m => { if (m.type() === 'error') errors.push('DESKTOP console: ' + m.text()); });
desk.on('pageerror', e => errors.push('DESKTOP pageerror: ' + e.message));
await desk.goto(URL, { waitUntil: 'networkidle' });
await desk.screenshot({ path: 'preview_desktop_hero.png' });
// Schrittweise nach unten scrollen, damit die Reveal-Beobachter echt auslösen.
await autoScroll(desk);
await desk.waitForTimeout(900);
await desk.screenshot({ path: 'preview_desktop_full.png', fullPage: true });

// Mobil
const mob = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
mob.on('console', m => { if (m.type() === 'error') errors.push('MOBIL console: ' + m.text()); });
mob.on('pageerror', e => errors.push('MOBIL pageerror: ' + e.message));
await mob.goto(URL, { waitUntil: 'networkidle' });
await mob.screenshot({ path: 'preview_mobil_hero.png' });
await autoScroll(mob);
await mob.waitForTimeout(900);
await mob.screenshot({ path: 'preview_mobil_full.png', fullPage: true });

await browser.close();

console.log('FEHLER:', errors.length ? errors.join('\n') : 'keine');

// Scrollt die Seite schrittweise bis ganz nach unten und wieder hoch.
async function autoScroll(page){
  await page.evaluate(async () => {
    await new Promise(resolve => {
      let y = 0;
      const step = 400;
      const timer = setInterval(() => {
        window.scrollBy(0, step);
        y += step;
        if (y >= document.body.scrollHeight) { clearInterval(timer); resolve(); }
      }, 120);
    });
  });
}
