# CEREBRO DE TIENDA · <NOMBRE>

> Plantilla para productos **físicos**. Mantiene la numeración §1-§7 de `_PLANTILLA-CEREBRO.md` para que los agentes encuentren cada dato.
> **El repo es público.** La copia llena va en los archivos privados del proyecto o en `cerebros/tienda-<slug>/` (ignorada por git). Pasa siempre su ruta al agente.
> Escribe el origen de cada número: **real**, **publicado** (enlace y fecha) o **supuesto**. Lo que falte queda `[POR COMPLETAR]`.

## 0. Tienda (común a todos los productos)
- **Marca y dominio:**
- **País de venta / moneda / idioma:**
- **Forma de pago:** [anticipado | contra entrega | ambos] · **Pasarela y comisión:**
- **Impuesto a las ventas incluido en el precio:**
- **Transportadoras y plazos reales:** [preparación + tránsito, por zona]
- **Gastos fijos al mes:** [plan, apps, dominio]
- **Atención:** [canal, horario, tiempo de respuesta]
- **Políticas publicadas:** [envíos, devoluciones, privacidad, términos: enlaces]
- **Medición:** [quién envía cada evento de compra a Meta]

## 1. Mercado y demanda
- **Problema o deseo que resuelve:**
- **Señales de demanda:** [anuncios activos, búsquedas, reseñas: enlace y fecha]
- **Alternativas actuales del cliente y su precio:**
- **Temporada:** [todo el año | fechas]

## 2. Avatar
- **Quién compra / quién lo usa:** [pueden ser distintos]
- **Momento en que aparece el problema:**
- **Qué ya probó y por qué no le sirvió:**
- **Objeciones:** [¿llega?, ¿es igual a la foto?, ¿me queda?, ¿y si sale malo?, precio]
- **Frases textuales:** [con fuente]

## 3. Producto y oferta
- **Producto, variantes y contenido de la caja:**
- **Medidas, material, peso, cuidados:** [solo lo que el proveedor puede documentar]
- **Promesa central (demostrable en video):**
- **Mecanismo:** [la característica física que explica por qué funciona]
- **Precio, unidades y paquetes:**
- **Garantía y devoluciones:** [plazo, quién paga el flete, qué acepta el proveedor]
- **Plazo de entrega prometido:** [el que se cumple de verdad]
- **Economía (de `evaluar-producto-fisico`):** CPA máximo ___ · CPA objetivo ___ · ROAS mínimo ___ · fecha ___
- **Proveedor principal y de respaldo:** [costo, plazo, existencias, trato para dañados]

## 4. Activos de prueba (SOLO REALES)
- **Muestra recibida y probada:** [fecha, fotos y videos propios]
- **Reseñas de compradores de ESTA tienda:** [con permiso para anuncios]
- **Certificados o fichas técnicas:** [documento]
- **Derecho de uso de fotos y videos:** [propios | licencia | permiso del proveedor]
> Las reseñas que recibió el proveedor en otro sitio no son de esta tienda: no se presentan como propias.
> Si está vacío, la página sale sin prueba social y se apoya en demostración, especificaciones y garantía.

## 5. Voz y estética
- **Cómo suena la marca:** · **Qué nunca decimos:**
- **Colores, tipografía, estilo de foto:**
- **Referencias:** [enlace + qué se toma de cada una]

## 6. Guardarraíles
- **Claims prohibidos para este producto:**
- **Permisos o certificados que exige el país:**
- **Normas del país de venta:** [ver `conocimiento/_COMPARTIDO/compliance-2025.md` §8]
- **Políticas de Meta/TikTok/Google para la categoría:**

## 7. Umbrales de la prueba (se fijan ANTES de gastar y los aprueba Alejo)
- presupuesto_maximo_prueba:
- cpa_maximo:                # de evaluar-producto-fisico
- cpa_objetivo:
- gasto_sin_compra_para_apagar:   # sugerido: 3 × cpa_objetivo
- compras_minimas_para_escalar:
- entregado_minimo_pct:      # contra entrega
- min_score_estrategia: 80
- min_score_angulo: 80
- min_score_conversion: 70
