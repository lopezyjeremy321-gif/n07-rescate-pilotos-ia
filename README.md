# N7 · Rescate y endurecimiento de pilotos de IA

Servicio para empresas cuyo piloto de IA «funcionaba en la demo, pero…»: **diagnóstico de precio fijo (US$750)**, después **endurecimiento por fases** con criterios de aceptación medibles (US$3.000–12.000) y **mantenimiento** (US$500–1.500 al mes). Conjunto de evaluación, aprobación humana, trazabilidad, topes de costo, barreras de seguridad, aviso del art. 50 del AI Act y un responsable con manual.

Página: https://n07-rescate-pilotos-ia.vercel.app/es/rescate-ia/ · English: https://n07-rescate-pilotos-ia.vercel.app/ai-rescue/

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Autodiagnóstico](docs/capturas/medidor-relleno.png)

## Qué incluye
- **Medidor de preparación en la cabecera** con 8 dimensiones; lo rellena el **autodiagnóstico** (8 preguntas, en el navegador, sin enviar nada), que da puntuación, ruta recomendada, rango del proyecto y los huecos a atacar primero.
- **Datos con fuente:** S&P Global (42 % abandonó la mayoría de sus iniciativas de IA), Gartner (más del 40 % de proyectos agénticos cancelados antes de que acabe 2027), MIT NANDA (comprar a especialistas sale bien ~2 veces más).
- **Tres videos guionados de 30 s** (texto en pantalla, subtítulos EN y ES) que explican diagnóstico, endurecimiento y mantenimiento; guion en `negocio/GUIONES-VIDEO.md`.
- **Documentos:** plantilla del diagnóstico escrito (secciones fijas, puntuación, mapa de riesgos, plan con esfuerzo y ahorro), contrato por fases con criterios de aceptación medibles, textos de Upwork/Contra, prospección (borradores), CRM y Creem.
- **Kit técnico reutilizable en un repositorio PRIVADO** (`n07-kit-tecnico-rescate`): aprobación humana con registro, trazas y topes de costo, evaluación con umbral, barreras OWASP y panel de costos (17 pruebas).

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Autodiagnóstico en el navegador (caso con 3 dimensiones en 0) | medidor de la cabecera relleno con las 8 respuestas, «Preparación: 29 de 100», ruta y huecos = cálculo en Python |
| Autodiagnóstico JS = Python en 6 casos | sí |
| Videos | 3 × 30 s, cargan en el navegador con subtítulos EN y ES |
| Enlaces a los casos P3, P8 y P16 (ES y EN) | 6/6 responden 200 |
| Accesibilidad (axe, EN y ES, claro y oscuro, con el resultado visible) | 0 violaciones |
| Móvil 390 px sin scroll horizontal | sí |
| Errores de JavaScript | 0 |
| Pruebas | 7/7 OK (+17 en el kit privado) |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/videos.py          # necesita ffmpeg
python scripts/build_site.py
python scripts/verify_site.py     # usa Edge para reproducir los mp4
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
