"""Fuente única de N7: las 8 dimensiones de madurez de un piloto de IA, el autodiagnóstico y el camino recomendado.
La página incrusta DIMENSIONES y RUTAS; web/diagnostico.js repite evaluar() (los tests comparan Python y JS).
Precios [inferencia] del prompt N7: diagnóstico US$750, proyecto US$3.000–12.000, retainer US$500–1.500/mes."""
from __future__ import annotations

DIAGNOSTICO = 750
PROYECTO_MIN, PROYECTO_MAX, POR_HUECO = 3000, 12000, 1125
RETAINER = (500, 1500)

# Niveles por dimensión: 0 no existe · 1 a mano o a medias · 2 existe y se mide · 3 automatizado y vigilado
DIMENSIONES = [
    {"id": "evaluacion", "en": "Evaluation set", "es": "Conjunto de evaluación",
     "q": {"en": "Do you have a fixed set of real questions with expected answers, run before every change?", "es": "¿Tienen un conjunto fijo de preguntas reales con su respuesta esperada que se pasa antes de cada cambio?"},
     "arreglo": {"en": "Build a 50–200 question evaluation set from real usage and run it on every change, with a pass threshold.", "es": "Crear un conjunto de 50–200 preguntas reales y pasarlo en cada cambio, con un umbral para aprobar."}},
    {"id": "aprobacion", "en": "Human approval", "es": "Aprobación humana",
     "q": {"en": "Do actions with consequences (emails, payments, record changes) wait for a person to approve them?", "es": "¿Las acciones con consecuencias (correos, pagos, cambios de registros) esperan a que una persona las apruebe?"},
     "arreglo": {"en": "Put an approval step in front of every tool with side effects, with an audit log of who approved what.", "es": "Poner un paso de aprobación delante de cada herramienta con efectos, con registro de quién aprobó qué."}},
    {"id": "trazas", "en": "Traceability", "es": "Trazabilidad",
     "q": {"en": "Can you see, for any answer, which documents, prompt version and model produced it?", "es": "¿Pueden ver, para cualquier respuesta, qué documentos, versión del prompt y modelo la produjeron?"},
     "arreglo": {"en": "Log every call with prompt version, model, retrieved documents, tool calls and latency.", "es": "Registrar cada llamada con versión del prompt, modelo, documentos recuperados, herramientas y latencia."}},
    {"id": "costos", "en": "Cost control", "es": "Control de costos",
     "q": {"en": "Do you know the cost per conversation, and is there a hard cap per user and per day?", "es": "¿Saben el costo por conversación y hay un tope duro por usuario y por día?"},
     "arreglo": {"en": "Track tokens and cost per conversation, and enforce per-user and daily caps with alerts.", "es": "Medir tokens y costo por conversación, y aplicar topes por usuario y por día con alertas."}},
    {"id": "guardrails", "en": "Guardrails", "es": "Barreras de seguridad",
     "q": {"en": "Is the app protected against prompt injection, data leaks between users and unsafe output?", "es": "¿La app está protegida contra la inyección de instrucciones, fugas de datos entre usuarios y salidas inseguras?"},
     "arreglo": {"en": "Filter documents by owner before retrieval, separate data from instructions, escape output, and test it (OWASP LLM Top 10).", "es": "Filtrar documentos por dueño antes de buscar, separar datos de instrucciones, escapar la salida y probarlo (OWASP LLM Top 10)."}},
    {"id": "datos", "en": "Data and permissions", "es": "Datos y permisos",
     "q": {"en": "Does the AI only access the data and systems it needs, with its own least-privilege account?", "es": "¿La IA accede solo a los datos y sistemas que necesita, con una cuenta propia de mínimo privilegio?"},
     "arreglo": {"en": "Give the AI its own service account with least privilege, and remove shared or personal keys.", "es": "Dar a la IA su propia cuenta de servicio con mínimo privilegio y retirar claves compartidas o personales."}},
    {"id": "art50", "en": "AI notice (EU AI Act Art. 50)", "es": "Aviso de IA (art. 50 del AI Act)",
     "q": {"en": "Do users know they're talking to an AI before the first message, and is there a log you could show?", "es": "¿Los usuarios saben que hablan con una IA antes del primer mensaje, y hay un registro que podrían mostrar?"},
     "arreglo": {"en": "Add the AI notice before the first message and an auditable interaction log (open-source Art. 50 kit).", "es": "Añadir el aviso de IA antes del primer mensaje y un registro auditable (kit abierto del art. 50)."}},
    {"id": "operacion", "en": "Ownership and runbook", "es": "Responsable y manual de operación",
     "q": {"en": "Is there a named owner, a runbook for when it fails, and a way to switch it off quickly?", "es": "¿Hay un responsable con nombre, un manual para cuando falla y una forma de apagarla rápido?"},
     "arreglo": {"en": "Name an owner, write a one-page runbook (what to watch, how to roll back, kill switch) and rehearse it.", "es": "Nombrar un responsable, escribir un manual de una página (qué vigilar, cómo volver atrás, botón de apagado) y ensayarlo."}},
]

RUTAS = {
    "amplio": {"en": "Fixed-price diagnostic (US$750), then a broad hardening project.", "es": "Diagnóstico de precio fijo (US$750) y después un proyecto de endurecimiento amplio."},
    "acotado": {"en": "Fixed-price diagnostic (US$750), then a focused project on the gaps below.", "es": "Diagnóstico de precio fijo (US$750) y después un proyecto acotado a los huecos de abajo."},
    "retainer": {"en": "You're close: a maintenance retainer to keep evaluation, costs and guardrails in shape.", "es": "Está cerca: un retainer de mantenimiento para que evaluación, costos y barreras sigan en forma."},
}


def evaluar(niveles: dict[str, int]) -> dict:
    """niveles: id → 0..3 (lo que falte cuenta como 0). Devuelve puntuación, huecos ordenados, ruta y rango del proyecto."""
    v = {d["id"]: max(0, min(3, int(niveles.get(d["id"], 0) or 0))) for d in DIMENSIONES}
    puntos = round(100 * sum(v.values()) / (3 * len(DIMENSIONES)))
    huecos = [d["id"] for d in sorted(DIMENSIONES, key=lambda d: (v[d["id"]], DIMENSIONES.index(d))) if v[d["id"]] < 2]
    ruta = "amplio" if puntos < 40 else "acotado" if puntos < 75 else "retainer"
    if ruta == "retainer":
        rango = None
    else:
        alto = min(PROYECTO_MAX, PROYECTO_MIN + POR_HUECO * len(huecos))
        rango = [PROYECTO_MIN, max(PROYECTO_MIN, alto)]
    return {"puntos": puntos, "huecos": huecos, "ruta": ruta, "rango_proyecto": rango}
