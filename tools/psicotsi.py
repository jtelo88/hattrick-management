#!/usr/bin/env python3
"""PsicoTSI en Python: subnivel de la habilidad principal a partir del TSI (segunda opinión independiente).

Puerto de `calcMaxSkill` y `sim` de PsicoTSI (Re4Ver / lizardopoli / LA-MJ, licencia MIT), tal como viene en
Foxtrick (content/lib/psico.js). Usa una pequeña red neuronal por habilidad principal, ajustada con datos reales,
en vez de la fórmula cerrada de tools/tsi.py. Los pesos están en tools/psicotsi_parametros.json.

Uso:
  python3 tools/psicotsi.py --forma 6 --res 4 --jug 7 --ext 5 --ano 2 --pas 6 --def 4 --tsi 1460
  python3 tools/psicotsi.py equipo        # compara PsicoTSI, tools/tsi.py y la estimación del juego

Salida: nivel de la habilidad principal con decimales (7.45 = solid con 45 % de subnivel) en tres supuestos de forma
(subnivel de forma bajo, medio y alto). Se usa el del medio. No vale para porteros ni si hay empate de habilidad principal.
"""
import argparse, csv, json, math, os, sys
RED = json.load(open(os.path.join(os.path.dirname(__file__), "psicotsi_parametros.json")))["redes"]
NOMBRE = {3: "PM", 4: "WG", 5: "SC", 6: "PS", 7: "DF"}

def sim(pin, main):
    r = RED[main]; oculto = [1.0]
    for fila in r["IW"]:
        oculto.append(math.tanh(sum((pin[j] - r["meanp"][j]) / r["stdp"][j] * fila[j] for j in range(8))))
    return 10 ** (sum(o * w for o, w in zip(oculto, r["LW"])) * r["stdt"] + r["meant"])

def principal(forma, res, jug, ext, ano, pas, dfe, tsi, sub_forma="Avg"):
    """Devuelve (habilidad, nivel con subnivel)."""
    pin = [1, min(forma + {"Low": .01, "Avg": .5, "High": .99}[sub_forma], 8), res + .25 if res < 9 else res,
           jug + .25, ext + .25, ano + .25, pas + .25, dfe + .25]
    vals = {3: jug, 4: ext, 5: ano, 6: pas, 7: dfe}
    k = max(vals, key=lambda i: (vals[i], -i))
    pin[k] -= .2 if pin[k] > 7 else .1
    nivel, sub, n = pin[k], 0.0, 0
    nuevo = sim(pin, NOMBRE[k])
    while abs(nuevo - tsi) > 1 and n < 100:
        sub += -(.5 ** n) if nuevo > tsi else (.5 ** n)
        pin[k] = nivel + sub; nuevo = sim(pin, NOMBRE[k]); n += 1
    if sub < 0: sub /= 8
    if sub > 1: sub = 1 + (sub - 1) / 8
    return NOMBRE[k], nivel + sub

def cmd_equipo():
    raiz = os.path.join(os.path.dirname(__file__), ".."); sys.path.insert(0, os.path.dirname(__file__))
    from proyeccion import rango_sub
    import tsi as T
    P = {r["player_id"]: r for r in csv.DictReader(open(os.path.join(raiz, "data", "plantilla.csv")))}
    E = list(csv.DictReader(open(os.path.join(raiz, "data", "estimacion-juego.csv")))); ult = max(r["fecha_lectura"] for r in E)
    print("| Jugador | TSI | PsicoTSI | Fórmula (tsi.py) | Juego | Lectura |"); print("|---|---|---|---|---|---|")
    for e in (r for r in E if r["fecha_lectura"] == ult):
        p = P.get(e["player_id"])
        if not p: continue
        f = lambda k: int(p[k])
        _, ps = principal(f("forma"), f("resistencia"), f("jugadas"), f("extremo"), f("anotacion"), f("pases"), f("defensa"), f("tsi"))
        niv = {"def": f("defensa"), "jug": f("jugadas"), "pas": f("pases"), "ext": f("extremo"), "ano": f("anotacion"), "res": f("resistencia"), "forma": f("forma")}
        c = T.analizar(niv, f("tsi"))[4]
        lo, hi, _, _ = rango_sub(int(e["nivel"]), int(e["semana_actual"]), int(e["semana_completo"]), int(e["semana_parcial"]))
        juego = int(e["nivel"]) + (lo + hi) / 2
        d = ps - juego
        lect = "TSI por encima del juego: puede subir antes" if d > .25 else ("coinciden" if abs(d) <= .25 else "TSI por debajo del juego")
        if f("jugadas") <= max(f("defensa"), f("pases"), f("extremo"), f("anotacion")): lect = "NO VÁLIDO: empate de habilidad principal"
        print(f"| {e['jugador']} | {f('tsi'):,} | {ps:.2f} | {int(e['nivel']) + max(c, 0):.2f} | {int(e['nivel'])}.{int(lo*100):02d}–{int(e['nivel'])}.{int(hi*100):02d} | {lect} |")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "equipo": cmd_equipo(); sys.exit()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("forma", "res", "jug", "ext", "ano", "pas", "tsi"): ap.add_argument("--" + k, type=int, required=True)
    ap.add_argument("--def", dest="dfe", type=int, required=True)
    a = ap.parse_args()
    for etiqueta, s in (("forma baja", "Low"), ("forma media", "Avg"), ("forma alta", "High")):
        hab, v = principal(a.forma, a.res, a.jug, a.ext, a.ano, a.pas, a.dfe, a.tsi, s)
        print(f"Habilidad principal {hab}: {v:.2f}  (subnivel de {etiqueta})")
