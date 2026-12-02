# Diagnóstico escrito · Written diagnostic — [Piloto / Pilot] · [Cliente] · [fecha]

> Secciones fijas. Una semana, en solo lectura y con NDA. No es una certificación. · Fixed sections. One week, read-only, under NDA. Not a certification.

## 1. Resumen en una página · One-page summary
- **Qué hace el piloto y para quién / What the pilot does and for whom:** [ ]
- **Veredicto / Verdict:** [rescatable con proyecto acotado · rescatable con proyecto amplio · no compensa: razones]
- **Puntuación de madurez / Readiness score:** [n]/100
- **Las 3 cosas que más importan / The 3 things that matter most:** 1. [ ] 2. [ ] 3. [ ]

## 2. Puntuación de madurez · Maturity score (0 no existe · 1 a mano/a medias · 2 existe y se mide · 3 automatizado y vigilado)
| Dimensión / Dimension | Nivel / Level | Evidencia / Evidence |
|---|---|---|
| Conjunto de evaluación / Evaluation set | [0–3] | [qué se vio: archivo, script, ausencia] |
| Aprobación humana / Human approval | | |
| Trazabilidad / Traceability | | |
| Control de costos / Cost control | | |
| Barreras de seguridad / Guardrails (OWASP LLM Top 10) | | |
| Datos y permisos / Data and permissions | | |
| Aviso de IA (art. 50 AI Act) / AI notice | | |
| Responsable y manual / Ownership and runbook | | |

## 3. Arquitectura y costos · Architecture and costs
Diagrama simple (entradas → recuperación → modelo → herramientas → salida). Costo medido por conversación y por mes (de las facturas o registros reales): [US$]. Mayores consumos: [ ].

## 4. Calidad · Quality
Muestra de [n] conversaciones reales anonimizadas: [n] bien, [n] mal, [n] dudosas. Patrones de fallo: [ ].

## 5. Mapa de riesgos · Risk map
| Riesgo / Risk | Probabilidad / Likelihood | Impacto / Impact | Comentario |
|---|---|---|---|
| [ej.: la IA puede enviar correos sin revisión] | Alta / Media / Baja | Alto / Medio / Bajo | |

## 6. Plan priorizado · Prioritized plan
| # | Arreglo / Fix | Esfuerzo / Effort (días) | Ahorro o beneficio estimado / Estimated saving | Criterio de aceptación medible / Measurable acceptance |
|---|---|---|---|---|
| 1 | [ej.: topes de costo por usuario] | [ ] | [US$/mes, con el cálculo] | [ej.: ningún usuario supera US$x/día en 2 semanas] |

El ahorro se calcula con datos del cliente y se muestra la fórmula; si no hay datos, se dice «no estimable todavía». · Savings use the client's data with the formula shown; if there's no data, it says "not estimable yet".

## 7. Qué no se revisó · Not reviewed
[Lo que quedó fuera y por qué.]
