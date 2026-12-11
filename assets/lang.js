/* English / Spanish switch for odperez.com.
   Spanish pages live under /es/ (plus Spanish blog posts, marked with lang: es).
   On Spanish pages this script translates the navbar and points it to /es/,
   and on every page it adds a flag linking to the other language. */
(function () {
  var PAGES = ["index.html", "research.html", "publications.html", "blog.html", "teaching.html", "media.html", "cv.html"];
  var NAV_ES = { "Research": "Investigación", "Publications": "Publicaciones", "Blog": "Blog",
                 "Teaching": "Docencia", "Media": "Medios", "CV": "CV" };
  var FLAG_ES = '<svg viewBox="0 0 30 20" width="22" height="15" aria-hidden="true"><rect width="30" height="10" fill="#fff"/><rect y="10" width="30" height="10" fill="#D52B1E"/><rect width="10" height="10" fill="#0039A6"/><polygon points="5.00,1.90 5.73,3.99 7.95,4.04 6.19,5.39 6.82,7.51 5.00,6.25 3.18,7.51 3.81,5.39 2.05,4.04 4.27,3.99" fill="#fff"/></svg>';
  var FLAG_GB = '<svg viewBox="0 0 60 30" width="22" height="15" aria-hidden="true"><clipPath id="gbS"><path d="M0,0 v30 h60 v-30 z"/></clipPath><clipPath id="gbT"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath><g clip-path="url(#gbS)"><path d="M0,0 v30 h60 v-30 z" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#gbT)" stroke="#C8102E" stroke-width="4"/><path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/><path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></g></svg>';

  var meta = document.querySelector('meta[name="quarto:offset"]');
  var root = new URL(meta ? meta.getAttribute("content") : "./", window.location.href);
  function relOf(href) {
    var u = new URL(href, window.location.href);
    var p = decodeURI(u.pathname);
    var r = decodeURI(root.pathname);
    var rel = p.indexOf(r) === 0 ? p.slice(r.length) : p.replace(/^\//, "");
    if (rel === "" || rel.slice(-1) === "/") rel += "index.html";
    return rel;
  }
  var here = relOf(window.location.href);
  var isES = here.indexOf("es/") === 0 || (document.documentElement.lang || "").indexOf("es") === 0;

  // Where the flag points
  var target;
  if (here.indexOf("es/") === 0) {
    target = here.slice(3);
  } else if (PAGES.indexOf(here) !== -1) {
    target = "es/" + here;
  } else {
    var alt = document.querySelector(".lang-switch-banner a");
    target = alt ? relOf(alt.getAttribute("href")) : (isES ? "index.html" : "es/index.html");
  }

  // Translate and redirect the navbar on Spanish pages
  if (isES) {
    document.querySelectorAll(".navbar a.nav-link, .navbar a.navbar-brand").forEach(function (a) {
      var h = a.getAttribute("href");
      if (!h || /^(https?:|mailto:)/.test(h)) return;
      var rel = relOf(h);
      if (PAGES.indexOf(rel) !== -1) a.setAttribute("href", new URL("es/" + rel, root).href);
      var span = a.querySelector(".menu-text");
      if (span && NAV_ES[span.textContent.trim()]) span.textContent = NAV_ES[span.textContent.trim()];
    });
    var left = document.querySelector(".nav-footer-left");
    if (left) left.innerHTML = left.innerHTML
      .replace("Department of Industrial Engineering, University of Chile", "Departamento de Ingeniería Industrial, Universidad de Chile");
  }

  // Add the flag
  var nav = document.querySelector(".navbar .navbar-nav.ms-auto") || document.querySelector(".navbar .navbar-nav");
  if (nav) {
    var li = document.createElement("li");
    li.className = "nav-item lang-switch";
    var a = document.createElement("a");
    a.className = "nav-link lang-flag";
    a.href = new URL(target, root).href;
    a.setAttribute("hreflang", isES ? "en" : "es");
    a.setAttribute("aria-label", isES ? "Switch to English" : "Ver en español");
    a.title = isES ? "English" : "Español";
    a.innerHTML = (isES ? FLAG_GB : FLAG_ES) + '<span class="lang-code">' + (isES ? "EN" : "ES") + "</span>";
    li.appendChild(a);
    nav.appendChild(li);
  }
})();
