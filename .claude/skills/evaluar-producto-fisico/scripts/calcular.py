#!/usr/bin/env python3
"""Economía de un producto físico, por pedido generado. Sin dependencias ni red.

Uso: calcular.py datos.json | calcular.py - (lee stdin) | calcular.py --ejemplo
Los porcentajes van como número de 0 a 100. Todo en la misma moneda.
"""
import json
import math
import sys

OBLIGATORIOS = ["precio", "costo_producto", "envio"]
DEFECTOS = {
    "impuesto_incluido_pct": 0,      # impuesto a las ventas ya incluido en el precio
    "aranceles": 0,                  # por pedido despachado
    "comision_pct": 0,               # pasarela o recaudo, sobre lo cobrado
    "comision_fija": 0,
    "despachado_pct": 100,           # pedidos generados que sí se envían
    "entregado_pct": 100,            # de lo despachado, lo que se entrega y cobra
    "flete_devolucion": 0,           # por cada envío no entregado
    "producto_recuperado_pct": 0,    # parte del costo que se recupera si no se entrega
    "reembolso_pct": 0,              # de lo entregado, lo que se reembolsa completo
    "costo_por_reembolso": 0,        # logística extra de cada reembolso
    "otros_por_pedido": 0,           # confirmación, empaque, mensajes
    "ganancia_objetivo": 0,          # por pedido generado, después de publicidad
    "tasa_compra_pct": None,         # visitas que compran; para el CPC máximo
    "gastos_fijos_mes": 0,
}
PORCENTAJES = [k for k in DEFECTOS if k.endswith("_pct")]
EJEMPLO = {
    "moneda": "USD", "precio": 100, "costo_producto": 40, "envio": 12,
    "comision_pct": 3, "comision_fija": 0.3, "despachado_pct": 90, "entregado_pct": 85,
    "flete_devolucion": 8, "producto_recuperado_pct": 100, "reembolso_pct": 4,
    "ganancia_objetivo": 8, "tasa_compra_pct": 1.5, "gastos_fijos_mes": 60,
}


def preparar(datos):
    desconocidos = set(datos) - set(OBLIGATORIOS) - set(DEFECTOS) - {"moneda", "producto"}
    if desconocidos:
        raise ValueError("Campos que no reconozco: " + ", ".join(sorted(desconocidos)))
    faltan = [k for k in OBLIGATORIOS if datos.get(k) is None]
    if faltan:
        raise ValueError("Faltan datos: " + ", ".join(faltan))
    d = {**DEFECTOS, **datos}
    for k in OBLIGATORIOS + list(DEFECTOS):
        v = d[k]
        if v is None and k == "tasa_compra_pct":
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
            raise ValueError(f"{k} debe ser un número de 0 en adelante")
        if k in PORCENTAJES and v > 100:
            raise ValueError(f"{k} va de 0 a 100")
    if d["precio"] == 0:
        raise ValueError("precio debe ser mayor que 0")
    return d


def calcular(d):
    p = lambda k: d[k] / 100
    enviado = p("despachado_pct")
    entregado = enviado * p("entregado_pct")
    fallido = enviado - entregado
    reembolsado = entregado * p("reembolso_pct")
    neto = d["precio"] / (1 + p("impuesto_incluido_pct"))
    ingreso = (entregado - reembolsado) * neto
    costos = (
        enviado * (d["costo_producto"] + d["envio"] + d["aranceles"])
        - fallido * d["costo_producto"] * p("producto_recuperado_pct")
        + fallido * d["flete_devolucion"]
        + entregado * (d["precio"] * p("comision_pct") + d["comision_fija"])  # no se devuelve al reembolsar
        + reembolsado * d["costo_por_reembolso"]
        + d["otros_por_pedido"]
    )
    cpa_max = ingreso - costos
    cpa_obj = cpa_max - d["ganancia_objetivo"]
    r = {"ingreso_neto": ingreso, "costos": costos, "cpa_maximo": cpa_max, "cpa_objetivo": cpa_obj}
    r["roas_minimo"] = d["precio"] / cpa_max if cpa_max > 0 else None
    tasa = d["tasa_compra_pct"]
    r["cpc_maximo"] = cpa_max * tasa / 100 if tasa and cpa_max > 0 else None
    return r


def adverso(d):
    """Costo y envío +10 %/+20 %, entrega -10 puntos, reembolsos +5 puntos."""
    a = dict(d)
    a["costo_producto"] *= 1.10
    a["envio"] *= 1.20
    a["flete_devolucion"] *= 1.20
    a["entregado_pct"] = max(0, a["entregado_pct"] - 10)
    a["reembolso_pct"] = min(100, a["reembolso_pct"] + 5)
    return a


def resultado_economico(base, malo):
    if base["cpa_objetivo"] <= 0:
        return "NO DA: no queda dinero para publicidad y la ganancia objetivo"
    if malo["cpa_objetivo"] <= 0:
        return "AJUSTADO: solo da si todo sale como se supone"
    return "DA en los dos escenarios (faltan filtros, proveedor y demanda)"


def main(argv):
    if argv == ["--ejemplo"]:
        datos = EJEMPLO
        print("EJEMPLO CON NÚMEROS INVENTADOS\n" + json.dumps(datos, ensure_ascii=False, indent=2) + "\n")
    elif len(argv) == 1:
        if argv[0] == "-":
            datos = json.load(sys.stdin)
        else:
            with open(argv[0], encoding="utf-8") as f:
                datos = json.load(f)
        if not isinstance(datos, dict):
            raise ValueError("El archivo debe ser un objeto JSON")
    else:
        print(__doc__)
        return 2
    d = preparar(datos)
    base, malo = calcular(d), calcular(adverso(d))
    m = d.get("moneda", "")
    f = lambda v: "no aplica" if v is None else f"{v:,.2f}"
    print(f"Por pedido generado ({m or 'moneda sin indicar'})")
    print(f"{'':24}{'Base':>14}{'Adverso':>14}")
    for k, t in [("ingreso_neto", "Ingreso neto"), ("costos", "Costos sin publicidad"),
                 ("cpa_maximo", "CPA máximo (empate)"), ("cpa_objetivo", "CPA objetivo"),
                 ("roas_minimo", "ROAS mínimo"), ("cpc_maximo", "CPC máximo")]:
        print(f"{t:24}{f(base[k]):>14}{f(malo[k]):>14}")
    if d["gastos_fijos_mes"] and d["ganancia_objetivo"]:
        n = math.ceil(d["gastos_fijos_mes"] / d["ganancia_objetivo"])
        print(f"\nPedidos al mes para cubrir gastos fijos, ganando el objetivo: {n}")
    print("\nEconomía: " + resultado_economico(base, malo))
    print("Adverso = producto +10 %, fletes +20 %, entrega -10 puntos, reembolsos +5 puntos.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
