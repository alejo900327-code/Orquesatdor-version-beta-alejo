# Alejo Cloud — orquestador personal

Proyecto PERSONAL de Alejo, separado de la empresa. Aquí se construyen y prueban productos propios (el primero: "Decide Tú").

## Cuentas (únicas permitidas)
- **GitHub:** cuentas `Alejoobregon27` y `alejo900327-code`. Un hook `pre-push` bloquea cualquier otro remoto. El repo de `alejo900327-code` es público: no guardar ahí datos de la tienda, proveedores, costos reales, pedidos ni clientes.
- **Cloudflare:** cuenta personal `alejo900327@gmail.com`, ID `ff989b53c26e6dbfa506425033548f68`. Fijada en `.claude/settings.json` (`CLOUDFLARE_ACCOUNT_ID`) y en cada `wrangler.toml` (usar `plantillas/wrangler.toml`). Wrangler usa un login propio (`XDG_CONFIG_HOME=~/.config/alejo-cloud`, lo fija `scripts/_cuenta.sh`) con alejo900327@gmail.com; nunca el login de la empresa. La cuenta `28a0caea…` quedó en desuso (2026-10-20).
- **Meta:** solo el Business Manager y la cuenta publicitaria personales.

## Reglas
- NUNCA desplegar, subir, publicar ni escribir en cuentas, repos, bases (D1/KV/R2), GHL, ClickUp o Meta de la empresa (Emprendimiento Consciente / MC / HIT, cuentas CF `1302c769…` y `9d0de308…`). Solo con permiso explícito de Alejo en el chat.
- Antes de `wrangler deploy` o cualquier acción en Cloudflare, confirmar que el `account_id` es `ff989b53…`.
- No traer aquí datos de clientes ni bases de contactos de la empresa.
- Responder siempre en español.

## Publicar ("deployalo")
- Cada producto vive en `productos/<slug>/` (`wrangler.toml` + `public/`). Crear: `bash scripts/nuevo-producto.sh <slug> [dominio]`.
- Publicar SOLO por el carril `bash scripts/deploy.sh <slug>` — ver skill `publicar`. El hook `guardia-cuentas` bloquea `wrangler deploy` suelto y cualquier comando con cuentas de la empresa.
- Cada deploy queda anotado en `productos/<slug>/DEPLOYS.md`.
