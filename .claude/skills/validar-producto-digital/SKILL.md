---
name: validar-producto-digital
description: Decide si vale la pena construir un producto digital (guía, plantilla, micro app, curso, membresía) antes de construirlo, con evidencia de que la gente paga, una prueba barata con reglas escritas y un veredicto CONSTRUIR, AJUSTAR o DESCARTAR. Úsala con "tengo una idea de producto digital", "¿esto se vendería?", "valida esta app", "¿qué infoproducto lanzamos?". Para objetos físicos usa evaluar-producto-fisico.
---

# Validar un producto digital

Construir ya es barato. Lo caro es construir y pautar algo que nadie paga. Esta skill busca la razón para **no** hacerlo.

## Paso 1. La apuesta en una frase
"**[Persona concreta]** paga **[precio]** por **[resultado]** porque hoy lo resuelve con **[alternativa]**, que le cuesta **[dinero, tiempo o vergüenza]**."
Si no cabe en la frase, todavía no es un producto.

## Paso 2. Escalera de evidencia
Marca hasta dónde llega, con enlace y fecha:

| Nivel | Evidencia | Qué permite |
|---|---|---|
| 0 | Opinión, "qué buena idea", la IA dice que sí | Nada |
| 1 | Personas se quejan del problema con sus palabras | Seguir investigando |
| 2 | Ya gastan dinero o muchas horas en resolverlo | Diseñar la prueba |
| 3 | Competidores cobran por algo parecido y siguen activos | Diseñar la prueba |
| 4 | Dan algo a cambio: correo, su caso, una cita | Hacer versión mínima |
| 5 | Intentan pagar | Construir lo mínimo entregable |
| 6 | Pagan, lo usan y no piden reembolso | Escalar |

Vistas, seguidores y registros no son nivel 5. Las ventas que publica un creador son declaradas por él.

Herramientas: `investigador-avatar`, `voice-of-customer`, `competitor-offer-analysis`, `investigar-redes`. Revisa antes `conocimiento/_COMPARTIDO/investigaciones/`.

## Paso 3. Filtros
Un no se corrige o se descarta:
- El resultado se puede **mostrar en pantalla** en 20 segundos.
- Se nota la primera utilidad en la primera sesión.
- ChatGPT gratis o un video no lo resuelven igual. Pruébalo de verdad y anota qué falta.
- No depende de promesas de ingresos, salud o resultados ajenos.
- No guarda datos sensibles ni usa contenido con derechos de otros.
- Se puede dar soporte sin que Alejo atienda uno por uno.

## Paso 4. Economía mínima
Con `modelador-economico`: `neto = precio − comisión − impuestos − costo de IA o soporte − reembolsos`. El costo máximo por compra sale de ese neto. Con un precio bajo la pauta casi no tiene espacio: revisa si hace falta orden adicional, producto siguiente, tráfico orgánico o combinarlo con un físico. No supongas que el adicional se venderá.

## Paso 5. Prueba barata, con regla escrita antes
Elige la que responda la duda más grande:
1. **Conversaciones:** 5 a 10 personas del público. Pregunta por la última vez que tuvieron el problema y qué pagaron, no si les gusta la idea.
2. **Hecho a mano:** entregar el resultado manualmente a 3 personas que paguen.
3. **Herramienta gratis:** una parte útil que lleva a la oferta. Mide cuántos llegan a pagar, no cuántos la usan.
4. **Preventa honesta:** se dice que no está listo, la fecha real y que se devuelve el dinero. Solo si es seguro que se entrega.
5. **Botón de compra sin producto:** al hacer clic se explica enseguida que aún no está disponible. No se pide ni guarda ningún dato de pago.

Escribe: `duda · prueba · público · gasto máximo · fecha límite · qué número significa seguir · qué número significa parar`. Todo contacto o gasto lleva OK de Alejo.

**Antes de mandar tráfico a un pago:** compra de prueba completa desde un celular, en el país y con un medio de pago local. Debe llegar el acceso y abrir. Sin eso, "nadie compró" no dice nada sobre la idea.

## Paso 6. Leer el resultado
Usa el agente `analista-pruebas`. Separa tres fallas distintas:
- **No hacen clic:** ángulo o público.
- **Entran y no avanzan:** promesa, claridad o confianza.
- **Llegan al pago y no pagan:** precio, medio de pago, error técnico o confianza. Se prueba el pago antes de culpar al producto.

## Veredicto
- **CONSTRUIR:** nivel 5 o 6, pasa filtros y la economía cierra. Se construye lo mínimo con `creador-producto-digital`.
- **AJUSTAR:** hay evidencia de nivel 2 a 4, pero falla una pieza. Di cuál y la siguiente prueba.
- **DESCARTAR:** falla un filtro sin arreglo o se cumplió la regla de parar.

## Salida
```
# <Idea> · <país> · <fecha>
Veredicto, razón en una frase y nivel de evidencia
La apuesta · alternativas y precios (enlace, fecha)
Tabla de evidencia: dato · fuente · comprobado o supuesto
Economía: neto, costo máximo por compra
Prueba: diseño, regla y resultado
Lo que NO debe llevar la primera versión
```
