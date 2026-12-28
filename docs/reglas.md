# Reglas de juego de Satoshian FC

Documento único de reglas vigentes. Si algo aquí contradice un apunte viejo de `pendientes.md` o del log, manda este archivo. Cada regla lleva su origen: [Joan] = instrucción directa; [lección] = aprendida de un caso real, con el caso citado.
Última revisión: 7-dic-2026.
Los aprendizajes se anotan primero en `docs/aprendizajes.md` (hipótesis → en prueba → confirmado); solo lo confirmado se vuelve regla aquí.

## 1. Aprobaciones y límites
1. Claude propone y ejecuta solo con aprobación de Joan. Excepción: alineaciones para aprovechar el entrenamiento (actuar e informar). [Joan, 29-nov]
2. Acciones irreversibles (despedir, vender, comprar) se aprueban por nombre. [Joan]
3. Nunca perseguir una puja por encima del tope aprobado. [Joan, 27-nov]
4. Claude no escribe contraseñas ni compra Credits/autobids extra. No se ingresan credenciales en sitios externos.
5. Antes de despedir a alguien, abrir su ficha y revisar para qué se fichó. [lección: Aguilera es el prospecto de entrenador y estuvo a punto de despedirse el 6-dic]

## 2. Compras
1. Carácter: pleasant o mejor; controversial y nasty fuera salvo compra marcada PRIORIDAD ALTA/URGENTE (ver §11). [Joan, 27-nov; relajada 21-dic; restablecida 27-dic]
2. Nunca pujar ni poner topes en decenas de mil redondas (10,000, 20,000…): usar X3,000 / X7,000. [Joan, 29-nov]
3. Un solo autobid gratis a la vez: ponerlo de una vez al tope en el objetivo prioritario y pasarlo al siguiente cuando cierre. Los rivales suelen tener autobid; con empate gana el autobid más antiguo. [lección: D'Angelo, Sigdel]
4. **El tope y el precio de venta se fijan contra la mediana de Transfer Compare leída ese mismo día** (`docs/precios.md`), corregida por edad y hora de cierre; nunca contra la puja visible ni contra "Estimated Value" (que es la media). Las pujas tempranas no indican el precio final. [lección: Sylvestre 1,000 → 24,000; D'Angelo 8,000 → 309,060]
5. Tope orientativo: puesto de 100% ≤ 35–40% de la reventa esperada; puesto de 50% ≤ 15–20%. Subir el tope solo si la reventa lo aguanta.
6. Perfiles que más rinden: (a) PM7 con pases 6+ (PM8+P6 mediana 168,000; PM9+P6 a los 17 años mediana 393,500); (b) jugadores "a punto de subir" (ver 4).
7. Prima de edad: los 17 años con menos de ~25 días se pagan carísimo y esa prima se pierde al entrenar; los de 25–75 días son la franja barata. Preferir la franja barata salvo que el joven pueda llegar a PM9.
8. Precipicio de los 18: un PM9+P6 de 17 años vale ~393,500 y con 18 ~66,000. Todo aprendiz se vende antes de los 17a100d. [lección: comparables 4-dic]
9. Preferencia por jugadores estadounidenses (sin recargo de extranjeros). [Joan, 25-nov] En la práctica se ha comprado por perfil y precio; mantener como desempate.
10. Límite de compras: lo fija Joan en cada ronda (8 hasta el 5-dic; +2 aprobadas el 6-dic).

12. **Hora de cierre al comprar (hipótesis A13, en medición).** A igualdad de perfil y precio, preferir subastas que cierran en horas de poco tráfico (00:00–12:00 HT entre semana). Los datos hasta ahora son mixtos: no pagar más ni cambiar de objetivo solo por la hora. [Joan, 7-dic]
11. **Tesis por compra.** Cada compra se registra el mismo día en `docs/tesis-de-compras.md` y `data/tesis.csv`: por qué creemos que da dinero, nivel y precio de venta esperados, fecha esperada, fecha límite (17a100d) y qué invalidaría la tesis. Sin tesis escrita no se puja. [Joan, 7-dic]

## 3. Ventas
1. **Hora de cierre en tráfico alto.** Toda subasta nuestra debe cerrar en horas de más usuarios conectados. La subasta dura exactamente 72 horas: el jugador se lista a la misma hora del día en que queremos que cierre, tres días antes. [Joan, 6-dic]
   - Franja objetivo provisional: **19:00–23:30 HT** (13:00–17:30 Florida), mejor sábado o domingo; el domingo ~23:20 HT coincide con los partidos de liga. Evidencia hasta ahora: conectados leídos en la cabecera del juego (`data/trafico.csv`) y el caso Ferrán (cierre dom 23:32 HT, 59 pujas).
   - Para cerrar en domingo hay que listar el jueves; para sábado, el miércoles. Si el jugador sube de nivel el viernes 03:30 HT, listar ese mismo viernes en la franja → cierra lunes por la noche HT.
   - Nunca listar de madrugada HT (00:00–08:00): cerraría de madrugada.
   - La franja se recalibra con los datos: cada visita registra hora y conectados en `data/trafico.csv`.
2. Vender el mismo día en que el jugador sube de nivel (el precio se decide por el nivel visible). [lección: Ferrán]
3. Salida en 1,000 para atraer pujas y hotlists tempranos; el mercado pone el precio. [lección: Ferrán 1,000 → 63,240]
4. Listar cuesta **1,000 US$** de tarifa (no reembolsable) y el club recibe 85–93% del precio según el tiempo en el club (85.41% a los 3 días, 87.04% a los 11, 93% desde 16 semanas). Jugadores cuyo perfil se vende en ~1,000 se despiden, no se listan. [lección: Algeier, 6-dic]
5. Se puede cancelar una venta solo durante los 10 minutos siguientes a listarla.
6. La venta se liquida al terminar el partido si el equipo está jugando en ese momento. [observado: Ferrán]
7. **Cierre de tesis.** Al vender (o dar de baja) a un jugador comprado se completa su ficha en `docs/tesis-de-compras.md`: resultado, ganancia, si acertamos y el aprendizaje; lo repetible pasa a estas reglas. [Joan, 7-dic]
8. La mediana del perfil sobreestima a los jugadores de más edad: descontar ~35% a partir de los 70 días. [lección: Ferrán 63,240 frente a 99,500]

## 4. La jugada "a punto de subir" (lección Ferrán)
Ferrán: comprado 11,000 (PM7 D6 Technical, 17a61d, TSI 1,240 con forma 5); subió a PM8 en el primer entrenamiento; vendido en 63,240 a los 7 días.
1. Buscar PM7 de 17 años con 25–75 días, defensa o pases 6+, y **TSI alto para su perfil y su forma** (señal de subnivel alto). Referencias: PM7+D6 fresco 700–1,000 (Heinloth 690); PM7+P6 fresco 790–1,000; alto ≥1,700 (Mascort 1,880 al comprar, subió en 1 semana).
2. Entran al 100% en el primer partido posible y tienen prioridad sobre los jóvenes que tienen tiempo de sobra.
3. Se listan el día que suben.
4. El TSI orienta, no garantiza. [contraejemplo: Petri TSI 1,330, no subió en su primera semana]

## 5. Entrenamiento y alineaciones
1. Se entrena Jugadas, 3-5-2 en liga y amistoso; el entrenamiento manda sobre el resultado. [Joan]
2. 10 puestos por semana: 6 interiores al 100% (3 por partido) y 4 extremos al 50% (2 por partido, orden "Toward Middle"). Nadie repite puesto de entrenamiento en la semana. Detalle en `docs/regla-puestos-entrenamiento.md`. [Joan, 29-nov]
3. Los de mayor retorno esperado van al 100%; los demás al 50%. Al 50% solo PM7 con ≤40 días de edad; nunca PM6.
4. Preferencia de Joan (27-nov): no mover jugadores entre 100% y 50% salvo decisión expresa.
5. Jugador comprado para entrenar entra en el siguiente partido sin esperar instrucción. [Joan, 29-nov]
6. Carey, Coppock y Peterson solo juegan partidos oficiales; Nelson en amistosos. [Joan, 2–5 dic]
7. Verificar siempre el texto "Orders have been saved": el primer clic en "Send Orders" a veces no guarda. [lección, 5-dic]

## 6. Plantilla y sueldos
1. Sobrantes: despedir si su perfil se vende en ~1,000; listar solo si las ventas reales superan claramente la tarifa. [Joan, 6-dic]
2. Aguilera se conserva hasta poder convertirlo en entrenador (~20-mar-2027).

## 7. Cantera
1. El marcador no importa; se alinea para revelar habilidades.
2. Entrenamiento principal = revela nivel actual; secundario = revela potencial (uno por informe, jugador con ≥44 min en puesto de entrenamiento). Para cribar potencial de jugadas: Pases principal + Jugadas secundario. [comunidad + nuestros datos, 6-dic]
3. En medio y extremos solo jugadores cuyo potencial de jugadas no se conoce.
4. Llamar al scout cada semana; con un solo scout el prospecto queda seleccionado por defecto (declinar si no interesa).
5. Punto de decisión ~6-ene-2027: seguir (10,000/semana) solo si aparece potencial ≥7 en una habilidad principal, o ≥6 con especialidad.
6. Revelado dirigido: en los puestos que entrenan la habilidad buscada, un solo jugador con dato desconocido; el resto, jugadores con ese dato ya conocido. [8-dic]
7. Un solo caballo: principal y secundario según el mejor prospecto; no combinar Jugadas+Extremo ni Defensa+Extremo; evitar Individual. [comunidad, 8-dic]
8. Táctica "jugar creativamente" en partidos juveniles para revelar especialidades; amistoso cada 3 semanas siempre. [comunidad, 8-dic]
9. Scout: tipo "cualquiera"; aceptar 15 años con actual ≥5 o potencial ≥6 o especialidad. Detalle en docs/cantera-optimizacion.md.

## 8. Operación
1. Leer el host (wwwNN) con tabs_context antes de navegar; trabajar en una pestaña de fondo propia.
2. La sesión se cae si se cierra el panel o si Joan entra desde otro dispositivo; avisar una sola vez por caída.
3. Sin sesión se puede leer el dueño de un jugador en el título de su ficha pública.
4. Registrar cada evento en el repo y hacer push; `pendientes.md` es el estado vivo.

## 9. Añadidos del 20–21 dic-2026
1. **Reventas y la regla de listado.** Solo se puede listar a quien jugó al menos un partido con nosotros (y no más veces que partidos jugados). Toda compra para revender se alinea una vez, en un puesto que no quite entrenamiento, antes de listarla. [oficial; A48]
2. **Vender en fin de semana por la tarde** (sábado o domingo 18:00–22:00 HT); comprar lejos de esa franja. [A45]
3. **Menores de 18 días: no se persiguen.** Solo se anotan sus cierres. [A39, `docs/precios.md` §4]
4. **Al cambiar de plan, revisar los `solo-info`** de la watchlist que encajen en el plan nuevo antes del siguiente cierre. [A47]
5. **Herramientas externas:** solo las del catálogo CHPP y solo si Joan las autoriza él mismo en `chpp.hattrick.org`. [`docs/herramientas-externas.md`]
6. Los topes vigentes y el límite de plantilla del momento están en `pendientes.md`; las clases de compra, en `docs/clases-de-compra-2026-12-19.md`.

## 10. Decidir con las herramientas (obligatorio desde el 21-dic-2026) [Joan]
Ninguna propuesta de compra, venta o reparto de puestos se hace sin correr antes las herramientas propias. Detalle y uso: `docs/herramientas/README.md`.
1. **Compra (tope):** mediana de Transfer Compare del candidato y del perfil al que llegaría → `tools/tsi.py` y `tools/psicotsi.py` (subnivel; si difieren más de 0.3 no fiarse) → `tools/htms.py` (competencia esperada) → `tools/proyeccion.py scout` (cuándo sube y con qué edad) → `tools/puestos.py --con …` (si hay puesto y cuánto suma a la cartera). El tope sale de ahí y se cita en la propuesta.
2. **Venta:** mediana de Transfer Compare del día → `tools/venta.py listar` (hora) y `neto` (cuánto queda).
3. **Puestos y alineaciones de la semana:** `tools/proyeccion.py equipo` y `tools/puestos.py`; se alinea según su tabla salvo motivo anotado. En liga, el resto de puestos sale de `tools/calificaciones.py optimizar`, y después del partido se corre `predecir --real` para medir el error.
4. **Viernes tras el entrenamiento:** releer Training estimation, añadirla a `data/estimacion-juego.csv`, actualizar `data/plantilla.csv` y correr `proyeccion.py equipo`, `tsi.py equipo` y `puestos.py`.
5. Si una herramienta falla o contradice al juego, se dice en el reporte y se anota en `docs/aprendizajes.md`.

- (21-dic) Compras 'cerca de subir': además de TSI y Transfer Compare, correr `tools/sueldo.py`; si el sueldo y el TSI no coinciden en subnivel alto, bajar el tope o descartar.
- (21-dic) [Joan] **Siempre buscar amistoso**, del primer equipo y de la cantera: comprobar cada semana que hay uno reservado; si no, entrar al pool de amistosos y retar rivales. El reingreso automático al pool del primer equipo depende de Supporter (vence 23-dic): desde entonces, hacerlo a mano cada jueves.
- (21-dic) [Joan] Carácter: se RELAJA la prohibición de comprar 'controversial'/'nasty' para flips ('relájala a ver qué sale pero siempre alértame'). Se pueden proponer y comprar, pero SIEMPRE avisando a Joan del carácter y del riesgo de ánimo (controversial 47 %, nasty 69 %) en la propuesta y al comprar. Esta línea sustituye a las menciones anteriores de 'no comprar controversial/nasty'. **[SUSTITUIDA el 27-dic-2026 por §11: pleasant o mejor salvo prioridad alta/urgente.]**
- (21-dic) [Joan] Cantera: no contratar más ojeadores por ahora ('esperemos mejor').

## 11. Calidad primero; las excepciones solo con prioridad declarada (Joan, 27-dic-2026)
1. **Objetivo permanente de compras:** comprar los MEJORES jugadores al MEJOR precio, pesando tres cosas: rentabilidad (precio de compra vs. venta esperada), beneficio (cuán cerca está de subir: 1–3 entrenamientos) e impacto del carácter en el equipo.
2. **Carácter: pleasant o mejor** (pleasant, sympathetic, popular, beloved). Vuelve a ser la norma. Controversial y nasty quedan fuera por defecto. Esta línea sustituye la relajación del 21-dic (§10, línea "Carácter").
3. **No saltarse las reglas para comprar jugadores de menor calidad.** Las reglas de este documento (carácter, edad ≥25 días, subnivel cerca de subir, topes, piso de caja, cierres de venta en fin de semana) no se relajan por conveniencia ni porque "haya un hueco".
4. **Única excepción:** que Joan (o Claude con su aprobación explícita) marque la compra como **PRIORIDAD ALTA o URGENTE**. Solo entonces se puede proponer un jugador que incumpla alguna regla, diciendo cuál incumple y por qué compensa. Sin esa marca, el candidato no se propone.
5. Toda propuesta de compra lleva: subnivel estimado (sueldo/TSI y fecha de la medición), entrenamientos para subir, carácter, tope en miles redondos, venta esperada y qué regla incumple (si alguna; normalmente "ninguna").
6. Efecto inmediato: Scigliano (controversial) no cumple; no se sube su puja de 1,700 salvo prioridad declarada.
