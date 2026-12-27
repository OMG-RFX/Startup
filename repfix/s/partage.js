/* Page d'ouverture d'un partage RepFix.
   Tout arrive après le # de l'adresse : le navigateur ne l'envoie à aucun serveur.
   Le lien peut venir de n'importe qui : rien n'est inséré en HTML, tout passe par textContent. */
(function () {
  "use strict";
  // Passer à true le jour où l'appli est en vente sur l'App Store.
  var EN_VENTE = false;
  var APP_STORE = "https://apps.apple.com/app/id6845291391";

  var T = {
    fr: {
      sortes: { seance: "Une séance", programme: "Un programme", defi: "Un défi", invitation: "Une invitation",
        profil: "Un profil", record: "Un record", resultat: "Un résultat" },
      de: function (n) { return n ? n + " t’envoie" : "On t’envoie"; },
      exos: function (n) { return n + (n > 1 ? " exercices" : " exercice"); },
      jours: function (n) { return n + (n > 1 ? " séances par semaine" : " séance par semaine"); },
      reste: function (n) { return "et " + n + (n > 1 ? " autres" : " autre"); },
      copie: "Copié. Ouvre RepFix : en bas de l’Accueil, « J’ai reçu un lien ou un code ».",
      copieKo: "La copie est bloquée ici. Ouvre ce lien dans Safari.",
      lienCopie: "Lien copié. Colle-le dans Safari."
    },
    en: {
      sortes: { seance: "A workout", programme: "A program", defi: "A challenge", invitation: "An invitation",
        profil: "A profile", record: "A record", resultat: "A result" },
      de: function (n) { return n ? n + " sent you" : "Someone sent you"; },
      exos: function (n) { return n + (n > 1 ? " exercises" : " exercise"); },
      jours: function (n) { return n + (n > 1 ? " workouts a week" : " workout a week"); },
      reste: function (n) { return "and " + n + " more"; },
      copie: "Copied. Open RepFix: at the bottom of Home, “I received a link or a code”.",
      copieKo: "Copying is blocked here. Open this link in Safari.",
      lienCopie: "Link copied. Paste it in Safari."
    }
  };
  var FIG = { seance: "seance", programme: "programme", defi: "defi", invitation: "defi", profil: "seance", record: "programme", resultat: "programme" };
  var lang = document.documentElement.lang === "en" ? "en" : "fr";
  var t = T[lang];
  var $ = function (id) { return document.getElementById(id); };
  var racine = lang === "en" ? "../" : "";

  function court(v, max) {
    v = (v || "").replace(/[\u0000-\u001f\u007f\u200b-\u200f\u2028-\u202e\u2066-\u2069]/g, " ").replace(/\s+/g, " ").trim();
    return v.length > max ? v.slice(0, max - 1).trim() + "…" : v;
  }
  function entier(v, max) {
    var n = /^\d{1,4}$/.test(v || "") ? parseInt(v, 10) : 0;
    return n > 0 && n <= max ? n : 0;
  }
  function montre(id, texte) { var e = $(id); if (texte) { e.textContent = texte; e.hidden = false; } else { e.hidden = true; } }

  function lire() {
    var p = new URLSearchParams(location.hash.slice(1));
    var k = p.get("k");
    var d = p.get("d") || "";
    var ok = p.get("v") === "1" && Object.prototype.hasOwnProperty.call(FIG, k) && /^[A-Za-z0-9_-]{4,12000}$/.test(d);
    return {
      ok: ok, k: k, d: d,
      de: court(p.get("de"), 24), t: court(p.get("t"), 60).replace(/ ([·:!?]) /g, "\u00a0$1 "),
      n: entier(p.get("n"), 60), m: entier(p.get("m"), 600),
      e: (p.get("e") || "").split("|").map(function (x) { return court(x, 48); }).filter(Boolean).slice(0, 12)
    };
  }

  var attente = 0;
  function cacheAide() { clearTimeout(attente); $("rien").hidden = true; }

  function affiche() {
    var x = lire();
    cacheAide();
    $("etat").hidden = true;
    $("ok").hidden = !x.ok;
    $("ko").hidden = x.ok;
    if (!x.ok) return;
    var f = $("fig");
    f.src = racine + FIG[x.k] + ".webp";
    f.className = FIG[x.k] === "programme" ? "fig" : "fig large";
    montre("de", t.de(x.de));
    var titre = x.t && !(x.k === "profil" && x.t === x.de) ? x.t : "";
    montre("titre", titre || t.sortes[x.k]);
    var res = [];
    if (titre) res.push(t.sortes[x.k]);
    if (x.n && x.k === "seance") res.push(t.exos(x.n));
    if (x.n && x.k === "programme") res.push(t.jours(x.n));
    if (x.m) res.push(x.m + " min");
    montre("res", res.join(", "));
    var l = $("liste");
    l.textContent = "";
    var vus = x.e.length > 5 ? x.e.slice(0, 4) : x.e;
    var total = x.k === "seance" ? Math.max(x.n, x.e.length) : x.e.length;
    vus.forEach(function (nom) { var li = document.createElement("li"); li.textContent = nom; l.appendChild(li); });
    if (vus.length && total > vus.length) {
      var li = document.createElement("li"); li.className = "m"; li.textContent = t.reste(total - vus.length); l.appendChild(li);
    }
    l.hidden = !vus.length;
    $("ouvrir").href = "repfix://recevoir?v=1&k=" + x.k + "&d=" + x.d;
    code = x.d;
  }

  var code = "";
  function copier(texte, dit) {
    var fin = function (bien) { montre("etat", bien ? dit : t.copieKo); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texte).then(function () { fin(true); }, function () { fin(false); });
    } else { fin(false); }
  }

  var ua = navigator.userAgent;
  var iphone = /iPhone|iPod/.test(ua);
  var ios = iphone || /iPad/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var dansAppli = /Instagram|FBAN|FBAV|musical_ly|TikTok|Snapchat|Twitter/i.test(ua);

  $("vente").hidden = !EN_VENTE;
  $("bientot").hidden = EN_VENTE;
  $("store").href = APP_STORE;
  $("pasios").hidden = ios;
  $("ouvrir").hidden = !ios;
  $("dansappli").hidden = !(ios && dansAppli);

  $("ouvrir").addEventListener("click", function () {
    // Safari demande d'abord la permission d'ouvrir RepFix : on laisse le temps de répondre.
    // Si l'appli s'ouvre, la page passe derrière et l'aide ne s'affiche pas.
    cacheAide();
    attente = setTimeout(function () { if (!document.hidden) { $("rien").hidden = false; } }, 5000);
  });
  document.addEventListener("visibilitychange", function () { if (document.hidden) cacheAide(); });
  window.addEventListener("pagehide", cacheAide);
  $("copier").addEventListener("click", function () { copier(code, t.copie); });
  $("copierlien").addEventListener("click", function () { copier(location.href, t.lienCopie); });
  window.addEventListener("hashchange", affiche);
  affiche();
})();
