#!/usr/bin/env python3
"""Lee los totales de una prueba de anuncios y aplica playbook-escalamiento.md §1.b.

Uso: diagnosticar-prueba.py datos.json | - (stdin) | --ejemplo
Sin red ni dependencias. No decide por Alejo: dice qué regla se cumple.
"""
import json
import math
import sys

PASOS = [("impresiones", "Impresiones"), ("clics", "Clics"), ("visitas", "Visitas"),
         ("carritos", "Carritos"), ("inicios_pago", "Inicios de pago"), ("compras", "Compras")]
NUMEROS = {"gasto", "cpa_objetivo", "cpa_maximo", "pedidos_cerrados", "pedidos_entregados",
           "entregado_minimo_pct"} | {k for k, _ in PASOS}
OTROS = {"nombre", "moneda", "contra_entrega", "tasas_esperadas_pct"}
EJEMPLO = {
    "nombre": "Ejemplo inventado", "moneda": "USD", "gasto": 60, "impresiones": 6000,
    "clics": 150, "visitas": 120, "carritos": 12, "inicios_pago": 8, "compras": 1,
    "cpa_objetivo": 15, "cpa_maximo": 20, "contra_entrega": True,
    "pedidos_cerrados": 0, "pedidos_entregados": 0, "entregado_minimo_pct": 70,
    "tasas_esperadas_pct": {"visitas>carritos": 8, "inicios_pago>compras": 50},
}


def validar(d):
    if not isinstance(d, dict):
        raise ValueError("Los datos deben ser un objeto JSON")
    raros = set(d) - NUMEROS - OTROS
    if raros:
        raise ValueError("Campos que no reconozco: " + ", ".join(sorted(raros)))
    faltan = [k for k in ("gasto", "compras") if d.get(k) is None]
    if faltan:
        raise ValueError("Faltan datos: " + ", ".join(faltan))
    for k in NUMEROS & set(d):
        v = d[k]
        if v is None:
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
            raise ValueError(f"{k} debe ser un número de 0 en adelante")
    for k in [p for p, _ in PASOS] + ["pedidos_cerrados", "pedidos_entregados"]:
        if d.get(k) is not None and d[k] != int(d[k]):
            raise ValueError(f"{k} debe ser un número entero")
    for k in ("cpa_objetivo", "cpa_maximo"):
        if d.get(k) == 0:
            raise ValueError(f"{k} debe ser mayor que 0")
    if d.get("cpa_objetivo") and d.get("cpa_maximo") and d["cpa_objetivo"] > d["cpa_maximo"]:
        raise ValueError("cpa_objetivo no puede superar a cpa_maximo")
    if (d.get("pedidos_entregados") or 0) > (d.get("pedidos_cerrados") or 0):
        raise ValueError("pedidos_entregados no puede superar a pedidos_cerrados")
    tasas = d.get("tasas_esperadas_pct") or {}
    if not isinstance(tasas, dict) or any(
            isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 100 for v in tasas.values()):
        raise ValueError("tasas_esperadas_pct debe llevar números de 0 a 100")
    return d


def rango(x, n, z=1.96):
    """Intervalo de Wilson del 95 % para x de n."""
    p, c = x / n, 1 + z * z / n
    centro = (p + z * z / (2 * n)) / c
    medio = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / c
    return max(0.0, centro - medio), min(1.0, centro + medio)


def poisson_hasta(k, media):
    """Probabilidad de ver k compras o menos si se esperaban `media`."""
    termino = total = math.exp(-media)
    for i in range(1, int(k) + 1):
        termino *= media / i
        total += termino
    return min(1.0, total)


def decidir(d):
    g, c = d["gasto"], d["compras"]
    obj, maxi = d.get("cpa_objetivo"), d.get("cpa_maximo")
    if not obj or not maxi:
        return "SIN REGLA", "Faltan CPA objetivo y máximo. Se fijan antes de gastar."
    if c == 0:
        if g >= 3 * obj:
            return "APAGAR Y REVISAR", (f"0 compras con {g / obj:.1f} veces el CPA objetivo gastado "
                                        "(límite: 3). Revisar pago, página y medición.")
        return "SEGUIR", f"0 compras y aún no llega al límite de {3 * obj:,.2f} de gasto."
    cpa = g / c
    if cpa > maxi:
        prob = poisson_hasta(c, g / maxi)
        if c >= 10 or prob < 0.05:
            return "APAGAR O CAMBIAR", (f"CPA {cpa:,.2f} supera el máximo {maxi:,.2f}. Ver tan pocas compras "
                                        f"por azar tendría probabilidad de {prob:.0%} si el CPA real fuera el máximo.")
        return "SEGUIR CON TOPE", (f"CPA {cpa:,.2f} por encima del máximo, con solo {int(c)} compra(s): "
                                   f"aún puede ser azar ({prob:.0%}).")
    if c < 10:
        return "SEGUIR", f"CPA {cpa:,.2f} dentro del máximo, con {int(c)} compras: faltan datos para subir."
    if cpa > obj:
        return "MANTENER", f"CPA {cpa:,.2f} entre objetivo y máximo. Mejorar una sola cosa."
    if d.get("contra_entrega"):
        cerrados, minimo = d.get("pedidos_cerrados") or 0, d.get("entregado_minimo_pct")
        if minimo is None or cerrados < 20:
            return "MANTENER", (f"CPA {cpa:,.2f} cumple, pero hay {int(cerrados)} pedidos cerrados. "
                                "Faltan 20 y el mínimo de entrega para poder subir.")
        real = 100 * (d.get("pedidos_entregados") or 0) / cerrados
        if real < minimo:
            return "NO SUBIR", f"Entrega {real:.0f} % por debajo del mínimo {minimo:g} %. Recalcular el CPA máximo."
    return "PUEDE SUBIR", (f"CPA {cpa:,.2f} cumple el objetivo con {int(c)} compras. Subir cerca de 20 % "
                           "y medir a los 3-4 días, con OK y existencias.")


def informe(d):
    m = d.get("moneda", "")
    out = [f"# {d.get('nombre', 'Prueba')}", "", f"Gasto: {d['gasto']:,.2f} {m}".rstrip()]
    out.append(f"CPA: {d['gasto'] / d['compras']:,.2f} {m}".rstrip() if d["compras"] else "CPA: sin compras")
    accion, razon = decidir(d)
    out += ["", f"Regla que se cumple: {accion}", razon, "", "Paso | Datos | Tasa | Rango 95 %", "---|---|---|---"]
    hay = [(k, n) for k, n in PASOS if d.get(k) is not None]
    esperadas, usadas, fugas, avisos = d.get("tasas_esperadas_pct") or {}, set(), [], []
    for (a, na), (b, nb) in zip(hay, hay[1:]):
        n, x = d[a], d[b]
        clave = f"{a}>{b}"
        if n == 0:
            out.append(f"{na} → {nb} | {int(x)} de 0 | sin datos | sin datos")
            continue
        if x > n:
            avisos.append(f"{nb} ({int(x)}) supera a {na} ({int(n)}): revisar cómo se mide.")
            out.append(f"{na} → {nb} | {int(x)} de {int(n)} | no válida | revisar medición")
            continue
        lo, hi = rango(x, n)
        out.append(f"{na} → {nb} | {int(x)} de {int(n)} | {100 * x / n:.1f} % | {100 * lo:.1f} a {100 * hi:.1f} %")
        if clave in esperadas:
            usadas.add(clave)
            if 100 * hi < esperadas[clave]:
                fugas.append(f"{na} → {nb}: se esperaba {esperadas[clave]:g} % y el rango queda por debajo.")
    out.append("")
    if fugas:
        out += ["Fugas claras frente a lo supuesto:"] + ["- " + f for f in fugas]
    elif usadas:
        out.append("Ningún paso queda claramente por debajo de lo supuesto con estos datos.")
    else:
        out.append("Sin tasas esperadas: no se puede decir qué paso está mal, solo su rango.")
    sobran = set(esperadas) - usadas
    if sobran:
        avisos.append("Tasas esperadas sin usar (paso ausente, sin datos o inválido): " + ", ".join(sorted(sobran)))
    if avisos:
        out += ["", "Avisos:"] + ["- " + a for a in avisos]
    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--ejemplo":
        print(json.dumps(EJEMPLO, ensure_ascii=False, indent=2), end="\n\n")
        print(informe(validar(EJEMPLO)))
        return
    try:
        f = sys.stdin if sys.argv[1] == "-" else open(sys.argv[1], encoding="utf-8")
        print(informe(validar(json.load(f))))
    except (OSError, ValueError) as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
