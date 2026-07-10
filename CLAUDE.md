# CLAUDE.md — Terra Gartenservice Website

Moderne **Mehrseiten-Website** für **Terra Gartenservice** (Garten- & Landschaftsbau,
Bochum). Eigenständiges Projekt, baut auf dem Branding des Flyers auf
(`~/Documents/claude/Gartenlandschaft_Flyer/`). Ziel laut User: „super übersichtlich,
modern, ansprechend, aber nicht übertrieben". Auf Wunsch (2026-07-09) vom
Scroll-One-Pager auf echte, per Menü verlinkte Einzelseiten umgestellt.

## Stil
Hell, frisch, freundlich. Grund ist ein **helles Grün** `#e6f1db` (Variable `--cream`,
Name aus der Historie; auf User-Wunsch 2026-07-09 von Creme auf Grün umgestellt),
Naturgrün `#317d40`/`#184a24`, Terrakotta-Akzent `#d1602f`, weiße Karten `#ffffff`,
dunkelgrüne Kontaktsektion. Fonts: Space Grotesk (Display) + Manrope (Body).
Logo = grünes Signet mit Spross (`assets/logo_mark.svg`). Alle Farben zentral in
`style.css` (`:root`), davon abgeleitete Verläufe: `.page-hero`, `.bg-warm`, Header-rgba.

## Architektur (WICHTIG)
Statische Mehrseiten-Site, **kein Framework, kein Node-Build**. Gemeinsame Teile stehen
genau einmal, die HTML-Dateien werden generiert:
- `build.py` — **Single Source of Truth für Inhalt/Struktur.** Enthält Firmendaten,
  Navigation (`NAV`), Icons, Leistungs-/Galerie-/Warum-/Ablauf-Daten und die
  `main_*`-Funktionen je Seite sowie `header()`/`footer()`/`cta_band()`. `python3 build.py`
  schreibt alle `.html`. Menü/Fußzeile also nur hier ändern, nicht in 7 Dateien.
- `style.css` — gemeinsames Aussehen für alle Seiten.
- `app.js` — gemeinsames Verhalten (Burger-Menü, Scroll-Reveal, Formular→mailto,
  Footer-Jahr). Als klassisches Script (kein ES-Modul), damit es auch per `file://` lädt.
- Generierte Seiten: `index.html` (Start), `leistungen.html`, `referenzen.html`,
  `ueber-uns.html` (Warum + Ablauf), `kontakt.html`, `impressum.html`, `datenschutz.html`.
- `assets/` — `hero.jpg`, `g1`–`g6.jpg` (Pexels-Platzhalter, 1:1 an den Leistungen),
  `logo_mark.svg`, `logo_terra_hell.png`, `logo_terra_dunkel.png`.
  **`g3.jpg` = Terrassen** (2026-07-09 ersetzt: Holzterrasse mit Pergola, Pexels 7587879;
  altes Motiv war ein unpassender Innenhof).
- `shot.mjs` — Playwright-Verifikation: screenshotet alle Seiten via `file://`, prüft
  Konsole, testet Navigations-Klick + Mobil-Menü. Nutzt Playwright aus dem Flyer-Projekt.

## Navigations-/JS-Verhalten
- Menü verlinkt auf die Einzelseiten; aktive Seite bekommt `class="active"` (Unterstrich).
- Mobiles Burger-Menü (`.nav-links.open`), Header-CTA unter 640px ausgeblendet.
- Scroll-Reveal als **Progressive Enhancement**: Inhalte ohne JS / bei
  `prefers-reduced-motion` voll sichtbar; `opacity:0` nur unter `.js .reveal`.
- Anfrage-Formular baut `mailto:`-Link an `skelkim@gmail.com` (kein Backend).
- Impressum/Datenschutz sind eigene Seiten (stabile URL), kein JS-Overlay.

## Live / Hosting
- Öffentlich unter **https://nullpointer44.github.io/terra-gartenservice/**
  (GitHub Pages, Repo `nullpointer44/terra-gartenservice`, Quelle: Branch `main`, Root).
- Deploy = einfach nach `main` pushen; Pages baut automatisch neu.
- Eigene Domain `terra-gartenservice.de` später als Custom Domain in den Pages-Settings.

## Rebuild / Vorschau
```bash
python3 build.py          # Seiten aus den Bausteinen neu erzeugen
node shot.mjs             # Screenshots aller Seiten + Konsolen-/Navigationscheck
# Ansehen: index.html doppelklicken, oder lokaler Server:
python3 -m http.server 8600 --directory .
```

## Offene Punkte (siehe Tasks/Todo.md)
- **Impressum + Datenschutz**: Platzhalter → echte Angaben vor Launch (Pflicht in DE).
- Echte Arbeitsfotos statt Pexels-Beispiele.
- „15+ Jahre Erfahrung" im Hero bestätigen/anpassen.
- Hosting + Domain `terra-gartenservice.de`; danach QR-Code im Flyer bestätigen.

## Konventionen
- Fotos sind Platzhalter (lizenzfrei Pexels) — vor echtem Launch durch eigene ersetzen.
- Keine Gedankenstriche (—/–) in sichtbaren Texten (User-Vorgabe); Umlaute korrekt.
- HTML-Dateien nicht dauerhaft von Hand ändern (werden von `build.py` überschrieben).
