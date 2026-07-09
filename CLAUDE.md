# CLAUDE.md — Terra Gartenservice Website

Moderne einseitige Website (One-Pager) für **Terra Gartenservice** (Garten- &
Landschaftsbau, Bochum). Eigenständiges Projekt, baut auf dem Branding des Flyers auf
(`~/Documents/claude/Gartenlandschaft_Flyer/`). Ziel laut User: „super übersichtlich,
modern, ansprechend, aber nicht übertrieben".

## Stil (identisch zum Flyer)
Hell, warm, freundlich. Creme-Grund `#f4efe2`, Naturgrün `#317d40`/`#184a24`,
Terrakotta-Akzent `#d1602f`, weiße Karten, grüne Kontaktsektion. Fonts:
Space Grotesk (Display) + Manrope (Body). Logo = grünes Signet mit Spross
(`assets/logo_mark.svg`, aus dem Flyer übernommen).

## Struktur
- `index.html` — komplette Seite, ein File. HTML + CSS + minimales Vanilla-JS inline,
  kein Framework, keine Build-Tools. Abschnitte: Header (sticky) · Hero · Leistungen
  (6) · Referenzen (6 Fotos) · Warum wir (4) · Ablauf (3 Schritte) · Kontakt
  (Info + Formular) · Footer · Impressum/Datenschutz-Overlay.
- `assets/` — `hero.jpg`, `g1.jpg`–`g6.jpg` (aus dem Flyer, Pexels-Platzhalter,
  1:1 an den Leistungen ausgerichtet), `logo_mark.svg`, `logo_terra_hell.png`,
  `logo_terra_dunkel.png`.
- `shot.mjs` — Playwright-Screenshots (Desktop + Mobil), nutzt das Playwright aus
  dem Flyer-Projekt (kein eigener node_modules-Install).
- `.claude/launch.json` — statischer Server (`python3 -m http.server 8600`) auf den
  Projektordner. Bewusst projekt-lokal, damit die Preview NICHT die fremde Config
  im übergeordneten `claude/`-Ordner (Immobilien-Streamlit-App) greift.

## JS-Verhalten
- Mobile-Menü (Burger) toggelt `.nav-links.open`.
- Scroll-Reveal via IntersectionObserver. **Progressive Enhancement:** Inhalte sind
  ohne JS und bei `prefers-reduced-motion` voll sichtbar; `opacity:0` gilt nur unter
  `.js .reveal`. Die `js`-Klasse setzt ein Inline-Script früh im `<head>`.
- Anfrage-Formular baut einen `mailto:`-Link an `skelkim@gmail.com` (kein Backend).
- Footer-Jahr per JS. Impressum/Datenschutz als Overlay-Fenster (Platzhaltertexte).

## Rebuild / Vorschau
```bash
# Lokaler Server (falls Preview-Tool genutzt wird, sonst reicht Doppelklick):
python3 -m http.server 8600 --directory .
# Screenshots + Konsolencheck:
node shot.mjs
```

## Offene Punkte (siehe Tasks/Todo.md)
- **Impressum + Datenschutz**: aktuell Platzhalter → vor Online-Stellen mit echten
  Angaben füllen (rechtliche Pflicht in DE).
- Echte Arbeitsfotos statt Pexels-Beispiele.
- Hosting + Domain `terra-gartenservice.de`; danach QR-Code im Flyer bestätigen.
- „15+ Jahre Erfahrung" im Hero ist eine Annahme → vom Kunden bestätigen/anpassen.

## Konventionen
- Fotos sind Platzhalter (lizenzfrei Pexels) — vor echtem Launch durch eigene ersetzen.
- Keine Gedankenstriche (—/–) in sichtbaren Texten (User-Vorgabe).
- Umlaute korrekt (ä, ö, ü, ß).
