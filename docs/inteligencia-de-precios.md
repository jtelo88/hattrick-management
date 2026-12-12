# Inteligencia de precios y caza de gangas (implementado 12-dic-2026)

Aprobado por Joan el 12-dic: "enfócate solo en los jugadores baratos… hacerle seguimiento hasta que termine, pujando hasta el precio que consideres conveniente, siempre buscando gangas… prepara e implementa el plan".

## Piezas
| Pieza | Qué hace |
|---|---|
| `data/comparables.csv` | Ventas reales (perfil, especialidad sí/no, edad, TSI, precio). Crece con cada cierre observado y cada Transfer Compare leído. |
| `tools/precios.py valor` | Cuánto se vende un perfil (misma especialidad y edad parecida). |
| `tools/precios.py tope` | Tope de ganga = 25 % del neto conservador (percentil 25) al subir de nivel, con máximo por perfil y un **tope duro de 35,700**. Cifra nunca redonda. |
| `data/watchlist.csv` + `watch-add/list/close` | Lista de seguimiento: jugador, cierre, tope, estado, precio final, ganador. Al cerrar, el precio entra solo a comparables. |
| `tools/precios.py resumen` | Cuántos seguimos, cuántos cerraron por debajo de nuestro tope, cuántos ganamos. |
| `data/auditoria-mercado.csv` | Barrido del 12-dic con topes "valor" (referencia). |

## Reglas del programa (pre-aprobadas; Claude ejecuta sin pedir permiso por nombre)
1. Filtro: 17 años, 20–60 días (≤65 si Defensa 7), Jugadas 7, con Pases 6–7 o Defensa 6–7; carácter no controversial ni nasty.
2. Tope por jugador = `precios.py tope` (hoy: Pases 7 → 33,700; Pases 6 → 19,700 / 21,700 con especialidad; Defensa 7 → 24,700; Defensa 6 → 11,700 / 13,700). **Nunca más de 35,700.** Por encima de eso se consulta a Joan por nombre.
3. Puja manual en los últimos ~8 minutos; se responde hasta el tope y no más. El autobid no se usa (queda libre).
4. Límites: máximo **2 comprados sin puesto de entrenamiento asignado**; caja ≥ 100,000; plantilla ≤ 30. Al llegar al límite se deja de pujar.
5. Cada compra: ficha de tesis el mismo día; entra al siguiente partido (100 % si es Pases 7 o el de mayor TSI; si no, 50 %, desplazando primero a MacDonald/Yangki).
6. Ventas: el que sube se lista ese día para cerrar en hora pico; si entra una compra y hace falta puesto o caja, se propone a Joan vender a uno que ya subió.
7. Informe diario a Joan: qué se siguió, qué se pujó, qué se ganó.

## Ciclo operativo
- **Barrido** (1–2 veces al día): búsqueda en el mercado con el filtro → fichas → `watch-add`.
- **Cierre** (un disparador ~10 min antes de cada cierre de la lista): leer pujas/visitas, pujar si el mínimo ≤ tope, vigilar hasta el final, `watch-close`, programar el siguiente cierre.
- **Viernes**: `data/entrenamientos.csv` + estimación del juego; ventas de los que suban.
- **Semanal**: `precios.py resumen` y revisión de topes con los cierres nuevos.

## Limitaciones conocidas
- Los topes se apoyan en pocas ventas por perfil (3–10); mejoran con cada cierre registrado.
- Si la sesión de Hattrick se cae o el panel del navegador está cerrado, no se puede pujar: se pierde ese cierre.
- Un disparador puede quedar esperando aprobación de la app si una acción la requiere.
