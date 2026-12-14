#!/usr/bin/env python3
"""Base de datos de mercado (medios de 17 años). Una fila por subasta en data/mercado-subastas.csv.

Procedimiento: docs/procedimiento-mercado.md. Uso:
  mercado.py ingest --visto "2026-12-13 21:10" --temporada 93 --semana 5 [--conectados N] < filas.json
      entrada = lista JSON o texto plano, una fila por línea, como la devuelve el script ROWS2 del navegador:
      id|nombre|edad_dias|tsi|sueldo|exp|lid|forma|res|po|de|ju|la|pa|an|bp|especialidad|cierre "MM-DD-YYYY HH:MM"|precio|postor
  mercado.py pendientes [--solo-clases]      subastas vencidas sin precio final
  mercado.py close --id ID --precio N --comprador "X" [--cierre "AAAA-MM-DD HH:MM"]
  mercado.py relistados                      jugadores con más de una subasta (compra → reventa)
  mercado.py resumen                         conteos y medianas por perfil / edad / especialidad
"""
import argparse, csv, json, os, statistics, sys
from datetime import datetime

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "mercado-subastas.csv")
CAMPOS = ["player_id", "nombre", "edad_dias", "tsi", "sueldo", "exp", "lid", "forma", "res",
          "porteria", "defensa", "jugadas", "lateral", "pases", "anotacion", "balon_parado",
          "especialidad", "cierre_ht", "dia_cierre", "hora_cierre", "precio_visto", "postor_visto",
          "primera_vez_ht", "ultima_vez_ht", "temporada", "semana", "conectados_visto",
          "precio_final", "comprador", "nota"]
DIAS = ["lun", "mar", "mie", "jue", "vie", "sab", "dom"]
PREMIUM = {"Powerful", "Technical"}


def leer():
    if not os.path.exists(BASE):
        return []
    return list(csv.DictReader(open(BASE, newline="")))


def guardar(rows):
    tmp = BASE + ".tmp"
    with open(tmp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, BASE)          # nunca deja el archivo a medias


def num(x):
    x = "".join(ch for ch in str(x) if ch.isdigit())
    return int(x) if x else 0


def clase(r):
    """Clase de compra según docs/procedimiento-mercado.md (A reventa, B entrenar, B- tardío, I solo info)."""
    e, pa, de, sp = num(r["edad_dias"]), num(r["pases"]), num(r["defensa"]), r["especialidad"]
    if num(r["jugadas"]) < 7 or max(pa, de) < 6:
        return "I"
    if e >= 63:
        return "I"
    if sp in PREMIUM or de >= 7 or (sp == "Head" and pa >= 7):
        return "A"
    return "B" if e <= 55 else "B-"


def cmd_ingest(a):
    txt = sys.stdin.read().strip()
    # Acepta una lista JSON o texto plano con una fila por línea (salida de ROWS2 unida con saltos de línea)
    filas = json.load(__import__("io").StringIO(txt)) if txt.startswith("[") else [l for l in txt.splitlines() if l.strip()]
    rows = leer()
    idx = {(r["player_id"], r["cierre_ht"]): r for r in rows}
    nuevos = act = 0
    for s in filas:
        p = s.split("|")
        if p[0] == "U" and len(p) >= 4:          # fila corta de R3: U|id|cierre|precio|postor (subasta ya conocida)
            try:
                cu = datetime.strptime(p[2].strip(), "%m-%d-%Y %H:%M").strftime("%Y-%m-%d %H:%M")
            except ValueError:
                continue
            r = idx.get((p[1], cu))
            if r:
                r["precio_visto"], r["postor_visto"], r["ultima_vez_ht"] = num(p[3]), (p[4] if len(p) > 4 else ""), a.visto
                act += 1
            continue
        if len(p) < 20:
            print("fila ignorada:", s[:60]); continue
        try:
            c = datetime.strptime(p[17].strip(), "%m-%d-%Y %H:%M")
        except ValueError:
            print("cierre ilegible:", s[:60]); continue
        cierre = c.strftime("%Y-%m-%d %H:%M")
        k = (p[0], cierre)
        d = {"player_id": p[0], "nombre": p[1], "edad_dias": num(p[2]), "tsi": num(p[3]), "sueldo": num(p[4]),
             "exp": p[5], "lid": p[6], "forma": p[7], "res": p[8], "porteria": p[9], "defensa": p[10],
             "jugadas": p[11], "lateral": p[12], "pases": p[13], "anotacion": p[14], "balon_parado": p[15],
             "especialidad": p[16], "cierre_ht": cierre, "dia_cierre": DIAS[c.weekday()], "hora_cierre": c.hour,
             "precio_visto": num(p[18]), "postor_visto": p[19], "ultima_vez_ht": a.visto,
             "temporada": a.temporada, "semana": a.semana, "conectados_visto": a.conectados or ""}
        if k in idx:
            r = idx[k]
            for campo in ("precio_visto", "postor_visto", "ultima_vez_ht", "conectados_visto"):
                r[campo] = d[campo]
            act += 1
        else:
            d.update({"primera_vez_ht": a.visto, "precio_final": "", "comprador": "", "nota": ""})
            rows.append(d); idx[k] = d; nuevos += 1
    guardar(rows)
    print(f"ingest: {nuevos} nuevas, {act} actualizadas, total {len(rows)}")


def cmd_pendientes(a):
    ahora = a.ahora or datetime.utcnow().strftime("%Y-%m-%d %H:%M")
    for r in sorted(leer(), key=lambda r: r["cierre_ht"]):
        if r["precio_final"] or r["cierre_ht"] > ahora:
            continue
        cl = clase(r)
        if a.solo_clases and cl == "I":
            continue
        if a.max_visto and num(r["precio_visto"]) > a.max_visto:
            continue
        print(f'{r["player_id"]} | {r["nombre"]:<16} | {cl:<2} | {r["cierre_ht"]} | visto {r["precio_visto"]}')


def cmd_close(a):
    rows = leer()
    cand = [r for r in rows if r["player_id"] == a.id and not r["precio_final"]
            and (not a.cierre or r["cierre_ht"] == a.cierre)]
    if not cand:
        print("sin subasta abierta para", a.id); return
    r = sorted(cand, key=lambda r: r["cierre_ht"])[0]
    r["precio_final"], r["comprador"] = a.precio, a.comprador or ""
    if a.nota:
        r["nota"] = (r["nota"] + " | " + a.nota).strip(" |")
    guardar(rows)
    print("cerrada", r["nombre"], r["cierre_ht"], a.precio)


def cmd_relistados(a):
    por = {}
    for r in leer():
        por.setdefault(r["player_id"], []).append(r)
    for pid, rs in por.items():
        if len(rs) < 2:
            continue
        rs.sort(key=lambda r: r["cierre_ht"])
        for x, y in zip(rs, rs[1:]):
            print(f'{x["nombre"]:<16} {x["cierre_ht"][:10]} {x["edad_dias"]}d TSI {x["tsi"]} PM{x["jugadas"]} '
                  f'→ {x["precio_final"] or "?"}  ||  {y["cierre_ht"][:10]} {y["edad_dias"]}d TSI {y["tsi"]} '
                  f'PM{y["jugadas"]} → {y["precio_final"] or "en venta"}')


def cmd_resumen(a):
    rows = leer()
    cer = [r for r in rows if r["precio_final"]]
    print(f"subastas: {len(rows)} | con precio final: {len(cer)}")
    g = {}
    for r in cer:
        sec = "P" if num(r["pases"]) >= num(r["defensa"]) else "D"
        niv = max(num(r["pases"]), num(r["defensa"]))
        e = num(r["edad_dias"])
        tramo = "0-19d" if e < 20 else "20-39d" if e < 40 else "40-55d" if e < 56 else "56-62d" if e < 63 else "63+d"
        esp = "premium" if r["especialidad"] in PREMIUM else "esp" if r["especialidad"] else "sin"
        g.setdefault((f'PM{r["jugadas"]}+{sec}{niv}', tramo, esp), []).append(num(r["precio_final"]))
    for k in sorted(g):
        v = sorted(g[k])
        print(f"{k[0]:<8} {k[1]:<7} {k[2]:<8} n={len(v):<3} min {v[0]:>8,} mediana {int(statistics.median(v)):>8,} max {v[-1]:>9,}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ingest"); p.add_argument("--visto", required=True); p.add_argument("--temporada", default="")
    p.add_argument("--semana", default=""); p.add_argument("--conectados", default=""); p.set_defaults(f=cmd_ingest)
    p = sub.add_parser("pendientes"); p.add_argument("--solo-clases", action="store_true")
    p.add_argument("--max-visto", type=int, default=0, help="omitir subastas cuyo último precio visto supere este valor")
    p.add_argument("--ahora", help="hora HT actual AAAA-MM-DD HH:MM (por defecto UTC)"); p.set_defaults(f=cmd_pendientes)
    p = sub.add_parser("close"); p.add_argument("--id", required=True); p.add_argument("--precio", required=True)
    p.add_argument("--comprador", default=""); p.add_argument("--cierre"); p.add_argument("--nota", default="")
    p.set_defaults(f=cmd_close)
    sub.add_parser("relistados").set_defaults(f=cmd_relistados)
    sub.add_parser("resumen").set_defaults(f=cmd_resumen)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
