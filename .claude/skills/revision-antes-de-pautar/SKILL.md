---
name: revision-antes-de-pautar
description: Revisión final de una tienda Shopify antes de pagar tráfico — economía aprobada, políticas visibles, coherencia anuncio-página, píxel y eventos de compra sin duplicar, compra de prueba y reglas de la prueba — con veredicto LISTO o NO LISTO. Úsala con "¿puedo prender los anuncios?", "revisa la tienda antes de pautar", "¿está bien el píxel?", "haz la compra de prueba", o cuando Meta y Shopify muestren compras distintas.
---

# Revisión antes de pautar

Ningún anuncio se activa con un punto crítico abierto. Esta skill **revisa y reporta**: no cambia la tienda, no hace pedidos y no activa anuncios sin el OK de Alejo para esa acción.

Marca cada punto **OK**, **CORREGIR** o **SIN COMPROBAR**, y di cómo lo sabes: *visto* (página, evento, pantalla), *dicho* (Alejo) o *deducido*. "Sin comprobar" en un punto crítico (★) cuenta como NO LISTO.

## 1. Economía
- ★ Hay evaluación de `evaluar-producto-fisico` con veredicto PROBAR y costos vigentes.
- ★ CPA máximo, presupuesto total y regla de apagado escritos antes de gastar.
- Muestra recibida, y las fotos y videos muestran ese producto.
- Existencias confirmadas y proveedor de respaldo identificado.

## 2. Página y políticas (revisar en celular)
- ★ Precio total, costo de envío y plazo visibles **antes** del pago.
- ★ El plazo publicado es el que cumple el proveedor: preparación + tránsito.
- ★ Políticas de envíos, devoluciones, privacidad y términos publicadas y coherentes con el país (`conocimiento/_COMPARTIDO/compliance-2025.md` §8).
- ★ Datos de contacto reales y un canal que alguien responde.
- ★ Sin reseñas inventadas, precio tachado falso, contador que se reinicia ni existencias falsas.
- Variantes con nombre, foto, precio y existencias correctos.
- Carga rápido, el botón de compra se ve y no hay texto cortado.

## 3. Anuncio y página
- ★ El producto, precio y oferta del anuncio son los de la página.
- ★ Cada afirmación del anuncio está respaldada en la página.
- ★ `verificador-creativos` dio APROBADO a cada pieza terminada.
- Derechos sobre fotos, videos, música y personas.
- `guardian-etico` dio APROBADA al anuncio y a la página.

## 4. Medición
Primero haz la lista de **todos** los que envían eventos: app de Facebook e Instagram de Shopify, píxeles en Configuración → Eventos de cliente, apps y código en el tema. No concluyas que falta medición solo porque no la ves en la página: los envíos por servidor no se ven ahí.

- ★ Un solo camino para la compra, o dos que comparten el mismo identificador de evento. Meta une píxel y servidor por [nombre e identificador del evento](https://developers.facebook.com/documentation/ads-commerce/conversions-api/deduplicate-pixel-and-server-events).
- ★ La compra se dispara con el pedido confirmado, no con el clic en el botón.
- ★ Valor y moneda correctos. Anota si incluye impuestos y envío; el píxel de Shopify usa el [total del pedido](https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing).
- Llegan también ver producto, añadir al carrito e iniciar pago.
- Los anuncios llevan parámetros UTM y el pedido de prueba los conserva.
- En contra entrega: Meta cuenta el pedido, no el cobro. Compara siempre contra entregados.

Las opciones de Shopify para compartir datos con Meta cambiaron en noviembre de 2026. Lee la ayuda actual antes de dar instrucciones de menú.

## 5. Compra de prueba ★
Opciones, según la [ayuda de Shopify](https://help.shopify.com/en/manual/checkout-settings/test-orders):

| Opción | Cobra | Cuidado |
|---|---|---|
| Prueba de una sola sesión de pago (Shopify Payments) | No | No afecta las ventas reales |
| Modo de prueba de toda la tienda | No | **Impide compras reales** mientras está activo |
| Pasarela de prueba | No | Requiere plan pago |
| Pedido real, cancelado y reembolsado | Sí | La pasarela puede quedarse con su comisión |

1. Pide OK: qué opción, qué tienda y qué puede costar.
2. Compra desde un celular, entrando por el enlace del anuncio con UTM.
3. Comprueba: total correcto, correo de confirmación, pedido en Shopify, existencias, y que **no** se envíe al proveedor.
4. En el Administrador de eventos de Meta busca **una** compra, con valor y moneda correctos. Que la etiqueta se dispare no prueba que Meta la recibió. Si la opción de prueba no genera el evento, déjalo SIN COMPROBAR y propone un pedido real.
5. Cancela o reembolsa, y desactiva el modo de prueba si se usó.

## 6. Operación
- Quién confirma, despacha y responde, y en cuánto tiempo.
- Qué se hace con agotado, retraso, dañado y devolución.
- Hay caja para pagar al proveedor antes de recibir el dinero de la pasarela.

## Salida
```
# Revisión · <producto> · <fecha>
LISTO | NO LISTO — N críticos abiertos
Los 3 arreglos más importantes, con el cambio exacto
Tabla: punto · estado · cómo lo sé · arreglo
Compra de prueba: opción, hora, resultado en Shopify y en Meta
Reglas de la prueba: presupuesto, CPA máximo, cuándo apagar y cuándo escalar
```

## Si Meta y Shopify no coinciden
No cambies nada todavía. Compara el mismo periodo y zona horaria, revisa duplicados, pedidos cancelados y ventana de atribución. Reporta la causa con evidencia; si no aparece, di qué descartaste. El dinero cobrado manda sobre lo que reporta Meta.

> Lista de lanzamiento adaptada de [dsers-agent-skills](https://github.com/dsers/dsers-agent-skills) (MIT-0, d3b8a8a). Principios de medición inspirados en `conversion-tracking` de [marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, © 2025 Corey Haines, 52e78c7).
