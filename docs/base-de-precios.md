# Base de datos de precios de transferencias

> **SUSTITUIDO el 13-dic-2026 por docs/procedimiento-mercado.md.** Se conserva como histórico.

Objetivo: saber cuándo un jugador está caro o barato antes de pujar, y a cuánto se revende ya entrenado.

## Archivos
- `data/ventas.csv` — ventas **cerradas** (precio final real). Fuente: herramienta Transfer Compare del juego (10 últimas ventas por perfil). Una fila por venta.
- `data/subastas-seguidas.csv` — subastas que vimos abiertas (nuestras y de referencia). Se completa `precio_final` y `ganador` cuando cierran; así medimos cuánto sube el precio entre "X horas antes" y el cierre.

## Cómo se alimenta
1. En cada revisión: abrir las subastas seguidas ya cerradas (pestaña Transfers del jugador) y anotar precio final.
2. Por cada perfil que nos interese comprar o vender: leer Transfer Compare y añadir las ventas nuevas (clave: player_id + fecha).
3. Perfiles a cubrir: 17a PM7 (D5/D6/D7, con y sin pases), 17a W7; 18a y 19a PM9/PM10/PM11 (mono, +D, +P); extremos equivalentes.

## Reglas de lectura (provisionales, 26-nov, n=10 por perfil)
- Precio depende de: nivel visible, TSI (subnivel oculto), días de edad, especialidad, secundarias. Posible factor no visible: nacionalidad (selecciones Sub-21) — sin verificar.
- "Barato" = por debajo del percentil 25 de su perfil con TSI igual o mayor a la mediana. "Caro" = por encima de la mediana con TSI menor.
- El precio a varias horas del cierre NO es el precio final: registrar ambos para calcular el multiplicador.

## Aporte en el campo
Antes de pujar, calcular el aporte del candidato con `tools/aporte.py` (ver `docs/referencia/04-contribucion-por-puesto.md`) y compararlo con el de los aprendices actuales: un jugador se compra si mejora una línea o si su perfil se revende mejor, no solo por precio.

## Limitaciones
- Transfer Compare solo da 10 ventas y agrupa con criterios propios; la muestra es chica y los rangos anchos.
- Sin acceso CHPP, la carga es manual por navegador.

## Escalera con pases como secundaria (28-nov-2026) [juego, Transfer Compare]

17 años con ≥ 25 días, 10 ventas por perfil:

| Perfil | Mediana | Rango | Sin especialidad |
|---|---|---|---|
| PM6 + P6 | 13,000 | 1,000–96,900 | 1,000 · 25,000 |
| PM7 + P6 | 63,503 | 4,000–419,000 | 4,000 · 5,000 · 23,000 · 102,005 |
| PM8 + P6 | 246,000 | 99,000–650,000 | 128,000 · 180,000 |

Comparación con defensa: PM7+D6 mediana 4,000; PM8+D6 mediana 102,990. **Pases 6 vale mucho más que defensa 6 en un jugador de jugadas.** Los de más de 100 días y sin especialidad caen a 4,000–5,000.

## Precios finales reales de subastas seguidas (27–28 nov 2026) [juego, historial de cada jugador]

| Jugador | Perfil | Edad | TSI | Precio final | ¿Pujamos? |
|---|---|---|---|---|---|
| Barbui | PM7 D5 | 78 d | 1,320 | 1,000 | no (controversial) |
| Grezar | PM7 D5 P5 W5 SC5 | 67 d | 2,010 | 2,000 | no (controversial) |
| Yashnov | PM6 P6 D5 | 27 d | 830 | 2,000 | no |
| Granath | PM7 D6, Powerful | 68 d | 1,040 | 3,000 | no (controversial) |
| Sturzenegger | PM7 D6 | 53 d | 1,140 | 4,000 | no (controversial) |
| Umfahrer | PM7 D6, Powerful | 72 d | 1,050 | 4,000 | sí, no defendido |
| Emonts | PM6 P7 W6 | 62 d | 2,070 | 5,000 | no |
| Sinkić | PM6 P6 D5 | 35 d | 1,460 | 7,000 | no (controversial) |
| Witt | PM6 P6, Technical | 30 d | 880 | 7,000 | no |
| Heinen | PM6 P7 | 53 d | 1,570 | 11,000 | no |
| Leisibach | PM7 D5, Unpredictable | 3 d | 660 | 15,000 | sí |
| Bakkan | PM6 P7 | 26 d | 1,310 | 16,000 | no |
| Vähäsoini | PM6 P6 D5 | 39 d | 1,360 | 22,000 | no |
| Stanke | PM7 D6 | 2 d | 800 | 29,000 | sí, tope 16,500 |
| Sinkovits | PM6 D7 | 60 d | 3,100 | 30,000 | sí, tope 21,000 |
| van Turenhout | PM6 P6 D5 | 30 d | 1,290 | ≥ 30,000 | sí, tope 30,000 |
| Kaplun | PM6 P7 D5 W5 SC5 | 67 d | 3,290 | 34,000 | no |

Lectura: el precio lo decide cuántos pujan, no el perfil. Perfiles casi iguales cerraron entre 2,000 y 30,000 el mismo día. Con tope de 35,000 habríamos ganado todos los de esta tabla salvo quizá van Turenhout.

## Transfer Compare 1-dic-2026 19:55 HT (17 años, ≥25 días; 10 ventas por perfil)

| Perfil | Como PM7: mediana | Como PM8: mediana | PM8 sin especialidad (mediana aprox.) | Ventas PM8 (días/TSI/especialidad/precio) |
|---|---|---|---|---|
| + D7 | 142,500 | 280,000 | 254,000 | 95/2640/Unp/112,200 · 104/3450/Pow/350,000 · 77/2370/-/235,000 · 44/3150/Quick/1,190,000 · 109/4480/Unp/357,000 · 73/2420/-/153,000 · 36/3350/-/462,060 · 87/2230/-/260,000 · 84/2230/-/300,000 · 62/2180/-/248,000 |
| + P6 | 19,000 | 189,500 | 179,000 | 93/2090/Tech/46,000 · 42/1780/-/107,000 · 44/1980/-/204,000 · 52/2130/Head/249,900 · 59/1650/Tech/200,000 · 95/2360/-/200,000 · 51/1730/-/247,500 · 67/2410/-/179,000 · 72/2490/-/100,000 · 67/2300/-/111,000 |
| + D6 | 4,500 | 99,500 | 73,500 | 66/2130/Res/164,000 · 91/2350/Head/94,000 · 41/1760/Pow/300,000 · 79/1670/Tech/510,000 · 79/2340/-/77,000 · 93/2580/-/69,000 · 104/2120/-/70,000 · 73/1560/Quick/25,000 · 93/2400/-/105,000 · 62/2570/Pow/333,000 |
| + D6 + W5–6 | ~4,500 | 102,510 | 100,000 | incluye una de 2,162,400 (26 d, Quick) |
| + D5 | 1,750 | 67,500 | 60,000 | 13,000–225,000 |
| + P5 + SC4–6 | 5,500 | 59,000 | 46,000 | 16,000–326,000 |
| + D5 + P5 | 7,003 | sin muestra | — | — |

Regla de precio máximo de compra (1-dic): 100% → hasta ~35–40% de la reventa PM8 sin especialidad; 50% → hasta ~15–20% (doble de semanas, más riesgo de edad).

## PM8 vs PM9 con pases 6 (4-dic-2026) [juego, Transfer Compare, 10 ventas]
| Perfil | Ventas | Mediana |
|---|---|---|
| PM8+P6(+Sc4-6) 17a ≥25d (perfil Mascort) | 100,000 · 157,000 · 225,420 · 209,000 · 43,000 · 179,000 · 420,000 · 100,000 · 111,000 · 195,000 | 168,000 |
| PM9+P6(+Sc) 17a ≥25d | 350,000 · 387,000 · 500,000 · 1,372,000 · 350,000 · 255,000 · 430,440 · 693,600 · 400,000 · 292,740 | 393,500 |
| PM9+P6 17a ≥25d (sin Sc) | 209,000 – 693,600 | 368,500 |
| PM9+P6 18a | 26,000 – 146,000 | 66,000 |
| PM7+P6 ≤24d (4-dic) | 51,000 · 44,000 · 126,000 · 6,000 · 81,000 · 64,260 · 234,600 · 56,100 · 8,000 · 14,000 | 53,550 |
| PM7+P6+W6 ≤24d | 50,000 – 1,020,000 | 428,000 |
| PM7+P6+D5 ≤24d | 8,000 – 316,000 | 192,300 |

Lectura: el salto PM8→PM9 con 17 años vale ~+225,000; al cumplir 18 el mismo PM9 cae a ~66,000. Vender siempre antes de ~17a100d.

## PM7 vs PM8 con pases 7–8, 17 años ≥25 días (7-dic-2026) [juego, Transfer Compare, 10 ventas]
| Perfil | Ventas (edad/TSI/fecha/precio) | Mediana |
|---|---|---|
| PM7+P7 simple | 125,000 · 5,000 · 3,000 · 39,000 · 75,000 · 40,000 · 128,520 · 25,000 · 4,000 · 267,000 | 39,500 |
| PM7+P8 (+D/W) | 60,000 · 555,000 · 99,000 · 275,000 · 76,000 · 250,000 · 420,000 · 89,000 · 87,000 · 199,000 | 149,000 |
| PM7+P9 | 132,000 – 1,008,000 | 357,240 |
| **PM8+P7 simple** | 59d 745,000 · 44d 300,000 · 111d 495,000 · 80d 320,000 · 73d 225,000 · 107d 167,280 · 55d 743,000 · 83d 169,000 · 68d 185,000 · 28d 306,000 | **303,000** |
| PM8+P7–9 | igual, más 111d 399,000 | 310,000 |
| PM7+P6 (+Sc) ≥25d | 27,000 · 32,000 · 38,000 · 255,000 · 11,000 · 40,000 · 20,000 · 42,000 · 28,000 · 100,000 | 35,000 |
| PM8+P6 (+Sc) ≥25d (4-dic) | 43,000 – 420,000 | 168,000 |

Lectura: el escalón PM7→PM8 con pases 7 vale ~260,000 (39,500 → 303,000) y se paga incluso con 107–111 días de edad (167,280–495,000). Es el mejor margen visto. Con pases 6 el escalón vale ~130,000.
Venta propia: Ferrán PM8+D6 Technical 17a70d → 63,240 (6-dic; mediana del perfil 99,500).
