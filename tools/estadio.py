#!/usr/bin/env python3
"""Dimensionador de estadio (clon del ArenaSizer de Hattrick Organizer).

Reglas que usa HO (comprobadas contra nuestro estadio: mantenimiento 7,100 y taquilla potencial 105,000):
  - Capacidad ideal = socios × 20 (rango razonable: × 15 a × 25).
  - Reparto ideal: 60 % gradas · 23.5 % asientos · 14 % bajo techo · 2.5 % palcos.
  - Entrada por asiento (US$): 7 · 10 · 19 · 35.   Mantenimiento semanal por asiento: 0.5 · 0.7 · 1.0 · 2.5.
  - Obra: 10,000 fijos + construir 45 · 75 · 90 · 300 por asiento; demoler 6 por asiento.

Uso:
  python3 tools/estadio.py --socios 594 --gradas 8000 --asientos 3000 --techo 1000 --palcos 0 [--ocupacion 0.80]
"""
import argparse
ENTRADA = (7, 10, 19, 35); MANT = (0.5, 0.7, 1.0, 2.5); OBRA = (45, 75, 90, 300); DEMOLER = 6; FIJO = 10000
REPARTO = (0.60, 0.235, 0.14, 0.025); NOMBRES = ("gradas", "asientos", "bajo techo", "palcos")

def ingreso(c, ocup=1.0): return sum(x * e for x, e in zip(c, ENTRADA)) * ocup
def mant(c): return sum(x * m for x, m in zip(c, MANT))
def obra(actual, nuevo):
    if list(actual) == list(nuevo): return 0
    return FIJO + sum((n - a) * o if n > a else (a - n) * DEMOLER for a, n, o in zip(actual, nuevo, OBRA))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("socios", "gradas", "asientos", "techo", "palcos"): ap.add_argument("--" + k, type=int, required=True)
    ap.add_argument("--ocupacion", type=float, default=0.80, help="fracción de asientos vendidos en un partido de liga en casa")
    a = ap.parse_args()
    act = (a.gradas, a.asientos, a.techo, a.palcos)
    print(f"Actual: {sum(act):,} localidades · taquilla llena {ingreso(act):,.0f} · con {a.ocupacion:.0%} de ocupación {ingreso(act, a.ocupacion):,.0f} · mantenimiento {mant(act):,.0f}/semana")
    print(f"Capacidad ideal con {a.socios} socios: {a.socios*20:,} (rango {a.socios*15:,}–{a.socios*25:,})\n")
    print("| Escenario | Capacidad | Reparto | Taquilla por partido | Mantenimiento/sem | Obra | Semanas para recuperar la obra |")
    print("|---|---|---|---|---|---|---|")
    base = ingreso(act, a.ocupacion) / 2 - mant(act)          # un partido en casa cada dos semanas
    for nombre, factor in (("mínimo (×15)", 15), ("ideal (×20)", 20), ("máximo (×25)", 25), ("misma capacidad, reparto ideal", None)):
        cap = sum(act) if factor is None else a.socios * factor
        nuevo = tuple(int(cap * r) for r in REPARTO)
        ocup = min(1.0, a.ocupacion * sum(act) / cap)          # la demanda no crece por tener más asientos
        sem = ingreso(nuevo, ocup) / 2 - mant(nuevo)
        costo = obra(act, nuevo); mejora = sem - base
        rec = f"{costo / mejora:,.0f}" if mejora > 0 else "nunca (no mejora)"
        print(f"| {nombre} | {cap:,} | {' / '.join(f'{x:,}' for x in nuevo)} | {ingreso(nuevo, ocup):,.0f} | {mant(nuevo):,.0f} | {costo:,.0f} | {rec} |")
    print("\nNota: se supone la misma cantidad de espectadores repartida igual que los asientos; es una aproximación.")
