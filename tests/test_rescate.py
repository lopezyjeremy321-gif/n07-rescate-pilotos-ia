"""Pruebas de N7: contraste, autodiagnóstico JS = Python, reglas, guiones de video = documento, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from rescate.madurez import DIMENSIONES, POR_HUECO, PROYECTO_MAX, PROYECTO_MIN, evaluar

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from videos import GUIONES  # noqa: E402


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#1d1a16", "#f7f4ef"), "apagado": ("#4f4a42", "#fffdfa"), "apagado en lino": ("#4f4a42", "#f7f4ef"), "enlace": ("#9c4a1c", "#f7f4ef"), "enlace en tarjeta": ("#9c4a1c", "#fffdfa"),
         "peligro": ("#a3201a", "#fffdfa"), "héroe": ("#f6f1e9", "#1c1712"), "héroe apagado": ("#d4cbbd", "#1c1712"), "registro": ("#f2a46b", "#1c1712"),
         "medidor texto": ("#f6f1e9", "#332b23"), "medidor estado": ("#d4cbbd", "#26201a"), "botón": ("#1c1712", "#f2a46b"),
         "oscuro texto": ("#f3eee6", "#12100d"), "oscuro tarjeta": ("#f3eee6", "#1b1814"), "oscuro apagado": ("#cdc4b6", "#1b1814"), "oscuro enlace": ("#f2a46b", "#12100d"),
         "oscuro enlace tarjeta": ("#f2a46b", "#1b1814"), "oscuro peligro": ("#ff9e96", "#1b1814"), "oscuro héroe": ("#f6f1e9", "#0f0c09")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Diagnostico(unittest.TestCase):
    CASOS = [{}, {d["id"]: 3 for d in DIMENSIONES}, {d["id"]: 1 for d in DIMENSIONES}, {"evaluacion": 2, "aprobacion": 0, "trazas": 3, "costos": 1, "guardrails": 2, "datos": 2, "art50": 0, "operacion": 2},
             {d["id"]: 2 for d in DIMENSIONES}, {"evaluacion": "3", "costos": 9, "art50": -1}]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        c = {"DIMENSIONES": DIMENSIONES, "PROYECTO_MIN": PROYECTO_MIN, "PROYECTO_MAX": PROYECTO_MAX, "POR_HUECO": POR_HUECO}
        js = f"const N7=require({json.dumps(str(ROOT / 'web' / 'diagnostico.js'))});const c={json.dumps(c)};console.log(JSON.stringify({json.dumps(self.CASOS)}.map(n=>N7.evaluar(c,n))))"
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [evaluar(x) for x in self.CASOS])

    def test_reglas(self):
        nada = evaluar({})
        self.assertEqual((nada["puntos"], nada["ruta"], nada["rango_proyecto"]), (0, "amplio", [3000, 12000]))
        self.assertEqual(len(nada["huecos"]), 8)
        todo = evaluar({d["id"]: 3 for d in DIMENSIONES})
        self.assertEqual((todo["puntos"], todo["ruta"], todo["rango_proyecto"], todo["huecos"]), (100, "retainer", None, []))
        medio = evaluar({d["id"]: 2 for d in DIMENSIONES})
        self.assertEqual((medio["puntos"], medio["ruta"], medio["huecos"]), (67, "acotado", []))
        dos = evaluar({"evaluacion": 2, "aprobacion": 0, "trazas": 3, "costos": 1, "guardrails": 2, "datos": 2, "art50": 0, "operacion": 2})
        self.assertEqual(dos["huecos"], ["aprobacion", "art50", "costos"])                  # primero los de nivel 0, en orden
        self.assertEqual(dos["rango_proyecto"], [3000, 3000 + 3 * POR_HUECO])


class Videos(unittest.TestCase):
    def test_guiones_iguales_al_documento(self):
        doc = (ROOT / "negocio" / "GUIONES-VIDEO.md").read_text(encoding="utf-8")
        for nombre, planos in GUIONES.items():
            self.assertIn(f"({nombre})", doc)
            for en, es in planos:
                self.assertIn(f"| {en} | {es} |", doc)

    def test_videos_y_subtitulos_generados(self):
        for nombre in GUIONES:
            for suf in (".mp4", ".jpg", "-en.vtt", "-es.vtt"):
                self.assertTrue((ROOT / "web" / "videos" / f"{nombre}{suf}").exists(), nombre + suf)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "rescate"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".vtt"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
