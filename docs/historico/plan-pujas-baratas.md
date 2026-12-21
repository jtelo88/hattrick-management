# Plan de pujas baratas ("muchas pujas pequeñas") y auditoría de mercado

> **SUSTITUIDO el 13-dic-2026 por docs/procedimiento-mercado.md.** Se conserva como histórico.

Propuesto el 12-dic-2026 a partir de `docs/historico/revision-2026-12-12.md`. **Pendiente de aprobación de Joan** (las compras siguen en pausa hasta su sí).

## Idea
Pujar poco por todo jugador que cumpla nuestro perfil. Si nos superan, no importa; si ganamos, compramos barato algo que al subir vale 60,000–170,000. Evidencia propia: Petri (1,000 → PM8, ~120,000), Ferrán (11,000 → +43,196), Lang y Cociorvă (11,000 y 1,000, en curso).

## Lo que limita la idea (y cómo se resuelve)
1. **Solo hay 10 puestos de entrenamiento** (6 al 100 %, 4 al 50 %). Un jugador barato sin puesto no sube y no vale nada. → Tope de inventario.
2. **Solo hay un autobid.** → Las pujas baratas son manuales por el precio de salida (sin perseguir); el autobid se reserva para el mejor candidato del día.
3. **Cada jugador cuesta sueldo (350–550/sem) y listar cuesta 1,000.** → Lo que no entre en un puesto en 2 semanas se despide.

## Filtro (todos obligatorios)
- 17 años y **≤ 60 días** (≤ 65 si es Defensa 7); Jugadas 7 (no PM6).
- Secundaria: **Pases 6–7** (prioridad), Defensa 7, o Defensa 6.
- TSI alto para el perfil: PM7+P6 ≥ 1,300 · PM7+P7 ≥ 1,700 · PM7+D6 ≥ 1,200 · PM7+D7 ≥ 1,700.
- Carácter que no sea controversial ni nasty. Especialidad: suma (tope × 1.5).
- Estimación del juego: edad + semanas × 7 < 100 días.

## Cuánto pujar (tope "barato" por perfil, sin especialidad)
| Perfil | Vale al subir (sin especialidad) | Puja manual de apertura | Tope del autobid del día |
|---|---|---|---|
| PM7 + Pases 7 | ≥ 167,000 | precio de salida, hasta 5,000 | 43,700 |
| PM7 + Pases 6 | ~120,000 | precio de salida, hasta 5,000 | 23,700 |
| PM7 + Defensa 7 | 153,000–300,000 | precio de salida, hasta 5,000 | 31,700 |
| PM7 + Defensa 6 | 63,000–100,000 | precio de salida, hasta 2,000 | 11,700 |
Nunca cifras redondas. Si nos superan en una puja manual: no se persigue.

## Límites del programa
- Inventario: como máximo **2 jugadores comprados sin puesto de entrenamiento asignado**. Con 2 en espera se deja de pujar.
- Exposición: suma de pujas abiertas ≤ 40,000. Caja nunca por debajo de 100,000.
- Plantilla ≤ 30.
- Para abrir sitio: sacar a Yangki y MacDonald del entrenamiento (ya decidido) y despedirlos con sí de Joan → quedan 1–2 puestos del 50 % libres.

## Qué se hace con lo ganado
1. Hay puesto libre → entrena (50 % primero; sube al 100 % cuando se venda uno del carril rápido).
2. No hay puesto → si las ventas del mismo perfil/especialidad son ≥ 3× lo pagado + 2,000, se relista para cerrar en hora pico (reventa directa); si no, espera máx. 2 semanas y, sin puesto, se despide (pérdida ≤ lo pagado).
3. Ficha de tesis el mismo día.

## Economía esperada [inferencia]
Historial: ~8 pujas de 1,000 → ~8,000 gastados → 1 acierto grande (Petri ~+100,000) y 1 en curso. Si 1 de cada 6–8 pujas ganadas acierta, cada 10,000 gastados devuelve 60,000–120,000. El riesgo real no es el dinero sino llenar la plantilla de jugadores sin puesto.

## Aprobación propuesta
Joan aprueba el **programa** (filtro + topes + límites) y Claude ejecuta sin pedir permiso por cada nombre, informando cada día qué pujó y qué ganó. Cualquier puja por encima de los topes de la tabla se consulta por nombre.

## Auditoría de mercado (sin comprar)
Durante los próximos días, un barrido diario: se anotan en `data/auditoria-mercado.csv` los 3–5 mejores candidatos, lo que pagaría (tope barato y tope "valor"), y después el precio de cierre real. A la semana se evalúa: cuántos habríamos ganado con cada tope y qué tan buen negocio eran.

## Ajuste 12-dic: cómo cazar gangas (a partir de A28–A30)
1. **Red ancha:** barrido diario de TODOS los PM7 de 17 años (20–60 d) con Pases 6–7 o Defensa 6–7 que cierran en las próximas 24 h.
2. **Señal de abandono a 30 min del cierre:** ≤1 puja, ≤5 visitas, 0 hotlists, precio ≤5,000.
3. **Pujar tarde y una vez:** puja manual en los últimos 5–10 minutos por el mínimo; si responden, como máximo dos subidas hasta el tope barato del perfil; sin guerra.
4. **Volumen:** 10–15 intentos por semana para ganar 2–4.
5. **Los "caros con valor"** (Pases 7, especialidad) van aparte, con tope alto y uno a la vez.
6. **Salida:** vender el día que sube en hora pico; lo que no suba, vender antes de los 90 días.
