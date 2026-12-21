#!/usr/bin/env python3
"""Predicción de calificaciones por sector y asistente de alineación.

Puerto a Python del modelo de Hattrick Organizer (core/rating/RatingPredictionModel.java, commit 42716f8,
fórmulas de Schum). Los 108 coeficientes de aporte por puesto están en tools/calificaciones_parametros.json,
extraídos automáticamente del código de HO!.

Uso:
  python3 tools/calificaciones.py predecir --alineacion "GK=Carey;RCD=Whitaker;MCD=Coppock;LCD=Peterson;RW=MacDonald:TM;RIM=Lang;CIM=Mascort;LIM=Choi;LW=Yangki:TM;RFW=Sanders;LFW=Atwood" --visitante
  python3 tools/calificaciones.py optimizar --fijos "RIM=Lang;CIM=Mascort;LIM=Choi;RW=MacDonald:TM;LW=Yangki:TM" --visitante
  python3 tools/calificaciones.py jugador --nombre Mascort            # mejor puesto de un jugador

Puestos: GK · RB LB (laterales) · RCD MCD LCD (centrales) · RW LW (extremos) · RIM CIM LIM (interiores) · RFW CFW LFW (delanteros)
Órdenes (tras dos puntos): N normal (por defecto) · O ofensivo · D defensivo · TM hacia el medio · TW hacia la banda
Opciones: --local | --visitante · --espiritu 4.5 · --confianza 4.5 · --tactica normal|creativo|contras|centro|bandas|presion|tiros
          --sub 0.5 (subnivel supuesto de todas las habilidades) · --jugadores data/plantilla.csv
Escala de salida: la del juego (1.00 = disastrous muy bajo; cada nivel son 4 cuartos; 3.75 = poor muy alto).
"""
import argparse, csv, itertools, json, math, os, sys

RAIZ = os.path.join(os.path.dirname(__file__), "..")
PARAM = json.load(open(os.path.join(os.path.dirname(__file__), "calificaciones_parametros.json")))["parametros"]
SECTOR_ROL = {"GK": "Goal", "RB": "Back", "LB": "Back", "RCD": "CentralDefence", "MCD": "CentralDefence", "LCD": "CentralDefence",
              "RW": "Wing", "LW": "Wing", "RIM": "InnerMidfield", "CIM": "InnerMidfield", "LIM": "InnerMidfield",
              "RFW": "Forward", "CFW": "Forward", "LFW": "Forward"}
LADO_ROL = {r: ("R" if r[0] == "R" else "L" if r[0] == "L" and r != "LB" or r == "LB" else "M") for r in SECTOR_ROL}
LADO_ROL.update({"GK": "G", "MCD": "M", "CIM": "M", "CFW": "M", "RB": "R", "LB": "L"})
ORDEN = {"N": "NORMAL", "O": "OFFENSIVE", "D": "DEFENSIVE", "TM": "TOWARDS_MIDDLE", "TW": "TOWARDS_WING"}
SECTORES = [("Mediocampo", "MIDFIELD", "M"), ("Defensa derecha", "SIDE_DEFENCE", "R"), ("Defensa central", "CENTRAL_DEFENCE", "M"),
            ("Defensa izquierda", "SIDE_DEFENCE", "L"), ("Ataque derecho", "SIDE_ATTACK", "R"), ("Ataque central", "CENTRAL_ATTACK", "M"),
            ("Ataque izquierdo", "SIDE_ATTACK", "L")]
ESCALA = {"MIDFIELD": .312, "SIDE_DEFENCE": .834, "CENTRAL_DEFENCE": .501, "CENTRAL_ATTACK": .513, "SIDE_ATTACK": .615}
EXP_K = {"SIDE_DEFENCE": .345, "CENTRAL_DEFENCE": .48, "MIDFIELD": .73, "SIDE_ATTACK": .375, "CENTRAL_ATTACK": .45}
HACINAMIENTO = {"CentralDefence": {2: .964, 3: .9}, "InnerMidfield": {2: .935, 3: .825}, "Forward": {2: .945, 3: .865}}
HAB = {"KEEPER": "porteria", "DEFENDING": "defensa", "PLAYMAKING": "jugadas", "WINGER": "extremo", "PASSING": "pases", "SCORING": "anotacion"}
NIVELES = ["", "disastrous", "wretched", "poor", "weak", "inadequate", "passable", "solid", "excellent", "formidable", "outstanding",
           "brilliant", "magnificent", "world class", "supernatural", "titanic", "extra-terrestrial", "mythical", "magical", "utopian", "divine"]

def restringido(rol, lado_sector, r):
    l = LADO_ROL[rol]
    if r == "NONE": return False
    if r == "MIDDLE_ONLY": return l != "M"
    if r == "THIS_SIDE_ONLY": return l != lado_sector
    if r == "OPPOSITE_SIDE_ONLY": return l != {"R": "L", "L": "R"}.get(lado_sector, "?")
    return False

def fuerza(j, hab, sub):
    hg = int(j.get("lealtad") or 0) >= 20                        # jugador de la casa: lealtad máxima + bono de club de origen
    leal = 1.5 if hg else max(int(j.get("lealtad") or 1) - 1, 0) / 19
    forma = .378 * math.sqrt(min(7., max(int(j["forma"]) - 1 + sub, 0)))
    return (max(int(j[HAB[hab]]) - 1 + sub, 0) + leal) * forma

def aporte(j, rol, orden, pset, lado, sub):
    tot = 0.
    for p in PARAM:
        if p["set"] != pset or p["sector"] != SECTOR_ROL[rol] or p["beh"] != ORDEN[orden]: continue
        if restringido(rol, lado, p["side"]): continue
        if p["spec"] and p["spec"].lower() != (j.get("especialidad") or "").lower(): continue
        if not p["spec"] and any(q["spec"] and q["spec"].lower() == (j.get("especialidad") or "").lower() and
                                 (q["set"], q["skill"], q["sector"], q["side"], q["beh"]) == (p["set"], p["skill"], p["sector"], p["side"], p["beh"]) for q in PARAM):
            continue                                              # la especialidad tiene su propio coeficiente
        tot += fuerza(j, p["skill"], sub) * p["v"]
    return tot

def experiencia(j, pset):
    e = max(int(j.get("experiencia") or 1) - 1, 0)
    return (-.00000725 * e**4 + .0005 * e**3 - .01336 * e**2 + .176 * e) * EXP_K[pset]

def resistencia(res, minuto, presion=False):
    p = 1.1 if presion else 1.; s = max(res - 1, 0)
    if s < 7: r0, d = 102. + 23. / 7. * s, p * (27. / 70. * s - 5.95)
    else: r0, d = 125. + (s - 7.) * 100. / 7., -3.25 * p
    r = r0 + min(45, minuto) * d / 5.
    if minuto >= 45:
        r = min(r0, r + 18.75) + (min(90, minuto) - 45) * d / 5.
    return min(1., r / 100.)

def factor_sector(pset, a):
    r = 1.
    if pset == "MIDFIELD":
        r *= {"local": 1.19892, "derbi": 1.11493}.get(a.sede, 1.)
        r *= {"pic": .83945, "mots": 1.1149}.get(a.actitud, 1.)
        r *= {"contras": .93, "tiros": .96}.get(a.tactica, 1.)
        r *= .1 + .425 * math.sqrt(a.espiritu)
    elif pset == "SIDE_DEFENCE": r *= 1.02 * {"centro": .85, "creativo": .93}.get(a.tactica, 1.)
    elif pset == "CENTRAL_DEFENCE": r *= 1.02 * {"bandas": .85, "creativo": .93}.get(a.tactica, 1.)
    else: r *= 1.02 * (.96 if a.tactica == "tiros" else 1.) * (.8 + .05 * (a.confianza + .5))
    return r

def calificar(al, a, minuto=None):
    """al: lista (rol, orden, jugador). Devuelve dict sector -> calificación (media del partido o en un minuto)."""
    cuenta = {}
    for rol, _, _ in al: cuenta[SECTOR_ROL[rol]] = cuenta.get(SECTOR_ROL[rol], 0) + 1
    minutos = [minuto] if minuto is not None else list(range(0, 90, 5))
    out = {}
    for nombre, pset, lado in SECTORES:
        acum = 0.
        for m in minutos:
            s = 0.
            for rol, orden, j in al:
                c = aporte(j, rol, orden, pset, lado, a.sub)
                if c > 0:
                    c *= HACINAMIENTO.get(SECTOR_ROL[rol], {}).get(cuenta[SECTOR_ROL[rol]], 1.)
                    c += experiencia(j, pset)
                    c *= resistencia(int(j["resistencia"]), m, a.tactica == "presion")
                s += c
            s *= factor_sector(pset, a) * ESCALA[pset]
            acum += (s ** 1.2 / 4. + 1.) if s > 0 else .75
        out[nombre] = acum / len(minutos)
    return out

def etiqueta(x):
    q = round(x * 4) / 4; n = int(q); sub = ["muy bajo", "bajo", "alto", "muy alto"][int(round((q - n) * 4))]
    return f"{q:.2f} ({NIVELES[min(n, 20)]} {sub})"

def cargar(ruta):
    return list(csv.DictReader(open(ruta)))

def buscar(J, nombre):
    c = [j for j in J if nombre.lower() in j["nombre"].lower()]
    if len(c) != 1: sys.exit(f"Jugador '{nombre}': {len(c)} coincidencias en la plantilla")
    return c[0]

def parsear(txt, J):
    al = []
    for parte in filter(None, txt.split(";")):
        rol, quien = parte.split("="); orden = "N"
        if ":" in quien: quien, orden = quien.split(":")
        al.append((rol.strip().upper(), orden.strip().upper(), buscar(J, quien.strip())))
    return al

def imprimir(cal, real=None):
    print("| Sector | Predicción |" + (" Real | Diferencia |" if real else "")); print("|---|---|" + ("---|---|" if real else ""))
    for i, (n, v) in enumerate(cal.items()):
        print(f"| {n} | {etiqueta(v)} |" + (f" {real[i]:.2f} | {v - real[i]:+.2f} |" if real else ""))
    d = (cal["Defensa derecha"] + cal["Defensa central"] + cal["Defensa izquierda"]) / 3
    at = (cal["Ataque derecho"] + cal["Ataque central"] + cal["Ataque izquierdo"]) / 3
    print(f"\nMediocampo {cal['Mediocampo']:.2f} · defensa media {d:.2f} · ataque medio {at:.2f}")

def puntaje(cal, pesos):
    d = cal["Defensa derecha"] + cal["Defensa central"] + cal["Defensa izquierda"]
    at = cal["Ataque derecho"] + cal["Ataque central"] + cal["Ataque izquierdo"]
    return pesos[0] * cal["Mediocampo"] * 3 + pesos[1] * d + pesos[2] * at

def cmd_predecir(a):
    J = cargar(a.jugadores); al = parsear(a.alineacion, J)
    real = [float(x) for x in a.real.split(",")] if a.real else None
    imprimir(calificar(al, a), real)

def cmd_optimizar(a):
    J = cargar(a.jugadores); fijos = parsear(a.fijos, J)
    usados = {j["player_id"] for _, _, j in fijos}; excl = [x.strip().lower() for x in a.excluir.split(",") if x.strip()]
    libres = [j for j in J if j["player_id"] not in usados and not any(e in j["nombre"].lower() for e in excl)]
    huecos = [r for r in a.formacion.split(",") if r not in {f[0] for f in fijos}]
    top = lambda k, n: sorted(libres, key=lambda j: -int(j[k]))[:n]
    cand = {r: (top("porteria", 2) if r == "GK" else top("defensa", 6) if SECTOR_ROL[r] in ("CentralDefence", "Back") else
                top("anotacion", 5) if SECTOR_ROL[r] == "Forward" else top("extremo", 4) if SECTOR_ROL[r] == "Wing" else top("jugadas", 5)) for r in huecos}
    mejor, pesos = None, [float(x) for x in a.pesos.split(",")]
    for combo in itertools.product(*[cand[r] for r in huecos]):
        if len({j["player_id"] for j in combo}) < len(combo): continue
        al = fijos + [(r, "N", j) for r, j in zip(huecos, combo)]
        p = puntaje(calificar(al, a, minuto=0), pesos)
        if mejor is None or p > mejor[0]: mejor = (p, al)
    print("Mejor alineación con los puestos fijos dados (pesos mediocampo, defensa, ataque = " + a.pesos + "):\n")
    print("; ".join(f"{r}={j['nombre'].split()[-1]}" + (f":{o}" if o != "N" else "") for r, o, j in mejor[1]) + "\n")
    imprimir(calificar(mejor[1], a))

def cmd_jugador(a):
    J = cargar(a.jugadores); j = buscar(J, a.nombre)
    print(f"{j['nombre']}: aporte al sector principal de cada puesto (orden normal, sin compañeros)\n")
    for rol, pset, lado in (("GK", "CENTRAL_DEFENCE", "M"), ("MCD", "CENTRAL_DEFENCE", "M"), ("RB", "SIDE_DEFENCE", "R"), ("CIM", "MIDFIELD", "M"),
                            ("RW", "SIDE_ATTACK", "R"), ("CFW", "CENTRAL_ATTACK", "M")):
        print(f"  {rol:<4} → {pset:<16} {aporte(j, rol, 'N', pset, lado, a.sub):.2f}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jugadores", default=os.path.join(RAIZ, "data", "plantilla.csv"))
    ap.add_argument("--sub", type=float, default=0.5); ap.add_argument("--espiritu", type=float, default=4.5); ap.add_argument("--confianza", type=float, default=4.5)
    ap.add_argument("--tactica", default="normal"); ap.add_argument("--actitud", default="normal")
    g = ap.add_mutually_exclusive_group(); g.add_argument("--local", dest="sede", action="store_const", const="local"); g.add_argument("--visitante", dest="sede", action="store_const", const="visitante")
    ap.set_defaults(sede="visitante")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("predecir"); p.add_argument("--alineacion", required=True); p.add_argument("--real", default="")
    o = sp.add_parser("optimizar"); o.add_argument("--fijos", default=""); o.add_argument("--excluir", default="")
    o.add_argument("--formacion", default="GK,RCD,MCD,LCD,RW,RIM,CIM,LIM,LW,RFW,LFW"); o.add_argument("--pesos", default="1,1,1")
    jg = sp.add_parser("jugador"); jg.add_argument("--nombre", required=True)
    a = ap.parse_args()
    {"predecir": cmd_predecir, "optimizar": cmd_optimizar, "jugador": cmd_jugador}[a.cmd](a)
