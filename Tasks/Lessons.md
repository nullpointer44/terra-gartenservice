# Lessons — Terra Gartenservice Website

Format: Problem → Fix → Regel.

1. **Reveal-Animation versteckte Inhalte im Screenshot (und potenziell für echte Nutzer).**
   - Problem: `.reveal { opacity:0 }` + IntersectionObserver. Beim Full-Page-Screenshot
     (und ohne JS / bei `prefers-reduced-motion`) blieben ganze Abschnitte unsichtbar.
   - Fix: `opacity:0` nur unter `.js .reveal` gescoped; `js`-Klasse per Inline-Script
     im `<head>` gesetzt; `@media (prefers-reduced-motion: reduce)` macht alles sichtbar.
   - Regel: Scroll-Animationen immer als Progressive Enhancement bauen — Inhalt ist
     ohne JS sichtbar, Animation ist Zugabe. Nie Inhalt hinter JS-abhängigem opacity:0.

2. **Preview-Server startete das falsche Projekt.**
   - Problem: `preview_start` griff die `launch.json` im übergeordneten `claude/`-Ordner
     und startete die fremde Immobilien-Streamlit-App statt der Website.
   - Fix: Verifikation über einen selbst gestarteten `python3 -m http.server` +
     Playwright-Screenshots, unabhängig vom Preview-Tool.
   - Regel: Bei neuen Projekten im Sandbox-Root nicht davon ausgehen, dass die Preview
     die richtige Config nimmt. Server-Scope explizit auf den Projektordner setzen.

3. **Mobil-Header: CTA-Button überlappte den Markennamen.**
   - Problem: „Angebot anfragen" blieb auf 390px im Header und schob sich über „TERRA".
   - Fix: Header-CTA unter 640px ausblenden (`.nav-cta .btn-primary{display:none}`);
     CTA bleibt prominent im Hero.
   - Regel: Auf Mobil im Header nur das Nötigste (Logo + Burger). Immer den Mobil-Hero
     screenshoten, nicht nur den Full-Page-Shot.

4. **Mehrseiten statt One-Pager ohne Copy-Paste-Hölle.**
   - Problem: 7 Seiten mit identischem Kopf/Menü/Fußzeile — Duplizieren wäre wartungs-
     feindlich (Menü-Änderung = 7 Dateien).
   - Fix: Generator `build.py` hält die gemeinsamen Teile einmal und schreibt die HTML;
     `style.css` + `app.js` ausgelagert. `app.js` als klassisches Script (kein ES-Modul),
     damit es auch per `file://` (Doppelklick) lädt — Module scheitern dort an CORS.
   - Regel: Ab ~3 Seiten mit gleichem Gerüst nicht duplizieren, sondern generieren.
     CSS/JS immer auslagern (per `file://` unkritisch, anders als `fetch`/ES-Module).

5. **Rechtstexte (Impressum) als echte Seiten, nicht als JS-Overlay.**
   - Problem: Impressum/Datenschutz zuerst als JS-Overlay — bei JS-Ausfall unerreichbar,
     rechtlich heikel und keine teilbare URL.
   - Fix: eigene `impressum.html`/`datenschutz.html` mit stabiler URL.
   - Regel: Pflicht-Rechtstexte gehören auf eigene, JS-unabhängige Seiten.
