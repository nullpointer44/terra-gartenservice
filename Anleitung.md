# Anleitung — Terra Gartenservice Website

Eine moderne **Mehrseiten-Website** für **Terra Gartenservice** (Bochum), im warmen
Stil des Flyers. Die Menüpunkte oben führen auf eigene Seiten (kein Scroll-One-Pager).

## Ansehen
Doppelklick auf `index.html` öffnet die Startseite im Browser. Über das Menü oben
kommt man auf die anderen Seiten. Es wird kein Server gebraucht (nur Internet für die
Schriften; ohne Netz nimmt der Browser eine Standardschrift, alles bleibt lesbar).

## Die Seiten
- `index.html` — Start (Hero, Leistungs-Überblick, Aufruf zum Angebot)
- `leistungen.html` — die 6 Leistungen mit Beschreibung
- `referenzen.html` — Foto-Galerie
- `ueber-uns.html` — „Warum Terra" + Ablauf in 3 Schritten
- `kontakt.html` — Kontaktdaten + Anfrage-Formular
- `impressum.html` / `datenschutz.html` — Rechtstexte (Platzhalter!)

## WICHTIG: So werden Texte geändert (bitte lesen)
Die Seiten werden **automatisch erzeugt**. Gemeinsame Teile (Menü, Fußzeile, Kopf)
stehen nur an **einer** Stelle: in der Datei `build.py`. So muss man das Menü nicht in
sieben Dateien einzeln ändern.

**Ablauf zum Ändern von Texten, Menü oder Kontaktdaten:**
1. `build.py` mit einem Text-Editor öffnen.
2. Die Stelle ändern (Kontaktdaten stehen ganz oben als `PHONE`, `EMAIL`, `ADDRESS`;
   Leistungen unter `SERVICES`; Menü unter `NAV`; die Fließtexte in den `main_*`-Blöcken).
3. Im Terminal im Projektordner `python3 build.py` ausführen — alle `.html`-Dateien
   werden neu geschrieben.

**Nur schnell einen Text anpassen und kein Terminal zur Hand?** Man kann die fertige
`.html`-Datei auch direkt bearbeiten. Achtung: beim nächsten `python3 build.py` wird das
wieder überschrieben. Für dauerhafte Änderungen also besser in `build.py`.

Das **Aussehen** (Farben, Abstände, Schriftgrößen) steht in `style.css`, das gemeinsame
**Verhalten** (Menü, Formular) in `app.js` — beide gelten für alle Seiten gleichzeitig.

## Fotos austauschen
Die Fotos sind lizenzfreie Beispielbilder (Pexels), passend zu den Themen. Zum Ersetzen
die Dateien in `assets/` durch eigene Bilder mit **gleichem Namen** überschreiben:
- `hero.jpg` — großes Bild auf der Startseite
- `g1.jpg`–`g6.jpg` — Referenz-Galerie (Gartengestaltung, Pflasterarbeiten, Terrassen,
  Teich & Wasser, Bepflanzung, Heckenpflege)

Empfohlen: querformatige Fotos, mindestens 1200 px breit. (Kein `build.py` nötig, Fotos
werden direkt geladen.)

## Anfrage-Formular
Das Formular (Seite Kontakt) öffnet beim Absenden das E-Mail-Programm des Besuchers mit
vorbereiteter Nachricht an `skelkim@gmail.com`. Kein Server, keine laufenden Kosten. Ein
„echtes" Formular (Absenden ohne E-Mail-Programm) lässt sich später mit einem Dienst wie
Formspree nachrüsten.

## WICHTIG vor dem Online-Stellen: Impressum & Datenschutz
Geschäftliche Websites in Deutschland brauchen ein korrektes **Impressum** (§ 5 DDG) und
eine **Datenschutzerklärung**. Beides ist aktuell nur **Platzhalter** (`impressum.html`,
`datenschutz.html`, im Footer verlinkt). Vor der Veröffentlichung dort die echten Angaben
eintragen (Inhabername, ladungsfähige Anschrift, ggf. USt-ID; vollständige
Datenschutzerklärung).

## Online stellen (Hosting)
Reine HTML-Seiten, daher genügt einfacher Webspace. Bequem und kostenlos: den kompletten
Projektordner (alle `.html`, `style.css`, `app.js`, `assets/`) zu **Netlify** oder
**Cloudflare Pages** per Drag & Drop hochladen. Danach die Domain
`terra-gartenservice.de` darauf zeigen lassen. Sobald online, kann der QR-Code im Flyer
bestätigt werden.

## Vorschau/Test selbst erzeugen (optional, technisch)
`node shot.mjs` erstellt Screenshots aller Seiten und prüft auf Fehler. Nutzt Playwright
aus dem Nachbar-Projekt `Gartenlandschaft_Flyer/`. Für normales Ändern nicht nötig.
