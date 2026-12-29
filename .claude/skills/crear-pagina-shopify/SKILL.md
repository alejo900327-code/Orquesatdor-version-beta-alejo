---
name: crear-pagina-shopify
description: Monta en Shopify la página de un producto ya confirmado, con PagePilot o con el tema de la tienda, reemplazando textos y fotos genéricas, quitando reseñas y urgencias inventadas, y revisándola en celular antes de pedir permiso para publicar. Úsala con "crea la página del producto", "monta la landing en Shopify", "hazla en PagePilot", "la página está muy básica". El texto lo escribe redactor-pdp.
---

# Crear la página en Shopify

## Requisitos (si falta uno, solo borrador)
- Producto y proveedor confirmados: contenido, costo, existencias, plazo.
- Texto de `redactor-pdp` y fotos de `fotos-que-ensenan`.
- Ficha de marca: nombre, colores, letra, tono.
- Tienda correcta. Confirma nombre y dominio `.myshopify.com` antes de tocar nada.

## Qué camino usar
- **PagePilot:** cuando Alejo lo pidió o se quiere una base rápida. Parte del enlace de un producto.
- **Tema de Shopify:** cuando hace falta algo que PagePilot no permite (calendario, animaciones, secciones propias).
- No mantengas dos páginas del mismo producto con textos distintos.

## Camino PagePilot
1. `list_shops` y `list_pages`. Si ya hay página del producto, se edita esa.
2. Elige el enlace del producto que **más se parezca a lo que entrega el proveedor**. Anota las diferencias: PagePilot heredará fotos y datos de ese enlace.
3. `create_page` con `language: Spanish`, `gender` y un `angle` de una frase salido de la oferta. Crea un borrador en PagePilot; no toca la tienda, pero puede contar contra el plan.
4. `check_page_status` cada 10 segundos hasta `completed`. Si falla, reporta el error; no crees páginas en serie.
5. **Leer todo antes de escribir:** `get_page_texts`, `get_page_price`, `get_page_variants`, `get_page_images`, `get_page_gallery`. Usa sus id y claves exactas.
6. **Limpiar lo inventado.** Busca y quita o reemplaza:
   - reseñas, nombres, estrellas, "miles de clientes", porcentajes y estudios
   - contadores, "últimas unidades", precio tachado, descuentos
   - garantías, plazos y envío gratis que no sean los de la tienda
   - logos de medios, sellos médicos y promesas de salud
   - medidas, piezas o variantes del enlace de origen que no sean las reales

   Si un bloque no se puede vaciar sin dejar un hueco, cámbialo por contenido cierto (contenido de la caja, pasos de uso, preguntas) o anótalo para quitarlo en el editor.
7. `update_page_texts` conservando el HTML. `update_page_price` para el precio. Cuidado: `update_page_variants` y `update_page_gallery` **reemplazan todo**; lo que no incluyas se borra.
8. Fotos: primero las propias. `generate_page_images` gasta el cupo del plan y genera escenas: di cuántas y espera OK. No actives `replace_gallery` sin que Alejo lo pida.
9. Vuelve a leer textos y precio, y compáralos con la ficha.

## Camino tema
Trabaja en una copia sin publicar. Reutiliza las secciones del tema y crea propias solo si aportan demostración. Los textos quedan editables en el editor. Publicar el tema requiere OK cada vez.

## Para que no se vea básica
- La primera pantalla del celular muestra el producto en uso, qué es, precio total, pago y botón.
- Una idea por sección y ningún bloque sin imagen o dato que enseñe algo.
- Al menos una sección que solo pueda ser de este producto: el armado, el plan de uso, la comparación.
- Alterna ritmo: imagen grande, pasos, tabla, detalle. No repitas la misma foto.
- Colores y letra de la marca, no los de la plantilla.
- Botón de compra siempre alcanzable, sin tapar contenido.

## Revisión
Captura a 390 px y a 1440 px. Comprueba texto cortado, contraste, fotos repetidas, enlaces, variantes, precio con formato del país, carrito y plazo igual al de las políticas. Pasa `verificador-adversarial` al texto, `verificador-creativos` a las capturas y `guardian-etico` a las afirmaciones.

## Publicar
`publish_to_shopify` y publicar el tema cambian la tienda. Pide OK con: tienda, producto que se crea o actualiza, qué se reemplaza y si la tienda está abierta. Al volver a publicar se actualiza el mismo producto; usa `create_new` solo si se quiere otro. Después abre la página real y prueba el carrito. Lo que no se pudo probar se dice.

Sigue con `revision-antes-de-pautar`.
