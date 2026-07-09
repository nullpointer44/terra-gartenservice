#!/usr/bin/env python3
"""Baut die statischen HTML-Seiten der Terra-Gartenservice-Website.

Alle gemeinsamen Teile (Kopf, Menü, Fußzeile, CTA-Band) stehen hier genau einmal.
Aufruf:  python3 build.py
Ergebnis: index.html, leistungen.html, referenzen.html, ueber-uns.html,
          kontakt.html, impressum.html, datenschutz.html
Bei Änderungen an Menü/Fußzeile/Texten hier bearbeiten und neu ausführen.
"""

# ---- Firmendaten (zentral) ------------------------------------------------
PHONE = "0157 5111 0190"
PHONE_TEL = "+4915751110190"
EMAIL = "skelkim@gmail.com"
ADDRESS = "Westenfelderstr. 109b, 44867 Bochum"
WEBSITE = "www.terra-gartenservice.de"

# ---- Navigation -----------------------------------------------------------
NAV = [
    ("index.html", "Start"),
    ("leistungen.html", "Leistungen"),
    ("referenzen.html", "Referenzen"),
    ("ueber-uns.html", "Über uns"),
    ("kontakt.html", "Kontakt"),
]

# ---- Icons (Inhalt eines 24x24-SVG) --------------------------------------
IC = {
    "garten": '<path d="M12 20c0-6 1-11 8-15-1 9-4 15-8 15Z"/><path d="M12 20c0-5-1-9-7-11 0 6 3 11 7 11Z"/>',
    "pflaster": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "terrasse": '<path d="M4 21V8l4-3 4 3 4-3 4 3v13"/><path d="M4 13h16M9 5v16M15 8v13"/>',
    "wasser": '<path d="M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11Z"/>',
    "rasen": '<path d="M4 20c2-4 3-8 3-12M9 20c1-4 1-8 1-13M14 20c1-4 2-8 2-12M19 20c1-3 1-6 1-9"/>',
    "hecke": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><path d="M8 7.5 20 17M8 16.5 20 7"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "phone": '<path d="M5 4h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
    "shield": '<path d="M12 2 4 5v6c0 5 3.5 8.5 8 11 4.5-2.5 8-6 8-11V5l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    "euro": '<circle cx="12" cy="12" r="9"/><path d="M12 7v10M9.5 9.5c0-1 1-1.6 2.5-1.6s2.5.7 2.5 1.8-1 1.5-2.5 1.8-2.5.7-2.5 1.8 1 1.8 2.5 1.8 2.5-.7 2.5-1.6"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2Z"/>',
    "burger": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "send": '<path d="M22 2 11 13M22 2 15 22l-4-9-9-4Z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def svg(key, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">{IC[key]}</svg>'


# ---- Leistungen (Daten) ---------------------------------------------------
SERVICES = [
    ("garten", "Gartengestaltung", "Planung und Design für Ihren neuen Garten, individuell auf Grundstück und Wünsche abgestimmt."),
    ("pflaster", "Pflasterarbeiten", "Wege, Einfahrten und Hofflächen, sauber verlegt und dauerhaft belastbar."),
    ("terrasse", "Terrassen &amp; Zäune", "Terrassen und Sichtschutz aus Holz, Stein oder WPC, passend zu Haus und Garten."),
    ("wasser", "Teich &amp; Wasser", "Teichanlagen und Wasserläufe inklusive Technik, für Ruhe und Leben im Garten."),
    ("rasen", "Rollrasen &amp; Beete", "Neue Rasenflächen und Bepflanzung, damit Ihr Garten schnell grün und lebendig wird."),
    ("hecke", "Baum- &amp; Heckenpflege", "Fachgerechter Schnitt und Rückschnitt von Hecken, Sträuchern und Bäumen."),
]

GALLERY = [
    ("g1.jpg", "Gartengestaltung"),
    ("g2.jpg", "Pflasterarbeiten"),
    ("g3.jpg", "Terrassen"),
    ("g4.jpg", "Teich &amp; Wasser"),
    ("g5.jpg", "Bepflanzung"),
    ("g6.jpg", "Heckenpflege"),
]

WHY = [
    ("pin", "Aus der Region", "Zu Hause in Bochum und Umgebung, schnell vor Ort und gut erreichbar."),
    ("shield", "Zuverlässig", "Termine werden eingehalten, die Baustelle bleibt sauber, Absprachen gelten."),
    ("euro", "Faire Preise", "Transparente Angebote ohne versteckte Kosten. Sie wissen vorher, woran Sie sind."),
    ("chat", "Persönliche Beratung", "Kostenloses Vor-Ort-Gespräch, in dem wir gemeinsam Ihre Ideen durchgehen."),
]

STEPS = [
    ("Beratung vor Ort", "Wir schauen uns Ihren Garten an, hören uns Ihre Wünsche an und beraten Sie kostenlos und unverbindlich."),
    ("Angebot &amp; Planung", "Sie erhalten ein transparentes Festpreis-Angebot und einen klaren Zeitplan für die Umsetzung."),
    ("Umsetzung &amp; Pflege", "Wir setzen alles sauber und termingerecht um. Auf Wunsch übernehmen wir danach die laufende Pflege."),
]


# ---- Bausteine ------------------------------------------------------------
def header(active):
    links = ""
    for href, label in NAV:
        cls = ' class="active"' if href == active else ""
        links += f'      <a href="{href}"{cls}>{label}</a>\n'
    return f"""<header>
  <div class="wrap nav">
    <a href="index.html" class="brand">
      <img src="assets/logo_mark.svg" alt="Terra Gartenservice Logo">
      <div class="bt"><b>TERRA</b><span>Gartenservice</span></div>
    </a>
    <nav class="nav-links" id="navLinks">
{links}    </nav>
    <div class="nav-cta">
      <a href="tel:{PHONE_TEL}" class="nav-phone">{svg('phone')} {PHONE}</a>
      <a href="kontakt.html" class="btn btn-primary">Angebot anfragen</a>
      <button class="burger" id="burger" aria-label="Menü öffnen">{svg('burger')}</button>
    </div>
  </div>
</header>"""


def cta_band():
    return f"""<section class="cta-band">
  <div class="wrap">
    <h2>Bereit für Ihren Traumgarten?</h2>
    <p>Kostenlose Beratung und ein unverbindliches Angebot vor Ort.</p>
    <div class="actions">
      <a href="kontakt.html" class="btn btn-light">Kostenloses Angebot</a>
      <a href="tel:{PHONE_TEL}" class="btn btn-outline-light">{svg('phone')} {PHONE}</a>
    </div>
  </div>
</section>"""


def footer():
    return f"""<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a href="index.html" class="brand">
          <img src="assets/logo_mark.svg" alt="Terra Gartenservice Logo" style="width:38px;height:38px">
          <div class="bt"><b>TERRA</b><span>Gartenservice</span></div>
        </a>
        <p>Garten- und Landschaftsbau in Bochum und Umgebung. Gestaltung, Bau und Pflege aus einer Hand.</p>
      </div>
      <div class="foot-col">
        <h4>Seiten</h4>
        <a href="leistungen.html">Leistungen</a>
        <a href="referenzen.html">Referenzen</a>
        <a href="ueber-uns.html">Über uns</a>
        <a href="kontakt.html">Kontakt</a>
      </div>
      <div class="foot-col">
        <h4>Kontakt</h4>
        <a href="tel:{PHONE_TEL}">{PHONE}</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <p>Westenfelderstr. 109b<br>44867 Bochum</p>
      </div>
    </div>
    <div class="foot-bottom">
      <span>&copy; <span id="jahr">2026</span> Terra Gartenservice &middot; Alle Rechte vorbehalten.</span>
      <span><a href="impressum.html">Impressum</a> &middot; <a href="datenschutz.html">Datenschutz</a></span>
    </div>
  </div>
</footer>"""


def page(filename, title, description, active, main):
    doc = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<script>document.documentElement.className += ' js';</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<script src="app.js" defer></script>
</head>
<body>

{header(active)}

<main>
{main}
</main>

{footer()}

</body>
</html>
"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(doc)
    print("geschrieben:", filename)


def page_hero(kicker, h1, sub=""):
    p = f'\n    <p>{sub}</p>' if sub else ""
    return f"""<section class="page-hero">
  <div class="wrap">
    <span class="kicker">{kicker}</span>
    <h1>{h1}</h1>{p}
  </div>
</section>"""


# ---- Seiten-Inhalte -------------------------------------------------------
def main_start():
    tiles = ""
    for key, name, _ in SERVICES:
        tiles += f'      <a href="leistungen.html" class="srv reveal"><div class="ic">{svg(key)}</div><h3>{name}</h3></a>\n'
    return f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <span class="kicker">Garten- &amp; Landschaftsbau &middot; Bochum</span>
      <h1>Ihr <em>Traumgarten</em>,<br>fachmännisch gemacht.</h1>
      <p class="lead">Wir gestalten und pflegen Ihren Garten. Vom ersten Entwurf bis zur letzten Pflanze. Zuverlässig, sauber und zu fairen Preisen im Raum Bochum.</p>
      <div class="hero-actions">
        <a href="kontakt.html" class="btn btn-primary">{svg('check')} Kostenloses Angebot</a>
        <a href="tel:{PHONE_TEL}" class="btn btn-ghost">{svg('phone')} {PHONE}</a>
      </div>
      <div class="hero-trust">
        <div class="t">{svg('check')} Kostenlose Beratung</div>
        <div class="t">{svg('check')} Bochum &amp; Umgebung</div>
        <div class="t">{svg('check')} Faire Preise</div>
      </div>
    </div>
    <div class="hero-media">
      <img src="assets/hero.jpg" alt="Gepflegter Garten mit Weg im warmen Abendlicht">
      <div class="float"><div class="n">15+</div><div class="l">Jahre Erfahrung<br>rund um den Garten</div></div>
    </div>
  </div>
</section>

<section class="bg-warm">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="sec-tag">Leistungen</span>
      <h2>Alles für Ihren Garten aus einer Hand</h2>
      <p>Von der Planung über den Bau bis zur regelmäßigen Pflege.</p>
    </div>
    <div class="services">
{tiles}    </div>
    <div style="text-align:center;margin-top:34px">
      <a href="leistungen.html" class="btn btn-ghost">Alle Leistungen ansehen {svg('arrow')}</a>
    </div>
  </div>
</section>

{cta_band()}"""


def main_leistungen():
    cards = ""
    for key, name, desc in SERVICES:
        cards += f'      <div class="srv reveal"><div class="ic">{svg(key)}</div><h3>{name}</h3><p>{desc}</p></div>\n'
    return f"""{page_hero('Leistungen', 'Alles für Ihren Garten aus einer Hand',
      'Von der Planung über den Bau bis zur regelmäßigen Pflege. Sagen Sie uns, was Sie sich wünschen.')}

<section>
  <div class="wrap">
    <div class="services">
{cards}    </div>
  </div>
</section>

{cta_band()}"""


def main_referenzen():
    shots = ""
    for src, cap in GALLERY:
        shots += f'      <div class="shot reveal"><img src="assets/{src}" alt="{cap}"><span class="cap">{cap}</span></div>\n'
    return f"""{page_hero('Referenzen', 'Ein Blick auf unsere Arbeit',
      'Ausschnitte aus Projekten rund um Gestaltung, Bau und Pflege.')}

<section>
  <div class="wrap">
    <div class="gallery">
{shots}    </div>
  </div>
</section>

{cta_band()}"""


def main_ueber():
    why = ""
    for key, h, p in WHY:
        why += f'      <div class="item reveal"><div class="ic">{svg(key)}</div><h3>{h}</h3><p>{p}</p></div>\n'
    steps = ""
    for i, (h, p) in enumerate(STEPS, 1):
        steps += f'      <div class="step reveal"><div class="num">{i}</div><h3>{h}</h3><p>{p}</p></div>\n'
    return f"""{page_hero('Über uns', 'Ihr Garten in besten Händen',
      'Terra Gartenservice steht für saubere Arbeit, verlässliche Termine und faire Preise im Raum Bochum.')}

<section class="bg-warm">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="sec-tag">Warum Terra</span>
      <h2>Darauf können Sie sich verlassen</h2>
    </div>
    <div class="why">
{why}    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="sec-tag">So läuft es ab</span>
      <h2>In drei Schritten zum fertigen Garten</h2>
    </div>
    <div class="steps">
{steps}    </div>
  </div>
</section>

{cta_band()}"""


def main_kontakt():
    return f"""<section class="contact-section">
  <div class="wrap contact-grid">
    <div class="contact-info reveal">
      <span class="sec-tag">Kontakt</span>
      <h2>Kostenloses <em>Vor-Ort-Angebot</em> für Ihren Traumgarten.</h2>
      <p class="intro">Rufen Sie uns an oder schreiben Sie uns kurz, worum es geht. Wir melden uns zeitnah bei Ihnen zurück.</p>
      <div class="clist">
        <div class="crow"><div class="ic">{svg('phone')}</div><div><div class="lbl">Telefon</div><a class="val" href="tel:{PHONE_TEL}">{PHONE}</a></div></div>
        <div class="crow"><div class="ic">{svg('mail')}</div><div><div class="lbl">E-Mail</div><a class="val" href="mailto:{EMAIL}">{EMAIL}</a></div></div>
        <div class="crow"><div class="ic">{svg('pin')}</div><div><div class="lbl">Adresse</div><span class="val">{ADDRESS}</span></div></div>
      </div>
      <div class="hours"><b>Erreichbarkeit:</b> Mo&ndash;Sa nach Absprache. Wir rufen auch gern zurück.</div>
    </div>
    <div class="form-card reveal">
      <h3>Anfrage senden</h3>
      <p class="sub">Kurz ausfüllen, wir kümmern uns um den Rest.</p>
      <form id="anfrageForm">
        <div class="field"><label for="name">Name</label><input type="text" id="name" name="name" placeholder="Ihr Name" required></div>
        <div class="field"><label for="kontaktweg">Telefon oder E-Mail</label><input type="text" id="kontaktweg" name="kontaktweg" placeholder="Damit wir Sie erreichen" required></div>
        <div class="field"><label for="nachricht">Ihr Anliegen</label><textarea id="nachricht" name="nachricht" placeholder="Was dürfen wir für Ihren Garten tun?" required></textarea></div>
        <button type="submit" class="btn btn-primary">{svg('send')} Anfrage absenden</button>
        <p class="form-note">Das Formular öffnet Ihr E-Mail-Programm mit den Angaben. Alternativ einfach anrufen.</p>
      </form>
    </div>
  </div>
</section>"""


def main_impressum():
    return f"""<section class="legal-page">
  <div class="wrap">
    <h1>Impressum</h1>
    <div class="hint">Platzhalter &ndash; bitte durch die echten gesetzlichen Angaben ersetzen (Pflicht nach &sect; 5 DDG/TMG für geschäftliche Websites in Deutschland).</div>
    <h2>Angaben gemäß &sect; 5 DDG</h2>
    <p>Terra Gartenservice<br>[Inhaber: Vor- und Nachname]<br>Westenfelderstr. 109b<br>44867 Bochum</p>
    <h2>Kontakt</h2>
    <p>Telefon: {PHONE}<br>E-Mail: {EMAIL}</p>
    <h2>Umsatzsteuer-ID / Steuernummer</h2>
    <p>[falls vorhanden eintragen]</p>
    <h2>Verantwortlich für den Inhalt</h2>
    <p>[Vor- und Nachname, Anschrift wie oben]</p>
  </div>
</section>"""


def main_datenschutz():
    return f"""<section class="legal-page">
  <div class="wrap">
    <h1>Datenschutz</h1>
    <div class="hint">Platzhalter &ndash; vor Veröffentlichung durch eine vollständige Datenschutzerklärung ersetzen (z. B. mit einem Generator erstellen oder rechtlich prüfen lassen).</div>
    <h2>Verantwortlicher</h2>
    <p>Terra Gartenservice, Westenfelderstr. 109b, 44867 Bochum.</p>
    <h2>Kontaktaufnahme</h2>
    <p>Wenn Sie uns über das Formular oder per E-Mail kontaktieren, verarbeiten wir Ihre Angaben (Name, Kontaktdaten, Anliegen) ausschließlich zur Bearbeitung Ihrer Anfrage. Eine Weitergabe an Dritte erfolgt nicht.</p>
    <h2>Ihre Rechte</h2>
    <p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung Ihrer Daten. Wenden Sie sich dazu an die oben genannte Adresse.</p>
  </div>
</section>"""


# ---- Erzeugen -------------------------------------------------------------
if __name__ == "__main__":
    T = "Terra Gartenservice"
    page("index.html", f"{T} · Garten- & Landschaftsbau in Bochum",
         "Terra Gartenservice aus Bochum: Gartengestaltung, Pflasterarbeiten, Terrassen, Teichbau, Bepflanzung und Heckenpflege. Kostenlose Beratung und faire Preise.",
         "index.html", main_start())
    page("leistungen.html", f"Leistungen · {T}",
         "Unsere Leistungen: Gartengestaltung, Pflasterarbeiten, Terrassen & Zäune, Teich & Wasser, Rollrasen & Beete, Baum- & Heckenpflege.",
         "leistungen.html", main_leistungen())
    page("referenzen.html", f"Referenzen · {T}",
         "Referenzen und Projektbeispiele von Terra Gartenservice aus Bochum.",
         "referenzen.html", main_referenzen())
    page("ueber-uns.html", f"Über uns · {T}",
         "Warum Terra Gartenservice: aus der Region, zuverlässig, faire Preise, persönliche Beratung. So läuft ein Projekt ab.",
         "ueber-uns.html", main_ueber())
    page("kontakt.html", f"Kontakt · {T}",
         "Kontakt zu Terra Gartenservice in Bochum: Telefon, E-Mail und Anfrageformular für ein kostenloses Vor-Ort-Angebot.",
         "kontakt.html", main_kontakt())
    page("impressum.html", f"Impressum · {T}", "Impressum von Terra Gartenservice.",
         "", main_impressum())
    page("datenschutz.html", f"Datenschutz · {T}", "Datenschutzerklärung von Terra Gartenservice.",
         "", main_datenschutz())
    print("Fertig.")
