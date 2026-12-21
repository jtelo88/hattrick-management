#!/usr/bin/env python3
"""Puntos HTMS: habilidad actual y potencial a los 28 años (el índice que muestra Foxtrick).

Puerto de `Foxtrick.modules.HTMSPoints.calc` (Foxtrick, content/information-aggregation/htms-points.js).
Cada nivel de cada habilidad vale unos puntos fijos; el potencial suma los puntos que podría ganar entrenando
hasta los 28 años. Es la vara con la que muchos compradores comparan jugadores de distinto perfil.

Uso:
  python3 tools/htms.py --edad 17 --dias 22 --por 1 --def 3 --jug 7 --ext 3 --pas 6 --ano 4 --bp 1
  python3 tools/htms.py equipo          # toda la plantilla, ordenada por potencial
"""
import argparse, csv, os, sys
PTS_SEMANA = {17: 10, 18: 9.92, 19: 9.81, 20: 9.69, 21: 9.54, 22: 9.39, 23: 9.22, 24: 9.04, 25: 8.85, 26: 8.66, 27: 8.47, 28: 8.27, 29: 8.07,
              30: 7.87, 31: 7.67, 32: 7.47, 33: 7.27, 34: 7.07, 35: 6.87, 36: 6.67, 37: 6.47, 38: 6.26, 39: 6.06, 40: 5.86, 41: 5.65,
              42: 6.45, 43: 6.24, 44: 6.04, 45: 5.83}
# portería, defensa, jugadas, extremo, pases, anotación, balón parado
PTS = [[0,0,0,0,0,0,0],[2,4,4,2,3,4,1],[12,18,17,12,14,17,2],[23,39,34,25,31,36,5],[39,65,57,41,51,59,9],[56,98,84,60,75,88,15],
       [76,134,114,81,104,119,21],[99,175,150,105,137,156,28],[123,221,190,132,173,197,37],[150,271,231,161,213,240,46],
       [183,330,281,195,259,291,56],[222,401,341,238,315,354,68],[268,484,412,287,381,427,81],[321,580,493,344,457,511,95],
       [380,689,584,407,540,607,112],[446,809,685,478,634,713,131],[519,942,798,555,738,830,153],[600,1092,924,642,854,961,179],
       [691,1268,1070,741,988,1114,210],[797,1487,1247,855,1148,1300,246],[924,1791,1480,995,1355,1547,287]]

def htms(edad, dias, por, dfe, jug, ext, pas, ano, bp):
    actual = sum(PTS[min(v, 20)][i] for i, v in enumerate((por, dfe, jug, ext, pas, ano, bp)))
    if edad < 28:
        dif = (112 - dias) / 7 * PTS_SEMANA[edad] + sum(16 * PTS_SEMANA[i] for i in range(edad + 1, 28))
    elif edad <= 45:
        dif = -(dias / 7 * PTS_SEMANA[edad] + sum(16 * PTS_SEMANA[i] for i in range(edad, 28, -1)))
    else: dif = -actual
    return actual, round(actual + dif)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "equipo":
        filas = []
        for p in csv.DictReader(open(os.path.join(os.path.dirname(__file__), "..", "data", "plantilla.csv"))):
            e, d = p["edad"].replace(")", "").split(" (")
            a, pot = htms(int(e), int(d), *(int(p[k]) for k in ("porteria", "defensa", "jugadas", "extremo", "pases", "anotacion", "balon_parado")))
            filas.append((pot, a, p["nombre"], f"{e}a{d}d"))
        print("| Jugador | Edad | HTMS actual | HTMS potencial |"); print("|---|---|---|---|")
        for pot, a, n, ed in sorted(filas, reverse=True): print(f"| {n} | {ed} | {a} | {pot} |")
    else:
        ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
        for k in ("edad", "dias", "por", "jug", "ext", "pas", "ano", "bp"): ap.add_argument("--" + k, type=int, required=True)
        ap.add_argument("--def", dest="dfe", type=int, required=True)
        a = ap.parse_args()
        act, pot = htms(a.edad, a.dias, a.por, a.dfe, a.jug, a.ext, a.pas, a.ano, a.bp)
        print(f"HTMS actual {act} · potencial a los 28 años {pot}")
