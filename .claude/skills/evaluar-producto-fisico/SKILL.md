---
name: evaluar-producto-fisico
description: Decide si un producto físico (dropshipping, Shopify) merece una prueba pagada — calcula costo puesto en destino, ganancia por pedido, costo máximo por compra y ROAS mínimo, revisa proveedor, plazo, marca, permisos y políticas, y termina en PROBAR, NEGOCIAR o DESCARTAR. Úsala con "¿este producto da?", "evalúa este producto", "cuánto puedo pagar por compra", "compara estos productos", o antes de crear página o anuncios de cualquier producto físico. No sirve para infoproductos (usa modelador-economico).
---

# Evaluar un producto físico

Un producto no pasa a página ni a anuncios sin esta evaluación. Su trabajo es descartar barato lo que perdería dinero caro.

## Paso 0 — Contexto
Lee los datos de la tienda (plantilla: `cerebros/_PLANTILLA-TIENDA.md`; los datos reales viven fuera del repo). Necesitas **país de venta** y **forma de pago** (anticipado o contra entrega). Sin esos dos datos no hay veredicto: pregúntalos.

## Paso 1 — Reunir datos, cada uno con su origen
Marca cada dato como **real** (cotización, factura, pedido), **publicado** (enlace y fecha) o **supuesto**.

| Dato | De dónde sale |
|---|---|
| Precio de venta e impuesto incluido | Oferta; tasa según el país |
| Costo de la variante que se venderá | Proveedor; no la variante más barata |
| Envío y plazo al país de venta | Proveedor o transportadora |
| Aranceles y manejo | Proveedor; preguntar si el precio ya los incluye |
| Comisión de pago o de recaudo | Contrato de la pasarela o transportadora |
| % de pedidos que se despachan | Historial; en contra entrega, los confirmados |
| % entregado de lo despachado | Historial o transportadora |
| % de reembolsos y costo de devolver | Historial; si no hay, supuesto declarado |

Nunca escribas de memoria tarifas, comisiones, impuestos o aranceles.

## Paso 2 — Filtros que descartan sin calcular
Un **sí** en cualquiera es DESCARTAR, salvo que haya un documento que lo resuelva:
- Usa marca, logo, personaje o diseño ajeno, o es una réplica.
- Necesita permiso sanitario, certificación o registro que el proveedor no puede mostrar (cosméticos, alimentos, suplementos, dispositivos médicos, productos para niños, eléctricos).
- Solo se vende con una promesa médica o un resultado que no se puede probar.
- La plataforma de anuncios o la pasarela prohíbe la categoría.
- Lleva batería, líquido, polvo o imanes y la transportadora no lo acepta.
- El plazo real supera lo que la ley o el cliente aceptan (ver `conocimiento/_COMPARTIDO/compliance-2025.md` §8).

## Paso 3 — Calcular
Usa el script, no cuentas a mano:

```bash
python3 <carpeta-de-esta-skill>/scripts/calcular.py datos.json
python3 <carpeta-de-esta-skill>/scripts/calcular.py --ejemplo   # muestra el formato (números inventados)
```

Todo se calcula **por pedido generado**, que es lo que Meta cuenta como compra. En contra entrega, muchos pedidos no se cobran, y por eso el costo máximo por compra baja.

- **Costo máximo por compra (CPA máximo):** lo que queda por pedido antes de pagar publicidad. Con ese costo se empata.
- **CPA objetivo:** el máximo menos la ganancia que se quiere por pedido.
- **ROAS mínimo:** valor del pedido ÷ CPA máximo. Es distinto para cada producto.
- **CPC máximo:** CPA máximo × tasa de compra supuesta.

El script repite el cálculo en un escenario adverso. Si el producto solo da en el escenario base, el veredicto no puede ser PROBAR. Los gastos fijos (plan, apps) van aparte: el script dice cuántos pedidos los cubren.

## Paso 4 — Proveedor
Compara al menos dos. Por cada uno: costo de la variante, envío, plazo, si el rastreo muestra la entrega final, existencias, reseñas recientes con foto, desde dónde despacha y qué pasa con agotados, dañados y devoluciones. Pide una **muestra** antes de pautar. Alertas: precio muy por debajo del resto, sin reseñas, fotos de otra marca, plazos vagos.

Contactar al proveedor o comprar la muestra requiere el OK de Alejo.

## Paso 5 — Demanda y competencia
Usa datos reales: Biblioteca de Anuncios de Meta, `investigar-redes`, `voice-of-customer`, `competitor-offer-analysis`. Muchos días al aire es una **señal** de que un anuncio funciona, no una prueba de ventas. Anota precio, plazo y garantía de tres competidores en el mismo país, con enlace y fecha.

## Paso 6 — Veredicto
- **PROBAR:** pasa los filtros, da en el escenario adverso, y costo y envío son reales o publicados.
- **NEGOCIAR:** da solo en el base, o faltan datos clave. Di qué número tendría que cambiar y cuánto.
- **DESCARTAR:** no pasa un filtro o no da en el base.

Si comparas varios, ordénalos por veredicto, luego por ganancia por pedido en el escenario adverso, y después por demanda y facilidad de mostrarlo en video.

## Salida
```
# <Producto> · <país> · <fecha>
Veredicto: PROBAR | NEGOCIAR | DESCARTAR — razón en una frase
CPA máximo · CPA objetivo · ROAS mínimo · CPC máximo (base y adverso)
Tabla de datos con origen (real / publicado / supuesto)
Filtros: cada uno con su respuesta y evidencia
Proveedores comparados y recomendado
Competencia y demanda, con enlaces y fechas
Los 3 supuestos que más pueden dañar el resultado
Qué falta antes de pautar
```
Guárdala fuera del repo (archivos del proyecto): trae costos y proveedores.

## Reglas
- No inventes ventas, demanda ni márgenes. Un dato que falta se escribe "falta", no se rellena.
- "Ganancia estimada" hasta que haya pedidos cobrados y entregados.
- Con los primeros 20-30 pedidos cerrados, repite el cálculo con tasas reales.

## Sigue con
`arquitecto-oferta` → `fotos-que-ensenan` → `redactor-pdp` → `crear-pagina-shopify` → `anuncios-que-venden` → `revision-antes-de-pautar`. La ruta completa está en `lanzar-producto`.

> Fórmulas y lista de proveedor adaptadas de [dsers-agent-skills](https://github.com/dsers/dsers-agent-skills) (MIT-0, commit d3b8a8a), sin su promoción. El cálculo por entrega y contra entrega es propio.
