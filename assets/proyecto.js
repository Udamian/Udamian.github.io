/* Boton «Volver a los resultados»: si vienes del buscador de este sitio, usa el historial
   (conserva la busqueda y el desplazamiento); si no, es un enlace normal a la portada. */
(function () {
  'use strict';
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[data-back]') : null;
    if (!a || ev.defaultPrevented || ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
    try {
      var r = document.referrer ? new URL(document.referrer) : null;
      var h = new URL(a.href, location.href);
      if (r && r.origin === location.origin && r.pathname === h.pathname && history.length > 1) {
        ev.preventDefault();
        history.back();
      }
    } catch (e) { /* sin historial: el enlace normal basta */ }
  });
})();
