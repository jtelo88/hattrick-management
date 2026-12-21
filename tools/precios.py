#!/usr/bin/env python3
"""Inteligencia de precios de Satoshian FC.

Usa data/comparables.csv (ventas reales) para estimar cuánto vale un jugador
al subir de nivel y cuánto conviene pujar como "ganga", y lleva la lista de
seguimiento de subastas en data/watchlist.csv.

Ejemplos:
  python3 tools/precios.py valor --perfil PM8+P6 --esp no --edad 70
  python3 tools/precios.py tope  --perfil PM7+P6 --esp si --edad 45
  python3 tools/precios.py watch-add --id 518615582 --nombre Lechowicz --perfil PM7+P6 --esp si --edad 47 --tsi 1490 --cierre "2026-12-15 10:19"
  python3 tools/precios.py watch-list
  python3 tools/precios.py watch-close --id 518615582 --precio 12000 --ganador "Otro FC" --nuestro 0
  python3 tools/precios.py resumen
"""
import argparse, csv, os, statistics, datetime

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
COMPS = os.path.join(BASE, "comparables.csv")
WATCH = os.path.join(BASE, "watchlist.csv")
WATCH_COLS = ["player_id","nombre","perfil","esp","edad_dias","tsi","cierre_ht","valor_salida_p25",
              "tope_ganga","estado","pujas_visitas","nuestra_puja","precio_final","ganador","nota"]

# Regla del programa de gangas (docs/historico/plan-pujas-baratas.md)
COMISION = 0.87          # lo que queda al vender (aprox.)
FRACCION_GANGA = 0.25    # pagar como mucho el 25 % del neto conservador al subir
TOPE_DURO = 35700        # nunca más que esto en el programa de gangas
# Topes calibrados el 12-dic con la distribución real de cierres de perfiles baratos
# (1k,1k,7k,11k,11k,13k,14k,16k,16k,17k,24k,28k,29k,34k,56k,76k): un tope de 13,700 ganaba ~35 %,
# 17,700 ~60 %, 29,700 ~80 %. Clases de especialidad: no / si (Unpredictable, Head, Quick, Support) /
# premium (Powerful, Technical: son las que el mercado paga más).
TOPES = {
    ("PM7+D6", "no"): 17700, ("PM7+D6", "si"): 19700, ("PM7+D6", "premium"): 27700,
    ("PM7+P6", "no"): 29700, ("PM7+P6", "si"): 33700, ("PM7+P6", "premium"): 35700,
    ("PM7+P7", "no"): 33700, ("PM7+P7", "si"): 35700, ("PM7+P7", "premium"): 35700,
    ("PM7+D7", "no"): 33700, ("PM7+D7", "si"): 35700, ("PM7+D7", "premium"): 35700,
}
MAX_FRACCION = 0.40      # control: el tope nunca supera el 40 % del neto conservador al subir
SIGUIENTE = {"PM7+P6": "PM8+P6", "PM7+P7": "PM8+P7", "PM7+D7": "PM8+D7", "PM7+D6": "PM8+D6",
             "PM7+D5": "PM8+D5", "PM7": "PM8", "PM8+P6": "PM9+P6"}

def comps(perfil, esp=None, edad=None, ventana=25):
    if esp == "premium": esp = "si"
    out = []
    with open(COMPS, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["perfil"] != perfil: continue
            if esp is not None and r["especialidad"] != esp: continue
            if edad is not None and abs(int(r["edad_dias"]) - edad) > ventana: continue
            out.append(int(r["precio"]))
    return sorted(out)

def stats(v):
    if not v: return None
    q = lambda p: v[min(len(v)-1, max(0, int(round(p*(len(v)-1)))))]
    return {"n": len(v), "min": v[0], "p25": q(0.25), "mediana": int(statistics.median(v)), "p75": q(0.75), "max": v[-1]}

def valor(perfil, esp, edad):
    """Estadísticas de venta; relaja primero la edad y luego la especialidad si hay pocas ventas."""
    for kw, nota in (({"esp": esp, "edad": edad}, "misma especialidad y edad ±25d"),
                     ({"esp": esp}, "misma especialidad, cualquier edad"),
                     ({}, "TODAS las ventas del perfil (dato débil)")):
        v = comps(perfil, **kw)
        if len(v) >= 3: return stats(v), nota
    return stats(comps(perfil)), "muy pocas ventas (dato muy débil)"

def tope(perfil, esp, edad):
    """Tope de ganga: tabla calibrada, limitada al 40 % del neto conservador al subir y al tope duro."""
    sig = SIGUIENTE.get(perfil)
    if not sig: return None
    esp_c = "si" if esp == "premium" else esp
    s, nota = valor(sig, esp_c, min(edad + 30, 105))   # se vende ~4 semanas después
    t = TOPES.get((perfil, esp), 5700)
    neto = int(s["p25"] * COMISION) if s else 0
    if s and s["n"] >= 3:
        lim = int(neto * MAX_FRACCION); lim = lim - (lim % 1000) + 700
        t = min(t, max(lim, 5700))
    # Regla de edad (13-dic): a partir de 56 días ya no da tiempo a subir con margen antes de los ~95 días.
    # Solo conservan el tope completo los perfiles que se revenden tal cual (Powerful/Technical y Defensa 7).
    if edad >= 63:
        t = 0                                   # solo información; no se puja (salvo "lotería Ferrán" si Joan la aprueba)
    elif edad >= 56 and esp != "premium" and perfil != "PM7+D7":
        t = min(t, 15700)
    return {"perfil_salida": sig, "ventas": s, "base": nota, "neto_p25": neto, "tope_ganga": min(t, TOPE_DURO)}

def read_watch():
    if not os.path.exists(WATCH): return []
    with open(WATCH, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))

def write_watch(rows):
    with open(WATCH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=WATCH_COLS); w.writeheader(); w.writerows(rows)

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("valor", "tope"):
        p = sub.add_parser(name); p.add_argument("--perfil", required=True); p.add_argument("--esp", choices=["si","no","premium"], default="no"); p.add_argument("--edad", type=int, default=60)
    p = sub.add_parser("watch-add")
    for a in ("id","nombre","perfil","cierre"): p.add_argument("--"+a, required=True)
    p.add_argument("--esp", choices=["si","no","premium"], default="no"); p.add_argument("--edad", type=int, required=True); p.add_argument("--tsi", type=int, default=0); p.add_argument("--nota", default="")
    sub.add_parser("watch-list")
    p = sub.add_parser("watch-close"); p.add_argument("--id", required=True); p.add_argument("--precio", type=int, required=True); p.add_argument("--ganador", default=""); p.add_argument("--nuestro", type=int, default=0); p.add_argument("--nota", default="")
    p = sub.add_parser("comp-add")
    for a in ("perfil","precio","edad"): p.add_argument("--"+a, required=True)
    p.add_argument("--esp", choices=["si","no"], default="no"); p.add_argument("--tsi", default="0"); p.add_argument("--fuente", default="venta observada")
    sub.add_parser("resumen")
    a = ap.parse_args()

    if a.cmd == "valor":
        s, nota = valor(a.perfil, a.esp, a.edad); print(a.perfil, "esp="+a.esp, "edad≈%dd" % a.edad, "→", s, "|", nota)
    elif a.cmd == "tope":
        print(tope(a.perfil, a.esp, a.edad))
    elif a.cmd == "watch-add":
        rows = [r for r in read_watch() if r["player_id"] != a.id]
        t = tope(a.perfil, a.esp, a.edad) or {}
        rows.append({"player_id": a.id, "nombre": a.nombre, "perfil": a.perfil, "esp": a.esp, "edad_dias": a.edad, "tsi": a.tsi,
                     "cierre_ht": a.cierre, "valor_salida_p25": (t.get("ventas") or {}).get("p25", ""), "tope_ganga": t.get("tope_ganga", ""),
                     "estado": "seguimiento", "pujas_visitas": "", "nuestra_puja": "", "precio_final": "", "ganador": "", "nota": a.nota})
        rows.sort(key=lambda r: r["cierre_ht"]); write_watch(rows); print("añadido", a.nombre, "tope", t.get("tope_ganga"))
    elif a.cmd == "watch-list":
        for r in read_watch():
            if r["estado"] in ("seguimiento", "pujado"):
                print(f'{r["cierre_ht"]} | {r["nombre"]:<22} | {r["perfil"]:<7} esp={r["esp"]} {r["edad_dias"]}d TSI {r["tsi"]} | tope {r["tope_ganga"]} | {r["estado"]} {r["nota"]}')
    elif a.cmd == "watch-close":
        rows = read_watch()
        for r in rows:
            if r["player_id"] == a.id:
                r["precio_final"] = a.precio; r["ganador"] = a.ganador; r["nuestra_puja"] = a.nuestro or r["nuestra_puja"]
                r["estado"] = "GANADO" if "Satoshian" in a.ganador else "cerrado"; r["nota"] = (r["nota"] + " " + a.nota).strip()
                with open(COMPS, "a", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow([datetime.date.today().isoformat(), r["perfil"], r["esp"], r["edad_dias"], r["tsi"], a.precio, "watchlist " + r["nombre"]])
        write_watch(rows); print("cerrado", a.id)
    elif a.cmd == "comp-add":
        with open(COMPS, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([datetime.date.today().isoformat(), a.perfil, a.esp, a.edad, a.tsi, a.precio, a.fuente])
        print("ok")
    elif a.cmd == "resumen":
        rows = read_watch(); cerr = [r for r in rows if r["precio_final"]]
        gan = [r for r in cerr if r["estado"] == "GANADO"]
        bajo = [r for r in cerr if r["tope_ganga"] and int(r["precio_final"]) <= int(r["tope_ganga"])]
        print(f"seguidos {len(rows)} · cerrados {len(cerr)} · ganados {len(gan)} · cerraron ≤ nuestro tope {len(bajo)}")
        for r in cerr: print(f'  {r["nombre"]:<22} {r["perfil"]:<7} final {r["precio_final"]:>7} tope {r["tope_ganga"]:>6} {r["estado"]}')

if __name__ == "__main__":
    main()
