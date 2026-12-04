"""Verificación de N7: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro, con el resultado del autodiagnóstico
visible; móvil sin scroll horizontal; el autodiagnóstico usado de verdad (rellena el medidor de la cabecera y da puntuación, ruta
y huecos); los tres videos cargan en el navegador con sus subtítulos; los enlaces a los casos responden.
Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rescate.madurez import DIMENSIONES, evaluar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/ai-rescue/", "/es/rescate-ia/")
PAGINAS_NUEVAS = ("/ai-maintenance/", "/es/mantenimiento-ia/")   # sin autodiagnóstico: solo axe y móvil
CASO = {"evaluacion": 1, "aprobacion": 0, "trazas": 2, "costos": 0, "guardrails": 1, "datos": 2, "art50": 0, "operacion": 1}


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)

    def send_head(self):   # Range para los videos
        rng = self.headers.get("Range")
        path = Path(self.translate_path(self.path))
        if not rng or not path.is_file():
            return super().send_head()
        import io
        datos = path.read_bytes()
        a, _, b = rng.replace("bytes=", "").partition("-")
        a, b = int(a or 0), int(b) if b else len(datos) - 1
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(str(path)))
        self.send_header("Content-Range", f"bytes {a}-{b}/{len(datos)}")
        self.send_header("Content-Length", str(b - a + 1))
        self.send_header("Accept-Ranges", "bytes")
        self.end_headers()
        return io.BytesIO(datos[a:b + 1])


def responder(pg):
    if not pg.locator("#diagnostico").count():   # páginas sin el autodiagnóstico (p. ej. /ai-maintenance/)
        return
    for d in DIMENSIONES:
        pg.check(f'input[name="{d["id"]}"][value="{CASO[d["id"]]}"]')
    pg.click("#diagnostico button")
    pg.wait_for_selector("#diagnostico-out h3")


def main():
    s = ThreadingHTTPServer(("127.0.0.1", 4495), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:4495"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS + PAGINAS_NUEVAS:
                pg.goto(base + path)
                responder(pg)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        antes = pg.eval_on_selector_all(".medidor li", "ls => ls.map(l => l.className)")
        responder(pg)
        despues = pg.eval_on_selector_all(".medidor li", "ls => ls.map(l => l.className)")
        estado = pg.inner_text("#medidor-estado")
        resultado = {"titulo": pg.inner_text("#diagnostico-out h3"), "huecos_mostrados": pg.locator("#diagnostico-out li").count(), "texto": pg.inner_text("#diagnostico-out")}
        pg.screenshot(path=str(shots / "medidor-relleno.png"), clip={"x": 0, "y": 0, "width": 1280, "height": 760})
        videos = pg.evaluate("""(async () => { const out = {};
            for (const v of document.querySelectorAll('.videos video')) { v.preload = 'auto'; v.load();
              await new Promise(r => { v.addEventListener('loadedmetadata', r, {once: true}); setTimeout(r, 8000); });
              out[v.querySelector('source').getAttribute('src')] = {duracion: Math.round(v.duration), pistas: v.querySelectorAll('track').length}; }
            return out; })()""")
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS + PAGINAS_NUEVAS:
            pg.goto(base + path)
            responder(pg)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    enlaces = {}
    for u in ("https://pp03-auditoria-llm.vercel.app/es/", "https://pp08-kit-art50-chatbot.vercel.app/es/", "https://pp16-triaje-correo.vercel.app/es/",
              "https://pp03-auditoria-llm.vercel.app/", "https://pp08-kit-art50-chatbot.vercel.app/", "https://pp16-triaje-correo.vercel.app/"):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "verificacion-n07"}), timeout=20) as r:
                enlaces[u] = r.status
        except Exception as e:
            enlaces[u] = str(e)[:80]
    esperado = evaluar(CASO)
    out.update({"medidor": {"antes": antes, "despues": despues, "estado": estado}, "diagnostico": resultado, "esperado": esperado, "videos": videos, "enlaces": enlaces, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    res = {"fecha": "2026-12-02", "diagnostico_caso": {"respuestas": CASO, "pagina": resultado["titulo"], "python": esperado}, "videos": videos, "enlaces_a_casos": enlaces,
           "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "medidor_vacio_al_cargar": set(antes) == {"nivel-x"},
        "medidor_relleno_con_las_respuestas": despues == [f"nivel-{CASO[d['id']]}" for d in DIMENSIONES] and str(esperado["puntos"]) in estado,
        "diagnostico_igual_que_python": resultado["titulo"] == f"Preparación: {esperado['puntos']} de 100" and resultado["huecos_mostrados"] == min(4, len(esperado["huecos"])),
        "videos_cargan_30s_con_2_subtitulos": len(videos) == 3 and all(v["duracion"] == 30 and v["pistas"] == 2 for v in videos.values()),
        "enlaces_a_casos_200": all(v == 200 for v in enlaces.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
