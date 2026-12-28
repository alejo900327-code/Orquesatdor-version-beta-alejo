# Playbook de Escalamiento — El sistema operativo de escala (capa COMPARTIDA)

> El **OS de operaciones y escala** de una máquina de marketing digital de alto volumen, agnóstico de marca.
> Destilado de "La Biblia de Escalamiento Digital" (estilo Rudy Mawer) + "04 Escala Commander". A diferencia
> de los otros playbooks (copy, psicología), este es de **operaciones**: cómo decidir cuándo escalar pauta,
> cómo lanzar rápido, cómo estructurar la máquina de ads y el testing. Es la capa que responde "¿meto más dinero o no?".
>
> **Regla del Gate:** los precios, el avatar y la prueba de una marca viven en su Cerebro. Aquí viven los
> SISTEMAS de operación. Las matemáticas de funnel y los % de mejora van como **ilustrativos**, no como promesa.
>
> Complementa `playbook-adquisicion.md` (el motor break-even) y `playbook-modelos-de-negocio.md` (las formas de negocio).

---

## 0 · Los 3 principios operativos

1. **Velocidad > perfección.** "Better done than perfect." Lanzar en días, no en meses. Un MVP imperfecto en
   el mercado enseña más que un plan perfecto en un doc.
2. **Data > opiniones.** Las decisiones de escala se toman con números, no con corazonadas (conecta con `modelador-economico`).
3. **Escalar agresivo lo que funciona, matar rápido lo que no.** El pecado capital no es fallar; es seguir
   financiando un perdedor o no meterle gasolina a un ganador.

> ⚠️ Nota cultural: el material original viene con una cultura de "hustle" extrema (70h/semana, "la mediocridad
> te enferma"). Eso es una ELECCIÓN de cultura, no un mandato — toma los sistemas, no necesariamente el tono.

---

## 1 · Los triggers de decisión de escala (lo más accionable)

> 🛑 **¿Producto físico? Salta a §1.b.** La tabla siguiente es para infoproductos, donde entregar una unidad más cuesta casi nada.

Reglas "si X → entonces Y" que convierten métricas en acciones. **Calibra los umbrales con los datos reales
de la marca** (vía `modelador-economico`); estos son puntos de partida de la práctica documentada:

| Si la métrica… | Acción |
|---|---|
| **CPA < 30% del precio** | Duplicar el spend (la adquisición sobra-rinde) |
| **Conversión > 3%** sostenida | Subir el precio ~20% y re-medir |
| **Tasa de finalización de quiz > 60%** | Meter más tráfico (el embudo aguanta) |
| **LTV:CAC > 3:1** | Contratar/expandir equipo (el modelo escala) |
| **ROAS > 3x** en un creativo/adset | Escalar sin límite ese ganador |
| **Creativo no rentable en 48h** | Matarlo (no esperar "a que mejore") |
| **Churn > 5%/mes** | Frenar adquisición, arreglar retención primero |

### 1.b · Producto físico: manda el margen, no el % del precio

Un CPA del 29% del precio puede ganar o perder dinero. Ejemplo inventado: precio $100, producto + envío + comisión $79. Quedan $21; con CPA de $29, cada venta pierde $8, y la regla del 30% mandaría duplicar.

Los límites salen de `evaluar-producto-fisico`: **CPA máximo** (empate), **CPA objetivo** (deja la ganancia buscada) y **ROAS mínimo** (precio ÷ CPA máximo). Se escriben antes de gastar.

| Situación | Acción |
|---|---|
| Gasto ≥ 3 × CPA objetivo y 0 compras | Apagar ese anuncio o conjunto y revisar página, precio y medición |
| CPA > CPA máximo, con 10 compras o más | Apagar o cambiar oferta, precio o costo. No escalar |
| CPA entre objetivo y máximo | Mantener el gasto y ajustar una sola cosa |
| CPA ≤ objetivo, con 10 compras o más y pedidos entregándose bien | Subir el presupuesto ~20% y volver a medir a los 3-4 días |
| Entregas por debajo de lo supuesto, o reembolsos por encima | Recalcular el CPA máximo **antes** de cualquier subida |
| Existencias, caja o atención no aguantan más pedidos | No escalar aunque el CPA sea bueno |

- **Por qué 3 ×:** si el anuncio de verdad lograra el CPA objetivo, gastar 3 veces ese valor sin una compra pasaría cerca del 5% de las veces (modelo de Poisson). Es una regla para no seguir perdiendo, no una certeza.
- **10 compras, 20% y 3-4 días** son puntos de partida prudentes, no umbrales oficiales. Alejo los aprueba en cada prueba y se ajustan con datos propios.
- El corte de 48 horas y "ROAS > 3x = escalar sin límite" **no aplican**: decide el gasto acumulado frente al CPA, y el ROAS mínimo de cada producto.
- Una compra en Meta es un pedido, no un cobro. En contra entrega decide con **pedidos entregados y cobrados**.
- Subir, bajar o apagar un anuncio requiere el OK de Alejo, salvo reglas que ya haya aprobado para esa prueba.

**El cockpit de 1 página** (output del "comandante de escala"): 3 números críticos · 3 acciones de esta semana ·
1 apuesta grande del mes. Diagnóstico por colores: 🔴 mayor fuga · 🟡 quick-wins de hoy · 🟢 dónde meter más dinero.

---

## 2 · El sistema de velocidad "Launch in 72"

Lanzar una oferta nueva en 72 horas (no 3 meses):
- **Hora 0-24 — Ideación + validación:** analizar competidores → encontrar el hueco/ángulo → validar con
  señales reales de demanda (DMs, posts en grupos, mini-encuesta) → diseñar la oferta (3 niveles de precio + garantía + bonus).
- **Hora 25-48 — Construcción:** landing + script de VSL/outline de webinar + secuencia de 5 emails + order
  form. En creativos: ~20 variaciones de ad + 10 subject lines + 5 hooks. Tech: pixel, pagos, automatización, tracking.
- **Hora 49-72 — Launch + decisión:** soft launch con presupuesto pequeño ($100) → leer data (conversión, CPA,
  feedback) → **decidir: escalar / pivotar / matar** según los triggers de §1.

**Velocity hacks:** (a) librería de plantillas pre-hechas (landings, secuencias, ad frameworks) — ahorra
cientos de horas; (b) procesamiento paralelo (mientras el equipo/agente construye X, tú decides Y); (c)
delegar/automatizar todo lo que no requiere tu criterio único ("delegar al 80% es 100% perfecto"). **Tu fábrica
multiagéntica ES este sistema de velocidad** — produce las 20 variaciones de ad y la landing en paralelo.

---

## 3 · La máquina de ads multicapa

Tres capas que trabajan juntas (estructura transferible, presupuestos ilustrativos):
1. **Prospecting frío:** repartir presupuesto entre plataformas (FB/IG, YouTube, TikTok, Google) + un % fijo a
   *testear lo nuevo*. Estructura tipo CBO con varios adsets (broad, lookalikes 1% y 1-3%, video-viewers,
   engaged). **Testea ~5 creativos nuevos/día; 20 variaciones del ganador; mata en 48h; escala si ROAS > 3x** (infoproductos; para físico, §1.b)**.**
2. **Retargeting inteligente** (por temperatura/comportamiento): visitantes 7d → oferta directa; 8-30d →
   contenido de valor; cart-abandoners → recordatorio + urgencia real; video 75%+ → testimonio fuerte;
   compradores → upsell/cross-sell. Secuencia que rota mensaje/creativo cada pocos días para evitar fatiga.
3. **Maximización post-compra:** flujo de upsells inmediatos + onboarding + pedido de reseña + incentivo de referido.

> Esto es el lado "fábrica de creativos con rotación de ángulos" de `playbook-adquisicion.md` §4, a escala de presupuesto.

---

## 4 · Contenido a escala (1 idea → 100+ piezas)

El sistema de repurposing extremo: **una idea central** se convierte en niveles:
- **Core:** 1 video largo (20-30 min) → episodio de podcast → post de blog → email principal.
- **Derivados:** 5-7 clips cortos (TikTok/Reels/Shorts) + carruseles + thread + artículo de LinkedIn.
- **Micro:** quotes, data-points, preguntas de engagement, polls, story-slides.
- **Resultado:** 100+ piezas de una sola sesión. (Es el patrón de los operadores que escalan con orgánico — y lo que tu fábrica puede automatizar.)

---

## 5 · Email segmentado (por valor y comportamiento)

- **Por valor:** Whales ($10K+) · Dolphins ($1K-10K) · Fish ($100-1K) · Plankton (<$100). Frecuencia y oferta distintas por tier.
- **Por comportamiento:** súper-engaged · moderados · fríos · zombies (sin abrir 60d → reactivación o limpieza).
- **Welcome series (30 días):** semana 1 conexión (historia, misión) → semana 2 educación (método) → semana 3 prueba social → semana 4 conversión (oferta suave → fuerte). Todo con valor real primero.

---

## 6 · Testing y optimización

- **Framework SPEED:** Select (variable de mayor impacto) → Prioritize (impacto vs esfuerzo) → Execute (test en ≤24h) → Evaluate (data en tiempo real) → Deploy (escalar ganador ya).
- **Orden de impacto** (igual que `playbook-adquisicion.md` §1.e): nivel 1 (headline, precio/estructura, oferta/bonus, CTA, garantía) → nivel 2 (hero, video vs texto, largo de copy) → nivel 3 (fuentes, layout, microcopy).
- **Page speed = conversión:** cada segundo de carga cuesta conversión; target < 1.5-2.5s (alineado con el presupuesto de performance del `constructor-pagina`). CDN, WebP, lazy-load, minify, caching.

> ⚠️ Caveat de matemática: el material original infla resultados ("1% diario = 3,778% anual", funnels de "$1M/mes"
> con tasas optimistas). El compounding es real como CONCEPTO, pero úsalo como dirección, no como proyección. Los
> números reales los pone el `modelador-economico` con datos de la marca, no esta plantilla.

---

## 7 · Modelos de negocio a escala (cross-ref)

Las "formas" para escalar (academia de alto ticket, SaaS+capa educativa, partnership con figura, incubadora de
infoproductos, educación→equity) viven en `playbook-modelos-de-negocio.md`. Aquí solo importa: el modelo define
el techo; el sistema operativo de este playbook define la velocidad para llegar.

---

## Nota de frontera (lo que NO vive aquí)

Los precios, el avatar, la prueba y la voz de una marca viven en su Cerebro. Las cifras de funnel y los % de
mejora de este playbook son **ilustrativos** — los reales salen del `modelador-economico` y de la data del
cockpit. Aquí viven los SISTEMAS de operación y los triggers de decisión.
