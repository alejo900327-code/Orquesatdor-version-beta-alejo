---
name: crear-producto-hotmart
description: Registra o corrige un producto digital en Hotmart desde el navegador de Alejo usando marca.json, configura precio, garantía, página de pago, entrega y medición, y no lo da por listo hasta probar la compra. Paso 4 de activos-digitales. Úsala con "súbelo a Hotmart", "crea el producto en Hotmart", "arregla el checkout" o "nadie termina el pago en Hotmart".
---

# Crear producto en Hotmart

> **Estado del método:** armado con el producto registrado en octubre de 2026 y la [guía de Hotmart](https://hotmart.com/es/blog/registrar-producto-en-hotmart) (2024). Los menús cambian: guíate por el texto en pantalla y corrige esta skill al terminar.

## Requisitos
- `productos/<slug>/marca/marca.json` con `hotmart.*` lleno y estado `preparado`.
- Archivo final de entrega de `creador-producto-digital`, ya abierto en un celular.
- Página de venta y política de privacidad publicadas.
- Alejo con su sesión iniciada. Claude no escribe contraseñas ni llena datos bancarios, fiscales o de identidad.

## Pasos
1. **Comprobar la cuenta.** Lee el nombre del perfil. Si es de la empresa, detente.
2. **Buscar si ya existe** en Productos. Si existe, se edita: no dupliques.
3. **Registrar:** Productos → Registrar producto → formato. Según la guía: nombre, descripción de al menos 200 caracteres, foto JPG, PNG o GIF de hasta 5 MB, idioma, mercado y categoría.
   - El formato debe ser el real. Una app web se entrega con un PDF o área de acceso que explique cómo entrar.
   - Descripción: qué recibe, cómo llega, qué necesita para usarlo y qué **no** incluye.
4. **Precio y garantía:** moneda, pago único o suscripción, cuotas, precio y días de garantía. Deben ser iguales a la página. Mira el precio **final en moneda local** que ve el comprador y pon ese en la página.
5. **Contenido:** sube el archivo y reabre la versión subida para confirmar que es la final.
6. **Página de pago:** producto, imagen, correo de soporte, nombre público de la marca (no el personal de Alejo) y medios de pago del país. Orden adicional solo si complementa y va sin premarcar. Copia el enlace exacto de la versión configurada: el enlace base puede abrir otra.
7. **Medición:** píxel con inicio de pago y compra. Revisa que no haya dos fuentes contando la misma compra (`revision-antes-de-pautar` §4).
8. **Checkpoint:** muestra a Alejo ficha, precio, garantía y contenido. Con su sí, envía a revisión. Leer y aceptar términos es de él.
9. **Registrar** en `marca.json`: `activos.hotmart` con estado, id, enlace de pago, fecha y nota.

## Compra de prueba (bloquea la pauta)
Con OK por el costo y desde un celular distinto al de la sesión:
1. Entra desde el anuncio o la página, no desde el panel.
2. Paga con el medio local más usado por el público.
3. Comprueba total cobrado, correo de acceso, archivo, enlace y que se pueda usar.
4. Comprueba **una** compra en Hotmart y una en Meta.
5. Pide el reembolso y confirma que el proceso funciona.

Si no se hace, el estado es `configurado, pago sin probar`, y se dice así. No basta con que el checkout abra.

## Si llegan al pago y no compran
Revisa en orden: error o medio de pago caído, total distinto al anunciado, moneda extranjera, nombre desconocido en el cobro, campos de más, falta de soporte o garantía, y solo después precio y oferta. Mira las ventas pendientes y canceladas en Hotmart, no solo las aprobadas. Cambia una cosa por vez.
