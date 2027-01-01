# Pendientes — estado vivo

> Reescrito el lun 21-dic-2026 06:30 HT. Lo anterior al 20-dic está en `docs/historico/pendientes-2026-12-07_a_2026-12-19.md`.
> Este archivo manda sobre cualquier tarea programada con texto viejo. Las reglas permanentes viven en `docs/reglas.md`; aquí solo va el estado y lo decidido en los últimos días.

## Estado al lun 21-dic 06:30 HT [juego]
- Temporada 96, semana 7. Caja 222,071. Plantilla 29. Host www86; pestaña de fondo `tab-1` (la activa `seed` es de Joan).
- **Supporter Gold vence el 23-dic-2026.** Ver `docs/guia-web-hattrick.md` §8: qué podríamos perder. Renovar es decisión y compra de Joan.
- En venta: Cociorvă (cierra mar 22-dic 19:51 HT, salida 1,000). Petri se lista mié 23-dic 20:30 HT (aprobado; sin volver a preguntar).
- Evento del secretario "Pick a new winger": recomendado Bowen (17a27d, lateral 6); lo firma Joan. Si entra, plantilla 30 y NO se puede listar hasta que juegue un partido.

## Decisiones vigentes de Joan
| Fecha | Decisión |
|---|---|
| 20-dic | Plan puestos del 50 %: máximo 2 compras entre Laurent, Maier, Rochhausen, Bodos y Hatim; el primero toma el puesto de MacDonald, el segundo el de Yangki. Vender o despedir a esos dos lo decide Joan después. |
| 20-dic | Plantilla hasta 32 hasta el sáb 26-dic; luego vuelve a 30. Caja ≥100,000 tras cada puja. |
| 21-dic | Topes: Laurent 42,700 · Maier 40,400 · Rochhausen 40,400 · Bodos 42,700 · Hatim 42,700 · Malezieux 49,700 (reventa). Manda la columna `tope_ganga` de `data/watchlist.csv`. |
| 21-dic | Usar Transfer Compare (mediana) antes de proponer cualquier tope o precio de venta. Documentar y ordenar el repo. |
| 19-dic | Petri: listar sin esperar aprobación a la hora acordada. Reventas no juegan ni entrenan. |

## Próximos cierres (HT = Florida + 6 h)
| Cierre HT | Jugador | Tope | Tipo |
|---|---|---|---|
| lun 21 11:01 | Laurent | 42,700 | plan 50 % |
| lun 21 19:39 | Maier | 40,400 | plan 50 % |
| lun 21 19:45 | Malezieux | 49,700 | reventa |
| lun 21 20:02 | Rochhausen | 40,400 | plan 50 % |
| mar 22 13:39 | Bodos | 42,700 | plan 50 % |
| mar 22 19:51 | Cociorvă | — | venta propia |
| mar 22 20:09 | Hatim Mohammed | 42,700 | plan 50 % |

## Tareas programadas (cadenas con send_later; cada una se reprograma sola)
- Keep-alive cada 90–110 min · Barrido 3/día (~04:00, ~12:00, ~20:00 UTC; el de la noche hace cierres y resumen diario) · Caza de gangas (10 min antes de cada cierre en seguimiento) · Cierre venta Cociorvă mar 22-dic 19:05 UTC · Listar a Petri mié 23-dic 19:30 UTC · Entrenamiento vie 25-dic 02:45 UTC · Cantera dom 27-dic 10:30 UTC.

## Abierto
- Joan: ¿fichó al extremo del secretario? ¿Renueva Supporter? ¿Autoriza alguna herramienta externa (ver `docs/herramientas-externas.md`)?
- Tras el cierre de Cociorvă: comparar con la mediana de Transfer Compare (59,120) y decidir si Petri cierra sábado o domingo.
- Amistoso juvenil: se puede reservar desde el 21-dic.

---
# Bitácora reciente (lo más nuevo abajo)

## Dom 20-dic 04:10 HT — PLAN PARA LOS DOS PUESTOS DEL 50 % (Yangki, MacDonald) — PROPUESTO, espera sí de Joan
- Idea: los puestos del 50 % son sala de espera hacia el 100 % (se liberan Choi 1-ene, Mascort y Brunello 8-ene, Lang al subir). Perfil: 20–45 días, Jugadas 7 + Pases 6 (o doble secundaria), carácter limpio, precio ≤ ~25,000.
- Búsqueda usada: `{d0:18,d1:50,sk:8,m0:6,m1:8,tsi:0,bid:'30000',pmax:7}` → 9 resultados hasta el 22-dic.
- Candidatos limpios: Maier (22 d, lun 19:39 HT) y Rochhausen (25 d, lun 20:02 HT), sin pujas; Bodos (43 d, mar 13:39) y Hatim (51 d, mar 20:09) ya en seguimiento. Descartados: Illig y Bérczes (controversial), Iriskul Uulu y Maça (nasty).
- Regla propuesta: máximo 2 compras entre esos cuatro; plantilla ≤30; al comprar, el nuevo toma el puesto de MacDonald (primero) o Yangki, y a esos dos se les lista con salida 1,000 o se decide despido con el sí de Joan.
- Estimated Value NO es fiable todavía: Rochhausen (PM7 P6, 25 d) 365,282 contra Kolczak (mismo perfil, 45 d) 42,700.

## Dom 20-dic 04:15 HT — PLAN PUESTOS 50 % APROBADO por Joan ("Aplica el plan"; pidió evaluar +10–20 % por caso)
- Topes finales: Laurent 42,700 (nuevo; D6, 19 d, TSI 1,760, clase T nivel 1, limpio; lun 21-dic 11:01 HT) · Maier 29,700 (lun 19:39 HT) · Rochhausen 29,700 (lun 20:02 HT) · Bodos 42,700 (mar 13:39 HT) · Hatim 42,700 (mar 20:09 HT). MÁXIMO 2 COMPRAS entre estos cinco; al segundo, el resto pasa a solo-info.
- Por qué +20 % y no más en Maier/Rochhausen: TSI 1,020 (forma 5) y 1,160 (forma 7), bajo la mediana P6 (1,370) = subnivel bajo. Comparables del mismo perfil 20–28 d: Witowski 13,000 (TSI 930, vie 23:37), Doumbia 20,000 (D6, sáb 20:13), Gustafsson 39,001 (TSI 1,290, lun 19:15). Lesage y Croce: sin venta registrada.
- Descartados hoy por carácter: Moua, Nisstad, Illig, Bérczes (controversial); Bancsó, Iriskul Uulu, Maça (nasty). Paksu (15 d, D6) cerró 149,000.
- CONFLICTO DE PLANTILLA: 29 hoy. Bucur (dom) + Malezieux (lun) + 2 del plan = 33. Regla vigente ≤30. Por defecto: PRIORIDAD a compras de entrenamiento sobre reventas; si Bucur entra (30), no se puja más hasta que Joan responda si permite 32 temporal (salen Cociorvă mar, Petri sáb, Yangki/MacDonald al ser sustituidos). PREGUNTADO a Joan.
- CAZA: orden de cierres = Bucur dom 21:26 → Laurent lun 11:01 → Maier lun 19:39 → Malezieux lun 19:45 → Rochhausen lun 20:02 → Bodos mar 13:39 → Hatim mar 20:09.

## Dom 20-dic 04:20 HT — Joan PERMITE 32 JUGADORES (temporal)
- Límite de plantilla para pujar: ≤32 (antes 30) hasta el sáb 26-dic; luego vuelve a 30. Donde una tarea CAZA diga "plantilla ≤30", vale 32. Caja ≥100,000 sigue igual.
- Ya no hay bloqueo entre reventas (Bucur, Malezieux) y compras del plan 50 % (máx. 2 entre Laurent, Maier, Rochhausen, Bodos, Hatim).

## Dom 20-dic 04:58 HT — Barrido de madrugada (2,023 conectados, semana 6)
- A y B, 4 páginas cada una (cubre cierres hasta lun 21-dic ~08:57 HT): 58 nuevas, 12 actualizadas (total 649). Sin candidatos nuevos que cumplan criterios.
- Precios vistos en seguimiento: Bucur 2,000. Próximo barrido 12:03 UTC. Texto de la tarea CAZA actualizado al plan 50 % (máx. 2 compras, plantilla ≤32).

## Dom 20-dic 13:05 HT — Barrido de mediodía (9,412 conectados)
- A y B, 4 páginas cada una (cubre cierres hasta lun 21-dic ~10:37 HT). Sin candidatos nuevos que cumplan criterios. Bucur sigue en 2,000. Laurent (lun 11:01 HT) aún fuera de las 4 páginas.
- CAZA programada 20:16 UTC (Bucur). Próximo barrido 21:05 UTC (con cierres y resumen diario).
- Cantera 20-dic hecha (ver docs/cantera-plantilla.md). Joan recibió evento "Pick a new winger": recomendado Bowen (17a27d, lateral 6) para revender; lo firma él. Si lo firma, plantilla 30.
- 20-dic 21:16 HT: Bucur SUPERADO (60,000 de asfoot10 a T-10, 26 pujas; tope 24,700). Sin puja. Final se lee en el barrido de 21:05 UTC. Siguiente CAZA: lun 21-dic 09:51 UTC (Laurent 11:01 HT; a las 19:38 HT de hoy iba en 31,000).

## Dom 20-dic 22:20 HT — Barrido de noche + cierres del día (11,705 conectados)
- A y B, 4 páginas (cubre hasta mar 22-dic ~07:27 HT): 101 nuevas. Sin candidatos nuevos que cumplan (Yüksel 7 d P7 y Završki PM8 28 d descartados: perfiles que cierran >100,000).
- CIERRES DOMINGO (final vs nuestro tope): Bucur 60,000 (24,700) · Al-Meslmani 306,000 (29,700) · Bogaers 293,000 (40,400) · Wegener 269,000 (40,400) · Fröhlich 309,000 (27,700) · Tran 254,000 (35,700) · Goicolejea 172,000 (33,700) · Kemna 132,600 (19,700) · Dinççınar 119,000 (40,400) · Kolotilin 24,000 (27,700; D6 18 d TSI 1,220, estaba en solo-info) · Shuhabi 7,000 (11,700; 65 d) · Johansen 7,000 (9,700; PM8? 72 d, cerró 07:17 HT). Sábado: Prates 1,189,000 · Jansse 101,000 · Appen 100,980. Kunčík (P6 33 d TSI 1,500) 60,000. Sin venta: Khadk (salida 40,000), Kakpo (50,000), Croce, Lesage.
- LECTURA: el domingo paga 3–10× nuestros topes en <20 d y en P7; los únicos cierres bajo tope fueron de madrugada/mañana o de 65+ d. Kolotilin (24,000) habría entrado en tope: se perdió por estar en solo-info tras Kolczak.
- Seguimiento vigente: Laurent lun 11:01 HT (iba 31,000; tope 42,700) · Maier lun 19:39 (0) · Malezieux lun 19:45 (2,000; tope 49,700) · Rochhausen lun 20:02 (0) · Bodos mar 13:39 · Hatim mar 20:09. CAZA programada lun 09:51 UTC.

## Lun 21-dic 05:14 HT — Barrido de madrugada (1,976 conectados, semana 7)
- Sin candidatos nuevos que cumplan. Laurent 33,000 (tope 42,700; cierra 11:01 HT). Maier y Rochhausen siguen sin pujas. Malezieux 2,000. Bodos 3,000. Croce relistado con salida 390,000 (antes 9,000).
- CAZA programada 09:51 UTC (Laurent). Próximo barrido 12:07 UTC.

## Lun 21-dic ~05:50 HT — Joan aprueba subir topes
- Maier y Rochhausen: tope 40,400 (antes 29,700). Donde el texto de la tarea CAZA diga 29,700 vale 40,400 (manda la columna tope_ganga).
- Joan pide usar el historial de transacciones de Hattrick para estimar precios de venta → investigar "Transfer Compare" en la ficha del jugador.

## Lun 21-dic 06:40 HT — plantilla y presupuesto releídos; herramienta propia de proyección
- `docs/plantilla.md`, `data/plantilla.csv` y `docs/presupuesto.md` actualizados con lectura del juego (29 jugadores; sueldos 14,686; semana de visitante −3,486; en casa ≈ +84,900).
- Joan no quiere HO! en su Mac → `tools/proyeccion.py` (subnivel por rango y fechas de subida; modo `scout`).
- Hallazgos de la herramienta: (1) **Kijanowski al 50 % subiría el 5-feb con 102 días: no llega**; necesita 4 entrenamientos al 100 % (15-ene, 81 d). (2) Kolczak, Petri y Sandbo tampoco llegan al 50 %. (3) Un Jugadas 7 comprado con 43–51 días (Bodos, Hatim) solo sirve al 100 %: al 50 % subiría con 110–118 días. (4) Maier (22 d) con plan 50,50,100 sube el 29-ene con 61 días.
- Pendiente de proponer a Joan: reparto de puestos del 100 % desde el 1-ene (se liberan Choi y Lang) entre Kijanowski, Heinloth y las compras.

## Lun 21-dic ~07:00 HT — herramientas clonadas de HO! y regla de uso obligatorio (pedido de Joan)
- Nuevos: `tools/tsi.py`, `tools/puestos.py`, `tools/venta.py`, `tools/estadio.py` (+ `proyeccion.py`). Fichas en `docs/herramientas/`. Regla: `docs/reglas.md` §10.
- **TODA tarea programada que proponga compra, venta o puestos debe correrlas y citar el resultado**, aunque su texto no lo diga.
- Lecturas de hoy: índice TSI de los candidatos 13–27 % (Laurent 24 %, Maier 17 %, Rochhausen 13 %, Bodos 27 %, Hatim 24 %, Malezieux 18 %): todos recién subidos, subnivel ~0 → 5 entrenamientos al 100 % para subir. Kolczak índice 36 %: puede subir antes de lo que dice el juego.
- `puestos.py`: sin compras quedan puestos vacíos desde el 15-ene. Con Maier+Rochhausen por Yangki+MacDonald la cartera esperada sube de ~1,173,000 a ~1,386,000; con Bodos+Hatim, ~1,547,000 (valor objetivo de 200,000 para ellos es [inferencia]).
- Estadio: tamaño correcto (594 socios → 11,880 ideal; tenemos 12,000). No tocar.
- Sugerencia del planificador para el amistoso del 23-dic: Heinloth de interior (100 %) y Sandbo al 50 %; casi empate en prioridad, no se cambió.

## Lun 21-dic ~07:40 HT — más herramientas (pedido de Joan): calificaciones, PsicoTSI, HTMS; comparativa de código abierto
- `tools/calificaciones.py` (puerto del modelo de HO!): validado con la liga del 20-dic, 5 de 7 sectores dentro de ±0.2. `tools/psicotsi.py` y `tools/htms.py` (portados de Foxtrick). Fichas en `docs/herramientas/`; comparativa en `docs/herramientas/comparativa.md`.
- PsicoTSI y tsi.py coinciden: **Kolczak ~7.40–7.49** (el juego asume 7.07–7.17) → puede subir 1–2 entrenamientos antes. Candidatos todos en subnivel ~0 (Laurent 7.19, Maier 7.03, Rochhausen 7.01, Bodos 7.05, Hatim 7.28; Malezieux 8.03).
- HTMS actual: Bodos 488, Laurent 470, Hatim 463 (más competencia esperable) · Rochhausen 396, Maier 390.
- Alineación sugerida por `optimizar` para liga: Gilland en vez de Atwood arriba y Peterson/Whitaker cambiados de lado; revisar el 25-dic al alinear el 27-dic.
- Espíritu de equipo: composed. Confianza: decent. (para `calificaciones.py`: 4.5 y 4.5)

## Lun 21-dic 06:45 HT — búsqueda de "cerca de subir" (pedido de Joan) — 3 opciones, ESPERA SÍ de Joan

Método: `psicotsi.py` + `tsi.py` sobre 136 subastas abiertas del CSV y 50 de dos búsquedas nuevas (17 a, 18–72 d, Jugadas 7, Pases/Defensa ≥5); carácter y Transfer Compare leídos en la ficha; `proyeccion.py scout` por opción.

| Opción | Edad | Perfil | Subnivel estimado | Cierre HT | Precio hoy | Venta al subir (mediana) | Tope propuesto |
|---|---|---|---|---|---|---|---|
| Saracco 518745718 | 68 d | D6 P5 S5 | ≥0.9 (rango 7.42–8.89) | mar 22 20:00 | sin pujas (1,000) | PM8+D6 59,120 | 29,700 |
| Ramberg 518770146 | 59 d | P6 D5 W5 S5 | ~0.6–0.7 (rango amplio) | mié 23 11:46 | pide 49,500 | PM8+P6 129,000 | 52,700 |
| Acton 518731781 | 50 d | D4 P5 W5, Head | ~0.9 (rango 7.35–8.49) | lun 21 13:35 | sin pujas (1,000) | PM8 mono ~13,000 [inferencia] | 3,700 |

- Descartados por carácter (regla): Moua, Valdés Correa (8.04), Marli, Gris, Verziaggi, Miró (controversial); Järvistö (nasty).
- Los de <25 días no sirven para esto: se pagan 130,000+ (Miró iba en 334,000 con 47 pujas).
- Límite del método: el TSI no separa el subnivel de Jugadas del de las secundarias; con muchas secundarias altas el rango se abre (Ramberg). Fiable con secundarias bajas (Acton, Rogaciov).
- Compiten por los 2 puestos del 50 % con Laurent/Maier/Rochhausen/Bodos/Hatim (subnivel ~0, necesitan 5 al 100 %). Los de subnivel alto sí rinden al 50 %.
- Reserva del mismo tipo que Acton: Geurts 518771254 (61 d, Head, P5 W6, ~7.9; cierra mié 23 08:30 HT). Helgesen 518755274 (64 d, D6, ~7.56) solo sirve al 100 %.

## Lun 21-dic — Joan APRUEBA pujar por Saracco ("incluso paga más de ser necesario")
- Saracco 518745718 pasa a `seguimiento`, tope duro **39,700** (subido desde 29,700 por su instrucción; no dio cifra, el número lo fijé yo: deja ~12,000 de margen sobre la venta neta esperada de ~51,700). Cierra mar 22-dic 20:00 HT (14:00 Florida).
- Cuenta como una de las 2 compras del plan de puestos del 50 % (quedaría 1 entre Laurent/Maier/Rochhausen/Bodos/Hatim). Caja ≥100,000 tras cada puja; plantilla ≤32.
- Si se gana: alinearlo de mediocampista en el amistoso del mié 23-dic, entrena vie 25-dic, y proponer listado ese mismo día si sube.
- Ramberg y Acton: sin respuesta de Joan → NO pujar.

## Lun 21-dic 11:01 HT — Laurent PERDIDO sin pujar: 399,000 (tope 42,700)
- 145 pujas; ganó FK Kozara Gradiska (el mismo que iba ganando a Miró en 334,000). A las 10:51 HT ya iba en 391,000: nunca estuvo al alcance. Leído a 11:01:25 HT, la ficha aún no mostraba el traspaso [incierto si hubo una puja más].
- Confirma A-nueva: los de <25 días con TSI alto se pagan 300,000+ aunque el subnivel estimado sea ~0 (PsicoTSI 7.19). No sirven ni como plan 50 % ni como flip.
- Siguen en seguimiento: Maier 19:39, Malezieux 19:45, Rochhausen 20:02 (tarea 18:29 UTC); mar 22: Bodos 13:39, Saracco 20:00 (tarea propia), Hatim 20:09. Compras del plan: 0 de 2.

## Lun 21-dic 11:35 HT — 2º barrido "cerca de subir" (pedido de Joan: optimizar ganancia/semana con flips de 1–2 semanas) — ESPERA SÍ
- 98 subastas leídas (17 a, 25–95 d, Jugadas 7–8, Pases ≥5 o Defensa ≥6, TSI ≥1,500, puja ≤150,000) → `data/mercado-subastas.csv`. Subnivel con `psicotsi.py` + fórmula TSI en tres supuestos de secundarias (.99/.5/.0). Medianas destino en `data/medianas-perfil.csv` (A50).
- Propuestos (watchlist `espera-aprobacion`): Geurts 7,700 (cierra mié 23 08:30 HT), Zanetti 14,700 (jue 24 03:30 HT), Soykök solo a 79,000 (mié 23 21:11 HT), Ramberg 52,700 (mié 23 11:46 HT). Saracco ya aprobado (39,700).
- Descartados: Tompor (nasty), Marli/Gris (controversial), Järvistö (nasty); Ratsihoarana, Principato, Wurm (≥89 d); Schalsch (80 d y cierra tras el amistoso); Narducci (77 d, cerraba 12:20 HT sin tiempo de aprobación); Acton (ya en 16,000).
- PREGUNTA ABIERTA a Joan: ¿los 2 puestos del 50 % pasan a flips (y se deja de pujar por Maier/Rochhausen/Bodos/Hatim, subnivel ~0)? La tarea de las 18:29 UTC puja por Maier/Rochhausen si no responde.

## Lun 21-dic 13:08 HT — Barrido de mediodía (7,319 conectados, semana 7)
- Búsquedas A (Pases ≥6) y B (Defensa ≥6), 4 páginas cada una: 55 subastas nuevas al CSV. Sin cambios en seguimiento: Maier y Rochhausen siguen sin pujas, Malezieux 2,000, Bodos 5,000, Saracco sin pujas.
- Candidatos nuevos según criterios del plan viejo: solo menores de 25 días (Zangheri 14 d P6, Dadak 2 d D7, Tulba 3 d D7, Brouwers 9 d D7). NO se proponen: por A51 esos cierran en 300,000+ (Laurent 399,000). Nada nuevo de 25–90 d con TSI alto y precio razonable para flip.
- Sigue abierta la pregunta a Joan (cambiar los 2 puestos del 50 % a flips; Geurts 7,700; Zanetti 14,700). Caza de las 18:29 UTC (Maier/Malezieux/Rochhausen) programada.

## Lun 21-dic 16:15 HT — Joan: "Aplica el plan" (PLAN FLIPS) — VIGENTE, sustituye al plan de puestos 50 % del 20-dic
- Regla nueva: cada puesto de entrenamiento solo para jugadores a 1–3 entrenamientos de subir (50 %: subnivel ≥0.8; 100 %: Pases 6 con subnivel ≥0.5). No comprar subnivel ~0 ni menores de 25 días. Vender el día que suben, cierre domingo tarde. Reventa pura como prueba (Malezieux).
- **Se puja (seguimiento):** Malezieux 49,700 (hoy 19:45 HT; iba 2,000; mediana PM8+P6+W 109,750) · Saracco 39,700 (mar 22 20:00; sin pujas) · Geurts 7,700 (mié 23 08:30; sin pujas) · Zanetti 14,700 (jue 24 03:30; 1 puja 5,000).
- **Ya NO se puja (solo-info):** Maier, Rochhausen, Bodos, Hatim. La tarea de caza de las 18:29 UTC solo debe pujar por Malezieux (la watchlist manda sobre el texto viejo de la tarea).
- Soykök (79,000) y Ramberg (52,700): NO aprobados, siguen en espera.
- Verificado 16:14 HT: caja 222,581; plantilla 29. Peor caso (los 4 al tope): caja 110,781 (≥100,000 ok); plantilla 33 → solo cabe el 4º (Zanetti) si antes se vendió Cociorvă (mar 22 19:51) o Joan no fichó al extremo del secretario; comprobar antes de pujar por Zanetti.
- Puestos: Saracco y Geurts toman los del 50 % de MacDonald y Yangki (amistoso mié 23 → entrenan vie 25). Malezieux juega el amistoso solo para poder listarse. Zanetti entra al puesto que libere la primera venta.

## Lun 21-dic 19:15 HT — Codex + Manual no escrito leídos; cantera; amistosos (pedido de Joan)
- Amistoso JUVENIL: retados Verts et pas mûrs, FC Mjuk Plast y New Kopist Young para mié 23-dic 12:00 HT (en casa, reglas normales) + equipo añadido al pool de amistosos (cualquier país; intervalo 22-dic 19:10 → 25-dic 10:00). PENDIENTE: ver cuál se confirma y poner alineación (misma lógica de revelar potenciales).
- Amistoso del PRIMER EQUIPO: reservado mié 23-dic 23:20 (Great Swamp Soccer Association). El reingreso automático al pool es de Supporter (vence 23-dic) → desde el jue 24-dic comprobar a mano cada semana (regla nueva en `docs/reglas.md`).
- Cantera: nadie es promovible hasta dentro de 85 días. Promociones sin límite semanal confirmado por editorial oficial. Entrenamiento (Pases + Jugadas) y ojeador ("cualquier tipo") ya estaban como recomienda la comunidad: sin cambios.
- Herramienta nueva `tools/sueldo.py` (A53). Resultados en `docs/herramientas/sueldo.md`.
- Para decidir Joan: (a) la regla de no comprar controversial/nasty solo protege el ánimo (47 %/69 % de riesgo de baja); (b) más ojeadores en cantera (+5,000/semana cada uno).

## Lun 21-dic 19:20 HT — Joan relaja la regla de carácter ("relájala a ver qué sale pero siempre alértame") y aplaza más ojeadores
- Regla nueva en `docs/reglas.md`: controversial/nasty permitidos para flips, SIEMPRE avisando del carácter y del riesgo de ánimo.
- Reevaluados los descartados que siguen en venta (sueldo + TSI): **Gris** (tope propuesto 24,700; cierra mar 22 21:24 HT), **Valdés Correa** (52,700; pide 50,000; cierra mar 22 09:03 HT), **Marli** (29,700; cierra mar 22 21:40 HT). Los tres `espera-aprobacion` (nombres nuevos). Järvistö (nasty, pide 50,000, sueldo 7.34) y Verziaggi (7.27, sin Pases 6 ni Defensa 6): no propuestos.
- Límite: caja. Si se ganan todos los aprobados al tope quedan ~110,800; cada nuevo resta su tope → priorizar según resultado de Malezieux (hoy 19:45 HT). Plantilla: 29 + 4 aprobados = 33 > 32.

## Lun 21-dic 19:48 HT — MALEZIEUX GANADO en 43,000 (tope 49,700) — reventa pura
- Valentin Malezieux 517890398, 17a50d, Jugadas 8 + Pases 6 + Lateral 5, sympathetic (0 % riesgo de ánimo). 32 pujas; rival Team 777 pujó a mano hasta 42,000; nuestra última 43,000 a las ~19:45:50; a las 19:50 la ficha mostraba el cierre vencido, sin campo de puja y nuestra puja como la más alta (traspaso aún sin procesar: VERIFICAR en /Club/Players/).
- Mediana Transfer Compare PM8+P6+Lateral 3–5 (≥25 d): 109,750 → neto ~94,600 a 6 días → ganancia esperada ~51,000 [inferencia].
- Plan: jugar minutos en el amistoso del mié 23-dic (regla: debe jugar 1 partido para poder listarse) SIN quitar puesto de entrenamiento a Saracco/Geurts; proponer a Joan listado con cierre el domingo 27-dic por la tarde HT.
- Caja estimada: 222,581 − 43,000 = ~179,581. Plantilla 30.
- **INCIDENTE 19:50 HT: Cloudflare mostró "Performing security verification" (HTTP 403) en tab-1 al abrir /Club/Finances/**, tras ~20 recargas de la ficha en 8 minutos durante la puja. NO se intentó saltar. Navegación de fondo EN PAUSA hasta que Joan pase la verificación en su navegador o desaparezca sola. Lección: en la vigilancia de un cierre, recargar cada ≥30 s, no cada 6–20 s.
- Pendiente al recuperar acceso: verificar traspaso y caja; alineación del amistoso (Malezieux con minutos); decidir Valdés Correa/Gris si Joan aprueba.

## Lun 21-dic ~20:08 HT — Cloudflare resuelto por Joan; Malezieux CONFIRMADO
- Joan pasó la verificación. /Club/Players/: 30 jugadores, Malezieux en plantilla. Caja 179,161 [juego].
- Joan: NO bajar el piso de 100,000. Con eso: Valdés Correa DESCARTADO por mi recomendación (bloquearía a Saracco); Gris sigue en espera del sí explícito de Joan (tope propuesto 24,700; cierra mar 22 21:24 HT).
- Margen sobre el piso: 79,161. Topes comprometidos: Saracco 39,700 + Geurts 7,700 + Zanetti 14,700 = 62,100 (quedarían 117,061). Con Gris 24,700: 92,361 → Zanetti solo si la caja lo permite (antes entra la venta de Cociorvă).
- Amistoso mié 23-dic 23:20 HT (776504043): interiores al 100 % para las compras "cerca de subir" que se ganen (Saracco, Geurts, Gris si se aprueba); Malezieux con minutos (cualquier puesto) para poder listarlo. Verificar quién jugó la liga del 20-dic antes de mover puestos.
- Vigilancia de cierres: recargar cada ≥30 s (lección Cloudflare).

## Lun 21-dic — Joan APRUEBA Gris ("sí puja por Gris, quizás un poco más incluso")
- Gris 518763560 → `seguimiento`, tope duro **29,700** (subido desde 24,700; el número lo fijé yo: con Saracco 39,700 + Gris 29,700 + Geurts 7,700 la caja queda en ~102,000, justo sobre el piso). Cierra mar 22-dic 21:24 HT (15:24 Florida). CONTROVERSIAL: 47 % de riesgo de baja de ánimo (Joan avisado).
- Tarea propia programada mar 22-dic 20:10 UTC. Zanetti (14,700) queda condicionado a la caja tras estas compras y la venta de Cociorvă.
- Pendiente de respuesta: listar a Malezieux el jue 24-dic ~17:00 HT con salida 49,700.

## Lun 21-dic 21:15 HT — Barrido de noche NO HECHO: navegador integrado sin conexión
- Las herramientas del navegador de la app de Claude dejaron de estar disponibles (~20:14 UTC): la app de escritorio de Joan parece cerrada, dormida o sin red. No se usó otro navegador (la sesión de Hattrick vive en el integrado). Joan avisado.
- PENDIENTE al volver la conexión: barrido; cierres del día de la watchlist (Maier 19:39, Rochhausen 20:02, Acton 13:35, Włodarczak 18:24, Moua 17:46, Narducci 12:20: precio final); comprobar amistoso juvenil.
- Las pujas de mañana (Saracco 18:44 UTC, Gris 20:10 UTC) y la venta de Cociorvă dependen de que la app esté abierta.

## Lun 21-dic 22:36 HT — SESIÓN DE HATTRICK CERRADA (caída nueva, avisada a Joan)
- El navegador integrado volvió (panel recién abierto, sin pestañas ni scripts en sessionStorage) pero Hattrick pide login (ReturnUrl). Última actividad con sesión: 20:08 HT (~148 min antes). Causa probable: la app de escritorio se reinició.
- Joan debe iniciar sesión él mismo en el navegador de la app. Al recuperar: recrear scripts desde tools/navegador-scripts.md; TAREAS PENDIENTES POR CAÍDA: barrido; precios finales de cierres del 21-dic (Maier, Rochhausen, Acton, Włodarczak, Moua, Narducci); confirmar amistoso juvenil.
- En riesgo si no entra antes: venta Cociorvă (mar 19:51 HT, se cierra sola), pujas Saracco (mar 20:00 HT) y Gris (mar 21:24 HT).

## Mar 22-dic 09:56 HT — Sesión restaurada por Joan (host nuevo: **www89**)
- Scripts recreados en la pestaña de fondo tab-1 (SR, ROWS2, PG, ST, BID, TC; faltan CL/TH/RF: recrear si hacen falta). Banner de cookies: "Reject All".
- Estado [juego]: Cociorvă 1 puja de 1,000 (cierra hoy 19:51 HT). Saracco sin pujas (20:00 HT, ya tiene 69 d). Gris sin pujas (21:24 HT). Geurts sin pujas (mié 08:30 HT). Zanetti 5,000 (jue 03:30 HT).
- Amistoso juvenil HOY 22:10 HT reservado por el pool; alineación guardada (ver docs/cantera-plantilla.md).
- Siguen pendientes por la caída: barrido (tarea 12:05 UTC) y precios finales de los cierres del 21-dic (barrido de 20:00 UTC).

## Mar 22-dic 13:06 HT — Barrido de mediodía (6,930 conectados, semana 7)
- Búsqueda A (Pases ≥5, 25–95 d, TSI ≥1,500, puja ≤150,000): 65 subastas, 18 nuevas. Búsqueda B no corrida (se hará en el barrido de 20:00 UTC).
- Sin candidatos nuevos "cerca de subir" en que coincidan sueldo y TSI. Los mejores siguen siendo los ya aprobados (Saracco, Geurts, Zanetti) y Gris.
- Los de subnivel ~0 que dejamos de perseguir se fueron caros: Hatim 105,060 y Bodos 37,000 con horas por delante [juego] → confirma que esos topes de 42,700 no alcanzaban.
- Candidato nuevo de REVENTA: Belderok 518808403 (Jugadas 8 + Pases 6, 68 d, va en 5,000, cierra jue 25-dic 00:48 HT). En `espera-aprobacion`; depende de la caja.
- Tareas de puja comprobadas: Saracco 18:44 UTC, Gris 20:10 UTC, Geurts mié 07:20 UTC (encadena Zanetti).
- Mar 22-dic 13:35 HT — Amistosos comprobados: primer equipo reservado mié 23-dic 23:20 HT y con reingreso automático al pool (mientras dure Supporter); cantera juega hoy 22:10 HT con alineación guardada. Próxima revisión jue 24-dic 12:30 UTC.

## Mar 22-dic 19:44–19:58 HT — SARACCO PERDIDO POR CAÍDA DE SESIÓN (segunda caída del día)
- A las 19:44 HT el panel del navegador se había reiniciado (tab-1 desapareció, sessionStorage vacío) y Hattrick pedía login en www89. Última actividad con sesión: 18:41 HT (63 min antes). Joan avisado 19:45 HT con SendUserMessage; sin login hasta las 19:58:32 HT → no se pujó. Tope aprobado 39,700; a las 13:06 HT no tenía pujas.
- PENDIENTE al recuperar sesión: (1) leer en la ficha/historial si Saracco se vendió y a cuánto, o si quedó sin vender (si lo relistan, sigue aprobado hasta 39,700); (2) precio final de Cociorvă (cerraba 19:51 HT; iba en 4,000 a las 18:41 HT) y caja; (3) cierres del 21-dic sin precio; (4) barrido B.
- EN RIESGO: Gris (21:24 HT, tope 29,700; tarea 20:10 UTC), Geurts (mié 08:30 HT), alineación del amistoso (mié), Zanetti (jue 03:30 HT).
- Causa raíz: el navegador integrado pierde el login de Hattrick cada vez que se reinicia la app/panel (21-dic ~21:14 HT y 22-dic entre 18:41 y 19:44 HT). Proponer a Joan: no cerrar la app de Claude ni dejar dormir el equipo en las horas de cierre; marcar "recordarme" al entrar si el juego lo ofrece.
- Regla nueva: no navegar la pestaña `seed` (es donde Joan escribe el login); sondear en tab-1.

## Mar 22-dic 20:04 HT — Sesión restaurada por Joan (host nuevo: **www82**); revisión completa
- Scripts recreados en tab-1 (SR, ROWS2, PG, ST, BID, TC). No tocar la pestaña `seed`.
- **Saracco: vendido en 30,000** a Győri Ballábas Egyesület (30 pujas). Estaba dentro de nuestro tope (39,700): se perdió solo por la caída de sesión. Referencia de precio para "Jugadas 7 + Defensa 6 a punto de subir, 69 d": 30,000.
- **Cociorvă: VENDIDO** a Hoàng Mai Gia Lai; ingreso neto por ventas esta semana 22,737 [juego, Finanzas] (precio bruto 26,000 [juego, historial]; mediana de su perfil PM8+D6 era 59,120 → salió a menos de la mitad; cierre martes 19:51 HT con salida 1,000).
- **Caja 201,898. Plantilla 29.** Margen sobre el piso: 101,898.
- Gris: sin pujas, cierra 21:24 HT, tope 29,700 (tarea 20:10 UTC). Con Saracco perdido la caja ya no limita: Zanetti (14,700) y Geurts (7,700) caben; Belderok (reventa, 49,700) cabría pero espera el sí de Joan.
- Lección de venta (A55): salida 1,000 con cierre en martes a media tarde HT dio 26,000 aprox. para un perfil de mediana 59,120 → usar precio de salida cercano al punto de equilibrio y cierre en domingo.
- **PETRI EN ESPERA (22-dic 20:10 HT):** tras el resultado de Cociorvă propuse a Joan cambiar el listado de Petri (salida 59,700 en vez de 1,000; listar jueves ~17:00 HT para cerrar domingo tarde). La tarea "Listar a Petri" del mié 23-dic 19:30 UTC NO debe listar si Joan no ha respondido: solo recordárselo. Si Joan confirma las condiciones viejas (salida 1,000, cierre sábado), listar como estaba.

## Mar 22-dic 20:10 HT — Respuestas de Joan y reevaluación de reventas
- **Gris: tope 34,000** (Joan: "súbelo a 34000"). La tarea de las 20:10 UTC dice 29,700 en su texto: rige 34,000 (watchlist).
- **Malezieux: listado APROBADO** ("me parece bien"): jue 24-dic ~17:00 HT, salida 49,700 → cierra dom 27-dic ~17:00 HT. Antes debe jugar el amistoso del mié 23. Tarea programada jue 16:00 UTC.
- **Belderok: evaluado, espera sí.** Las medianas están cayendo (PM8+P6 129,000 → 97,500 en un día; perfil de Malezieux 109,750 → 71,250) y los comparables de TSI ~1,750–1,860 cerraron en 60,000–62,000. Venta realista ~60,000 → neto ~51,700. Tope propuesto 24,700 (no 49,700).
- **Malezieux, expectativa corregida [inferencia]:** con venta realista de ~60,000 la ganancia es ~+8,700, no +50,000. La salida de 49,700 cubre el punto de equilibrio (49,900 bruto).
- **Regla para reventas:** no usar la mediana a secas; mirar en Transfer Compare los comparables de TSI y edad parecidos. Tope de compra ≤ 50 % de esa venta realista.
- **Plantilla:** 29 hoy; con Gris + Geurts + Zanetti serían 32 y el límite baja a 30 el sáb 26-dic, pero Petri y Malezieux cierran el dom 27 → un día por encima. Consultado a Joan.
- Petri: sigue EN ESPERA (propuesta revisada: salida 39,700, listar jue para cerrar dom).

## Mar 22-dic 20:25 HT — Joan aprueba Belderok y Petri; revisión de despidos
- **Belderok APROBADO** hasta 24,700 → `seguimiento` (cierra vie 25-dic 00:48 HT = jue 23:48 UTC). Lo toma la cadena "Caza" después de Zanetti; si la cadena no lo tiene programado, crear tarea a las 23:35 UTC del jue 24.
- **Petri APROBADO**: salida 39,700, listar jue 24-dic 19:00 HT (tarea 18:00 UTC) → cierra dom 27 ~19:00 HT. Tarea vieja del mié 23 (salida 1,000) DESACTIVADA.
- **Despidos (Joan: "vamos a revisar qué jugadores deberíamos despedir, y lo hacemos")** — PROPUESTA, espera sí por nombre: Watson (518180449), Elsner (518180453), Moak (518180450), Freeman (518180455). Los cuatro son de la plantilla original, sin rol desde nov (docs/plantilla.md), Freeman no tuvo ni una visita a 2,000. Ahorro 1,490/sem. Plantilla 29 → 25; con las 4 compras 29; tras vender Petri y Malezieux 27.
- Segunda tanda posible (NO propuesta todavía): Simes y Atwood; hoy son los suplentes de defensa y delantera.
- Sin despidos NO hay cupo para Belderok (sería el 33.º): las pujas respetan plantilla ≤32.

## Mar 22-dic 20:35 HT — Despidos ejecutados (sí de Joan por nombre: "sí despide esos 4")
- Despedidos: Watson (518180449), Elsner (518180453), Moak (518180450), Freeman (518180455). Verificado en /Club/Players/: "Your 25 Players", ninguno aparece.
- Procedimiento: ficha → [id$=ucOwnerActions_lnkSack] → confirmación en la página → [id$=ucOwnerActions_btnSackConfirm] (sin diálogo del navegador).
- Plantilla 25 → hay cupo para Gris, Geurts, Zanetti y Belderok (29). Ahorro 1,490/sem.
- Ojo alineaciones: ya no están como suplentes; revisar banquillo en amistoso mié 23 y liga dom 27.

## Mar 22-dic 21:30 HT — Gris PERDIDO (superó el tope de 34,000)
- Pujamos 8,000 → 10,700 → 15,000 → 17,000 → 19,000 → 21,000 → 23,000 (última nuestra, 21:28:43 HT). A las 21:29:23 HT iba en 46,000 (De Vettige Vaddertjes; antes Pajackoti), mínimo 47,000 > tope. No se persiguió.
- PRECIO FINAL PENDIENTE: leerlo en el barrido de las 20:50 UTC y correr `precios.py watch-close --id 518763560 --precio FINAL --nuestro 23000` + `mercado.py close`.
- Dato: PM7+D6 controversial con subnivel ~7.8 pasó de 46,000 → el mercado paga el "cerca de subir" más de lo que supusimos (tope 34,000 sobre venta PM8+D6 59,120). Revisar topes de Geurts (7,700) y Zanetti (14,700): probablemente cortos.
- Caja 201,898; plantilla 25.

## Mar 22-dic 21:55 HT — Barrido nocturno (búsqueda A, 51 filas; B no se corrió) y cierres
- **Gris se vendió en 116,000** (De Vettige Vaddertjes); nuestra última puja 23,000, tope 34,000. Coincide con la mediana del perfil destino PM8+D6+W3–5 (117,000): el mercado paga el "cerca de subir" casi a precio del perfil ya subido.
- Cierres: **Hatim 213,000**, **Bodos 202,000** (PM7+P6, 45–54 d, TSI 1,870–1,980); **Maier 3,000**, **Rochhausen 7,000** (PM7+P6, <26 d, TSI ~1,000–1,160). Valdés Correa no se vendió (relistado, cierra 25-dic 18:28). Pendientes de leer: Acton, Włodarczak, Moua, Narducci.
- A58: el precio lo mandan el TSI (subnivel) y los secundarios, no el nivel visible: mismo perfil PM7+P6 va de 3,000 a 213,000. Nuestros topes de 7,700–34,000 para jugadores a punto de subir con TSI alto están muy por debajo del mercado.
- Candidatos nuevos en `espera-aprobacion`: **Seferoğlu** (PM7+P7 Quick, cierra mié 23-dic 11:45 HT, tope propuesto 44,700) y **Szombati** (PM7+P6+D6, cierra vie 25-dic 16:16 HT, tope propuesto 29,700).
- Propuesta a Joan de subir topes: Geurts 7,700 → 14,700; Zanetti 14,700 → 24,700 (sin respuesta aún).
- Conectados no leídos con fiabilidad en este barrido. Caja 201,898; plantilla 25.

## Mar 22-dic 23:36 HT — SESIÓN CAÍDA (3.ª vez); avisado a Joan
- El panel del navegador se reinició: tab-1 desapareció y la pestaña seed pide login (ReturnUrl). Última actividad con sesión: ~21:55 HT (barrido). Scripts de sessionStorage perdidos: recrear tras el login.
- En riesgo: Geurts (mié 08:30 HT), Seferoğlu si Joan lo aprueba (mié 11:45 HT), alineación del amistoso (mié 23:20 HT; Malezieux debe jugar para poder listarse).

## Mar 22-dic 23:54 HT — Sesión RESTAURADA (Joan hizo login); scripts recreados
- Host www82; tab-1 nueva; SR/ROWS2/PG/ST/BID/TC recreados (por base64 del JSON de tools/navegador-scripts.md: evita errores de escape) y verificados.
- Joan dice que él no cierra la pestaña; causa del reinicio del panel desconocida. Regla: NUNCA navegar sin comprobar antes con tabs_context que tab-1 existe (si no, la navegación cae en seed).
- Siguen sin respuesta: Seferoğlu (44,700), topes Geurts (14,700) y Zanetti (24,700). Sin sí: Geurts 7,700, Zanetti 14,700, Seferoğlu no se puja.

## Mié 23-dic 05:25 HT — Barrido de madrugada (búsqueda B, 21 filas)
- Sesión OK (www82). Candidato nuevo en `espera-aprobacion`: **Schalsch** (PM7, Defensa 6, Anotación 6; controversial; sueldo 7.77 y TSI 7.96 coinciden: a 1 entrenamiento), cierra mié 23:57 HT, tope propuesto 14,700. Tucci en `solo-info`.
- Tan (PM8+D6 Quick, 50 d, TSI 2,270) sale sin precio, cierra sáb 26 02:39 HT: mirar como reventa en el barrido de mediodía.
- Sin respuesta de Joan a: despedir Yangki/MacDonald; Seferoğlu 44,700 (cierra 11:45 HT); topes Geurts 14,700 / Zanetti 24,700. Rige: Geurts 7,700, Zanetti 14,700, Seferoğlu NO.
- Pendiente: cierres de Acton, Włodarczak, Moua, Narducci.

## Mié 23-dic 06:45 HT — Respuestas de Joan al plan "sacar plata más rápido"
- 1) Yangki y MacDonald: NO despedir todavía; primero conseguir sustitutos (compras a punto de subir) y entonces pedirle el sí para despedirlos.
- 2) **Seferoğlu APROBADO** ("dale vamos a hacerlo"): tope 44,700, cierra mié 11:45 HT → `seguimiento`; lo toma la cadena "Caza" tras Geurts (si no, crear tarea 10:35 UTC). Si se gana: interior al 100 % en el amistoso de hoy en lugar de Heinloth.
- 3) y 4) de acuerdo: no vender antes de subir a Choi/Mascort/Brunello; todas las ventas con precio de salida y cierre en domingo.
- Topes de Geurts (7,700) y Zanetti (14,700): Joan NO respondió a la subida → siguen igual; vuelto a preguntar. Schalsch sin respuesta.

## Mié 23-dic 06:55 HT — Joan sube topes y aprueba Schalsch
- Geurts tope **14,700** (cierra 08:30 HT); Zanetti tope **24,700** (cierra jue 03:30 HT); **Schalsch APROBADO** hasta 14,700 (cierra hoy 23:57 HT; controversial → avisar al reportar). Seferoğlu 44,700 (11:45 HT); Belderok 24,700 (vie 00:48 HT).
- Piso de caja 100,000: si se ganan todos, caja ~78,000 → dejar fuera a Belderok (último en cerrar, no entrena) o bajar su tope efectivo. Comprobar caja antes de CADA puja.
- La cadena "Caza" debe encadenar: Geurts 07:20 UTC → Seferoğlu 10:35 UTC → Schalsch 22:45 UTC → Zanetti jue 02:20 UTC → Belderok jue 23:35 UTC.
- Cuando haya 2 sustitutos comprados, pedir a Joan el sí para despedir a Yangki y MacDonald.

## Mié 23-dic 08:38 HT — Geurts PERDIDO en 14,000 (Tptp Crew II); nuestra última 13,000, tope 14,700
- Tptp Crew II igualó cada puja a mano; tras su 14,000 el mínimo era 15,000 > tope. A59: con pasos de 1,000, un tope "X,700" equivale a X,000 si entramos en miles cerrados; para que el tope rinda, pujar mínimo+700 desde el principio (así el rival necesita un paso más) o fijar topes pensando en quién tiene la paridad.
- Siguiente: Seferoğlu 11:45 HT (tarea 10:33 UTC), tope 44,700. Caja 201,898; plantilla 25.

## Mié 23-dic 11:34 HT — Seferoğlu: SIN PUJAR (ya sobre el tope)
- A 11 minutos del cierre iba en 44,001 (jægerpiloterne, 33 pujas); mínimo 46,000 > tope 44,700. No se pujó. PRECIO FINAL PENDIENTE (leer en el barrido de 12:40 UTC y correr watch-close/mercado close, id 518775254).
- Siguiente: Schalsch 23:57 HT (tarea 22:45 UTC, tope 14,700, primera puja mínimo+700). Caja 201,898; plantilla 25.
- Patrón de hoy: Gris 116,000, Geurts 14,000, Seferoğlu ≥44,001: todos por encima de nuestros topes. Revisar con Joan si subimos topes hacia los comparables o cambiamos de tipo de objetivo.

## Mié 23-dic 13:15 HT — Alineación del amistoso (776504043, 23:20 HT) GUARDADA y verificada
- 3-5-2 Normal: Nelson; Simes, Parker, Manning; Kijanowski (ext. TM), Kolczak, Heinloth, Brunello, Sandbo (ext. TM); Gilland, **Malezieux** (delantero: minutos para poder listarlo el jueves, sin quitar puesto de entrenamiento). Suplentes: Hausmann (del.), Whitaker (def.).
- Sin compras ganadas esta semana (Saracco, Gris, Geurts, Seferoğlu perdidos). "Orders have been saved."
- Página: /Club/Matches/MatchOrder/Simple.aspx?MatchID=…&SourceSystem=Hattrick&teamId=3524617 (selects ddl<Puesto>; guardar con [id$=buttonSaveLineup]).

## Mié 23-dic 13:45 HT — Barrido de mediodía (búsqueda A, 57 filas; solo las 7 nuevas ingeridas)
- **Seferoğlu se vendió en 44,001** (jægerpiloterne): nadie más pujó. Con 46,000 (1,300 sobre el tope) era nuestro.
- Balance real de las 4 perdidas: Saracco 30,000 (tope 39,700; sesión caída), Geurts 14,000 (tope 14,700; escalera de miles), Seferoğlu 44,001 (tope 44,700; mínimo 46,000), Gris 116,000 (tope 34,000). Solo Gris estaba lejos: las otras tres se perdieron por mecánica, no por precio. CORRIGE lo dicho a Joan a las 11:34 HT ("más demanda de la calculada").
- Propuesta a Joan: tolerancia de UN paso sobre el tope (hasta +2,000) cuando esa puja nos deja primeros; y primera puja mínimo+700 (A59).
- Candidato nuevo `espera-aprobacion`: **Wojno** (PM7, Pases 6, Anotación 6, Defensa 5; 26 d; sueldo 7.68), cierra sáb 26 10:24 HT, tope provisional 34,700 (falta ficha y TC).
- Pendiente del barrido de las 20:40 UTC: búsqueda B, ficha+TC de Wojno, Tan (reventa PM8+D6), cierres de Acton/Włodarczak/Moua/Narducci, resumen diario.

## Mié 23-dic 20:15 HT — NAVEGADOR INTEGRADO NO DISPONIBLE (app de escritorio desconectada); avisado a Joan
- Las herramientas del navegador integrado desaparecieron de la sesión (ToolSearch no las encuentra). Última actividad con sesión: 18:38 HT (keep-alive).
- En riesgo: Schalsch (23:57 HT, tope 14,700), Zanetti (jue 03:30 HT, 24,700), barrido 20:40 UTC. La alineación del amistoso (23:20 HT) YA está guardada.
- Al volver: tabs_context, crear tab-1 si falta, comprobar login y recrear scripts (base64).

## Mié 23-dic 21:41 HT — Barrido de la tarde NO REALIZADO (navegador integrado sigue sin estar disponible)
- PENDIENTE por caída (correr en el primer barrido con sesión): búsquedas A y B, ficha+TC de Wojno, Tan, cierres de Acton/Włodarczak/Moua/Narducci, resultado del amistoso y si Malezieux jugó.
- Schalsch (23:57 HT) en riesgo: faltan ~2 h; Joan avisado dos veces (20:15 y 21:41 HT).

## Mié 23-dic 23:46 HT — Schalsch: SIN PUJAR (navegador integrado no disponible desde ~19:00 HT)
- A 11 min del cierre las herramientas del navegador siguen sin aparecer. No se pujó. PRECIO FINAL PENDIENTE (id 518789548) para el primer barrido con sesión.
- Siguiente: Zanetti jue 03:30 HT (tarea 02:18 UTC), tope 24,700. Joan avisado en cada comprobación.

## Jue 24-dic ~00:10 HT — Sesión RESTAURADA con tarjeta de inicio de sesión; LOGIN GUARDADO; host nuevo www84
- Joan pidió abrir el navegador; se abrió el panel (pestaña seed en login), se usó browser_form_request → Joan entró y ELIGIÓ GUARDAR el login (password_accepted=true reportado). Host: **www84**. tab-1 nueva.
- **CAMBIO IMPORTANTE: tras el llenado, `javascript_tool` queda RECHAZADO en hattrick.org** (puede durar hasta reiniciar la app). Los scripts de sessionStorage (SR/ROWS2/PG/ST/BID/TC) NO se pueden usar. Método alternativo que SÍ funciona:
  - Leer: `get_page_text` (tabId tab-1) y `find` (p. ej. "Deadline", "Highest Bid", "US$").
  - Pujar: `find` "bid" → ref de la caja de puja y del botón; `form_input` (valor) y `computer left_click` por ref; verificar con get_page_text/find.
  - Historial de traspasos: `find` "transfer" → link "Transfers" con btnViewTransferHistory → click por ref → `find` "US$".
  - Alineaciones: `form_input` sobre los selects por ref y click en el botón de guardar por ref.
  - Búsqueda de mercado: rellenar el formulario con form_input por ref y leer la tabla con get_page_text (probar en el próximo barrido).
- No tocar ni cerrar la pestaña seed (es la que se llenó); no intentar saltarse el bloqueo de JS.
- **Schalsch se vendió en 10,000** (Liverpool Bulgaria), tope 14,700: perdido por la caída del navegador, no por precio.
- Malezieux: su ficha aún no muestra el partido del 23-dic (amistoso quizá en curso); verificar antes de listarlo el jueves.
- Caja 201,898.

## Jue 24-dic ~01:00 HT — SESIÓN CAÍDA otra vez (~45 min después del login guardado); tarjeta de inicio de sesión EXPIRÓ sin respuesta
- En tab-1 (www84) una ficha salió en vista pública (/en-us/…) y /Club/Finances/ redirigió al login (ReturnUrl). Se pidió la entrada con browser_form_request sobre tab-1; el login guardado está en "Ask every time" (pide aprobación de Joan) y la petición expiró sin respuesta. NO volver a pedirla hasta que Joan lo diga.
- Causa probable [inferencia]: al rellenar el login la app recarga/limpia las pestañas del sitio; la sesión no sobrevivió. No está claro.
- En riesgo: Zanetti (03:30 HT), listados de Malezieux (jue 17:00 HT) y Petri (19:00 HT), Belderok (vie 00:48 HT). Resultado del amistoso sin leer.
- Para que el re-login funcione sin Joan delante haría falta "Always allow" en el login guardado (Settings > Capabilities > Saved logins) — decisión de Joan.

## Jue 24-dic 02:30 HT — Sesión RESTAURADA (Joan aprobó la tarjeta; el Mac estaba bloqueado antes); host **www88**
- Causa de las caídas de hoy: el Mac Studio bloqueado/en reposo deja el navegador integrado sin servicio (la app lo dice al pedir login: "this computer is locked").
- Caja **209,460** (entró taquilla del amistoso, 7,562). JS sigue rechazado en hattrick.org; se trabaja con get_page_text / find / form_input / click por ref (funciona: leídas finanzas y fichas).
- **Zanetti: fuera de alcance** — a 1 h del cierre va en 125,250 con 44 pujas (tope 24,700). No se puja; leer precio final después.
- **Malezieux JUGÓ el amistoso del 23-dic** (ficha muestra 12-23-2026 y enlace "Sell" disponible) → se puede listar el jueves 17:00 HT (salida 49,700). Listado sin JS: click en "Sell" por ref → form_input del precio → botón de venta por ref → verificar "Asking Price".
- Pendiente por caída: barrido (A y B), ficha+TC de Wojno, Tan, cierres de Acton/Włodarczak/Moua/Narducci, resultado del amistoso.

## Jue 24-dic 03:20 HT — SESIÓN CAÍDA otra vez (~50 min después del login de las 02:27 HT); Zanetti sin precio final
- tab-1 (www88) muestra vista pública y /Club/Finances/ redirige al login. La pestaña seed ya no existe (solo queda tab-1) y la app indica que el usuario hizo clic/tecleó en la pestaña entre medias.
- Dos caídas seguidas a los 45–50 min de entrar. Hipótesis [inferencia]: (a) Hattrick solo mantiene UNA sesión por cuenta y un login de Joan en otro dispositivo/navegador (teléfono, Chrome) expulsa esta; (b) la limpieza de pestañas tras el login guardado. Preguntado a Joan.
- NO pedir la tarjeta de login hasta que Joan diga que está delante. Tarea de Belderok programada (jue 23:34 UTC, sin JS).
- Zanetti iba en 125,250 a 1 h del cierre (tope 24,700): no se pujó; precio final pendiente.

## Jue 24-dic 13:31 HT — Barrido de mediodía y revisión de amistosos NO REALIZADOS (sesión caída desde las 03:20 HT)
- Hattrick pide login; Joan avisado en cada comprobación; no se pide la tarjeta sin que él esté delante.
- Reprogramado: barrido 20:30 UTC (incluye amistosos), revisión de amistosos vie 25-dic 13:00 UTC.
- EN RIESGO HOY: listar Malezieux (17:00 HT, tarea 16:00 UTC) y Petri (19:00 HT, tarea 18:00 UTC); Belderok (vie 00:48 HT). Amistoso del mié 30-dic sin reservar (Supporter vencido: no hay reingreso automático al pool).

## Jue 24-dic 17:01 HT — Listado de Malezieux NO REALIZADO (sesión caída)
- Hattrick pide login. PENDIENTE por caída: listar a Malezieux (517890398) con salida 49,700 en cuanto haya sesión (aprobado por Joan el 22-dic). Si se lista más tarde, el cierre se corre 72 h exactas desde el listado: preferir que caiga dom 27 por la tarde/noche HT; si ya no se puede (después de ~jue 23:00 HT), consultar a Joan antes de listar para cerrar lunes.
- Petri (tarea 18:00 UTC) depende de lo mismo.

## Jue 24-dic 19:01 HT — Listado de Petri NO REALIZADO (sesión caída)
- PENDIENTE por caída: listar a Petri (517914203) con salida 39,700 y a Malezieux (517890398) con salida 49,700, en cuanto haya sesión. Sin JS: find "Sell" → click por ref → form_input del precio → botón de venta por ref → verificar "Asking Price" y Deadline con get_page_text. Si la sesión vuelve después de ~jue 23:00 HT, preguntar a Joan antes de listar (cerraría lunes).

## Jue 24-dic 20:10 HT — Sesión restaurada (Joan aprobó la tarjeta; host www84) y TODO LO PENDIENTE HECHO sin JS
- **Malezieux LISTADO**: salida 49,700, Deadline dom 27-dic 20:09 HT, retención 85.41 % (3 días en el club). Verificado en su ficha ("Asking Price: 49 700 US$").
- **Petri LISTADO**: salida 39,700, Deadline dom 27-dic 20:09 HT, retención 88.43 % (23 días). Verificado ("Asking Price: 39 700 US$"). Quedaron con el mismo minuto de cierre (no se escalonaron 2 h por el riesgo de otra caída).
- **Amistoso mié 30-dic RESERVADO** por el pool: fuera vs RRVFC (IV), 22:50 HT.
- Caja 209,970. Belderok va en 14,000 (tope 24,700), cierra vie 00:48 HT; tarea 23:34 UTC.
- Procedimiento de listado sin JS (probado): find "Sell" → click ref → find "textbox" (la caja de precio es la de type=text junto a "Asking Price") → form_input → zoom para leer el % de retención → click en button "Sell" → find "Deadline"/"Asking Price".
- Tarea de lectura de cierres: dom 27-dic 19:25 UTC.
- Pendiente aún: barrido, precio final de Zanetti, Wojno, Tan, cierres viejos, resultado del amistoso del 23.

## Jue 24-dic 21:32 HT — SESIÓN CAÍDA otra vez (≤80 min tras el login de las 19:55 HT); barrido no realizado
- Tercera caída seguida a los 45–80 min de entrar CON LA TARJETA de login guardado (00:10, 02:27 y 19:55 HT). Antes del 24-dic, con Joan tecleando el login en la propia pestaña, las sesiones duraban muchas horas (hasta que el Mac se bloqueaba). Hipótesis principal [inferencia]: el login hecho con la tarjeta no deja una sesión duradera (cookie de sesión corta o limpieza de la app tras el llenado). Propuesto a Joan: volver a entrar tecleando él mismo en la pestaña del navegador integrado, marcando "recordarme" si existe.
- Los listados de Malezieux y Petri y el amistoso del 30 YA están hechos (no dependen de la sesión). En riesgo: Belderok (vie 00:48 HT, va en 14,000, tope 24,700).
- Pendiente: barrido, Zanetti final, Wojno, Tan, cierres viejos, amistoso del 23.

## Vie 25-dic 00:36 HT — Belderok: SIN PUJAR (sesión caída desde ~21:30 HT)
- A 12 min del cierre Hattrick pide login; Joan avisado dos veces, sin respuesta. No se pujó (iba en 14,000 a las 20:10 HT; tope 24,700). PRECIO FINAL PENDIENTE (id 518808403).
- No queda ningún jugador en `seguimiento` con cierre próximo salvo lo que diga watch-list. En `espera-aprobacion`: Wojno (sáb 26 10:24 HT), Szombati (vie 25 16:16 HT), Marli/Ramberg/Soykök vencidos.

## Vie 25-dic 00:40 HT — Sesión RESTAURADA con LOGIN MANUAL de Joan en tab-1 (host **www83**); JS VUELVE A FUNCIONAR
- Joan tecleó el login él mismo en la pestaña (~00:35 HT). `javascript_tool` responde de nuevo en hattrick.org → se pueden recrear los scripts de sessionStorage (método base64) cuando hagan falta. MEDIR cuánto dura esta sesión (hipótesis: la tarjeta de login guardado daba sesiones de <80 min).
- Caja 207,970 (−2,000 por las dos tarifas de listado).
- **Belderok: fuera de alcance** — a 8 min del cierre va en 72,420 (tope 24,700). No se pujó. Precio final pendiente.
- Corrección: a las 23:36 UTC dije a Joan que no había podido pujar por la sesión; con sesión tampoco se habría podido (72,420).

## Vie 25-dic 00:50 HT — Barrido completo con scripts (A: 29 filas, B: 13) y propuesta a Joan
- Sesión con login manual sigue viva (www83). Scripts SR/ROWS2/PG/TC recreados.
- Mejores candidatos (sueldo + TSI + ficha + TC), esperan sí de Joan: **Tucci** (vie 13:23 HT, tope 14,700, sympathetic), **Vandervorst** (sáb 16:13 HT, tope hasta 73,700 por piso de caja, pleasant; el más cerca de subir: sueldo 7.90 + TSI 7.99), **Soykök** (sáb 21:31 HT, tope 19,700, pleasant). Wojno y Tompor son NASTY → solo-info. Szombati descartado.
- Caja 207,970; si se ganan los tres: 207,970 − 108,100 = 99,870 ≈ piso (ajustar el último tope para quedar ≥100,000).
- Pendiente: precios finales de Belderok y Zanetti; cierres viejos.

## Vie 25-dic 02:30 HT — SESIÓN CAÍDA: el PANEL del navegador se cerró/reinició (sin pestañas) <2 h después del login manual
- tabs_context: browserOpen=false, 0 pestañas. Al reabrir, Hattrick pide login. La sesión manual duró entre 15 min y 1 h 55 (última actividad con sesión 00:50 HT).
- Conclusión [inferencia]: la sesión NO sobrevive al cierre/reinicio del panel del navegador (cookie de sesión), sea cual sea el método de login. Lo que hay que evitar es que el panel se cierre: Mac bloqueado/en reposo, app reiniciada, o el panel lateral cerrado.
- No hay opción visible de "recordarme" en el formulario (campos: Email or Login, Password, LOG IN).
- En riesgo: Tucci (vie 13:23 HT) si Joan lo aprueba; entrenamiento de las 03:30 HT (lectura, no urgente); alineación de liga dom 27.

## Vie 25-dic 03:46 HT — Revisión del entrenamiento NO REALIZADA (sesión caída)
- PENDIENTE por caída (hacer en cuanto haya sesión): leer /Club/Players/ (subidas de Jugadas, TSI), TeamEstimation, correr proyeccion/tsi/puestos, y poner alineación de liga dom 27-dic (775625021, fuera vs Utah Gurus: 3 interiores al 100 % + 2 extremos TM al 50 %; Petri y Malezieux en venta NO juegan) y del amistoso mié 30-dic (vs RRVFC). Reprogramada la revisión semanal para el vie 1-ene 02:45 UTC.

## Vie 25-dic 04:10 HT — Sesión restaurada (login manual de Joan, www84; trabajo en tab-2) y revisión del entrenamiento
- **LANG SUBIÓ a Jugadas 8** (PM8, Defensa 6, Anotación 6, TSI 2,610, 53 d). Nadie más subió: Choi 7 (TSI 2,570, forma 5), Brunello 7 (2,300), Kolczak 7 (1,450), Kijanowski 7 (1,300), Heinloth 7 (1,030), Yangki 7 (1,090), MacDonald 7 (650, forma 4); Mascort 8 (3,070), Sandbo 8 (1,640).
- TC de Lang (PM8+D6+Sc): mediana 133,140; comparables de TSI parecido: 90d/2550 → 100,000; 91d/3020 → 116,280; 110d/2180 → 183,600; el bajo 94d/1720 → 16,000. Venta realista ~100,000 [inferencia]. Propuesto a Joan: listar con salida 59,700; espera su sí.
- **Alineación de liga dom 27-dic (775625021) GUARDADA y verificada**: Carey; Peterson, Coppock, Whitaker; Yangki (ext. TM), Mascort, Choi, Brunello, MacDonald (ext. TM); Sanders, Gilland. Suplentes Nelson, Manning, Kijanowski, Atwood, Parker. Petri, Malezieux y Lang fuera.
- Precios finales: **Belderok 93,000**, **Zanetti 125,250** (topes 24,700): muy fuera de alcance.
- Pendiente: TeamEstimation + proyeccion/tsi/puestos; alineación del amistoso mié 30 (interiores Kolczak, Heinloth, Sandbo; extremo Kijanowski + un puesto libre al 50 %); cierres viejos (Acton, Włodarczak, Moua, Narducci).
- sessionStorage es por pestaña: en tab-2 no están los scripts (se usó JS en línea).

## Vie 25-dic 05:32 HT — SESIÓN CAÍDA con el panel ABIERTO (seed y tab-2 seguían ahí) → nueva hipótesis: caducidad por INACTIVIDAD
- La sesión del login manual de ~04:00 HT murió antes de las 05:31 HT sin que el panel se cerrara. Tabla de caídas desde el 24-dic (minutos sin actividad antes de encontrarla muerta): 45, 49, 80, 98, 84. Antes del 24-dic las sesiones aguantaban huecos de 90–110 min entre keep-alives.
- Lo que cambió el 24-dic: **venció Supporter (23-dic)**. Hipótesis [inferencia]: sin Supporter la sesión caduca tras ~30–45 min de inactividad. PRUEBA: en el próximo login, keep-alive cada 25 min y ver si aguanta.
- Amistoso mié 30-dic: MatchID **776600104** (RRVFC - Satoshian FC). Alineación pendiente.
- Tucci (13:23 HT) sin aprobación de Joan; barrido ligero no realizado (sin sesión).

## Vie 25-dic 07:55 HT — Sesión restaurada (login manual de Joan ~07:50 HT, www83, tab-2) y PRUEBA de keep-alive cada 25 min en marcha
- Keep-alive nuevo (25 min) armado a las 06:53 UTC. El keep-alive viejo de 100 min (08:14 UTC) NO se re-arma cuando llegue (un solo hilo).
- **Alineación del amistoso mié 30-dic (776600104, fuera vs RRVFC) GUARDADA y verificada**: Nelson; Simes, Parker, Manning; Kijanowski (ext. TM), Kolczak, Heinloth, Sandbo, Hausmann (ext. normal, puesto del 50 % LIBRE para una compra); Gilland, Atwood. Suplentes Whitaker, Sanders.
- Caja 207,970. Tucci va en 11,000 (2 pujas), mínimo 12,000, cierra 13:23 HT; SIN aprobación de Joan todavía.

## Vie 25-dic 08:05 HT — Joan dice SÍ a las 4 preguntas
- **Tucci** (518815286): pujar hasta 14,700; cierra hoy 13:23 HT (12:23 UTC). Tarea 12:08 UTC.
- **Lang** (517853821): LISTAR hoy 20:00 HT (19:00 UTC = 14:00 Florida) con salida 59,700 → cierra lun 28-dic 20:00 HT. Tarea 19:00 UTC.
- **Vandervorst** (518767684): hasta 73,700; cierra sáb 26 16:13 HT (15:13 UTC). Tarea 14:58 UTC.
- **Soykök** (517248560): hasta 19,700; cierra sáb 26 21:31 HT (20:31 UTC). Tarea 20:16 UTC.
- **REGLA NUEVA (aprobada)**: se puede pasar el tope en UN solo paso de puja, hasta +2,000, únicamente si esa puja nos deja como mejor postor; nunca un segundo paso.
- Piso de caja 100,000 sigue: caja 207,970 → antes de cada puja, tope efectivo = min(tope, caja − 100,000 − compras ya ganadas).
- Vie 25-dic 10:04 HT: sesión viva 2 h 14 min tras el login (pulsos cada 25 min) → la hipótesis de caducidad por inactividad sin Supporter se sostiene.
- Vie 25-dic 12:14 HT: sesión viva 4 h 24 min tras el login (pulsos cada 25 min).

## Vie 25-dic 13:09 HT — Tucci fuera de alcance (sin puja)
- Tucci (518815286): a 14 min del cierre iba en 21,000 (Selimto), 12 pujas, mínimo 22,000 → por encima del tope 14,700 y de la tolerancia de un paso (16,700). NO se pujó. [juego]
- Pendiente: leer precio final y comprador en el barrido de las 13:40 UTC y cerrar con watch-close / mercado close.
- Otro caso A58: sueldo 7.40 / TSI 7.90 con especialidad → el mercado paga el subnivel aunque el "Estimated Value" marque 12,700.
- Vie 25-dic 13:32 HT: Tucci cerró en 24,000 → Geen idee, Wel Bier (tope 14,700; sin puja). Sesión viva 5 h 42 min.
- Vie 25-dic 14:01 HT: revisión de amistosos — primer equipo OK (Booked: RRVFC fuera, mié 30-dic 22:50 HT, 776600104, alineación ya guardada); cantera: no toca hasta ~12-ene. Próxima revisión jue 31-dic 12:30 UTC (amistoso del 6-ene).

## Vie 25-dic 14:41 HT — Barrido (43 subastas, 13 nuevas) — sin candidatos nuevos para pujar
- Búsquedas A (Pases ≥5) y B (Defensa ≥6), 17 a, 25–95 d, Jugadas 7, TSI ≥1,400, puja ≤60,000 → ingestadas (total 1,018). sueldo.py + tsi.py a las 43.
- Siguen siendo los mejores los ya aprobados: Vandervorst (sueldo 7.89 / TSI 7.99; asking 40,000, sin pujas) y Soykök (7.05 / 7.74; 1,000).
- Solo-info (no proponer): Petschnig 518487649 (90 d, 7.70/7.71, pleasant, Def 2 → comparables de TSI parecido 2,000–4,000; cierra 28-dic 11:41 HT); Rathmanner 518615404 (67 d, TSI 2,450, promovido 12-dic con sueldo 7.01 → ~7.2 real, controversial 47 %; cierra 28-dic 10:42 HT); Bechtiger 518831294 (7.62/7.46, pleasant, ya en 30,000); Valdés 518258876 (33 d, 7.07/7.99, controversial, 20,000, cierra hoy 18:28 HT); Wojno y Tompor siguen (nasty).
- Narducci (516880435) vuelve a estar listado (cierra hoy 22:14 HT, 1 US$): cierre viejo sigue pendiente.
- Próximo barrido 20:15 UTC (con resumen diario).

## Vie 25-dic 15:15 HT — CAYÓ la sesión (resultado de la prueba de keep-alive)
- Login manual de Joan 06:50 UTC → viva en todos los pulsos hasta 13:49 UTC → a las 14:15 UTC redirige a /en-us/?ReturnUrl. Duró ~7 h (entre 6 h 59 y 7 h 25).
- La caída llegó 26 min después del último pulso (y con actividad intensa del barrido a 13:40–13:49) → NO fue por inactividad. [inferencia] El keep-alive sí evita la caducidad corta de ~45–100 min de ayer, pero hay otro límite: o una duración máxima de sesión (~7 h) o un reinicio del panel/app. Sin confirmar.
- Pendiente hoy con sesión: LISTAR A LANG 19:00 UTC (14:00 Florida, 59,700). Mañana: Vandervorst 15:13 UTC, Soykök 20:31 UTC. Avisado a Joan. Keep-alive pasa a 100 min hasta nuevo login.

## Vie 25-dic 20:00 HT — Lang NO listado (sin sesión) → PENDIENTE
- A las 19:00 UTC Hattrick pide login (sesión caída desde ~14:00 UTC). Listado de Lang (517853821, salida 59,700) queda PENDIENTE: hacerlo en cuanto Joan entre; cierra 72 h después del listado. Evitar que el cierre caiga de madrugada HT: si Joan entra muy tarde, preguntar/posponer a una hora con cierre entre 18:00–22:00 HT.
- Vie 25-dic 21:16 HT: barrido de las 20:15 UTC NO hecho (sin sesión). Próximo 04:10 UTC. Resumen diario dado a Joan.

## Sáb 26-dic 06:40 HT — Joan entró (www85). Pujas tempranas de cobertura
- Login manual de Joan ~05:35 UTC, host www85, en tab-2 (única pestaña). Caja 207,970. [juego]
- Ventas: Malezieux (49,700) 1 visita, 0 pujas; Petri (39,700) 2 visitas, 0 pujas; cierran dom 27-dic 20:09 HT. Poca tracción → si llegan sin pujas, proponer relistado más bajo.
- DECISIÓN (dentro de lo aprobado, topes sin cambio): como la sesión dura ~7 h y los cierres caen fuera de esa ventana, se puso YA la primera puja para no depender de tener sesión al cierre:
  - Vandervorst 518767684: 40,700 → "Highest Bid: 40 700 by Satoshian FC" (3 visitas, sin otros postores). Tope sigue 73,700. Dato nuevo: promovido de cantera el 20-dic → su sueldo (510) es de hace 6 días → Jugadas 7.89 entonces; TSI 7.99 → muy cerca de subir.
  - Soykök 517248560: 1,700 → "Highest Bid: 1 700 by Satoshian FC" (2 visitas). Tope sigue 19,700.
- Las tareas de puja al cierre (15:13 y 20:31 UTC) siguen: defender hasta el tope si hay sesión.
- Lang: listar hoy 17:30 UTC (18:30 HT) → cierre mar 29-dic 18:30 HT (12:30 Florida). Tarea programada.
- Keep-alive a 25 min reactivado.
- Sáb 26-dic 08:25 HT: sesión viva 1 h 50 min (www85; mi pestaña ahora es tab-3, tab-2 la usa Joan). Joan tiene un evento 'Pick a new winger' (Bowen 17 a Lateral 6 vs Kolar 27 a Lateral 9): recomendado Bowen (ambos valen 0–1,000 en mercado; sueldo ~270 vs ~760).
- Sáb 26-dic 10:35 HT: sesión viva 4 h. A las 09:52 HT: primeros en Vandervorst (40,700; 1 puja, 3 visitas) y Soykök (1,700; 1 puja, 2 visitas); Malezieux/Petri 0 pujas; plantilla 25 (extremo del evento sin fichar).
- Sáb 26-dic 12:45 HT: sesión viva 6 h 10 min (www85, pulsos cada 25 min).

## Sáb 26-dic 13:11 HT — Barrido (59 subastas; 26 nuevas) → 1 candidato: Scigliano
- Sesión viva 6 h 37 min a las 13:12 HT.
- **Scigliano 518748806** (17 a 80 d, Jugadas 7, Defensa 7, Lateral 5, Pases 3; TSI 2,330; sueldo 530 → Jugadas 7.77 al 19-dic, TSI 7.56). Asking 0, cierra mar 29-dic 12:34 HT (06:34 Florida). Controversial y dishonest (47 % riesgo de ánimo). Transfer Compare PM7+D7: mediana 76,220; parecidos 91d/1350→58,000, 67d/1630→79,000, 110d/1660→30,000, 27d/2380→153,000. → vale ~50,000–80,000 TAL CUAL (reventa pura) y más si sube a 8. Propuesto a Joan: tope 39,700 (espera-aprobacion), sujeto a piso de caja.
- Otros (solo-info): Esparon 518883133 (90 d, 7.53/7.90, Support, asking 0, 29-dic 12:39), Rodil 518864369 (77 d, 7.52/7.60, asking 0, 28-dic 17:52), Nourn 518876205 (25 d, 7.50/7.66, asking 0, 29-dic 10:07) — recién promovidos (sueldo = foto reciente) pero a ~4 entrenamientos.
- Vandervorst 40,700 (nuestra) y Soykök 1,700 (nuestra) siguen sin rival en la tabla.
- Sáb 26-dic 14:05 HT: sesión viva 7 h 30 min → supera la del 25-dic (cayó a ~7 h–7 h 25). No hay límite fijo de ~7 h; la caída del 25 tuvo otra causa (sin identificar; coincidió con el final del barrido de las 13:40–13:49 UTC).

## Sáb 26-dic 16:13 HT — COMPRADO Vandervorst por 40,700 (única puja)
- Cierre 16:13 HT: "Bidding is finished!", Highest Bid 40 700 by Satoshian FC; 1 puja, 5 visitas. Tope era 73,700. [juego]
- Caja tras la compra: 166,658 (207,970 − 40,700 − 612 de cargos). Plantilla 26.
- Amistoso mié 30-dic (776600104): Vandervorst de interior central (100 %) en lugar de Heinloth → "Orders have been saved". Resto igual (Nelson; Simes, Parker, Manning; Kijanowski TM, Kolczak, Vandervorst, Sandbo, Hausmann; Gilland, Atwood).
- Pleasant: 30 % de riesgo de baja de ánimo (avisado a Joan).
- A52/A59 confirmado al revés: una puja temprana a mínimo+700 en un jugador con pocas visitas se lo llevó sin competencia → nuevo aprendizaje A60 (pendiente de escribir en docs/aprendizajes.md): cuando la sesión no está garantizada al cierre, poner la primera puja temprano.
- Si se gana Soykök (20:31 UTC) ya serían 2 compras → pedir a Joan el sí para despedir a Yangki y MacDonald.
- Sesión viva 9 h 45 min.

## Sáb 26-dic 16:42 HT — CAYÓ la sesión (duró ~10 h)
- Viva a 15:16 UTC, caída a 15:42 UTC (login 05:35 UTC → ~9 h 41–10 h 07). El 25-dic cayó entre 13:49 y 14:15 UTC tras ~7 h. Duraciones distintas → no es un límite fijo; ambas caídas son a media mañana de Florida (8:49–9:15 y 10:16–10:42). [inferencia] Hipótesis nueva: Joan abre Hattrick en otro dispositivo/app a esa hora y Hattrick invalida esta sesión (sesión única). Preguntado a Joan.
- Pendiente con sesión: listar a Lang (17:30 UTC; franja 18:00–22:00 HT) y defender Soykök (cierra 20:31 UTC; somos primeros con 1,700).
- Sáb 26-dic 18:30 HT: Lang NO listado (sin sesión desde ~16:30 HT). Sigue PENDIENTE; el keep-alive lo lista si Joan entra entre 18:00 y 22:00 HT; si no, mañana dom 27 en esa franja.

## Sáb 26-dic 18:59 HT — Joan entró (www88). LANG LISTADO
- Login manual ~18:55 HT (17:55 UTC), host www88; mi pestaña sigue siendo tab-3.
- Lang (517853821): "Asking Price: 59 700 US$", Deadline 12-29-2026 18:59 HT (mar 12:59 Florida). Retención 88.79 % (27 días en el club). Lectura del cierre programada mar 29-dic 18:04 UTC.
- En venta: Malezieux 49,700 (1 visita, 0 pujas), Petri 39,700 (4 visitas, 0 pujas) → dom 27 20:09 HT. Soykök: seguimos primeros con 1,700 (1 puja, 4 visitas), cierra hoy 21:31 HT; tarea de puja 20:16 UTC.
- Keep-alive a 25 min reactivado.

## Sáb 26-dic ~19:05 HT — Joan CANCELÓ la venta de Lang. REGLA NUEVA de listado
- Error mío: listé a Lang para cerrar un martes 12:59 Florida. Joan lo corrigió: canceló la subasta él mismo (una subasta sin pujas SÍ se puede cancelar; yo no encontré el botón en ucOwnerActions — buscarlo la próxima vez en la ficha/pantalla de traspasos antes de decir que no existe).
- **REGLA (Joan, 26-dic):** las ventas se listan SOLO para que cierren en fin de semana (sáb/dom, 18:00–22:00 HT = 12:00–16:00 Florida). Si una fecha aprobada se corre, preguntar antes de listar. Aplica a Lang, Yangki, MacDonald y cualquier otra.
- Lang: relistar jue 31-dic ~19:30 HT (18:30 UTC) a 59,700 → cierra dom 3-ene. Tarea programada; la lectura de cierre del 29-dic quedó borrada.
- Respuestas de Joan hoy: no abrió Hattrick en otro dispositivo (hipótesis de sesión única descartada; caídas sin causa conocida). Pendiente su sí/no: Scigliano ≤39,700; listar (no despedir) Yangki/MacDonald a 2,700; login guardado en "Always allow".

## Sáb 26-dic ~19:20 HT — Puestos de entrenamiento (criterio de Joan: no entrenar a los que ya están para venta)
- Joan: Lang no debe jugar más; no gastar puestos en subniveles bajos de un jugador que se va a vender. Lang, Petri y Malezieux ya estaban fuera de liga (27-dic) y amistoso (30-dic).
- Amistoso 30-dic (776600104) cambiado y GUARDADO: Heinloth pasa a extremo derecho "Toward Middle" (50 %) en lugar de Hausmann (delantero, no entrenaba). Queda: Nelson; Simes, Parker, Manning; Kijanowski (TM), Kolczak, Vandervorst, Sandbo, Heinloth (TM); Gilland, Atwood.
- Propuesto a Joan: si se gana Soykök, entra de extremo TM en la liga del dom 27 en lugar de MacDonald (TSI 650).

## Sáb 26-dic ~20:50 HT — Joan: "Sí a estas 4 preguntas" (aprobaciones)
1. Amistoso 30-dic (776600104): Kijanowski a interior derecho (100 %) y Sandbo a extremo izq. "Toward Middle" (50 %) → HECHO, "Orders have been saved". Queda: Nelson; Simes, Parker, Manning; Sandbo (TM), Kolczak, Vandervorst, Kijanowski, Heinloth (TM); Gilland, Atwood.
2. Soykök por MacDonald en la liga del dom 27 si se gana hoy; MacDonald se lista jue 31-dic a 2,700 (NO despedir). Yangki se queda (2–4 entrenamientos de subir).
3. Jue 31-dic 18:30 UTC: listar Lang 59,700, Choi 89,700, Vandervorst 59,700 (si ya jugó el amistoso) y MacDonald 2,700 → cierran dom 3-ene. Tarea única programada (sustituye a la de Lang).
4. Scigliano: aprobado tope 39,700. Puja temprana puesta: "Highest Bid: 1 700 by Satoshian FC" (1 visita). Tarea de cierre mar 29-dic 11:19 UTC.
- Análisis de los 10 medios dado a Joan (subniveles: estimación del juego del 21-dic + entrenamiento del 25 + tsi.py): Vandervorst/Choi 7.9–8.0, Brunello 7.7–7.8, Mascort 8.6–8.8, Yangki 7.7–7.8, Heinloth 7.2–7.7, Kijanowski 7.0–7.5, Kolczak 7.3–7.4, Sandbo 8.0–8.3, MacDonald 7.2–7.5.

## Sáb 26-dic 21:31 HT — COMPRADO Soykök por 4,700
- Un rival (diedreifragezeichen95) subió a 3,000; respondí 4,700 a las 21:28 HT; "Bidding is finished", 3 pujas, 6 visitas. Tope 19,700. [juego]
- Caja 160,514 (incluye los 1,000 del listado cancelado de Lang, que NO se devuelven, y ~440 de cargos). Plantilla 27.
- Liga dom 27-dic (775625021) GUARDADA: Soykök extremo derecho "Toward Middle" en lugar de MacDonald. Queda: Carey; Peterson, Coppock, Whitaker; Yangki (TM), Mascort, Choi, Brunello, Soykök (TM); Sanders, Gilland. MacDonald fuera de los dos partidos; se lista jue 31-dic a 2,700.
- Pleasant ×2 esta semana (Vandervorst y Soykök): 30 % de riesgo de ánimo cada uno; avisado a Joan.
- Semana: 2 compras (45,400 en total). Sustitutos de Yangki/MacDonald conseguidos; Yangki se queda (decisión del 26-dic).
- Sáb 26-dic 21:50 HT: barrido de las 20:50 UTC NO ejecutado (Joan preguntó por el plan de puestos; puestos llenos y caja reservada para Scigliano). Próximo 04:15 UTC. Plan de puestos explicado a Joan (ver respuesta): semana 1 (27/30-dic) 100 %: Mascort, Choi, Brunello, Kolczak, Vandervorst, Kijanowski; 50 %: Yangki, Soykök, Sandbo, Heinloth. Scigliano (si se gana el 29) → extremo 50 % del amistoso por Sandbo. Tras ventas del 3-ene (Choi, Vandervorst): suben al 100 % Soykök y Heinloth/Scigliano.
- Sáb 26-dic ~22:00 HT: Joan BAJA el tope de Scigliano a 20,000 → operativo 19,700, sin tolerancia de un paso (nunca >20,000). Motivo: a 39,700 no era ganga (comps de su edad 30,000–79,000; venta realista 45,000–58,000 a ~90 d, neto 38,000–49,000). Error mío: propuse 39,700 mirando la mediana (76,220) y no los comparables de su edad (A57). Tarea de cierre reemplazada (mar 29-dic 11:19 UTC). Criterio de Joan: no comprar salvo ganga.
- Sáb 26-dic ~22:05 HT: **Joan corrige: tope de Scigliano = 21,000** y REGLA: los topes van en MILES REDONDOS (21,000, 23,000…), no en X,700; se siguen evitando las decenas de miles exactas. Deja sin efecto la parte de A59 de "tope en X,700" para los TOPES (las pujas X,700 sí las acepta el juego: 40,700, 1,700 y 4,700 entraron hoy). Sin tolerancia de un paso para Scigliano. Tarea de cierre reemplazada; memoria actualizada.

## Sáb 26-dic 22:27 HT — CAYÓ la sesión (duró ~3 h 20)
- Login 17:55 UTC (www88); viva a 21:01 UTC; caída a 21:27 UTC. Tres sesiones: ~7 h, ~10 h, ~3 h 20 → duración errática, no es límite fijo ni inactividad. Al caer, el panel del navegador estaba visible y tab-3 era la pestaña activa (Joan mirando/usando el panel). Causa sin identificar.
- Nada urgente hoy. Con sesión hacen falta: dom 27 19:25 UTC (cierres Malezieux/Petri, solo lectura), mar 29 11:19 UTC (Scigliano; ya somos primeros), jue 31 18:30 UTC (listados). Alineaciones de liga (27) y amistoso (30) ya guardadas.

## Dom 27-dic 04:22 HT — Joan entró (www82, en tab-3). Revisión completa
- Mi pestaña pasa a ser tab-4. Caja 157,386. Plantilla 27 (extremo del evento sin fichar). Entrenamiento: Playmaking, intensidad 100 %, resistencia 10 %.
- Ventas: Malezieux 49,700 (2 visitas, 0 pujas), Petri 39,700 (4 visitas, 0 pujas) → cierran HOY 20:09 HT. Compra: Scigliano 1,700 nuestra (1 puja, 1 visita), tope 21,000, mar 29 12:34 HT.
- Liga hoy 23:20 HT (775625021) verificada: Carey; Peterson, Coppock, Whitaker; Yangki (TM), Mascort, Choi, Brunello, Soykök (TM); Sanders, Gilland; supl. Nelson, Manning, Kijanowski, Atwood, Parker.
- Amistoso mié 30 (776600104) verificado: Nelson; Simes, Parker, Manning; Sandbo (TM), Kolczak, Vandervorst, Kijanowski, Heinloth (TM); Gilland, Atwood; supl. Whitaker, Sanders.
- Semana: gastos 46,628 vs ingresos 43,500 sin taquilla (partido fuera) → −3,128.
- Dom 27-dic 05:16 HT: barrido A (50 subastas, 11 nuevas ingestadas; B no ejecutado). Sin gangas claras → nada que proponer (criterio de Joan: solo gangas). Sesión viva 1 h tras el login de las 04:20 HT.
- Dom 27-dic 06:33 HT: sesión viva 2 h 13 min (www82, mi pestaña tab-4).
- Dom 27-dic 08:43 HT: sesión viva 4 h 23 min (www82).
- Dom 27-dic 10:53 HT: sesión viva 6 h 33 min (www82).
- Dom 27-dic 11:35 HT: tarea de cantera hecha (ver docs/cantera-plantilla.md). Sesión viva 7 h 15 min.
- Dom 27-dic 13:03 HT: sesión viva 8 h 43 min (www82).

## Dom 27-dic 13:11 HT — Barrido B (Defensa ≥6): candidato GIULIANO (ganga probable)
- 16 subastas (3 nuevas). **Vittorio Giuliano 518880758**: 17 a 68 d, Jugadas 7, Defensa 6, Anotación 6, TSI 2,700, sueldo 530 → Jugadas **7.87 medido AYER** (lo descubrieron los scouts del vendedor el 26-dic) y TSI 7.99 → sube con UN entrenamiento al 100 %. Pleasant + dishonest (30 %). Asking 10,000, 0 visitas, cierra mar 29-dic 14:39 HT (08:39 Florida).
- Valor: como Jugadas 7 + Defensa 6 de su edad 6,000–35,000 (TC); subido es el perfil de Lang (Jugadas 8 + D6 + An6): comps 100,000–183,600 (uno de 16,000 con TSI bajo).
- Propuesto a Joan: tope 23,000; entraría de interior 100 % en el amistoso del 30 (por Kijanowski, que vuelve al 50 % por Sandbo) → subiría el vie 1-ene → listar jue 7-ene para dom 10-ene. Caja: 157,386 − 21,000 (Scigliano) − 23,000 = 113,386 ≥ piso. Plantilla 29.
- Otros: Villegas 518875324 (82 d, TSI 2,590, 7.62/7.99, D6 Ext6, asking 0, 29-dic 21:41 HT) solo-info; Bant (7.11/7.48) no.
- Keep-alive dom 27-dic 14:13 UTC: sesión viva 10 h 53 min (login 03:20 UTC, www82). Ventas 13:47 UTC: Malezieux 3 visitas / Petri 5 visitas, 0 pujas; Scigliano seguimos con 1,700. Giuliano: esperando sí/no de Joan.
- Keep-alive dom 27-dic 16:23 UTC: sesión viva 13 h 03 min (login 03:20 UTC, www82). Ventas 15:31 UTC: Malezieux 5 visitas / Petri 6 visitas, 0 pujas.
- Keep-alive dom 27-dic 18:07 UTC: sesión viva 14 h 47 min. Ventas: Petri 43,000 (MFC Thomas Team, 4 pujas, 8 visitas); Malezieux 0 pujas, 7 visitas; Scigliano seguimos con 1,700.

## Dom 27-dic 20:25 HT — CIERRE DE VENTAS: Petri 60,000 y Malezieux 49,700
- **Petri → AS Flaver 60,000** (salida 39,700; pujas llegaron en las últimas 3 h: 42,000 → 43,000 → 46,000 → 60,000). Neto ~51,944; ganancia ~50,944 (costo 1,000).
- **Malezieux → Alamos Majestic 49,700** (única puja, a <1 h del cierre). Neto ~41,826 tras listado; −1,174 sobre costo 43,000 (flip en tablas; liberó puesto).
- Finanzas [juego]: Player Sales 95,507; **caja 252,892**. Plantilla 25.
- Lección: cierre de domingo 20:09 HT funcionó; las pujas llegan en las últimas 2–3 h aunque haya 0 visitas antes. Salida baja (Petri) generó guerra; salida alta (Malezieux) solo una puja al mínimo.
- Sesión viva 16 h 05 min (login 03:20 UTC).

## Dom 27-dic 21:16 HT — Barrido A (64 subastas, 21 nuevas) + resumen diario
- **Künzle 518918016**: 17a 62d, Jugadas 7, Pases 6, Extremo 6, TSI 2,260, sueldo 530 → 7.95 medido HOY (scouts 27-dic), TSI 7.99. Pleasant/fiery. Asking 0, 0 visitas. Cierra mié 30-dic 20:34 HT (14:34 Florida). Tope propuesto 33,000.
- **Arregui 518916177**: 17a 82d, Jugadas 7, Pases 6, TSI 1,700, sueldo 510 → 7.91 medido HOY (promovido 27-dic), TSI 7.99. Pleasant/temperamental. Asking 0, 0 visitas. Cierra mié 30-dic 18:55 HT (12:55 Florida). Tope propuesto 27,000.
- Referencia de hoy: Petri (Jugadas 7 + Pases 6, 52 d) se vendió en 60,000 SIN subir.
- Giuliano: sigue sin pujas (asking 10,000, 2 visitas). Barrido B no corrido en esta franja.
- Todos en espera-aprobacion: NO se puja sin el sí de Joan. Caja 252,892; con los 4 topes (21+23+33+27 = 104,000) quedarían 148,892.
- Sesión viva 17 h (login 03:20 UTC).
- Keep-alive dom 27-dic 22:01 UTC: sesión viva 18 h 41 min (login 03:20 UTC, www82). Künzle, Arregui y Giuliano: esperando sí/no de Joan.
- Lun 28-dic 00:11 UTC: LIGA jornada 7: Utah Gurus 2–1 Satoshian FC (Sanders 9'; posesión 52 %/50 %; ocasiones 5–5). Alineación jugada: Carey; Whitaker, Coppock, Peterson; Soykök, Brunello, Choi, Mascort, Yangki; Gilland, Sanders (los 5 medios entrenan). Sesión viva 20 h 51 min.
- Keep-alive lun 28-dic 02:21 UTC: sesión viva 23 h 01 min (login dom 03:20 UTC, www82).

## Lun 28-dic 04:44 HT — Barrido amplio pedido por Joan (68 subastas PM7 17a 25–95 d, TSI ≥1,600)
- Joan (27-dic noche): cubrir los puestos vendidos con los mejores precio/beneficio a 1–3 semanas de subir; **carácter pleasant o mejor** (Scigliano es controversial → no subir más su puja sin su sí); aprovechar cierres entre semana.
- Ranking por subnivel (sueldo reciente / TSI): Künzle 7.95 (pleasant, mié 20:34 HT), Arregui 7.91 (pleasant, mié 18:55), Giuliano 7.87 (pleasant, mar 14:39), Schulte 7.70 (SYMPATHETIC, mar 21:08), da Cruz 7.65 (pleasant, HOY lun 12:29), Villegas 7.62 (pleasant, mar 21:41). Descartados: Petschnig (93 d), Ayala (85 d, ya en 20,000), resto <7.55.
- Dato propio (débil, perfiles mezclados): cierres con precio final en la base — entre semana n=36 mediana 39,000; fin de semana n=27 mediana 101,000.
- Topes propuestos: Künzle 33,000; Arregui 27,000; Giuliano 23,000; Schulte 17,000; Villegas 13,000; da Cruz 11,000. Parar al ganar 5 (plantilla 30). Todo en espera del sí de Joan.
- Liga J7: 1–2 en Utah Gurus; mediocampo igualado ("poor – very high" ambos), posesión 52/50.
- Lun 28-dic (dom noche Florida): Joan fija regla §11 (calidad primero; pleasant o mejor; excepciones solo con PRIORIDAD ALTA/URGENTE). Scigliano → no subir puja. Los 6 candidatos pleasant/sympathetic siguen en espera de su sí.
- Lun 28-dic (dom noche Florida): docs/reglas.md reescrito (versión 2, IDs por sección O/A/C/V/E/P/Y/X/H, estándar para agregar reglas en §0, tabla de sustituidas). Aprobado por Joan. Pendiente: V-05 (precio de salida) y el sí a los 5 candidatos.
- V-05 fijada (salida = no perder + 12,000/sem al 100 % + 6,000/sem al 50 %, con tope de cordura). Los precios de los listados del jue 31-dic (Lang, Choi, Vandervorst) se recalculan ese día con V-05 y Transfer Compare; los 59,700/89,700 del texto de la tarea quedan obsoletos. Compras: objetivo 3 (Giuliano, Schulte, Künzle); Arregui suplente; da Cruz fuera. Sin sí de Joan todavía.
- H-06/H-07 + tools/frescura.py (control de datos viejos). Añadidos a comparables.csv: ventas propias Petri y Malezieux y las 10 ventas del TC de Giuliano. VENCIDOS a atender: ventas.csv (último dato 27-nov), entrenamientos/estimación/plantilla (falta el entrenamiento del vie 25-dic y las altas/bajas desde el 21-dic).

## Lun 28-dic 05:20 HT — Datos al día, pujas aprobadas y sustitutos
- Joan aprobó (27-dic noche Florida): pujar por **Giuliano (tope 23,000)** y **Künzle (tope 33,000)**, sin perseguir por encima del tope. Puestas: Giuliano 11,000 y Künzle 1,000 (somos primeros en ambos). Tareas de defensa: mar 29-dic 13:24 UTC (Giuliano) y mié 30-dic 19:19 UTC (Künzle).
- Máximo 2 compras; entran en los puestos que liberan Choi y Vandervorst el dom 3-ene. Esta semana NO se desplaza a Kolczak (3,000; sube ≈15-ene), Kijanowski (7,000; sube ≈8-ene si sigue al 100 %) ni Vandervorst.
- **Sustitutos propuestos (EN ESPERA del sí de Joan; nombres nuevos):** Schulte 518894315 (sympathetic, 7.70, 2 entrenamientos, tope 11,000, cierra mar 29 21:08 HT) y Nourn 518876205 (popular, 27 d, 7.50, 3 entrenamientos, tope 17,000, cierra mar 29 10:07 HT). Solo se usan si se pierde Giuliano o Künzle.
- Corrección: Petri se vendió como Jugadas 8 + Pases 6 (subió el 11-dic), no como Jugadas 7.
- Datos: plantilla, entrenamiento del 25-dic, 95 ventas de TC en 10 perfiles; estimacion-juego congelada (era de Supporter).
- Keep-alive lun 28-dic 04:31 UTC: sesión viva 25 h 11 min (login dom 03:20 UTC, www82).
- **CORRECCIÓN 04:32 UTC: SESIÓN CAÍDA.** El pulso de las 04:31 UTC abrió una pestaña nueva ("seed") y Hattrick pidió login. La última acción con sesión fue ~04:25 UTC (lectura de Transfer Compare de Nourn) → duró ~25 h 05 min (login dom 03:20 UTC). Pista nueva: tab-4 ya no existía y el panel del navegador se recreó (solo queda la pestaña "seed"), o sea que la caída coincide con un reinicio/cierre del panel del navegador, no con inactividad. Avisado a Joan. Pujas ya puestas (no dependen de la sesión hasta el cierre): Giuliano 11,000 y Künzle 1,000. Próxima acción que necesita sesión: barrido 12:11 UTC; defensa de Giuliano mar 29-dic 13:24 UTC. Mi pestaña ahora: "seed" (ya no tab-4).
- Lun 28-dic 12:11 UTC: barrido NO ejecutado (sin sesión desde ~04:30 UTC; comprobado 04:57, 06:38, 08:19, 10:00, 11:41 y 12:11 UTC). Reprogramado 20:12 UTC. Sin leer: cierre de da Cruz (11:29 UTC).
- Lun 28-dic 20:12 UTC: barrido NO ejecutado (sin sesión desde ~04:30 UTC; ~16 h). Reprogramado 04:12 UTC. mercado-subastas y watchlist empiezan a quedar viejos (último dato 28-dic 04:44 HT).
- Mar 29-dic 04:13 UTC: barrido NO ejecutado (sin sesión desde el 28-dic ~04:30 UTC; ~24 h). Reprogramado 12:14 UTC. Cierre de Giuliano hoy 13:39 UTC: sin sesión no se podrá defender (puja puesta 11,000).
- Mar 29-dic 11:19 UTC: tarea vieja "Puja Scigliano" disparada; NO se puja (C-02/O-03: controversial; Joan fijó la regla el 27-dic) y además no hay sesión. Cierra 11:34 UTC con nuestra puja de 1,700 puesta: si nadie la superó, lo habremos comprado en 1,700 (leer al recuperar sesión). Cloudflare apareció a las 09:34 UTC y ya no aparece a las 11:19 UTC.
- Mar 29-dic 13:24 UTC: defensa de Giuliano NO ejecutada (sin sesión; puja puesta 11,000). Hallazgo: la ficha pública se abre sin login y el título da el club actual → sirve para saber quién ganó. Scigliano figura en "First FC Island Horses" (no Satoshian FC) 2 h después de su cierre → aparentemente no lo compramos. Giuliano sigue en St.Ritz F.C. (aún no cierra). Comprobación del resultado programada 13:52 UTC.
- Mar 29-dic 13:52 UTC (ficha pública): **Giuliano PERDIDO** → Lolo72190 FC (nuestra puja quedó en 11,000; no se defendió por falta de sesión; precio final por leer). Scigliano sigue en First FC Island Horses (no lo compramos). Schulte sigue en Kleines Ferkelchen (cierra 20:08 UTC). Künzle: única puja viva (1,000; tope 33,000; mié 19:34 UTC).
- Mar 29-dic 20:15 UTC: barrido NO ejecutado (sin sesión ~40 h). Schulte cerró 20:08 UTC sin puja nuestra. Reprogramado 04:15 UTC.
- Mié 30-dic 04:16 UTC: barrido NO ejecutado (sin sesión ~48 h). El panel del navegador se volvió a recrear (la app de Claude en la Mac se reabrió entre la 01:32 y las 04:16 UTC). Reprogramado 12:17 UTC.
- Mié 30-dic 17:00 UTC: sin sesión (~60 h). Aviso (a) al teléfono ENVIADO (Künzle). Keep-alive sigue cada 240 min.
- Mié 30-dic 19:19 UTC: defensa de Künzle NO ejecutada (sin sesión; puja puesta 1,000, tope 33,000).
- Mié 30-dic 19:50 UTC (ficha pública): **Künzle PERDIDO** → Domingo FC. Precio final por leer al recuperar sesión. Ya no queda ninguna puja viva. Huecos de Choi/Vandervorst (desde dom 3-ene) siguen sin sustituto: hace falta barrido con sesión.
- Mié 30-dic 20:18 UTC: barrido NO ejecutado (sin sesión ~64 h). Reprogramado 04:19 UTC.
- Jue 31-dic 04:19 UTC: barrido NO ejecutado (sin sesión ~72 h). Reprogramado 12:20 UTC.
- Jue 31-dic 12:20 UTC: barrido NO ejecutado (sin sesión ~80 h). Reprogramado 20:21 UTC.
- Jue 31-dic 12:30 UTC: revisión de amistosos NO ejecutada (sin sesión); reintento 18:31 UTC.
- Jue 31-dic 16:30 UTC: sin sesión (~84 h). Aviso (b) al teléfono ENVIADO (listados).
- Jue 31-dic 18:30 UTC: listados NO ejecutados (sin sesión). Reintentos: keep-alive 20:31 UTC y último intento 21:30 UTC; si no, pasan al jue 7-ene (preguntar a Joan).
- Jue 31-dic 20:21 UTC: barrido NO ejecutado (sin sesión ~88 h). Reprogramado 1-ene 04:22 UTC.
- Jue 31-dic 21:30 UTC: último intento de listados NO ejecutado (sin sesión ~89 h). **Lang, Choi, Vandervorst y MacDonald NO se listaron**: pasan al jue 7-ene (18:00–22:00 UTC, cierre dom 10-ene), pendiente de que Joan confirme o diga otra cosa. Consecuencia: puestos de Choi/Vandervorst no se liberan hasta ~10-ene → sin compras hasta entonces (C-14). Choi tendrá ~95 d al listar.

## Jue 31-dic 21:33 UTC (22:33 HT) — SESIÓN RECUPERADA (Joan hizo login; host www89) y LISTADOS HECHOS
- Sesión caída ~89 h (28-dic 04:30 → 31-dic 21:33 UTC). Mi pestaña "seed". OJO: usé fetch en página para leer 4 fichas y Cloudflare respondió con challenge en 2 → confirmado: SOLO navegación normal, nunca fetch.
- Caja 260,093 (New Signings 0 esta semana → Scigliano no se compró). Amistoso 30-dic: RRVFC 8–0 Satoshian; Vandervorst jugó IM 94' (ya se puede vender).
- LISTADOS (Joan: "lista a los jugadores", confirmando hora; 22:34–22:37 HT, dentro de V-01), cierre dom 3-ene:
  - Lang 517853821 (PM8 D6 Sc6, 59 d, TSI 2,610): salida 67,000 (V-05: (11,000+1,000+4×12,000)/0.8888); cierra 22:34 HT; retención 89.20 %. TC PM8+D6+Sc: 89,000–100,000 los más bajos de 90+ d; mediana 133,140.
  - Vandervorst 518767684 (PM7 P6, 76 d, TSI 2,070): salida 62,000 (V-05: (40,700+1,000+12,000)/0.8595); cierra 22:35 HT; retención 85.95 %. TC PM7+P6: mediana 52,500; sin especialidad TSI 2,130 96 d = 80,000; varios en 1,000.
  - Choi 516944810 (PM7 D7, 88 d, TSI 2,570, forma 5): salida 62,000 = punto de no perder (V-05 daba ~129,000 → tope de cordura; 85 % del esperado quedaba bajo el no-perder, se usa el no-perder); cierra 22:36 HT; retención 89.12 %. TC PM7+D7: mediana 108,500 pero de su edad sin especialidad 12,000 (83 d) y 58,000 (91 d, Powerful); 91,000–255,000 con especialidad.
  - MacDonald 518291831: salida 2,700; cierra 22:37 HT; retención 89.35 %.
- Pendiente con sesión: entrenamiento vie 1-ene (subidas Choi/Vandervorst), amistoso 6-ene, precios finales de la watchlist, barrido.
- Jue 31-dic 22:03 UTC: SESIÓN CAÍDA otra vez, solo ~30 min después del login (21:33 UTC); última página con sesión 21:37 UTC (/Club/Finances/). Hipótesis: Joan entró a Hattrick en otro navegador/dispositivo (cierra esta sesión) o cerró sesión; antes aguantaba 25 h con pulsos de 25 min. Las 4 ventas siguen listadas (no dependen de la sesión).
- Vie 1-ene 02:45 UTC: revisión del entrenamiento PENDIENTE por falta de sesión (caída desde 31-dic ~22:00 UTC). HALLAZGO: la ficha pública de un jugador EN VENTA muestra sus habilidades sin login. Leído así: **Choi subió a Jugadas 8** (TSI 2,570 → 2,970, forma 6, 89 d) y **Vandervorst subió a Jugadas 8** (TSI 2,070 → 2,290, resistencia 5, 77 d). Ambos con la subasta abierta (cierran dom 3-ene 22:35/22:36 HT; salidas 62,000). Pujas/visitas no se ven sin sesión. Falta con sesión: plantilla/entrenamientos.csv del resto, alineación liga dom 3-ene, amistoso 6-ene. Tarea reprogramada para vie 8-ene.
