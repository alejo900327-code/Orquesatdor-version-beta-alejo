---
name: pedidos-contra-entrega
description: Opera los pedidos contra entrega de una tienda (Colombia, Dropi u otra transportadora) desde que entran hasta que se cobran o devuelven, con confirmación, despacho, novedades, garantías, mensajes y tabla diaria con la tasa real de entrega. Úsala con "llegó un pedido", "el cliente no contesta", "hay una novedad", "muchas devoluciones", "qué le escribo al cliente", o al preparar la operación antes de pautar.
---

# Pedidos contra entrega

Aquí un pedido no es una venta hasta que se **entrega y se cobra**. Cada devolución suele costar flete, así que el trabajo es despachar bien, no despachar todo.

## Antes del primer pedido
Llena con datos de la transportadora o de Dropi, no de blogs:
- flete de ida y de devolución por ciudad, y quién lo paga
- cobertura, plazos, número de intentos y tiempo para responder una novedad
- comisión de recaudo y cuándo llega el dinero
- qué hace el proveedor con agotados, dañados y equivocados
- quién confirma y en qué horario

Alejo aprueba **una vez** las plantillas de mensaje y las reglas de cancelación. Sin eso no se escribe a clientes.

## Flujo
`NUEVO → CONFIRMADO → DESPACHADO → EN REPARTO → ENTREGADO → COBRADO`
Salidas: `CANCELADO`, `NOVEDAD`, `DEVUELTO`, `GARANTÍA`, `RETRACTO`.

### 1. Confirmar (el mismo día)
Verifica nombre, celular, ciudad, dirección completa con barrio e indicaciones, producto, variante, **total a pagar** y quién recibe.
- Primero mensaje, luego llamada. Punto de partida: dos intentos en horas distintas y decisión a las 24 horas. Ajusta con datos propios.
- **No despachar:** sin respuesta, celular inválido, dirección incompleta, pedido duplicado o precio que el cliente dice no conocer.
- No pidas cédula, datos bancarios ni códigos por chat.
- Si cancela, no insistas. Anota la razón: es información para la página.

### 2. Despachar
Revisa existencias antes de crear la guía. Copia la dirección confirmada, no la original. Envía la guía con el plazo real y el valor exacto que debe tener listo.

### 3. Novedades (revisar a diario)
| Novedad | Qué hacer |
|---|---|
| No había nadie | Acordar día y persona que recibe; pedir reintento |
| Dirección errada | Corregir en la plataforma antes del siguiente intento |
| Sin dinero en el momento | Acordar nueva fecha dentro del plazo de la transportadora |
| Rechazado | Preguntar la razón una vez; no presionar |
| Dice que no lo pidió | Detener, revisar duplicado o fraude |
| Dañado o perdido | Fotos, reclamo a la transportadora y solución al cliente |

### 4. Después de entregar
- Mensaje de uso y canal de ayuda. Si incluye un digital, comprueba que llegó.
- Pide reseña solo a quien recibió, sin condicionar el premio a que sea buena.
- **Retracto, garantía y reembolso:** aplica `compliance-2025.md` §8. Un cliente que ejerce un derecho no es una novedad que haya que convencer.

## Mensajes base
Usa la voz de la marca. Los corchetes se llenan con datos reales.
- **Confirmar:** "Hola, [nombre]. Soy [persona] de [tienda]. Recibimos tu pedido de [producto] por [total], que pagas al recibir. ¿Lo enviamos a [dirección, barrio, ciudad]? Respóndeme SÍ o escríbeme el cambio."
- **Segundo intento:** "Hola, [nombre]. Aún no despachamos tu [producto] porque falta confirmar la dirección. Si ya no lo quieres, dime y lo cancelamos sin costo."
- **En camino:** "Tu pedido va en camino con [transportadora], guía [número]. Llega entre [fecha] y [fecha]. Ten listos [total] en efectivo."
- **Novedad:** "La transportadora no pudo entregar tu pedido porque [motivo]. ¿Qué día y quién puede recibirlo?"
- **Entregado:** "¡Ya llegó tu [producto]! Para empezar, [primer paso]. Si algo vino mal, mándame una foto por aquí."

**Horario y publicidad:** la [Ley 2300 de 2023](https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=213990) limita los mensajes **publicitarios** a lunes a viernes de 7 a. m. a 7 p. m. y sábados de 8 a. m. a 3 p. m., sin domingos ni festivos, y exige una forma fácil de cancelarlos. Úsalo también como horario prudente para los del pedido. Comprar no autoriza publicidad: pide permiso aparte.

## Tabla diaria (nunca en el repo: trae datos personales)
`pedido · fecha · ciudad · anuncio (UTM) · total · estado · intentos · novedad · flete ida · flete vuelta · cobrado · razón de cancelación`

Cada semana, por grupo de fecha de pedido y solo con pedidos **cerrados**:
- despachados ÷ generados
- entregados ÷ despachados
- entregados y cobrados ÷ generados
- costo real por pedido entregado
- razones de cancelación y devolución, por ciudad y por anuncio

Pasa esas tasas a `evaluar-producto-fisico` con los primeros 20 o 30 cerrados. Si la entrega queda por debajo de lo supuesto, avisa y **no subas presupuesto** hasta recalcular. Un anuncio con compras baratas y muchas devoluciones puede ser el peor.

## Límites
Claude prepara mensajes, clasifica y arma la tabla. Escribir a clientes, crear guías, cancelar y reembolsar requiere OK o una regla que Alejo ya aprobó. Las cifras de entrega que circulan en blogs y cursos son de sus autores: no las uses como supuesto sin decirlo.
