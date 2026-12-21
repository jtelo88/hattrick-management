# Procedimiento estándar de mercado — medios de 17 años
Aprobado por Joan el 13-dic-2026 (opción 2, versión ligera). Es el ÚNICO procedimiento vigente para datos de mercado, pujas y compra-venta. Sustituye a docs/historico/base-de-precios.md y a docs/historico/plan-pujas-baratas.md; los topes siguen saliendo de `tools/precios.py` (docs/historico/inteligencia-de-precios.md) y las clases de docs/historico/estrategia-subvalorados.md.

> **Herramientas obligatorias** (`docs/reglas.md` §10): todo candidato nuevo pasa por `tools/tsi.py`, `tools/proyeccion.py scout` y `tools/puestos.py --con` antes de proponer su tope.
> Antes de fijar un tope o un precio de venta: mediana de Transfer Compare del día (`docs/precios.md`). Límite de plantilla y topes del momento: `pendientes.md`.

## Límites que no se tocan
- Volumen: SIN tope diario desde el 18-dic (Hattrick autorizó la navegación por correo a Joan, con la condición de usar navegador con pantalla, no headless; ver docs/operacion.md). Antes: ~45 páginas al día. Navegación normal, una página a la vez, sin fetch dentro de la página, sin saltar Cloudflare, sin técnicas para disfrazar la automatización.
- Reglas de la casa (docs/operacion.md): la automatización está prohibida salvo autorización; borrador del mensaje de autorización entregado a Joan el 13-dic (lo envía él). Si Hattrick dice que no, todo esto se detiene.
- Solo medio campo: 17 años con Jugadas 7–8.
- Menores de 17 días: ENTRAN al programa con el tope normal de su perfil (aprobado por Joan el 18-dic).
- Clases de compra vigentes desde el 19-dic: docs/clases-de-compra-2026-12-19.md (J joven, M edad media 41–55 d, T TSI alto 41–72 d, V viejo normal). Los topes de M, T y V salen de esa tabla y se escriben a mano en data/watchlist.csv (la herramienta aún aplica la regla de edad antigua).
- Programa de compras: tope de la herramienta, tope duro 35,700, máximo 2 comprados sin puesto, caja ≥100,000, plantilla ≤30, carácter limpio (ni controversial ni nasty).

## 1. Barrido (3 al día, cada ~8 h: ~04:00, ~12:00 y ~20:00 UTC)
Motivo: la búsqueda devuelve como máximo 75 resultados ordenados por cierre, que cubren solo 16–20 h de subastas (medido el 13-dic); con 2 barridos se escaparían cierres.
1. tabs_context → host actual y pestaña de fondo. Si los scripts no están en sessionStorage, recrearlos desde tools/navegador-scripts.md.
2. Leer temporada y semana (página de la serie) y conectados.
3. Búsqueda A: 17 años, 0–111 días, Jugadas 7–8, Pases 6–8. Búsqueda B: igual con Defensa 6–8. Sin TSI mínimo ni precio máximo. Leer las páginas de resultados (máx. 3 por búsqueda) con ROWS2.
4. `python3 tools/mercado.py ingest --visto "AAAA-MM-DD HH:MM" --temporada N --semana N --conectados N < filas.json` (una vez por página o con todas las filas juntas).
5. Candidatos nuevos de clase A/B/B- (los marca `mercado.py pendientes`/la columna de clase): abrir ficha SOLO de los que cierren en las próximas 36 h y cuyo precio visto ≤ tope → carácter → `precios.py watch-add` o descartar.
6. commit + push.

## 2. Cierres (una vez al día, en el barrido de la tarde)
1. `python3 tools/mercado.py pendientes --solo-clases --max-visto 60000 --ahora "HORA HT"` → subastas vencidas de clase A/B/B- sin precio final y con último precio visto ≤ 60,000 (las de salida inflada casi nunca se venden y no se abren).
2. Para cada una (máx. 10 por día, las más recientes primero): ficha → CL → TH → `mercado.py close --id … --precio … --comprador …`.
3. Las de clase I (solo información) NO se abren: su precio queda como "precio visto" del último barrido. Dos veces por semana, Transfer Compare de los perfiles principales para completar.
4. Las de la watchlist: además `precios.py watch-close`.

## 3. Relistados y vendidos (viernes, después del entrenamiento)
- `python3 tools/mercado.py relistados` → jugadores que reaparecieron (compra → reventa, días, cambio de TSI y niveles, precios). No cuesta páginas.
- Visitar la ficha pública (TSI, forma, dueño) de hasta 15 vendidos de clase A/B con menos de 60 días al venderse; anotar en la nota de su fila.

## 4. Pujas (sin cambios)
Solo 10–20 minutos antes del cierre, por la tarea "Caza de gangas: cierre de subasta", con el tope de data/watchlist.csv. Puja mínima; no se persigue por encima del tope.

## 5. Compra-venta sin entrenar (piloto)
- Qué entra: clase A comprada por debajo del percentil 25 de su perfil.
- Punto de equilibrio: (compra + 1,000) / 0.85.
- CUÁNDO LISTAR (regla de Joan, 13-dic): la subasta dura 72 h exactas, así que la hora de listado ES la hora de cierre. No se lista al comprar: se espera a la siguiente ventana de tráfico alto y se lista ahí.
  - Ventana: 19:00–22:00 HT (13:00–16:00 Florida). Tráfico medido: 11,000–13,500 conectados en esa franja contra 2,000–3,000 entre 02:00 y 06:00 HT (data/trafico.csv, 40 muestras: muestra chica).
  - Día de cierre: todavía sin datos suficientes para preferir uno; la base lo medirá. Evitar que cierre de madrugada o por la mañana HT.
- Salida: 1,000 en las dos primeras ventas y punto de equilibrio en la tercera, para comparar.
- Piloto: 3 operaciones de hasta 20,000 cada una, 60,000 en total. Si tras 5 operaciones el neto es negativo, se detiene. Ningún jugador en reventa más allá de 90 días de edad.
- Cada operación: fila en docs/tesis-de-compras.md con compra, venta, neto y horas de cierre de ambas.

## 6. Reporte
- Diario (barrido de la tarde): cierres del día contra nuestro tope, compras, caja, nuevos en seguimiento, próximos cierres.
- Semanal (viernes): `mercado.py resumen` + relistados + propuesta de cambios de tope. Los topes solo cambian con datos (n ≥ 5 por casilla) y se anota en docs/aprendizajes.md.

## Notas de la primera carga (13-dic, temporada 96, semana 5)
- La columna de precio de la búsqueda muestra la puja actual o, si no hay pujas, el precio de salida: muchos listan con salidas de 300,000–2,500,000 que no se venden. El dato fiable es el precio final.
- Los resultados se pasan al repo copiando las filas (ROWS2 unido con saltos de línea) a un archivo y `mercado.py ingest < archivo`.

## Archivos
- data/mercado-subastas.csv — base: una fila por subasta (habilidades completas, cierre, precio final).
- data/watchlist.csv — subastas en las que vamos a pujar. data/comparables.csv — ventas para topes.
- data/trafico.csv — conectados por hora. tools/navegador-scripts.md — scripts del navegador.
