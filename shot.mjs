// Verifiziert die Mehrseiten-Website via file:// (wie beim Doppelklick):
// Screenshots aller Seiten (Desktop + Mobil), Konsolencheck, Navigations-Klicktest.
import { chromium } from '/Users/philippawwad/Documents/claude/Gartenlandschaft_Flyer/node_modules/playwright/index.mjs';

const DIR = 'file:///Users/philippawwad/Documents/claude/Terra_Gartenservice_Website/';
const PAGES = ['index', 'leistungen', 'referenzen', 'ueber-uns', 'kontakt', 'impressum', 'datenschutz'];
const errors = [];

const browser = await chromium.launch();

// Desktop-Screenshots aller Seiten
const desk = await browser.newPage({ viewport: { width: 1366, height: 768 } });
desk.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
desk.on('pageerror', e => errors.push('pageerror: ' + e.message));
for (const p of PAGES) {
  await desk.goto(DIR + p + '.html', { waitUntil: 'networkidle' });
  await desk.screenshot({ path: `preview_${p}.png` });
}

// Navigations-Klicktest: von der Startseite auf "Leistungen"
await desk.goto(DIR + 'index.html', { waitUntil: 'networkidle' });
await desk.click('.nav-links a[href="leistungen.html"]');
await desk.waitForLoadState('networkidle');
const navUrl = desk.url();
const navOk = navUrl.endsWith('leistungen.html');

// Mobil: Startseite + Burger-Menü geöffnet
const mob = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
mob.on('console', m => { if (m.type() === 'error') errors.push('mobil console: ' + m.text()); });
mob.on('pageerror', e => errors.push('mobil pageerror: ' + e.message));
await mob.goto(DIR + 'index.html', { waitUntil: 'networkidle' });
await mob.screenshot({ path: 'preview_mobil_start.png' });
await mob.click('#burger');
await mob.waitForTimeout(300);
await mob.screenshot({ path: 'preview_mobil_menu.png' });
const menuVisible = await mob.isVisible('.nav-links.open');

await browser.close();
console.log('FEHLER:', errors.length ? errors.join('\n') : 'keine');
console.log('Navigation Start -> Leistungen:', navOk ? 'OK (' + navUrl.split('/').pop() + ')' : 'FEHLER (' + navUrl + ')');
console.log('Mobiles Menü öffnet:', menuVisible ? 'OK' : 'FEHLER');
