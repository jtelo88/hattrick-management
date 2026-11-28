# Base de datos de precios de transferencias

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
