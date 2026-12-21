# Guía de la web de Hattrick — qué se puede hacer y dónde

Levantada el 21-dic-2026 navegando el juego con la sesión de Joan. Todo es **[juego]** salvo donde se indique.
Las direcciones son relativas al host de la sesión (`https://wwwNN.hattrick.org`; el número cambia en cada inicio de sesión).
Scripts de lectura: `tools/navegador-scripts.md`. Reglas de navegación: `docs/operacion.md`.

## 1. Mapa rápido

| Necesito… | Página | Sección |
|---|---|---|
| Saber cuánto vale un jugador | Transfer Compare | §2 |
| Buscar jugadores en venta | `/World/Transfers/` | §3 |
| Ver precio final de una subasta ya cerrada | ficha → pestaña Transfers | §3 |
| Ver qué estoy pujando y vendiendo, y comisiones | `/Club/Transfers/` y `BidsOverview.aspx` | §4 |
| Historial de compras y ventas del club | `/Club/Transfers/transfersTeam.aspx` | §4 |
| Cuándo sube cada jugador | `/Club/Training/TeamEstimation.aspx` | §5 |
| Simular cambios de entrenamiento | `/Club/Training/Planner.aspx` | §5 |
| Alinear | `/Club/Matches/MatchOrder/Simple.aspx?MatchID=…` | §6 |
| Estadísticas de mercado por país y TSI | `/World/Stats/Hub.aspx` → World → Transfers | §7 |
| Cantera | `/Club/Youth/`, `YouthPlayers.aspx` | §9 |

## 2. Transfer Compare — el historial de ventas comparables

**Es la herramienta para poner precio.** El manual la recomienda tanto para comprar como para vender. [oficial]

- **Acceso:** ficha del jugador → enlace "Transfer Compare", o directo:
  `/Club/Transfers/TransferCompare.aspx?playerId=ID&browseIds=`
  Funciona con cualquier jugador, propio o ajeno, esté o no en venta.
- **Qué muestra:** las 10 últimas ventas de jugadores con las mismas habilidades visibles: edad (años y días), TSI, forma, especialidad, fecha y precio. Debajo, media y mediana, y los criterios de búsqueda que usó. "Show more transfers" amplía la lista.
- **Cómo agrupa:** misma edad en años; dos tramos de días (**≤24 días** y **≥25 días**); habilidad principal exacta; secundarias por rango (por ejemplo "Winger between weak and passable").
- **"Estimated Value" de la ficha = la media de esta tabla.** Se infla con uno o dos cierres altos. **Usar la mediana.**
- **Lectura con script:** abrir la página y ejecutar `TC` (devuelve nombre, media, mediana, filas `edad/TSI/fecha/precio` y criterios).
- **Registro:** cada lectura va a `data/medianas-perfil.csv` (una fila por perfil y fecha) para ver la tendencia.

Límites: solo 10 ventas; mezcla edades de 25 a 111 días; no distingue hora ni día de cierre; el rango suele ir de 3,000 a 400,000 en el mismo perfil. Cómo corregir por edad y hora: `docs/precios.md`.

## 3. Mercado de traspasos

- **Búsqueda:** `/World/Transfers/`. Filtros: edad en años y días (mín. y máx.), hasta cuatro habilidades con mínimo y máximo, TSI, puja máxima, especialidad. Resultados ordenados por cierre, 25 por página, máximo 4 páginas (100). Scripts `SR` (lanza la búsqueda) y `ROWS2`/`RN` (leen la tabla).
- **Ficha del jugador:** `/Club/Players/Player.aspx?playerId=ID`. Carácter, dueño y desde cuándo, cierre, precio de salida, pujas, visitas y hotlists, mejor puja. Scripts `PG` (resumen) y `ST` (estado de la subasta).
- **Historial de traspasos del jugador:** botón "Transfers" de la ficha (`btnViewTransferHistory`). Da fecha, vendedor, comprador, TSI, edad y precio de cada venta. Scripts `CL` + `TH`. Así leemos el precio final de las subastas que seguimos.
- **Pujar:** campo `txtBid` y botón `btnBid` en la ficha. Script `BID` (respeta `window.__TOPE` y nunca puja decenas de mil redondas).
- **Vender:** `lnkSell` → `ucOwnerActions_txtPrice` → `btnSell`. Existe "Schedule Sale" (venta programada; sin probar).
- **Reglas del mercado [oficial, manual de traspasos]:**
  - La subasta dura 3 días exactos. Una puja en los últimos 3 minutos extiende el cierre 3 minutos.
  - Subida mínima: 1,000 o 2 %, lo que sea mayor.
  - Listar cuesta 1,000 y no se devuelve. Se puede cancelar en los primeros 10 minutos si no hay pujas.
  - **Para listar a un jugador tiene que haber jugado al menos un partido con nosotros, y no se puede listar más veces que partidos haya jugado.** Exentos: juveniles ascendidos y los que ya estaban al tomar el club.
  - Comisiones: agente según antigüedad en el club, 2 % club de origen, 3 % club anterior. Con 14 días retenemos 87.45 %; llega a 93 % a las 16 semanas.
  - Deuda máxima por pujas más sueldos: 200,000.
  - Autobid: una puja máxima activa a la vez; los demás solo ven la puja actual.
  - Plantilla máxima: 50.
  - "Gold bars" (porteros y futuros entrenadores que no juegan): la directiva retiene parte de la venta. No nos afecta con medios.

## 4. Nuestro lado del mercado

- `/Club/Transfers/` — pujas activas y jugadores propios en venta.
- `/Club/Transfers/BidsOverview.aspx` — detalle de comisiones de cada venta en curso (agente, club de origen, club anterior) y saldo neto. Sirve para leer el porcentaje exacto que retendremos.
- `/Club/Transfers/transfersTeam.aspx` — informe de actividad: todas las compras y ventas, por temporada, con totales. Al 21-dic: 21 traspasos, 275,060 en compras, 63,240 en ventas.
- `/Club/Finances/` — caja disponible e informe semanal.

## 5. Entrenamiento

- `/Club/Training/Training.aspx` — tipo, intensidad, parte de resistencia; pestañas "Current training" y "Completed reports".
- `/Club/Training/TeamEstimation.aspx?teamId=3524617&trainingType=8` — semanas estimadas hasta la próxima subida de cada jugador (peor caso). Es la base de nuestras proyecciones.
- `/Club/Training/Planner.aspx?teamId=3524617` — planificador a 16 semanas: se marca por jugador entrenamiento completo o parcial y muestra la evolución estimada. Sirve para comparar un puesto del 100 % contra uno del 50 % antes de comprar.
- `/Club/Training/Summary.aspx?teamId=3524617` — resumen por temporada (tipo, porcentaje, intensidad, semanas).
- Estadísticas de entrenamiento del mundo: `/World/Stats/Hub.aspx` → World → Training.

## 6. Partidos y alineaciones

- `/Club/Matches/` — calendario. Juveniles: `/Club/Matches/?TeamID=3524617&YouthTeamID=3296580`.
- Órdenes: `/Club/Matches/MatchOrder/Simple.aspx?MatchID=…&SourceSystem=Hattrick&teamId=3524617` (juvenil: `SourceSystem=Youth&youthTeamId=3296580`). Vista simple con un `select` por puesto (`ddlKeeper`, `ddlLeftMidfielder`, `ddlTactics`…). Esperar ~7 s a que cargue, asignar por texto de opción con evento `change`, pulsar "Send Orders" por coordenadas y verificar "Orders have been saved."
- `/Club/Challenges/` — reservar amistosos (el automático es función de Supporter).

## 7. Estadísticas (`/World/Stats/Hub.aspx`)

Pestañas: equipo propio, cantera, **World** y Community. En World: Teams, Players, Regions, Stadium, **Transfers**, **Training**, Cups, Trials.

- **World → Transfers:** comprador más activo, mayor gasto, "por liga, último mes" y "por mes, esta liga", con filtro por tramo de TSI (0–500 … 32,000–64,000). Da precio medio, TSI medio, **precio por punto de TSI** y número de traspasos. Lectura del 21-dic, todos los tramos: EE.UU. 1,680 traspasos al mes, 21.09 por punto de TSI; Italia 20,664 traspasos.
- Uso para nosotros: referencia gruesa del mercado y de dónde hay más compradores. No sustituye a Transfer Compare porque no separa por habilidad ni edad.

## 8. Supporter — qué tenemos y qué puede cambiar

- La cuenta tiene **Supporter Gold hasta el 23-dic-2026**.
- Niveles: Silver, Gold, Platinum, Diamond. Entre las funciones anunciadas: informe detallado de entrenamiento y archivo, reserva automática de amistosos, análisis previo de rival, estadísticas y gráficas, "Transfer Assistance Tools", "Training Tools", marcadores, recordatorios y notas.
- **[incierto]** No está verificado cuáles de las páginas que usamos dependen de Supporter. Candidatas a perderse: estadísticas (§7), planificador y estimación de entrenamiento (§5), marcadores, y quizá el botón de revelar en cantera. Transfer Compare figura en el manual general, así que debería seguir. **Comprobar el 24-dic** página por página y anotar aquí el resultado.
- Renovar es una compra con dinero real: la decide y la hace Joan.

## 9. Cantera

- `/Club/Youth/?YouthTeamID=3296580` — resumen, scouts ("Call scouts" una vez por semana; "Recruit to youth team" o "Decline all prospects").
- `/Club/Players/YouthPlayers.aspx?YouthTeamID=3296580` — plantilla con niveles actual/potencial revelados; botón "Reveal" (`btnUnlockAllSkills`).
- `/Club/Training/YouthTraining.aspx?YouthTeamID=3296580` — entrenamiento principal y secundario.
- Detalle y plan: `docs/cantera-optimizacion.md` y `docs/cantera-plantilla.md`.

## 10. Utilidades de la cuenta

- `/MyHattrick/Reminders/` — recordatorios con fecha y hora, por correo, HT-mail o notificación móvil. Posible respaldo para cierres importantes.
- `/MyHattrick/Bookmarks/` — marcadores de jugadores y equipos (hoy vacío). Alternativa nativa a nuestra watchlist; no la usamos porque no guarda topes.
- `/MyHattrick/Notes/` — notas libres.
- `/MyHattrick/Inbox/` — buzón. **No abrir sin que Joan lo pida.**
- `/Community/CHPP/` — catálogo de herramientas externas aprobadas: ver `docs/herramientas-externas.md`.
- Manual: `/Help/Rules/`. Reglas de la casa: `/Help/Rules/HouseRules.aspx`.

## 11. Pendiente de explorar

- "Show more transfers" en Transfer Compare (cuántas ventas llega a mostrar).
- "Schedule Sale": si permite fijar la hora de listado sin estar conectados.
- Pestaña "Completed reports" de entrenamiento (detalle por jugador).
- Qué desaparece al vencer Supporter (§8).
