#!/usr/bin/env python3
"""Calculadora de venta: cuánto nos queda de una venta y cuándo listar para cerrar a la hora deseada.

Comisiones oficiales (manual de Hattrick, Apéndice 4, leído 21-dic-2026):
  - Agente: según el tiempo del jugador en el club (12 % el día 0 … 2 % desde 16 semanas).
  - Club de origen: 2 %.   - Club anterior: 3 %.
  - Listar cuesta 1,000 y no se devuelve.
La subasta dura exactamente 72 horas: se lista a la misma hora en que debe cerrar, tres días antes.

Uso:
  python3 tools/venta.py neto --precio 129000 --dias-en-club 22 --costo 1000
  python3 tools/venta.py listar --cierre "2026-12-27 20:30"      # hora HT deseada de cierre
  python3 tools/venta.py minimo --costo 73000 --dias-en-club 30  # precio que deja en tablas
"""
import argparse, datetime

AGENTE = [(0, 12.0), (1, 10.45), (2, 9.95), (3, 9.59), (4, 9.3), (5, 9.05), (6, 8.83), (7, 8.62), (14, 7.55), (21, 6.76),
          (28, 6.12), (35, 5.57), (42, 5.09), (49, 4.65), (56, 4.24), (63, 3.87), (70, 3.52), (77, 3.19), (84, 2.88),
          (91, 2.58), (98, 2.3), (105, 2.03), (112, 2.0)]
ORIGEN, ANTERIOR, LISTADO = 2.0, 3.0, 1000

def pct_agente(dias):
    return [p for d, p in AGENTE if d <= dias][-1]

def retenido(dias):
    return 100 - pct_agente(dias) - ORIGEN - ANTERIOR

def cmd_neto(a):
    r = retenido(a.dias_en_club)
    neto = a.precio * r / 100 - LISTADO
    print(f"Precio {a.precio:,} · {a.dias_en_club} días en el club → agente {pct_agente(a.dias_en_club)} % + 2 % + 3 % = retenemos {r:.2f} %")
    print(f"Neto tras comisiones y listado: {neto:,.0f}")
    if a.costo is not None:
        print(f"Ganancia sobre el costo de {a.costo:,}: {neto - a.costo:,.0f}  ({(neto / a.costo - 1) * 100:,.0f} %)")
    for d in (7, 14, 28, 56, 112):
        if d > a.dias_en_club:
            print(f"  si esperáramos a {d} días en el club: retendríamos {retenido(d):.2f} % (+{a.precio * (retenido(d) - r) / 100:,.0f})")

def cmd_minimo(a):
    r = retenido(a.dias_en_club)
    print(f"Para no perder sobre {a.costo:,} con {a.dias_en_club} días en el club hay que vender en {(a.costo + LISTADO) / r * 100:,.0f} o más (retenemos {r:.2f} %).")

def cmd_listar(a):
    cierre = datetime.datetime.strptime(a.cierre, "%Y-%m-%d %H:%M")
    listar = cierre - datetime.timedelta(hours=72)
    dias = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
    f = lambda t: f"{dias[t.weekday()]} {t:%d-%b %H:%M}"
    print(f"Cierre deseado: {f(cierre)} HT  ({f(cierre - datetime.timedelta(hours=6))} Florida)")
    print(f"Hay que listar: {f(listar)} HT  ({f(listar - datetime.timedelta(hours=6))} Florida · {f(listar - datetime.timedelta(hours=1))} UTC)")
    if cierre.weekday() not in (5, 6) or not 18 <= cierre.hour <= 22:
        print("AVISO: fuera de la franja cara (sábado o domingo 18:00–22:00 HT). Ver docs/precios.md §4.")
    if listar.hour < 8:
        print("AVISO: listado de madrugada HT.")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    n = sp.add_parser("neto"); n.add_argument("--precio", type=int, required=True); n.add_argument("--dias-en-club", type=int, required=True); n.add_argument("--costo", type=int)
    m = sp.add_parser("minimo"); m.add_argument("--costo", type=int, required=True); m.add_argument("--dias-en-club", type=int, required=True)
    l = sp.add_parser("listar"); l.add_argument("--cierre", required=True)
    a = ap.parse_args()
    {"neto": cmd_neto, "minimo": cmd_minimo, "listar": cmd_listar}[a.cmd](a)
