#!/usr/bin/env python3
"""Frescura de los datos: avisa qué archivos del repo llevan demasiado tiempo sin actualizarse.

Regla H-06 de docs/reglas.md. Se corre en el resumen diario y antes de proponer una compra o un listado.
Uso:  python3 tools/frescura.py          (lista todo; sale con código 1 si algo está vencido)
La "fecha" de cada archivo es la del último dato que contiene (columna de fecha), no la del commit.
"""
import csv, datetime, re, sys, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# archivo: (columna de fecha, días máximos, cuándo se actualiza)
ARCHIVOS = {
    "data/comparables.csv":      ("fecha", 4,  "cada lectura de Transfer Compare, cada compra y cada venta propia"),
    "data/ventas.csv":           ("fecha_venta", 14, "tabla de ventas por perfil de Transfer Compare (base histórica de precios)"),
    "data/medianas-perfil.csv":  ("fecha", 7,  "releer en Transfer Compare los perfiles que compramos y a los que llegan"),
    "data/mercado-subastas.csv": ("ultima_vez_ht", 1, "cada barrido"),
    "data/watchlist.csv":        (None, 1,  "cada barrido y cada cierre seguido"),
    "data/tesis.csv":            (None, 7,  "cada compra y cada venta"),
    "data/entrenamientos.csv":   ("fecha_entrenamiento", 6,  "cada viernes tras el entrenamiento"),
    "data/estimacion-juego.csv": ("fecha_lectura", 9999, "CONGELADO: la estimación del juego era de Supporter (venció 23-dic); se sustituye por sueldo.py/tsi.py"),
    "data/plantilla.csv":        (None, 6,  "cada viernes y tras cada compra, venta o despido"),
    "data/trafico.csv":          (None, 7,  "conectados leídos en la cabecera, al menos semanal"),
    "docs/precios.md":           (None, 14, "revisión quincenal del método y de las medianas citadas"),
}

def fecha_dato(ruta, col):
    if col is None:
        return None
    mejor = None
    with open(ruta, newline="") as f:
        for fila in csv.DictReader(f):
            m = re.match(r"(\d{4})-(\d{2})-(\d{2})", (fila.get(col) or ""))
            if m:
                d = datetime.date(*map(int, m.groups()))
                mejor = d if mejor is None or d > mejor else mejor
    return mejor

def fecha_commit(ruta):
    import subprocess
    s = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=short", "--", str(ruta)],
                       capture_output=True, text=True, cwd=RAIZ).stdout.strip()
    return datetime.date.fromisoformat(s) if s else None

def main():
    hoy = datetime.datetime.now(datetime.timezone.utc).date()
    vencidos = 0
    print(f"Frescura de datos al {hoy} (UTC)")
    for rel, (col, maxd, cuando) in ARCHIVOS.items():
        ruta = RAIZ / rel
        if not ruta.exists():
            print(f"  FALTA    {rel}"); vencidos += 1; continue
        d = fecha_dato(ruta, col) or fecha_commit(ruta)
        edad = (hoy - d).days if d else 999
        estado = "ok      " if edad <= maxd else "VENCIDO "
        vencidos += edad > maxd
        print(f"  {estado} {rel:28s} último dato {d} ({edad} d; máx {maxd}) — {cuando}")
    sys.exit(1 if vencidos else 0)

if __name__ == "__main__":
    main()
