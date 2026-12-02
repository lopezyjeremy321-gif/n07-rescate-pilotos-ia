// Autodiagnóstico de 8 dimensiones. Se calcula en el navegador; no se envía nada. Misma lógica que rescate/madurez.py (evaluar).
// Además rellena el medidor de la cabecera (la firma de la página) con las respuestas.
"use strict";
const N7 = {
  evaluar(c, niveles) {
    const v = {};
    c.DIMENSIONES.forEach((d) => { v[d.id] = Math.max(0, Math.min(3, Math.floor(Number(niveles[d.id]) || 0))); });
    const total = Object.values(v).reduce((a, b) => a + b, 0);
    const puntos = Math.round((100 * total) / (3 * c.DIMENSIONES.length));
    const huecos = c.DIMENSIONES.map((d, i) => [d, i]).sort((a, b) => v[a[0].id] - v[b[0].id] || a[1] - b[1])
      .filter(([d]) => v[d.id] < 2).map(([d]) => d.id);
    const ruta = puntos < 40 ? "amplio" : puntos < 75 ? "acotado" : "retainer";
    const rango = ruta === "retainer" ? null : [c.PROYECTO_MIN, Math.max(c.PROYECTO_MIN, Math.min(c.PROYECTO_MAX, c.PROYECTO_MIN + c.POR_HUECO * huecos.length))];
    return { puntos, huecos, ruta, rango_proyecto: rango };
  },
};
if (typeof module !== "undefined") module.exports = N7;

if (typeof document !== "undefined") {
  const f = document.getElementById("diagnostico");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-diagnostico").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const out = document.getElementById("diagnostico-out");
    const fmt = (x) => "US$" + x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" });
    const medidor = () => {
      const d = new FormData(f);
      c.DIMENSIONES.forEach((dim) => {
        const seg = document.querySelector(`.medidor [data-dim="${dim.id}"]`);
        if (seg) seg.className = "nivel-" + (d.get(dim.id) === null ? "x" : d.get(dim.id));
      });
    };
    f.addEventListener("change", medidor);
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const d = new FormData(f);
      const r = N7.evaluar(c, Object.fromEntries(c.DIMENSIONES.map((x) => [x.id, d.get(x.id)])));
      medidor();
      document.getElementById("medidor-estado").textContent = c.textos.medidor.replace("{n}", r.puntos);
      out.textContent = "";
      const h = document.createElement("h3");
      h.textContent = c.textos.puntos.replace("{n}", r.puntos);
      out.appendChild(h);
      const p = document.createElement("p");
      p.textContent = c.RUTAS[r.ruta][lang] + (r.rango_proyecto ? " " + c.textos.rango.replace("{a}", fmt(r.rango_proyecto[0])).replace("{b}", fmt(r.rango_proyecto[1])) : "");
      out.appendChild(p);
      if (r.huecos.length) {
        const p2 = document.createElement("p");
        p2.textContent = c.textos.huecos;
        out.appendChild(p2);
        const ol = document.createElement("ol");
        r.huecos.slice(0, 4).forEach((id) => {
          const dim = c.DIMENSIONES.find((x) => x.id === id);
          const li = document.createElement("li");
          const b = document.createElement("strong");
          b.textContent = dim[lang] + ": ";
          li.appendChild(b);
          li.appendChild(document.createTextNode(dim.arreglo[lang]));
          ol.appendChild(li);
        });
        out.appendChild(ol);
      }
      out.focus();
    });
  }
}
