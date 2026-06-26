// CLEAR FA ACADEMY — interactions front-end (vanilla JS, sans dépendance)
document.addEventListener("DOMContentLoaded", function () {
  // Menu mobile
  var burger = document.querySelector(".bouton-burger");
  var nav = document.querySelector(".nav-principale");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      nav.classList.toggle("ouvert");
    });
  }

  // Carrousel de témoignages
  document.querySelectorAll("[data-carrousel]").forEach(function (carrousel) {
    var piste = carrousel.querySelector(".carrousel-piste");
    var cartes = carrousel.querySelectorAll(".temoignage-carte");
    var nav = carrousel.querySelector(".carrousel-nav");
    if (!piste || cartes.length === 0) return;
    var index = 0;

    cartes.forEach(function (_, i) {
      var puce = document.createElement("button");
      puce.className = "carrousel-puce" + (i === 0 ? " actif" : "");
      puce.setAttribute("aria-label", "Témoignage " + (i + 1));
      puce.addEventListener("click", function () { aller(i); });
      if (nav) nav.appendChild(puce);
    });

    function aller(i) {
      index = i;
      piste.style.transform = "translateX(-" + (index * 100) + "%)";
      if (nav) {
        nav.querySelectorAll(".carrousel-puce").forEach(function (p, j) {
          p.classList.toggle("actif", j === index);
        });
      }
    }

    if (cartes.length > 1) {
      setInterval(function () {
        aller((index + 1) % cartes.length);
      }, 6000);
    }
  });

  // Soumission automatique des filtres (selects) sur la page Formations / Ressources
  document.querySelectorAll("[data-filtre-auto] select").forEach(function (select) {
    select.addEventListener("change", function () {
      select.closest("form").submit();
    });
  });

  // Rafraîchissement du captcha (vérification humaine) sans recharger la page
  document.querySelectorAll("[data-captcha-actualiser]").forEach(function (bouton) {
    bouton.addEventListener("click", function () {
      var img = document.getElementById(bouton.getAttribute("data-captcha-actualiser"));
      if (img) {
        var base = img.src.split("?")[0];
        img.src = base + "?r=" + new Date().getTime();
      }
    });
  });
});
