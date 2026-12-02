# DECISIONES · N7

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | Autodiagnóstico de 8 dimensiones que rellena el medidor de la cabecera (firma interactiva). | Convierte el «funcionaba en la demo, pero…» en algo concreto y lleva al diagnóstico de pago sin tocar sistemas del cliente. |
| 2026-12-02 | Rutas por puntuación (<40 amplio, <75 acotado, ≥75 retainer) y rango del proyecto US$3.000 + US$1.125 por hueco (nivel <2), con tope de US$12.000. **[inferencia]** | El prompt da US$3.000–12.000 sin desglose; 8 huecos × 1.125 + 3.000 = 12.000. **Jeremy debe aprobarlo.** |
| 2026-12-02 | Kit técnico en un repo **privado** (`n07-kit-tecnico-rescate`), solo con biblioteca estándar y 17 pruebas. | Lo pide el prompt; es la ventaja del servicio. Sin dependencias, para que entre en cualquier stack del cliente. |
| 2026-12-02 | Videos sin voz (texto en pantalla) con subtítulos EN y ES. | El punto débil es el inglés hablado (prompt N7); el texto en pantalla vende igual y el guion sirve si Jeremy decide grabar su voz. |
| 2026-12-02 | Gartner citado como «antes de que acabe 2027» y como previsión. | La nota de prensa de Gartner habla de cancelaciones hasta finales de 2027; es una previsión, no un dato observado. |
| 2026-12-02 | Niveles de Upwork 750 / 3.000 / 6.000. **[inferencia]** | Diagnóstico + 1 o 2 fases; pendiente de aprobación. |
| 2026-12-02 | Fuentes: Instrument Serif 400, Albert Sans 400/700, Sometype Mono 400 (OFL-1.1, Fontsource 5.3 vía jsDelivr). | Combinación no usada en otros proyectos; permiso de descargas abiertas (2026-12-02). |
| 2026-12-02 | Los textos de los videos se parten a 36 caracteres. | A 46 px, las frases de más de ~40 caracteres se salían del cuadro (visto en el primer render). |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| AI pilot diagnostic | US$750 | https://www.creem.io/payment/prod_6B98Qr9cx5qgNqekUzqyDx |
| AI maintenance · Basic | US$500/mes | https://www.creem.io/payment/prod_6OwErWfRjkVVfReNf0ODXd |
| AI maintenance · Plus | US$1,500/mes | https://www.creem.io/payment/prod_3abQqBfzpxhQeAvpQDfjgv |

