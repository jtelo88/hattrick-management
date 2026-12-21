#!/usr/bin/env python3
"""Proyección de subidas de Jugadas y "ojeador" de compras. Herramienta propia (sin CHPP).

Combina dos fuentes:
  1. La estimación del juego (Training > Training estimation), guardada en data/estimacion-juego.csv:
     semana en que sube a puesto completo y a medio puesto.
  2. La fórmula de Schum (la que usa Hattrick Organizer), en tools/entrenamiento.py.
De ahí saca el SUBNIVEL de cada jugador (un rango) y cuándo sube según el puesto que le demos.

Uso:
  python3 tools/proyeccion.py equipo                      # todos los de data/estimacion-juego.csv
  python3 tools/proyeccion.py scout --nivel 7 --edad-dias 22 [--sub 0.0] [--plan 50,50,100]
                                    [--perfil PM8+P6]     # candidato del mercado
Notas:
  - Para un jugador comprado que aún no subió con nosotros, el juego asume que nunca entrenó:
    el subnivel que sale es un MÍNIMO (puede subir antes, nunca después).
  - Un jugador cumple 18 a los 112 días; se lista como tarde a los 90-100 días.
"""
import argparse, csv, datetime, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from entrenamiento import subida_semanal

RAIZ = os.path.join(os.path.dirname(__file__), "..")
SEMANAS_TEMPORADA = 16
VIERNES_BASE = (7, datetime.date(2026, 12, 25))   # semana 7 de la T96 -> entrenamiento del vie 25-dic-2026

def fecha_semana(sem):
    return VIERNES_BASE[1] + datetime.timedelta(weeks=sem - VIERNES_BASE[0])

def g(nivel, puesto="completo"):
    return subida_semanal(nivel, 17, puesto=puesto)

def rango_sub(nivel, sem_actual, sem_comp, sem_parc):
    """Subnivel [min, max] compatible con las dos estimaciones del juego."""
    n_c = sem_comp - sem_actual + 1            # entrenamientos que faltan al 100 %
    n_p = sem_parc - sem_actual + 1            # al 50 %
    gc, gp = g(nivel), g(nivel, "medio")
    lo = max(1 - n_c * gc, 1 - n_p * gp, 0.0)
    hi = min(1 - (n_c - 1) * gc, 1 - (n_p - 1) * gp, 0.999)
    if lo > hi:                                # redondeos del juego: quedarse con la de puesto completo
        lo, hi = max(1 - n_c * gc, 0.0), min(1 - (n_c - 1) * gc, 0.999)
    return lo, hi, n_c, n_p

def semanas_con_plan(nivel, sub, plan):
    """Entrenamientos hasta subir siguiendo 'plan' (lista de 100/50/0); el último valor se repite."""
    x, n = sub, 0
    while x < 1 and n < 60:
        pct = plan[min(n, len(plan) - 1)]
        x += g(nivel) * pct / 100
        n += 1
    return n

def mediana(perfil):
    p = os.path.join(RAIZ, "data", "medianas-perfil.csv")
    filas = [r for r in csv.DictReader(open(p)) if r["perfil"] == perfil and r["tramo_edad"] == ">=25d"]
    return (int(filas[-1]["mediana"]), filas[-1]["fecha"]) if filas else (None, None)

def cmd_equipo(a):
    p = os.path.join(RAIZ, "data", "estimacion-juego.csv")
    filas = list(csv.DictReader(open(p)))
    ult = max(r["fecha_lectura"] for r in filas)
    print(f"Lectura del juego: {ult}. Subida por entrenamiento al 100 %: nivel 7 = {g(7):.3f}, nivel 8 = {g(8):.3f}\n")
    print("| Jugador | Nivel | Subnivel (rango) | Faltan al 100 % | Sube (100 %) | Edad al subir | Faltan al 50 % | Sube (50 %) | Aviso |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in sorted((r for r in filas if r["fecha_lectura"] == ult), key=lambda r: int(r["semana_completo"])):
        niv, sa = int(r["nivel"]), int(r["semana_actual"])
        lo, hi, nc, np_ = rango_sub(niv, sa, int(r["semana_completo"]), int(r["semana_parcial"]))
        edad = int(r["edad_dias"])
        hoy = datetime.date.fromisoformat(ult)
        fc, fp = fecha_semana(int(r["semana_completo"])), fecha_semana(int(r["semana_parcial"]))
        ec, ep = edad + (fc - hoy).days, edad + (fp - hoy).days
        aviso = "pasa de 100 d al 50 %" if ep > 100 else ""
        if ec > 100: aviso = "pasa de 100 d incluso al 100 %"
        print(f"| {r['jugador']} | {niv} | {niv}.{int(lo*100):02d}–{niv}.{int(hi*100):02d} | {nc} | {fc:%d-%b} | {ec} d | {np_} | {fp:%d-%b} | {ep} d {aviso} |")

def cmd_scout(a):
    plan = [int(x) for x in a.plan.split(",")]
    n100 = semanas_con_plan(a.nivel, a.sub, [100])
    n50 = semanas_con_plan(a.nivel, a.sub, [50])
    npl = semanas_con_plan(a.nivel, a.sub, plan)
    print(f"Jugadas {a.nivel}, subnivel supuesto {a.sub:.2f}, {a.edad_dias} días. Primer entrenamiento: vie {fecha_semana(a.semana):%d-%b}.")
    for nombre, n in (("todo al 100 %", n100), ("todo al 50 %", n50), (f"plan {a.plan}", npl)):
        f = fecha_semana(a.semana + n - 1)
        edad = a.edad_dias + (f - a.hoy).days
        print(f"  {nombre:<16} {n:>2} entrenamientos → sube el {f:%d-%b-%Y} con {edad} días" + ("  ← DEMASIADO TARDE (>100 d)" if edad > 100 else ""))
    if a.perfil:
        m, fch = mediana(a.perfil)
        if m: print(f"  Mediana de venta {a.perfil} (≥25 d, leída {fch}): {m:,} bruto, ~{int(m*0.8745):,} neto")
        else: print(f"  Sin mediana registrada para {a.perfil} en data/medianas-perfil.csv")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("equipo")
    s = sp.add_parser("scout")
    s.add_argument("--nivel", type=int, default=7)
    s.add_argument("--edad-dias", type=int, required=True)
    s.add_argument("--sub", type=float, default=0.0)
    s.add_argument("--plan", default="50,50,100")
    s.add_argument("--perfil", default="")
    s.add_argument("--semana", type=int, default=7, help="semana HT del primer entrenamiento que recibirá")
    s.add_argument("--hoy", type=datetime.date.fromisoformat, default=datetime.date(2026, 12, 21))
    a = ap.parse_args()
    {"equipo": cmd_equipo, "scout": cmd_scout}[a.cmd](a)
