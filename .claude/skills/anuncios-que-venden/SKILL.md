---
name: anuncios-que-venden
description: Produce el paquete de anuncios terminado (imagen y video) para un producto físico o digital, con demostración, oferta y motivo para comprar, no afiches. Parte de evidencia del mercado, define conceptos distintos, hace guion, arte y texto, y pasa por revisión visual antes de entregar. Úsala con "haz los anuncios", "los anuncios están malos", "no van a vender", "necesito creativos para Meta o TikTok". Para solo texto usa fb-ad-copy; para un VSL usa anuncios-vsl.
---

# Anuncios que venden

**Un afiche dice algo. Un anuncio demuestra algo y deja claro qué recibo, cuánto cuesta y por qué ahora.** Ningún proceso garantiza ventas: el trabajo es llevar a prueba piezas distintas, claras y ciertas.

## Paso 0. Requisitos
- Ficha única del producto (ver `lanzar-producto`): qué recibe, precio, pago, plazo, garantía.
- Material de `fotos-que-ensenan`. Sin toma del producto en uso o de la pantalla real, se consigue primero.
- CPA máximo de `evaluar-producto-fisico` o `modelador-economico`.
- Límites de `conocimiento/_COMPARTIDO/compliance-2025.md`.

Si el producto no está confirmado, todo sale marcado BORRADOR y sin gastar créditos.

## Paso 1. Evidencia (antes de diseñar)
Mira de 10 a 20 anuncios activos de la categoría en el país: Biblioteca de Anuncios (`investigar-redes` o el conector de Meta). Anota `página · enlace · fecha de inicio · qué se ve en los primeros 3 s · qué demuestra · oferta`. Agrupa por página, no por anuncio.
- Llevar mucho tiempo activo es una señal, no prueba de ventas.
- Si solo pudiste leer títulos y no ver la pieza, dilo.
- Se toma la **estructura**. Nunca las imágenes, el texto ni la marca.

## Paso 2. Conceptos distintos
Elige tres o cuatro que cambien la **razón de compra**, no el color ni el titular:

| Concepto | Físico | Digital |
|---|---|---|
| Demostración | El producto haciendo su trabajo de corrido | Grabación de pantalla resolviendo un caso |
| Todo lo que recibes | Caja abierta, piezas contadas, precio | Recorrido por lo que incluye, precio |
| Problema y cambio | La situación molesta y luego resuelta | La tarea a mano y luego en segundos |
| Comparación | Contra la alternativa actual, con datos ciertos | Contra Excel, cuaderno o hacerlo solo |
| Objeción | "¿Aguanta?", "¿cabe?", "¿es difícil?", respondido en cámara | "¿Me sirve si no sé de…?", mostrado |
| Persona real | Comprador o creador que lo usó, con permiso | Igual, con su caso real |

Por concepto escribe: `para quién · momento · qué duda resuelve · qué se demuestra · oferta · dato que lo respalda`. Si no hay qué demostrar, el concepto no sirve.

## Paso 3. Armar cada pieza

**Imagen**
1. Producto o resultado ocupando al menos la mitad, en acción o con su contenido completo.
2. Titular con beneficio concreto u objeción. Máximo 8 palabras.
3. De dos a cuatro datos que ayudan a decidir: qué trae, medida, tiempo, compatibilidad.
4. Precio y forma de pago visibles, solo los reales ("Pagas al recibir" exige contra entrega activa).
5. Un llamado a la acción. El logo va pequeño.

**Video, 15 a 30 s**
| Tiempo | Qué pasa |
|---|---|
| 0-3 s | El producto ya en acción o el problema visible. Sin logo ni introducción |
| 3-8 s | Qué es y para quién |
| 8-20 s | La demostración completa, con dos usos o la objeción principal |
| 20-25 s | Qué recibe, precio, pago, envío |
| 25-30 s | Llamado a la acción sobre el producto en pantalla |

Debe entenderse **sin sonido** y tener voz o sonido real que sume. Fotos con zoom y texto animado no son una demostración: úsalas solo como borrador.

**Texto del anuncio:** `fb-ad-copy` o `redactor-anuncios`. Las primeras líneas llevan beneficio, qué incluye y precio. Lo que dice el anuncio aparece igual en la página.

**Ganchos:** dos por concepto con `hook-battery` o `generador-hooks`, cambiando solo los primeros 3 segundos.

## Paso 4. Producir
- 4:5 (1080×1350) para el feed y 9:16 (1080×1920) para historias y Reels. No recortes uno del otro: reacomoda.
- En 9:16 deja libre cerca de 14 % arriba, 35 % abajo y 6 % a cada lado. Es una [guía de terceros de 2026](https://billo.app/blog/meta-ads-safe-zones); confirma con la vista previa de Meta.
- Texto mínimo de unos 40 px sobre 1080 de ancho, con buen contraste.
- La oferta se escribe en el diseño, no la genera la IA: así no salen precios ni letras mal.
- Imágenes con IA: Meta puede [detectarlas y etiquetarlas](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/). No quites ni ocultes esas señales.
- Música con licencia comercial.
- Video real grabado con `ugc-brief` y editado antes que video generado. Todo gasto de créditos se aprueba antes, con cantidad.

## Paso 5. Revisión que bloquea
1. Agente `verificador-creativos` sobre los **archivos terminados**. RECHAZADO no se entrega; se corrige y se vuelve a pasar. Tras dos rechazos del mismo concepto, cámbialo.
2. `guardian-etico` para afirmaciones y prueba.
3. Compara con la página: mismo producto, precio, contenido y pago.

## Paso 6. Entregar
- Tabla `pieza · concepto · gancho · qué demuestra · archivo · página de destino · qué se aprende si gana o pierde`.
- Nombre de archivo `concepto-gancho-formato-vN`.
- Qué falta para reemplazar los borradores por material real.
- Orden de prueba y regla de apagado (`playbook-escalamiento.md` §1.b). No subas ni actives nada sin OK.

## No se permite
Testimonios actuados como reales, antes y después corporales, descuentos o contadores falsos, "últimas unidades" sin existencias que lo prueben, logos de medios sin publicación, resultados garantizados y piezas que el cliente no va a recibir.
