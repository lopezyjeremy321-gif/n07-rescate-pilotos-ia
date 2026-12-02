# AGENTS.md · N7 Rescate y endurecimiento de pilotos de IA

Pruebas que lo respaldan: PP3 (auditoría LLM), P8 (kit del art. 50), P16 (triaje de correo con aprobación humana). Kit técnico en el repo **privado** `n07-kit-tecnico-rescate` (`D:\ClaudeBrain\proyectos\n07-kit-tecnico-rescate`).

| Qué | Dónde / comando |
|---|---|
| Dimensiones, autodiagnóstico y rutas (fuente única) | `rescate/madurez.py` (la página lo incrusta; `web/diagnostico.js` repite `evaluar()` y los tests comparan) |
| Videos de 30 s con subtítulos EN/ES | `python scripts/videos.py` (guion en `GUIONES`, igual que `negocio/GUIONES-VIDEO.md`; un test lo comprueba) |
| Página /ai-rescue/ y /es/rescate-ia/ | `python scripts/build_site.py` → `site/` (Vercel `n07-rescate-pilotos-ia`, Root Directory `site`) |
| Verificación | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |

## Reglas
- Siempre empezar con el **diagnóstico de precio fijo**; nunca proyectos difusos.
- **Prohibido sin aprobación de Jeremy:** enviar, publicar, acceder a sistemas del cliente sin contrato y NDA.
- Mínimo privilegio y cuentas nominales; datos del cliente fuera de git y borrados a los 30 días.
- El ahorro estimado se calcula con datos del cliente y se muestra la fórmula; si no hay datos, «no estimable todavía».
- El kit no se publica: es la ventaja de N7.
