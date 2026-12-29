# Constantes de cuenta de Alejo Cloud. Se "sourcea" desde los demás scripts.
CUENTA_PERSONAL="ff989b53c26e6dbfa506425033548f68"      # Cloudflare alejo900327@gmail.com (dueño). Antes: 28a0caea (ya no se usa, 2026-10-20)
GITHUB_PERSONAL="Alejoobregon27"
# Cuentas de GitHub aceptadas al publicar. alejo900327-code: aprobada por Alejo el 2026-12-29.
GITHUB_PERSONALES_RE='github\.com[:/](Alejoobregon27|alejo900327-code)/'
# Cuentas de la EMPRESA: si aparecen, todo se bloquea.
CUENTAS_EMPRESA_RE='1302c769|9d0de308|Emprendimiento-Consciente|Escalaconsciente'
# Login de wrangler PROPIO de Alejo Cloud (separado del login de la empresa en ~/Library/Preferences/.wrangler).
# Primera vez: XDG_CONFIG_HOME="$HOME/.config/alejo-cloud" npx wrangler login   (con alejo900327@gmail.com)
export XDG_CONFIG_HOME="$HOME/.config/alejo-cloud"
