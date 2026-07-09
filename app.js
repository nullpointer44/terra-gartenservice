/* ============================================================
   Terra Gartenservice — gemeinsames Skript für alle Seiten.
   ============================================================ */
(function () {
  // Mobiles Menü (Burger)
  var burger = document.getElementById('burger');
  var navLinks = document.getElementById('navLinks');
  if (burger && navLinks) {
    burger.addEventListener('click', function () { navLinks.classList.toggle('open'); });
    navLinks.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { navLinks.classList.remove('open'); });
    });
  }

  // Scroll-Reveal (nur als Zugabe; Inhalt ist ohne JS sichtbar)
  var reveals = document.querySelectorAll('.reveal');
  if (reveals.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  // Aktuelles Jahr im Footer
  var jahr = document.getElementById('jahr');
  if (jahr) { jahr.textContent = new Date().getFullYear(); }

  // Anfrage-Formular -> öffnet das E-Mail-Programm (kein Backend nötig)
  var form = document.getElementById('anfrageForm');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var name = (document.getElementById('name') || {}).value || '';
      var kontakt = (document.getElementById('kontaktweg') || {}).value || '';
      var nachricht = (document.getElementById('nachricht') || {}).value || '';
      var betreff = encodeURIComponent('Gartenanfrage von ' + (name.trim() || 'Website'));
      var body = encodeURIComponent(
        'Name: ' + name.trim() + '\n' +
        'Kontakt: ' + kontakt.trim() + '\n\n' +
        'Anliegen:\n' + nachricht.trim()
      );
      window.location.href = 'mailto:skelkim@gmail.com?subject=' + betreff + '&body=' + body;
    });
  }
})();
