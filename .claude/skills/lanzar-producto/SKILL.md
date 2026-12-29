---
name: lanzar-producto
description: Punto de entrada para vender un producto nuevo, físico (Shopify, dropshipping), digital (Hotmart, micro app, guía) o los dos juntos. Dice en qué etapa está, qué agente o skill sigue, qué debe quedar escrito y qué necesita el OK de Alejo. Úsala con "quiero vender X", "lancemos un producto", "¿qué sigue?", "¿físico o digital?" o cuando no sepas qué skill usar para vender algo.
---

# Lanzar un producto

Una sola ruta con dos carriles. Cada etapa termina en una **compuerta**. Si no pasa, se arregla o se descarta ahí, antes de gastar en la siguiente.

## 1. Elegir carril

| Pregunta | Físico | Digital |
|---|---|---|
| ¿Qué paga el cliente? | Un objeto que resuelve algo visible | Un resultado, plantilla, plan o herramienta |
| Riesgo principal | Margen, proveedor y entregas | Que a nadie le importe lo suficiente para pagar |
| Primera compuerta | `evaluar-producto-fisico` | `validar-producto-digital` |
| Cobro y entrega | Shopify y transportadora | Hotmart, acceso inmediato |

**Los dos juntos** es una sola oferta, no dos lanzamientos. Casos que sirven:
- **Físico + digital incluido:** el digital ayuda a usar el objeto (kit + plan de uso). Se evalúa como físico. El digital debe existir, estar revisado y llegar solo al comprador **antes** de anunciarlo.
- **Digital + físico opcional:** se valida primero el digital.
- El digital no tapa un margen malo ni justifica un "valor" inventado.

## 2. Etapas

| # | Etapa | Físico | Digital | Compuerta |
|---|---|---|---|---|
| 1 | Encontrar | agente `buscador-productos` | investigación previa, `investigador-avatar`, `voice-of-customer` | 1 candidato y 2 reservas con evidencia |
| 2 | Decidir | `evaluar-producto-fisico` | `validar-producto-digital` | PROBAR / CONSTRUIR |
| 3 | Producto | muestra, ficha y contenido real de la caja | agente `creador-producto-digital` | Alguien lo usó de principio a fin |
| 4 | Oferta | `arquitecto-oferta` | `arquitecto-oferta`, `modelador-economico` | Precio con margen y promesa demostrable |
| 5 | Material visual | `fotos-que-ensenan` | `fotos-que-ensenan` (pantallas reales) | Cada foto responde una duda |
| 6 | Página | `redactor-pdp`, luego `crear-pagina-shopify` | `copywriter-landing`, `constructor-pagina`, `publicar` | `guardian-etico` y `verificador-adversarial` |
| 7 | Cobro | pagos y envíos de Shopify | `crear-producto-hotmart` | **Compra de prueba completa** |
| 8 | Anuncios | `anuncios-que-venden` | `anuncios-que-venden` | agente `verificador-creativos` aprueba la pieza terminada |
| 9 | Antes de pautar | `revision-antes-de-pautar` | misma lista, sin envíos | LISTO |
| 10 | Prueba | agente `analista-pruebas` | agente `analista-pruebas` | Regla escrita antes de gastar |
| 11 | Pedidos | `pedidos-contra-entrega` | soporte y reembolsos de Hotmart | Entregado y cobrado / usado |
| 12 | Aprender | `registrador-ganadores` | `registrador-ganadores` | Una lección para el siguiente |

Las etapas 5 a 8 pueden avanzar como **borrador** mientras se confirma el producto. No se genera material pagado ni se publica con un producto sin confirmar: si cambia el proveedor, se repite todo.

## 3. Cómo se corre
1. Lee lo que ya existe del producto y marca la etapa real. No repitas una etapa cerrada.
2. Di en una línea: carril, etapa, qué falta y quién lo hace.
3. Avanza hasta la siguiente compuerta. Decide lo reversible; pregunta lo de la lista de abajo.
4. Si dos personas o hilos trabajan a la vez, fija primero la **ficha única**: nombre, promesa, precio, contenido exacto, forma de pago y plazo. Página, anuncios y mensajes copian de ahí.

## 4. Necesita el OK de Alejo
Gastar (pauta, muestras, créditos de imagen, dominios), publicar o cambiar la tienda en vivo, activar o modificar anuncios, contactar proveedores o clientes, y subir cambios al repositorio. También su identidad legal, cuentas y contraseñas, que solo maneja él.

## 5. Ficha de estado (fuera del repo si trae costos)
```
Producto · carril · país · fecha
Etapa actual · compuerta · qué falta
Ficha única: nombre · promesa · precio · qué recibe · pago · plazo · garantía
Decisiones de Alejo: qué aprobó, con fecha y límite de gasto
Supuestos sin comprobar
```

## Errores que ya costaron tiempo o dinero
- **Pautar sin compra de prueba.** Un producto digital gastó USD 53,29 con 0 ventas aprobadas y nunca se probó el pago completo.
- **Hacer fotos y anuncios antes de confirmar el kit.** Hay que rehacerlos si el proveedor entrega otra cosa.
- **Aprobar anuncios leyendo solo el texto.** Se ven como afiches bonitos y no venden. Se revisa la pieza terminada, en tamaño de celular.
