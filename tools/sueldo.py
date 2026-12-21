#!/usr/bin/env python3
"""Estima el subnivel de Jugadas EN EL ÚLTIMO CUMPLEAÑOS a partir del sueldo.

El sueldo solo se recalcula cuando el jugador cumple años (X años y 0 días), así que es una
"foto" de sus habilidades ese día. Fórmula del Manual no escrito (hilo 17665541.23) [comunidad]:

  sueldo = (comp_principal + suma(comp_secundarias)/2) * (1 + balon_parado*0.0025) + 250
  comp = a * (nivel - 1) ** b        (nivel con decimales; sólido = 7.00–7.99)
  +10 % si tiene especialidad.

Uso:
  python3 tools/sueldo.py --sueldo 530 --jug 7 --def 6 --pas 5 --ext 3 --ano 5 --bp 1
  python3 tools/sueldo.py --sueldo 490 --jug 7 --def 3 --pas 5 --ext 6 --ano 3 --bp 1 --especialidad

Da el subnivel de Jugadas en dos supuestos: secundarias en .0 (máximo) y en .99 (mínimo).
Es un dato del día del cumpleaños; lo entrenado después no aparece (cota inferior de hoy).
Complementa a tsi.py / psicotsi.py, que miden el estado actual.
"""
import argparse, math
C = {"def": (0.0007145560, 6.4607813171), "jug": (0.0009418058, 6.4407950328),
     "pas": (0.0004476257, 6.5136791026), "ext": (0.0004437607, 6.4641257225),
     "ano": (0.0009136982, 6.4090063683)}

def comp(k, nivel):
    a, b = C[k]
    return a * max(nivel - 1, 0) ** b

def sueldo(niv, sub_jug, sub_otros, bp=1, esp=False):
    princ = comp("jug", niv["jug"] + sub_jug)
    sec = sum(comp(k, niv[k] + sub_otros) for k in ("def", "pas", "ext", "ano"))
    s = (princ + sec / 2) * (1 + bp * 0.0025) + 250
    return s * (1.10 if esp else 1.0)

def resolver(real, niv, sub_otros, bp, esp):
    lo, hi = -1.0, 2.0
    for _ in range(60):
        m = (lo + hi) / 2
        if sueldo(niv, m, sub_otros, bp, esp) < real: lo = m
        else: hi = m
    return lo

def estimar(real, niv, bp=1, esp=False):
    """(mínimo, central, máximo) del nivel de Jugadas con decimales el día del cumpleaños."""
    return tuple(niv["jug"] + resolver(real, niv, s, bp, esp) for s in (0.99, 0.5, 0.0))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sueldo", type=float, required=True)
    for k in ("jug", "pas", "ext", "ano"): ap.add_argument("--" + k, type=int, required=True)
    ap.add_argument("--def", dest="defensa", type=int, required=True)
    ap.add_argument("--bp", type=int, default=1); ap.add_argument("--especialidad", action="store_true")
    a = ap.parse_args()
    niv = dict(jug=a.jug, pas=a.pas, ext=a.ext, ano=a.ano); niv["def"] = a.defensa
    mn, c, mx = estimar(a.sueldo, niv, a.bp, a.especialidad)
    base = sueldo(niv, 0, 0, a.bp, a.especialidad)
    print(f"Sueldo {a.sueldo:,.0f} (mínimo teórico con todo en .0: {base:,.0f})")
    print(f"Jugadas el día del cumpleaños: {c:.2f} central · rango {mn:.2f}–{mx:.2f}")
    if mx < a.jug: print("  → el sueldo es de cuando tenía un nivel menos de Jugadas: subió después del cumpleaños.")
