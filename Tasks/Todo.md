# Todo — Terra Gartenservice Website

Moderne **Mehrseiten-Website** für **Terra Gartenservice** (Bochum), Stil wie der Flyer
(hell/warm, Creme + Naturgrün + Terrakotta). Eigenständiges Projekt.

## Erledigt
- [x] Erst als One-Pager gebaut, dann auf **Mehrseiten-Website** umgestellt
      (2026-07-09, User-Wunsch): Menüpunkte führen auf eigene Seiten statt Scrollen.
- [x] Seiten: Start · Leistungen · Referenzen · Über uns (Warum + Ablauf) · Kontakt
      · Impressum · Datenschutz.
- [x] **Generator-Architektur:** gemeinsame Teile (Menü/Fußzeile/Kopf) in `build.py`,
      Aussehen in `style.css`, Verhalten in `app.js`. `python3 build.py` erzeugt die 7 HTML.
- [x] Branding aus dem Flyer übernommen (Farben, Fonts, Logo-Signet, Kontaktdaten)
- [x] Responsiv (Desktop 1366 + Mobil 390 verifiziert), Burger-Menü, aktiver Menüpunkt
- [x] Scroll-Reveal als Progressive Enhancement (sichtbar ohne JS / bei red. Bewegung)
- [x] Anfrage-Formular ohne Backend (baut `mailto:`-Link)
- [x] Impressum/Datenschutz als **eigene Seiten** (stabile URL) mit Platzhaltertexten
- [x] **Terrassen-Foto ersetzt** (g3.jpg): unpassender Innenhof → Holzterrasse mit
      Pergola (Pexels 7587879)
- [x] Verifikation: Playwright-Screenshots aller Seiten, 0 Konsolenfehler,
      Navigations-Klicktest OK, Mobil-Menü öffnet
- [x] Hintergrund auf helles Grün `#e6f1db` umgestellt (User-Wunsch)
- [x] **Online gestellt (GitHub Pages)**: Repo `nullpointer44/terra-gartenservice` (public),
      live unter **https://nullpointer44.github.io/terra-gartenservice/** (verifiziert 200)
- [x] ZIP-Paket zum Verschicken erstellt (`Terra_Gartenservice_Website.zip`, gitignored)

## Wartet auf User-Antwort / Kunden-Input
- **Impressum + Datenschutz**: echte gesetzliche Angaben (Inhabername, Anschrift,
  ggf. USt-ID) — PFLICHT vor Online-Stellen.
- Echte **Arbeitsfotos** (ersetzen hero.jpg + g1–g6.jpg).
- „**15+ Jahre Erfahrung**" im Hero: stimmt die Zahl? Sonst anpassen/entfernen.
- **Eigene Domain**: aktuell läuft die Seite auf der GitHub-Pages-Adresse
  (https://nullpointer44.github.io/terra-gartenservice/). Für `terra-gartenservice.de`
  Domain kaufen und als Custom Domain in den Repo-Pages-Einstellungen hinterlegen.
  Danach QR-Code im Flyer bestätigen.

## Optional / Ausbaustufen
- [ ] Echtes Formular (Formspree o. ä.) statt mailto
- [ ] Unterseiten (z. B. eigene Leistungs-Seiten, Referenz-Detailseiten)
- [ ] Google-Bewertungen / Kundenstimmen-Sektion
- [ ] SEO-Feinschliff (Open-Graph-Bild, strukturierte Daten LocalBusiness)
- [ ] Cookie-Hinweis nur falls später Tracking/Karten eingebunden werden

## Daten
- Firma: Terra Gartenservice · Tel 0157 5111 0190 · skelkim@gmail.com
- Adresse: Westenfelderstr. 109b, 44867 Bochum · Domain (geplant): terra-gartenservice.de
- Fotos: lizenzfreie Pexels-Beispiele (Platzhalter)
