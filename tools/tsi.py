#!/usr/bin/env python3
"""TSI esperado y subnivel de Jugadas estimado a partir del TSI.

Fórmula (Schum, la que usa Hattrick Organizer en Player.calculateTSI):
  TSI = (1.034·Def³ + 1.031·Jug³ + 1.038·Ano³ + 1.035·Pas³ + 0.826·Ext³)² · √Res · √Forma / 1000
con cada habilidad = nivel − 1 + subnivel (subnivel 0.00–0.99, oculto).

Uso:
  python3 tools/tsi.py --jug 7 --def 4 --pas 6 --ext 5 --ano 2 --res 4 --forma 6 --tsi 1460
  python3 tools/tsi.py equipo          # todos los medios de data/plantilla.csv, comparado con el juego

Devuelve:
  - TSI mínimo / medio / máximo del perfil (todos los subniveles en 0, 0.5 y 0.99).
  - "Índice TSI": dónde cae el TSI real dentro de ese rango (0 % = recién subido en todo; 100 % = a punto de subir en todo).
  - Subnivel de Jugadas más probable suponiendo los demás subniveles en 0.5, y el rango si van de 0.25 a 0.75.
Precisión medida contra nuestros jugadores (21-dic): ±0.2–0.3 de subnivel. Sirve para ORDENAR candidatos, no para fechar una subida.
"""
import argparse, csv, math, os, sys

def tsi(d, j, a, p, e, res, forma):
    return (1.034*d**3 + 1.031*j**3 + 1.038*a**3 + 1.035*p**3 + 0.826*e**3)**2 * math.sqrt(res) * math.sqrt(forma) / 1000

def modelo(niv, sub_j, otros, sub_forma=0.5):
    ef = lambda k, s: max(niv[k] - 1 + s, 0)
    return tsi(ef("def", otros), ef("jug", sub_j), ef("ano", otros), ef("pas", otros), ef("ext", otros), ef("res", otros), ef("forma", sub_forma))

def resolver(niv, real, otros):
    """Subnivel de Jugadas (puede salir <0 o >1: señal de que los otros subniveles no son los supuestos)."""
    return min((abs(modelo(niv, s/100, otros) - real), s/100) for s in range(-50, 150))[1]

def analizar(niv, real):
    tmin, tmed, tmax = modelo(niv, 0, 0, 0), modelo(niv, .5, .5), modelo(niv, .99, .99, .99)
    idx = (real - tmin) / (tmax - tmin) * 100
    centro = resolver(niv, real, .5)
    lo, hi = sorted((resolver(niv, real, .75), resolver(niv, real, .25)))
    return tmin, tmed, tmax, idx, centro, lo, hi

def cmd_uno(a):
    niv = dict(jug=a.jug, pas=a.pas, ext=a.ext, ano=a.ano, res=a.res, forma=a.forma); niv["def"] = a.defensa
    tmin, tmed, tmax, idx, c, lo, hi = analizar(niv, a.tsi)
    print(f"TSI del perfil: mínimo {tmin:,.0f} · medio {tmed:,.0f} · máximo {tmax:,.0f}")
    print(f"TSI real {a.tsi:,} → índice {idx:.0f} %")
    print(f"Subnivel de Jugadas estimado: {a.jug}.{max(min(int(c*100),99),0):02d}  (rango {max(lo,0):.2f}–{min(hi,.99):.2f}; fuera de 0–1 indica otros subniveles atípicos)")

def cmd_equipo(a):
    raiz = os.path.join(os.path.dirname(__file__), "..")
    sys.path.insert(0, os.path.dirname(__file__))
    from proyeccion import rango_sub
    P = {r["player_id"]: r for r in csv.DictReader(open(os.path.join(raiz, "data", "plantilla.csv")))}
    E = list(csv.DictReader(open(os.path.join(raiz, "data", "estimacion-juego.csv"))))
    ult = max(r["fecha_lectura"] for r in E)
    print("| Jugador | TSI | Índice TSI | Subnivel por TSI | Subnivel según el juego | Lectura |")
    print("|---|---|---|---|---|---|")
    for e in (r for r in E if r["fecha_lectura"] == ult):
        p = P.get(e["player_id"])
        if not p: continue
        niv = {"def": int(p["defensa"]), "jug": int(p["jugadas"]), "pas": int(p["pases"]), "ext": int(p["extremo"]),
               "ano": int(p["anotacion"]), "res": int(p["resistencia"]), "forma": int(p["forma"])}
        tmin, tmed, tmax, idx, c, lo, hi = analizar(niv, int(p["tsi"]))
        glo, ghi, _, _ = rango_sub(int(e["nivel"]), int(e["semana_actual"]), int(e["semana_completo"]), int(e["semana_parcial"]))
        dif = c - (glo + ghi) / 2
        lect = "puede subir antes de lo que dice el juego" if dif > 0.25 else ("coincide" if abs(dif) <= 0.25 else "TSI bajo: otros subniveles bajos")
        print(f"| {e['jugador']} | {int(p['tsi']):,} | {idx:.0f} % | {max(c,0):.2f} | {glo:.2f}–{ghi:.2f} | {lect} |")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "equipo":
        cmd_equipo(None)
    else:
        ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
        for k in ("jug", "pas", "ext", "ano", "res", "forma", "tsi"): ap.add_argument("--" + k, type=int, required=True)
        ap.add_argument("--def", dest="defensa", type=int, required=True)
        cmd_uno(ap.parse_args())
