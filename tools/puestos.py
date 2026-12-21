#!/usr/bin/env python3
"""Planificador de puestos de entrenamiento (inspirado en el "Future Training" de Hattrick Organizer).

Cada semana hay 6 puestos al 100 % (tres interiores en liga y tres en amistoso) y 4 al 50 % (extremos
"Toward Middle"). Este script simula semana a semana a quién conviene darle cada puesto para que la
cartera valga lo máximo al venderla, respetando que todo se vende antes de los 100 días de edad.

Entradas:
  data/estimacion-juego.csv  subnivel y edad de cada jugador (lectura del juego)
  data/plan-puestos.csv      nivel objetivo y valor de venta hoy / al llegar al objetivo
  --con "Nombre,nivel,sub,edad_dias,valor_hoy,valor_objetivo"   jugadores hipotéticos (compras), repetible
  --sin Nombre               quitar a alguien (por ejemplo, si se vende ya), repetible

Regla de prioridad (heurística, no óptimo matemático):
  1. Quien ya no llega al objetivo antes de los 100 días ni al 100 % no recibe puesto completo.
  2. Entre los que llegan, primero el que gana más valor por entrenamiento que le falta
     (valor_objetivo − valor_hoy) / entrenamientos al 100 % restantes, con preferencia al que va justo de tiempo.
  3. Los 6 primeros van al 100 %, los 4 siguientes al 50 %; el que llega a su objetivo se vende y libera el puesto.

Uso:
  python3 tools/puestos.py
  python3 tools/puestos.py --con "Maier,7,0.0,22,16000,129000" --con "Bodos,7,0.0,43,102000,200000" --sin Yangki
"""
import argparse, csv, datetime, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from proyeccion import rango_sub, g, fecha_semana

RAIZ = os.path.join(os.path.dirname(__file__), "..")
LIMITE = 100

def cargar(sin):
    E = list(csv.DictReader(open(os.path.join(RAIZ, "data", "estimacion-juego.csv"))))
    ult = max(r["fecha_lectura"] for r in E)
    E = {r["player_id"]: r for r in E if r["fecha_lectura"] == ult}
    out, sem = [], 7
    for p in csv.DictReader(open(os.path.join(RAIZ, "data", "plan-puestos.csv"))):
        e = E.get(p["player_id"])
        if not e or p["estado"] != "entrena" or p["jugador"] in sin: continue
        sem = int(e["semana_actual"])
        lo, hi, _, _ = rango_sub(int(e["nivel"]), sem, int(e["semana_completo"]), int(e["semana_parcial"]))
        out.append(dict(n=p["jugador"], niv=int(e["nivel"]), x=(lo + hi) / 2, edad=int(e["edad_dias"]), obj=int(p["nivel_objetivo"]),
                        v0=int(p["valor_hoy"]), v1=int(p["valor_objetivo"]), fin=None, log=[]))
    return out, sem, datetime.date.fromisoformat(ult)

def faltan(j):                       # entrenamientos al 100 % hasta el objetivo
    x, niv, n = j["x"], j["niv"], 0
    while niv < j["obj"] and n < 60:
        x += g(niv); n += 1
        if x >= 1: x -= 1; niv += 1
    return n

def simular(J, sem0, hoy, semanas=12):
    filas = []
    for k in range(semanas):
        sem = sem0 + k; fecha = fecha_semana(sem)
        vivos = [j for j in J if j["fin"] is None]
        if not vivos: break
        for j in vivos:
            j["edad_v"] = j["edad"] + (fecha - hoy).days
            f = faltan(j); j["f"] = f
            holgura = (LIMITE - j["edad_v"]) // 7 + 1 - f       # entrenamientos de margen si va siempre al 100 %
            j["llega"] = holgura >= 0
            j["prio"] = ((j["v1"] - j["v0"]) / max(f, 1)) * (1.5 if 0 <= holgura <= 1 else 1.0) if j["llega"] else -1
        orden = sorted(vivos, key=lambda j: -j["prio"])
        asign = {}
        for i, j in enumerate(orden):
            pct = 100 if (i < 6 and j["llega"]) else (50 if i < 10 else 0)
            asign[j["n"]] = pct
            j["x"] += g(j["niv"]) * pct / 100; j["log"].append(pct)
            if j["x"] >= 1: j["x"] -= 1; j["niv"] += 1
            if j["niv"] >= j["obj"]: j["fin"] = ("sube y se vende", fecha, j["edad_v"], j["v1"])
            elif j["edad_v"] + 7 > LIMITE: j["fin"] = ("se vende sin subir (edad)", fecha, j["edad_v"], j["v0"])
        filas.append((sem, fecha, asign))
    return filas

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--con", action="append", default=[]); ap.add_argument("--sin", action="append", default=[])
    ap.add_argument("--semanas", type=int, default=12)
    a = ap.parse_args()
    J, sem0, hoy = cargar(set(a.sin))
    for c in a.con:
        n, niv, sub, edad, v0, v1 = c.split(",")
        J.append(dict(n=n + "*", niv=int(niv), x=float(sub), edad=int(edad), obj=int(niv) + 1, v0=int(v0), v1=int(v1), fin=None, log=[]))
    filas = simular(J, sem0, hoy, a.semanas)
    print(f"Simulación desde la semana {sem0} (entrenamiento del {fecha_semana(sem0):%d-%b}). * = compra hipotética.\n")
    print("| Semana | Entrenamiento | Al 100 % | Al 50 % | Sin puesto |")
    print("|---|---|---|---|---|")
    for sem, fecha, asg in filas:
        f = lambda p: ", ".join(n for n, v in asg.items() if v == p) or "—"
        print(f"| {sem} | {fecha:%d-%b} | {f(100)} | {f(50)} | {f(0)} |")
    print("\n| Jugador | Resultado | Fecha | Edad | Valor esperado |")
    print("|---|---|---|---|---|")
    total = 0
    for j in sorted(J, key=lambda j: (j["fin"] or ("", datetime.date.max))[1]):
        if j["fin"]:
            r, f, e, v = j["fin"]; total += v
            print(f"| {j['n']} | {r} | {f:%d-%b} | {e} d | {v:,} |")
        else:
            total += j["v0"]; print(f"| {j['n']} | sigue entrenando al final de la simulación | — | — | {j['v0']:,} (valor de hoy) |")
    print(f"\nSuma de valores esperados (bruto, medianas): {total:,}")
