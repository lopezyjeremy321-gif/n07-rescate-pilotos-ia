"""Genera site/: /ai-rescue/ (EN, también en /) y /es/rescate-ia/ (ES, también en /es/), con el medidor de madurez como firma
(lo rellena el autodiagnóstico), síntomas, causas con datos, fases, precios, videos guionados con subtítulos y documentos.
Uso: python scripts/build_site.py (los videos salen de scripts/videos.py)"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rescate.madurez import DIAGNOSTICO, DIMENSIONES, POR_HUECO, PROYECTO_MAX, PROYECTO_MIN, RETAINER, RUTAS  # noqa: E402

SITE = ROOT / "site"
URL = "https://n07-rescate-pilotos-ia.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n07-rescate-pilotos-ia"
CASOS = {"P3": "https://pp03-auditoria-llm.vercel.app", "P8": "https://pp08-kit-art50-chatbot.vercel.app", "P16": "https://pp16-triaje-correo.vercel.app"}
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
VIDEOS = ["diagnostico", "endurecimiento", "mantenimiento"]
DOCS = [("plantillas/DIAGNOSTICO-ESCRITO.md", "Written diagnostic template", "Plantilla del diagnóstico escrito"), ("CONTRATO-POR-FASES.md", "Phased contract with acceptance criteria", "Contrato por fases con criterios de aceptación"),
        ("GUIONES-VIDEO.md", "Video scripts", "Guiones de los videos")]

T = {
    "en": {"path": "/ai-rescue/", "other": "/es/rescate-ia/", "ol": "Español", "title": "AI pilot rescue and production hardening",
           "desc": "Your AI pilot worked in the demo, but not in production. Fixed-price diagnostic, then hardening: evaluation set, human approval, traceability, cost caps, guardrails and the AI Act Art. 50 notice.",
           "skip": "Skip to content", "tag": "Jeiperd Solutions", "reg": "From demo to production",
           "h1": "AI pilot rescue: from demo to production", "hero": "“It worked in the demo, but…” If your AI pilot answers inconsistently, costs more than expected, nobody trusts it to act on its own, or nobody can say why it said what it said, it's not dead: it's missing the boring parts of production. I find them in a fixed-price diagnostic and build them in.",
           "cta": "Diagnose your pilot", "cta2": "Book 15 minutes",
           "med_h": "Production readiness", "med_vacio": "Your pilot: not assessed yet. Answer the 8 questions below.", "med_txt": "Your pilot: {n} of 100",
           "sin_h": "Sound familiar?", "sin": ["It gives a great answer on Monday and a wrong one on Tuesday, and nobody knows which change caused it.", "The API bill doubled and nobody knows which feature or user did it.", "Legal won't let it send anything without a person checking, so it's stuck as a toy.", "A customer asked why it said something and nobody could answer.", "The person who built it left, and nobody knows how to turn it off."],
           "datos_h": "You're not alone", "datos": [("42%", "of companies abandoned most of their AI initiatives in 2025, up from 17% the year before (S&P Global, via CIO Dive)."),
                                                  (">40%", "of agentic AI projects will be canceled by the end of 2027 over costs, unclear value or missing risk controls (Gartner forecast)."),
                                                  ("~2×", "buying from specialized vendors succeeds about twice as often as building internally; the return is in back-office work (MIT NANDA).")],
           "fases_h": "How it works", "fases": [("1 · Diagnostic · US$750 fixed", "One week, read-only: architecture, costs, quality and risks. Written report with a maturity score per dimension, a risk map and a prioritized plan with effort and estimated savings. Yours to keep, even if you stop there."),
                                                 (f"2 · Hardening · US${PROYECTO_MIN:,}–{PROYECTO_MAX:,}", "Phases with milestones and measurable acceptance criteria: an evaluation set with a pass threshold, human approval before actions, traces for every answer, cost caps, guardrails, AI Act Art. 50 notice for the EU."),
                                                 (f"3 · Maintenance · US${RETAINER[0]:,}–{RETAINER[1]:,}/month", "Basic: monthly evaluation run, cost and trace review and a written report. Plus adds guardrail updates when the model or prompt changes and up to 8 hours of changes a month.")],
           "diag_h": "8-question self-diagnostic", "diag_p": "Runs in your browser; nothing is sent. It fills in the meter at the top of the page.",
           "niv": ["Doesn't exist", "Manual or partial", "Exists and is measured", "Automated and monitored"],
           "txt": {"puntos": "Readiness: {n} of 100", "huecos": "Start with:", "rango": "Typical project for these gaps: {a}–{b}.", "medidor": "Your pilot: {n} of 100"}, "diag_btn": "See my result",
           "videos_h": "Each service in 30 seconds", "videos": ["The diagnostic", "Hardening", "Maintenance"],
           "kit_h": "Built with a reusable kit", "kit": "I bring a tested kit, not a blank page: human-approval middleware with an audit log, cost and trace tracking with caps, an evaluation runner and guardrails. It stays my tool; what I build for you is yours.",
           "prueba_h": "Proof of work", "prueba": [("LLM app audit with recorded attacks and 3 runs (P3)", "P3"), ("Open-source AI Act Art. 50 kit (P8)", "P8"), ("Email-to-task triage with mandatory human approval (P16)", "P16")],
           "docs_h": "Documents", "faq_h": "Questions",
           "faq": [("Do you need access to our production systems?", "Not for the diagnostic: read-only access to code, configuration, logs and costs, under NDA. For the project, least-privilege access agreed in the contract."),
                   ("What if the diagnostic says the pilot isn't worth saving?", "Then the report says so, with the numbers. That's worth US$750 too."),
                   ("Which stacks?", "Python and JavaScript, OpenAI, Anthropic and open models, LangChain, LlamaIndex, n8n or plain code."),
                   ("Do you work in English?", "Yes, in writing. My spoken English is intermediate, so I work with written reports, recorded videos and short calls; Spanish is my native language.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/rescate-ia/", "other": "/ai-rescue/", "ol": "English", "title": "Rescate y endurecimiento de pilotos de IA",
           "desc": "Su piloto de IA funcionaba en la demo, pero no en producción. Diagnóstico de precio fijo y después endurecimiento: conjunto de evaluación, aprobación humana, trazabilidad, topes de costo, barreras de seguridad y aviso del art. 50 del AI Act.",
           "skip": "Saltar al contenido", "tag": "Jeiperd Solutions", "reg": "De la demo a producción",
           "h1": "Rescate de pilotos de IA: de la demo a producción", "hero": "«Funcionaba en la demo, pero…» Si su piloto de IA responde distinto cada día, cuesta más de lo previsto, nadie se fía de que actúe solo o nadie sabe explicar por qué dijo lo que dijo, no está muerto: le faltan las partes aburridas de producción. Las encuentro en un diagnóstico de precio fijo y las construyo.",
           "cta": "Diagnostique su piloto", "cta2": "Agenda 15 minutos",
           "med_h": "Preparación para producción", "med_vacio": "Su piloto: sin evaluar. Responda las 8 preguntas de abajo.", "med_txt": "Su piloto: {n} de 100",
           "sin_h": "¿Le suena?", "sin": ["El lunes da una respuesta perfecta y el martes una equivocada, y nadie sabe qué cambio lo causó.", "La factura de la API se duplicó y nadie sabe qué función o usuario fue.", "Legal no deja que envíe nada sin que una persona lo revise, así que se quedó en juguete.", "Un cliente preguntó por qué dijo algo y nadie supo responder.", "Quien lo construyó se fue y nadie sabe cómo apagarlo."],
           "datos_h": "No es solo usted", "datos": [("42 %", "de las empresas abandonó la mayoría de sus iniciativas de IA en 2025, frente al 17 % del año anterior (S&P Global, vía CIO Dive)."),
                                                   ("+40 %", "de los proyectos de IA agéntica se cancelarán antes de que acabe 2027 por costos, valor poco claro o falta de controles de riesgo (previsión de Gartner)."),
                                                   ("~2×", "comprar a especialistas sale bien unas dos veces más que construirlo dentro; el retorno está en el back-office (MIT NANDA).")],
           "fases_h": "Cómo funciona", "fases": [("1 · Diagnóstico · US$750 fijo", "Una semana, en solo lectura: arquitectura, costos, calidad y riesgos. Informe escrito con puntuación de madurez por dimensión, mapa de riesgos y plan priorizado con esfuerzo y ahorro estimado. Es suyo aunque se quede ahí."),
                                                  (f"2 · Endurecimiento · US${PROYECTO_MIN:,}–{PROYECTO_MAX:,}".replace(",", "."), "Fases con hitos y criterios de aceptación medibles: conjunto de evaluación con umbral, aprobación humana antes de actuar, trazas de cada respuesta, topes de costo, barreras de seguridad y aviso del art. 50 del AI Act para la UE."),
                                                  (f"3 · Mantenimiento · US${RETAINER[0]:,}–{RETAINER[1]:,} al mes".replace(",", "."), "Básico: evaluación mensual, revisión de costos y trazas e informe escrito. Plus añade el ajuste de las barreras cuando cambia el modelo o el prompt y hasta 8 horas de cambios al mes.")],
           "diag_h": "Autodiagnóstico de 8 preguntas", "diag_p": "Se calcula en su navegador; no se envía nada. Rellena el medidor de arriba de la página.",
           "niv": ["No existe", "A mano o a medias", "Existe y se mide", "Automatizado y vigilado"],
           "txt": {"puntos": "Preparación: {n} de 100", "huecos": "Empiece por:", "rango": "Proyecto típico para estos huecos: {a}–{b}.", "medidor": "Su piloto: {n} de 100"}, "diag_btn": "Ver mi resultado",
           "videos_h": "Cada servicio en 30 segundos", "videos": ["El diagnóstico", "El endurecimiento", "El mantenimiento"],
           "kit_h": "Con un kit propio y probado", "kit": "No empiezo de cero: traigo un kit probado con middleware de aprobación humana y registro, medición de costos y trazas con topes, un ejecutor de evaluaciones y barreras de seguridad. El kit sigue siendo mi herramienta; lo que construyo para usted es suyo.",
           "prueba_h": "Trabajo que lo respalda", "prueba": [("Auditoría de app LLM con ataques grabados y 3 corridas (P3)", "P3"), ("Kit abierto del art. 50 del AI Act (P8)", "P8"), ("Triaje de correo a tareas con aprobación humana obligatoria (P16)", "P16")],
           "docs_h": "Documentos", "faq_h": "Preguntas",
           "faq": [("¿Necesita acceso a nuestros sistemas de producción?", "Para el diagnóstico, no: acceso de solo lectura a código, configuración, registros y costos, con NDA. Para el proyecto, el mínimo acceso que se acuerde en el contrato."),
                   ("¿Y si el diagnóstico dice que el piloto no vale la pena?", "Entonces el informe lo dice, con números. Eso también vale los US$750."),
                   ("¿Con qué tecnologías?", "Python y JavaScript, OpenAI, Anthropic y modelos abiertos, LangChain, LlamaIndex, n8n o código propio."),
                   ("¿Trabaja en inglés?", "Sí, por escrito. Mi inglés hablado es intermedio, así que trabajo con informes escritos, videos grabados y llamadas cortas; el español es mi lengua materna.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


# Página propia del mantenimiento mensual (productos aparte en negocio/creem-links.json: Basic y Plus). Solo hechos de
# negocio/CREEM-PRODUCTOS.md, negocio/GUIONES-VIDEO.md (video 3) y de esta página.
MAN = {
    "en": {"path": "/ai-maintenance/", "ol": "Español", "enlace": "AI maintenance after hardening: Basic US$500 or Plus US$1,500 a month",
           "title": "AI maintenance retainer for production LLM apps", "desc": "Monthly AI maintenance: evaluation run, cost and trace review and a written report.",
           "h1": "AI maintenance for production LLM apps, from US$500 a month",
           "hero": "Models change. Prompts change. Quality drifts. Once your AI assistant is in production, maintenance runs its evaluation set every month and compares the results, reviews costs and traces, and sends you a written report, so a provider update or a prompt edit doesn't quietly break what worked.",
           "cta": "Book 15 minutes",
           "planes_h": "Plans", "mes": "/month", "planes": [("AI maintenance · Basic", "Basic", ["Monthly evaluation run, compared with the previous month", "Cost and trace review", "Written report every month"]),
                                                          ("AI maintenance · Plus", "Plus", ["Everything in Basic", "Guardrail updates when the model or prompt changes", "Up to 8 hours of changes a month"])],
           "pagar": "Subscribe with Creem",
           "video_h": "Maintenance in 30 seconds", "video": "Maintenance",
           "por_h": "Why it needs doing every month", "por": ["Providers update and retire models, and the same prompt can start answering differently.", "Small prompt or data changes can lower quality without anyone noticing until a customer does.", "Costs move with usage, and without a review nobody knows which feature or user caused a jump."],
           "antes": "Not in production yet, or not sure what's missing? Start with the fixed-price diagnostic", "stacks": "Stacks: Python and JavaScript, OpenAI, Anthropic and open models, LangChain, LlamaIndex, n8n or plain code. Work is in writing: reports, recorded videos and short calls.",
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/mantenimiento-ia/", "ol": "English", "enlace": "Mantenimiento de IA después del endurecimiento: Básico US$500 o Plus US$1.500 al mes",
           "title": "Mantenimiento mensual de aplicaciones de IA", "desc": "Mantenimiento mensual de IA: evaluación, revisión de costos y trazas, e informe escrito.",
           "h1": "Mantenimiento de IA para aplicaciones LLM en producción, desde US$500 al mes",
           "hero": "Los modelos cambian. Los prompts cambian. La calidad se mueve. Cuando su asistente de IA ya está en producción, el mantenimiento pasa cada mes su conjunto de evaluación y compara resultados, revisa costos y trazas y le envía un informe escrito, para que una actualización del proveedor o un cambio de prompt no rompa en silencio lo que funcionaba.",
           "cta": "Agenda 15 minutos",
           "planes_h": "Planes", "mes": " al mes", "planes": [("AI maintenance · Basic", "Básico", ["Evaluación mensual, comparada con el mes anterior", "Revisión de costos y trazas", "Informe escrito cada mes"]),
                                                            ("AI maintenance · Plus", "Plus", ["Todo lo del plan Básico", "Ajuste de las barreras cuando cambia el modelo o el prompt", "Hasta 8 horas de cambios al mes"])],
           "pagar": "Suscribirse con Creem",
           "video_h": "El mantenimiento en 30 segundos", "video": "El mantenimiento",
           "por_h": "Por qué hay que hacerlo cada mes", "por": ["Los proveedores actualizan y retiran modelos, y el mismo prompt puede empezar a responder distinto.", "Pequeños cambios de prompt o de datos pueden bajar la calidad sin que nadie lo note hasta que lo nota un cliente.", "Los costos se mueven con el uso, y sin revisión nadie sabe qué función o usuario causó un salto."],
           "antes": "¿Aún no está en producción o no sabe qué le falta? Empiece por el diagnóstico de precio fijo", "stacks": "Tecnologías: Python y JavaScript, OpenAI, Anthropic y modelos abiertos, LangChain, LlamaIndex, n8n o código propio. El trabajo va por escrito: informes, videos grabados y llamadas cortas.",
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


def creem(nombre: str) -> dict:
    return next(l for l in json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8")) if l["nombre"] == nombre)


def head(lang, t, alt=("/ai-rescue/", "/es/rescate-ia/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}"><meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}">
<meta property="og:image" content="{URL}/og.png"><meta name="theme-color" content="#1c1712"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def medidor(lang, t) -> str:
    segs = "".join(f'<li data-dim="{d["id"]}" class="nivel-x"><span>{E(d[lang])}</span></li>' for d in DIMENSIONES)
    return f'<div class="med"><h2 class="med-h">{t["med_h"]}</h2><ol class="medidor">{segs}</ol><p id="medidor-estado" class="med-estado" aria-live="polite">{E(t["med_vacio"])}</p></div>'


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    preg = "".join(f'''<fieldset><legend>{i + 1}. {E(d["q"][lang])} <span class="dim">({E(d[lang])})</span></legend><div class="opc">{"".join(f'<label><input type="radio" name="{d["id"]}" value="{n}"{" required" if n == 0 else ""}> {E(x)}</label>' for n, x in enumerate(t["niv"]))}</div></fieldset>''' for i, d in enumerate(DIMENSIONES))
    datos = {"DIMENSIONES": DIMENSIONES, "RUTAS": RUTAS, "PROYECTO_MIN": PROYECTO_MIN, "PROYECTO_MAX": PROYECTO_MAX, "POR_HUECO": POR_HUECO, "textos": t["txt"]}
    stats = "".join(f'<div class="dato"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in t["datos"])
    fases = "".join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in t["fases"])
    vids = "".join(f'''<figure><video controls preload="none" width="1280" height="720" poster="/videos/{v}.jpg"><source src="/videos/{v}.mp4" type="video/mp4"><track kind="captions" src="/videos/{v}-en.vtt" srclang="en" label="English"{" default" if not es else ""}><track kind="captions" src="/videos/{v}-es.vtt" srclang="es" label="Español"{" default" if es else ""}></video><figcaption>{E(n)}</figcaption></figure>''' for v, n in zip(VIDEOS, t["videos"]))
    prueba = "".join(f'<li><a href="{CASOS[c]}{"/es/" if es else "/"}">{E(n)}</a></li>' for n, c in t["prueba"])
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><div><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#diag">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div>{medidor(lang, t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-sin"><h2 id="h-sin">{t["sin_h"]}</h2><ul class="sintomas">{"".join(f"<li>{E(x)}</li>" for x in t["sin"])}</ul></section>
<section aria-labelledby="h-datos"><h2 id="h-datos">{t["datos_h"]}</h2><div class="datos">{stats}</div></section>
<section aria-labelledby="h-fases"><h2 id="h-fases">{t["fases_h"]}</h2><ol class="fases">{fases}</ol><p><a href="{MAN[lang]["path"]}">{E(MAN[lang]["enlace"])}</a></p></section>
<section id="diag" aria-labelledby="h-diag"><h2 id="h-diag">{t["diag_h"]}</h2><p class="lead">{E(t["diag_p"])}</p>
<form id="diagnostico" class="diagnostico">{preg}<button class="cta" type="submit">{t["diag_btn"]}</button></form>
<div id="diagnostico-out" class="diagnostico-out" aria-live="polite" tabindex="-1"></div>
<script type="application/json" id="datos-diagnostico">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-vid"><h2 id="h-vid">{t["videos_h"]}</h2><div class="videos">{vids}</div></section>
<section aria-labelledby="h-kit"><h2 id="h-kit">{t["kit_h"]}</h2><p class="lead">{E(t["kit"])}</p><h3>{t["prueba_h"]}</h3><ul>{prueba}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/diagnostico.js"></script></body></html>"""


def mantenimiento(lang: str) -> str:
    t, es = MAN[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    planes, ofertas = "", []
    for nombre, corto, inc in t["planes"]:
        l = creem(nombre)
        ofertas.append({"@type": "Offer", "name": nombre, "price": str(l["precio"]), "priceCurrency": "USD", "url": l["url"],
                        "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(l["precio"]), "priceCurrency": "USD", "unitCode": "MON"}})
        planes += (f'<div><h3>{E(corto)} · US${fmt(l["precio"])}{t["mes"]}</h3><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in inc)}</ul>'
                   f'<p><a class="cta sec" href="{E(l["url"])}" rel="noopener">{E(t["pagar"])}: {E(corto)}</a></p></div>')
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "description": t["desc"], "url": URL + t["path"], "serviceType": "AI application maintenance",
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}, "offers": ofertas}
    base = T[lang]["path"]
    otro = MAN["en" if es else "es"]["path"]
    v = "mantenimiento"
    video = (f'<figure><video controls preload="none" width="1280" height="720" poster="/videos/{v}.jpg"><source src="/videos/{v}.mp4" type="video/mp4">'
             f'<track kind="captions" src="/videos/{v}-en.vtt" srclang="en" label="English"{"" if es else " default"}><track kind="captions" src="/videos/{v}-es.vtt" srclang="es" label="Español"{" default" if es else ""}></video>'
             f'<figcaption>{E(t["video"])}</figcaption></figure>')
    return head(lang, {"title": t["title"], "desc": t["desc"], "path": t["path"]}, (MAN["en"]["path"], MAN["es"]["path"])) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{"Saltar al contenido" if es else "Skip to content"}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{base}">Jeiperd Solutions</a><a href="{otro}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><div><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="{CAL}">{t["cta"]}</a></p></div></div></header>
<main id="main" class="wrap">
<section id="comprar" aria-labelledby="h-planes"><h2 id="h-planes">{t["planes_h"]}</h2><div class="planes-man">{planes}</div></section>
<section aria-labelledby="h-por"><h2 id="h-por">{t["por_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["por"])}</ul><p>{E(t["stacks"])}</p><p><a href="{base}">{E(t["antes"])}</a></p></section>
<section aria-labelledby="h-vid"><h2 id="h-vid">{t["video_h"]}</h2><div class="videos">{video}</div></section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/rescate-ia", "ai-rescue", "docs/plantillas", "videos", MAN["en"]["path"].strip("/"), MAN["es"]["path"].strip("/")):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts", dirs_exist_ok=True)
    for f in ("site.css", "diagnostico.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "videos").exists():
        shutil.copytree(ROOT / "web" / "videos", SITE / "videos", dirs_exist_ok=True)
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for lang, rutas in (("en", ("", "ai-rescue")), ("es", ("es", "es/rescate-ia"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    for l in ("en", "es"):
        (SITE / MAN[l]["path"].strip("/") / "index.html").write_text(mantenimiento(l), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/ai-rescue/", "/es/rescate-ia/", MAN["en"]["path"], MAN["es"]["path"])) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
