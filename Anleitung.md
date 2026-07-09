# Anleitung — Terra Gartenservice Website

Eine moderne, einseitige Website (One-Pager) für **Terra Gartenservice** (Bochum),
im gleichen warmen Stil wie der Flyer.

## Ansehen
Doppelklick auf `index.html` öffnet die Seite im Browser. Alle Bilder liegen im
Ordner `assets/` daneben, es wird kein Internet und kein Server gebraucht.

## Aufbau der Seite
1. **Kopf** mit Logo, Menü und „Angebot anfragen"-Knopf
2. **Hero** mit Slogan, den zwei wichtigsten Knöpfen und Foto
3. **Leistungen** (6 Karten)
4. **Referenzen** (6 Fotos)
5. **Warum Terra** (4 Punkte)
6. **Ablauf** (3 Schritte)
7. **Kontakt** mit Anfrage-Formular und allen Kontaktdaten
8. **Footer** mit Impressum- und Datenschutz-Fenster

## Texte oder Kontaktdaten ändern
Alles steht direkt in `index.html`. Zum Anpassen die Datei mit einem Text-Editor
öffnen und die entsprechende Stelle suchen:
- **Telefonnummer:** kommt mehrfach vor (Kopf, Hero, Kontakt, Footer) — am besten
  im Editor „Ersetzen" nutzen. Wichtig: bei den `tel:`-Links die Nummer im Format
  `+4915751110190` lassen (internationale Schreibweise ohne Leerzeichen).
- **E-Mail:** `skelkim@gmail.com` ebenfalls per „Ersetzen" ändern.
- **Adresse, Slogan, Leistungstexte:** direkt im sichtbaren Text überschreiben.

## Fotos austauschen
Die aktuellen Fotos sind lizenzfreie Beispielbilder (Pexels), passend zu den Themen.
Zum Ersetzen einfach die Dateien in `assets/` durch eigene Bilder mit **gleichem
Namen** überschreiben:
- `hero.jpg` — großes Bild oben
- `g1.jpg` bis `g6.jpg` — Referenz-Galerie (Gartengestaltung, Pflasterarbeiten,
  Terrassen, Teich & Wasser, Bepflanzung, Heckenpflege)

Empfohlen: querformatige Fotos, mindestens 1200 px breit.

## Anfrage-Formular
Das Formular öffnet beim Absenden das E-Mail-Programm des Besuchers mit einer
vorbereiteten Nachricht an `skelkim@gmail.com`. Das braucht keinen Server und keine
laufenden Kosten. Wer später ein „echtes" Formular möchte (Absenden ohne
E-Mail-Programm), braucht einen kleinen Formular-Dienst (z. B. Formspree) — das
lässt sich nachrüsten.

## WICHTIG vor dem Online-Stellen: Impressum & Datenschutz
Geschäftliche Websites in Deutschland brauchen ein **korrektes Impressum** (§ 5 DDG)
und eine **Datenschutzerklärung**. Beides ist aktuell nur als **Platzhalter** hinterlegt
(unten im Footer verlinkt, öffnet ein Fenster). Vor der Veröffentlichung müssen dort
die echten Angaben rein:
- Voller Name des Inhabers, ladungsfähige Anschrift
- ggf. Umsatzsteuer-ID / Steuernummer
- vollständige Datenschutzerklärung (z. B. mit einem Generator erstellen oder
  rechtlich prüfen lassen)

## Online stellen (Hosting)
Da es eine reine HTML-Seite ist, reicht ein einfacher Webspace. Zwei bequeme
kostenlose Wege: `index.html` samt `assets/`-Ordner zu **Netlify** oder **Cloudflare
Pages** hochladen (Drag & Drop). Danach die Domain `terra-gartenservice.de` darauf
zeigen lassen. Sobald die Seite online ist, kann der QR-Code im Flyer bestätigt werden.

## Vorschau selbst erzeugen (optional, technisch)
`node shot.mjs` erstellt Screenshots (Desktop + Mobil). Nutzt Playwright aus dem
Nachbar-Projekt `Gartenlandschaft_Flyer/`. Für normales Ändern nicht nötig.
