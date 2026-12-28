# Aprendizajes — registro único

Aquí se anota **todo** lo que vamos aprendiendo del juego: hipótesis, conclusiones y errores. Es el paso previo a las reglas.
- Cada entrada tiene: fecha, qué creemos, evidencia, **estado** y dónde se aplica.
- Estados: **hipótesis** (idea por probar) · **en prueba** (se están juntando datos) · **confirmado** (pasa a `docs/reglas.md`) · **refutado** (se deja escrito para no repetirlo).
- Flujo: aprendizaje nuevo → se anota aquí el mismo día → si se confirma con datos, se convierte en regla y se cita la sección → si falla, se marca refutado.
- Aprendizajes de un jugador concreto: `docs/tesis-de-compras.md` (y se resumen aquí si son generales).
- Datos de apoyo: `data/subastas-seguidas.csv` (cierres y precios), `data/trafico.csv` (conectados por hora), `data/tesis.csv`, `docs/historico/base-de-precios.md` (comparables).

## A. Mercado — comprar

| ID | Fecha | Aprendizaje | Evidencia | Estado | Se aplica en |
|---|---|---|---|---|---|
| A1 | 26-nov | El precio lo decide cuántos pujan, no el perfil: perfiles casi iguales cierran entre 2,000 y 30,000 el mismo día. | 17 subastas del 27–28 nov | confirmado | reglas §2.4 |
| A2 | 26-nov | Pelear contra el autobid de un rival solo sube el precio y revela su techo. | Stas (26-nov), Vega (30-nov) | confirmado | reglas §2.3 |
| A3 | 29-nov | Las subastas se pierden en cifras redondas: usar X3,000 / X7,000. | percepción de Joan; Salemi 15,000, Girolamo 20,000 | en prueba | reglas §2.2 |
| A4 | 1-dic | Con empate de autobids gana el más antiguo: poner el tope pronto. | Sigdel 28,000; D'Angelo 53,000 | confirmado | reglas §2.3 |
| A5 | 3-dic | La puja visible horas antes no dice nada del cierre. | Sylvestre 1,000 → 24,000; D'Angelo 8,000 → 309,060; Kiziński | confirmado | reglas §2.4 |
| A6 | 3-dic | Los 17 años con <25 días se pagan con una prima enorme que se pierde al entrenar; la franja 25–75 días es la barata. | PM7+D6: ≤24d mediana 108,130 vs ≥25d 3,500 | confirmado | reglas §2.7 |
| A7 | 4-dic | Precipicio de los 18: PM9+P6 vale ~393,500 con 17 y ~66,000 con 18. | Transfer Compare 4-dic | confirmado | reglas §2.8 |
| A8 | 4-dic | Pases paga mucho más que defensa como secundaria. | PM8+P6 168,000 vs PM8+D6 99,500 | confirmado | reglas §2.6 |
| A9 | 7-dic | El mejor escalón visto: PM7+P7 (mediana 39,500) → PM8+P7 (mediana 303,000; mínimo 167,280 incluso con 107 días). | Transfer Compare 7-dic | en prueba (falta una operación propia) | topes de Bjelkåsen/Orman |
| A10 | 6-dic | TSI alto **para el perfil y la forma** anticipa subida de nivel. | Ferrán (1,240, forma 5) y Mascort (1,880) subieron en 1 semana; contraejemplo Petri (1,330) | en prueba | reglas §4 |
| A11 | 6-dic | No comprar PM6 ni PM7 sin secundaria 6: no tienen reventa. | Algeier, Bajer, Vohidov, Yangki, MacDonald (medianas 1,000–2,500) | confirmado | tesis; reglas §6.1 |
| A12 | 6-dic | Con topes bajos no se gana ni lo normal: los perfiles útiles cierran sobre su mediana. | Sylvestre 24,000, Leduc 17,000, Savinen 69,000 perdidos | confirmado | topes contra comparables |
| A13 | 7-dic | **Pujar por subastas que cierran en horas de poco tráfico** (madrugada y mañana HT, entre semana) debería salir más barato. | A favor: nuestras compras más baratas cerraron Mon 07:13 (Ferrán 11,000) y Tue 11:14 (Petri 1,000). En contra: Amestoy 816,000 (Fri 09:17), Mileder 233,580 (Sat 08:53), Ziętarski 51,000 (Fri 05:54). Con 49 cierres registrados **no hay patrón claro**: los autobid se dejan puestos horas antes. | hipótesis (datos mixtos) | a igualdad de candidatos, preferir el que cierra en hora valle; medir |
| A14 | 5-dic | Varios compradores repiten (KP Wicher Rabowice, Asterion Athletic): compiten por nuestro mismo perfil y usan autobid. | Sigdel, Carmi, Sylvestre, Hutniczak | en prueba | vigilar postor al fijar tope |

Cómo se va a probar A13: en `data/subastas-seguidas.csv` ya se guarda la hora de cierre y el precio final; se añade la mediana del perfil cuando se conozca y se compara precio/mediana por franja horaria y día. Revisar cuando haya ≥30 cierres con mediana.

## B. Mercado — vender

| ID | Fecha | Aprendizaje | Evidencia | Estado | Se aplica en |
|---|---|---|---|---|---|
| B1 | 6-dic | El margen está en cruzar el nivel visible: vender el día que sube. | Ferrán 11,000 → 63,240 | confirmado | reglas §3.2, §4 |
| B2 | 6-dic | Cerrar la subasta en horas de más conectados (19:00–23:30 HT, fin de semana). La subasta dura 72 h exactas. | Ferrán cerró dom 23:32 con 59 pujas; conectados: sáb 19:41 13,591 · dom 20:41 11,989 · lun 00:50 6,735 · lun 02:30 2,958 | en prueba (una sola venta) | reglas §3.1 |
| B3 | 6-dic | Salida en 1,000 atrae pujas y hotlists. | Ferrán | en prueba | reglas §3.3 |
| B4 | 6-dic | Listar cuesta 1,000 y el club cobra 85–93%: lo que vale ~1,000 se despide. | Algeier (caja −1,000 al listar) | confirmado | reglas §3.4 |
| B5 | 6-dic | La mediana del perfil sobreestima a los de más edad (~35% menos desde 70 días). | Ferrán 63,240 vs 99,500 | hipótesis (un caso) | reglas §3.8 |
| B6 | 29-nov | Un jugador sin demanda no se vende ni barato. | Freeman a 2,000: sin comprador | confirmado | no listar sin comparables |
| B7 | 6-dic | Listar antes de la actualización del viernes a un jugador que va a subir hace que cierre en domingo ya con el nivel nuevo. | Ferrán (listado jue 23:32 como PM7, subió vie 03:30) | hipótesis (arriesgado si no sube) | — |

## C. Entrenamiento y alineaciones

| ID | Fecha | Aprendizaje | Evidencia | Estado | Se aplica en |
|---|---|---|---|---|---|
| C1 | 29-nov | Nadie repite puesto de entrenamiento en la semana: cuentan los mejores 90 minutos. | página de entrenamiento del juego | confirmado | regla de puestos |
| C2 | 3-dic | Al 50% un PM7 tarda ~67 días: solo sirve si tiene ≤40 días de edad. | cálculo sobre 4.8 semanas al 100% | en prueba | reglas §5.3 |
| C3 | 7-dic | Cambiar a dos jugadores entre 100% y 50% no cambia el dinero total, solo qué venta llega antes. | análisis Cociorvă/Heinloth | confirmado (aritmética) | decidir por urgencia de edad |
| C4 | 6-dic | Con tres aprendices de 17 años en el medio perdemos el mediocampo en liga. | 8–0 vs _Barbarians_ (70% posesión rival) | confirmado | asumido: entrenamiento > resultado |
| C5 | 5-dic | El primer clic en "Send Orders" a veces no guarda. | amistoso 9-dic, entrenamiento juvenil | confirmado | reglas §5.7 |

## D. Cantera

| ID | Fecha | Aprendizaje | Evidencia | Estado | Se aplica en |
|---|---|---|---|---|---|
| D1 | 6-dic | Entrenamiento principal revela nivel actual; secundario revela potencial; uno por informe; ≥44 min en puesto. | comunidad (hattrick-youthclub) + nuestros datos | confirmado | reglas §7.2 |
| D2 | 6-dic | Con un solo scout el prospecto queda seleccionado al llamar, PERO no entra hasta pulsar "Recruit to youth team" (corregido 8-dic: Rossi estuvo 2 días sin reclutar). | Rossi | confirmado | reglas §7.4 |
| D3 | 6-dic | Hasta ahora ningún potencial revelado pasa de 5. | 9 jugadores con datos | en prueba | decisión de continuidad ~6-ene |
| D4 | 8-dic | El informe elige al azar entre los elegibles: meter 5 desconocidos en el medio diluye el dato que buscamos. Dejar un solo elegible. | manual + HY; alineación 12-dic mal planteada | hipótesis | reglas §7.6 |
| D5 | 8-dic | El valor de un juvenil lo marca la especialidad y completar habilidades a los 17a0d; un PM7 simple no paga los 160,000/temporada. | hilo r/hattrick + nuestros precios de mercado | en prueba | docs/cantera-optimizacion.md |
| D6 | 8-dic | "Jugar creativamente" en juveniles aumenta eventos y revela especialidades. | comunidad (artículo HT 22542, solo resumen) | hipótesis | reglas §7.8 |

## E. Operación

| ID | Fecha | Aprendizaje | Evidencia | Estado | Se aplica en |
|---|---|---|---|---|---|
| E1 | 25-nov | Sin sesión se pierden subastas. | Conor Ross; Avduievskyi (4-dic) | confirmado | keep-alive; avisar |
| E2 | 5-dic | La sesión cae al cerrar el panel o si Joan entra desde otro dispositivo. | caídas del 4 al 6-dic | en prueba | operacion.md |
| E3 | 6-dic | Antes de despedir, abrir la ficha y revisar por qué se fichó. | casi se despide a Aguilera (prospecto de entrenador) | confirmado | reglas §1.5 |
| E4 | 6-dic | No ejecutar bucles largos de clics en páginas del juego: marcó ~80 avisos como leídos. | buzón, 7-dic | confirmado | scripts cortos y acotados |
| E5 | 3-dic | El buscador corta en 100 resultados: usar segundo filtro. | barridos 3–6 dic | confirmado | operacion.md |

## Errores propios (para no repetir)
- Proponer despedir a Aguilera sin revisar su ficha (E3).
- Presentar el cambio Cociorvă/Heinloth como ventaja clara cuando era casi neutro (C3).
- Topes iniciales demasiado bajos frente a comparables (A12).
- Dar por buena la estimación de valor del juego para MacDonald/Yangki (20,850 y 25,182) cuando las ventas reales del perfil son 2,500 y 1,000.

### Notas 7-dic (pendiente clasificar)
- **A14 (hipótesis):** poner el autobid tarde nos hace perder empates: en Turbaiievs nuestro tope (109,000) igualó el de un autobid más antiguo y quedó él. Si un objetivo es prioritario, conviene tener el autobid puesto pronto; el límite de un autobid a la vez obliga a elegir cuál.
- **A15 (dato):** Kočević (PM7, cierre lun 20:19 HT) ya estaba en 68,000 seis horas antes del cierre: los topes de otros se revelan antes de la hora pico, no solo en el último minuto.
- **A16 (dato, 7-dic):** los perfiles PM7 con buena secundaria y ≤60 días cierran muy por encima de la mediana de Transfer Compare cuando el cierre cae en hora pico: Kočević 182,580 (lun 20:19 HT, 8,973 online) y Turbaiievs ya en 205,020 a 16 h del cierre. Nuestros topes (67,000 y 109,000) estaban calibrados a la mediana, no a la cola alta por edad. Apoya A13: buscar cierres en horas valle, porque en hora pico no competimos con este presupuesto.
- **A17 (dato, 8-dic):** Turbaiievs (PM7 P8 W6 D5, 17a54d, TSI 4,060) cerró en 459,000 un martes 12:40 HT con 6,724 conectados: 3.1x la mediana de Transfer Compare. El cierre en hora media NO lo abarató → A13 (cierres en hora valle) no aplica a perfiles premium multi-skill; la mediana de Transfer Compare subestima mucho a los ≤60 días con TSI alto. Regla práctica: si TSI > ~3,500 con 17 años, no es un objetivo para nuestro presupuesto.
- **A18 (dato, 8-dic):** Hera (PM7 P6, 41d, TSI 1,700 "alto para su perfil") cerró en 76,000, el doble de la mediana PM7+P6 (35,000–58,000). Tres de tres: el mercado YA paga el TSI alto. Los topes deben partir del valor tras subir de nivel (PM8+secundaria), no de la mediana del nivel actual.
- **A19 (confirmado, 8-dic):** primera subasta ganada frente a rivales activos: Brunello 73,000 con tope 117,000. Un tope holgado + puja manual escalonada en los últimos minutos gana; el rival manual (Portizuelo) subía +2,000 cada ronda en el último momento y se rindió en 71,017. El autobid ajeno (Palsonis) tenía tope ~45,000. Regla: el tope debe dejar ≥30–40 % de holgura sobre el precio esperado.
- **E (operación, 8-dic):** no se puede poner un segundo autobid ni moverlo mientras hay uno activo (solo "Place bid" o comprar autobid extra, que no usamos). Para un segundo objetivo: puja manual con presencia en el cierre. Y: si me interrumpen antes de programar el disparador, el cierre se pierde → programar el disparador ANTES de cualquier otra cosa.
- **C (entrenamiento, 11-dic):** Petri (PM7 P6, TSI 1,330 al comprar por 1,000) subió a PM8 en su 2.º entrenamiento al 100 %. Segundo acierto del criterio "TSI alto para el perfil + puja de apertura". El TSI previo a subir fue 1,540; tras subir 1,830.
- **E (operación, 11-dic):** Hattrick empezó a responder con reto de Cloudflare a los fetch en página. No saltarlo: navegación normal únicamente.
- **A20 (confirmado, 11-dic):** los veteranos mono-habilidad no valen nada: 27a PM9 Head mediana 1,750; 27a W9 mediana 1,000; y un 17a W6 D5 mediana 1,000. Los "regalos" del juego (picks) no son un activo vendible; elegir por sueldo bajo o utilidad deportiva, no por reventa.
- **A21 (balance, 11-dic):** de 9 compras con tesis, las de mejor retorno fueron las pujas de apertura de 1,000–11,000 con TSI alto y sin competencia (Ferrán +43,196 realizado; Petri PM8 por 1,000; Mascort PM8 por 42,000). Las subastas "calientes" con TSI alto se van a 2–4x la mediana. Estrategia de reposición: muchas pujas de apertura baratas en cierres de hora valle, no guerras de puja.
- **B (venta, 11-dic) — corrección importante:** la especialidad explica gran parte de las medianas altas. PM9+P6 17a: con especialidad 265,000–500,000; sin especialidad 128,000–225,000 (salvo ≤50d: 430,440). PM8+P6 sin especialidad ≈ 100,000–175,000 y casi no cae con la edad (94–96d: 141,000–144,000). Regla: toda proyección se hace con ventas del MISMO estado de especialidad; al comprar, la especialidad vale dinero real.
- **A22 (dato, 12-dic):** el TSI alto NO garantiza subida inmediata: Choi lleva 2 entrenamientos al 100 % con TSI en rango de PM8 (2,220 → 2,380) y sigue en PM7; Janahi (TSI 2,350) tampoco muestra subida tras cambiar de club. "Cerca de subir" significa 1–4 semanas, no 1–2. Para compras caras, exigir edad ≤65d (margen de 5 entrenamientos) y un perfil que conserve valor si no sube.

## Revisión del 12-dic-2026 (detalle en docs/historico/revision-2026-12-12.md)
- **A23 (confirmado):** el retorno salió de compras baratas (1,000–11,000) con TSI alto; las de 42,000–73,000 solo han pagado en 1 de 4 hasta ahora.
- **A24 (confirmado):** 8 subastas perdidas por ≤2,000 con topes en miles redondos. Regla: tope = valor objetivo + 5–10 %, terminado en cifra no redonda (p. ej. 34,700), y autobid puesto pronto (el empate lo gana el más antiguo).
- **A25 (confirmado):** el perfil con más margen para nosotros es PM7 + Pases 6–7 (PM8+P6 ~120,000 sin especialidad; PM8+P7 ≥167,000). Defensa 6 solo si cuesta ≤11,000. Defensa 7: edad ≤65d.
- **A26 (confirmado):** proyectar y pujar con ventas del mismo estado de especialidad; con especialidad el mismo jugador vale 1.5–3x.
- **C7 (confirmado):** usar cada viernes Training → Team training estimation: da la semana tope de subida (peor caso). Regla de compra por edad: edad actual + semanas de la estimación × 7 < 100 días.
- **C8 (dato):** medio puesto añade 3–4 semanas por nivel; nadie con fecha límite cercana debe estar al 50 %.
- **Proceso:** hasta el 12-dic no había un registro semanal estructurado de entrenamientos; creado `data/entrenamientos.csv`.
- **A27 (dato, 12-dic):** hasta un PM8 "pelado" vale algo si se vende antes de ~90 días: mono PM8 mediana 13,000 (con especialidad 26,000–54,000); PM8+D5 sin especialidad ~21,000. Con ≥97 días cae a 1,000–2,000. No despedir aprendices PM7 que caben en un puesto libre del 50 %: rinden +10,000–25,000 por un sueldo de ~400/sem. Error mío: propuse despedirlos sin mirar Transfer Compare del perfil ya subido.
- **A28 (análisis, 12-dic) — ¿por qué salieron baratas nuestras gangas?** No fue la hora: Petri cerró mar 11:14 HT (1 puja, 5 visitas), Ferrán lun 07:13 (1 puja, 9 visitas), Cociorvă sáb 19:37 en plena hora pico (única puja), MacDonald vie 20:38, Kijanowski mié 18:08. Lo común: perfil "soso" (una sola secundaria en 6, sin especialidad o especialidad poco buscada, TSI 1,200–1,600, 25–65 días), salida en 0–1,000 y casi nadie mirándolo. Lo que encarece: especialidad, 2+ secundarias, ≤20 días, TSI >2,000 y muchas visitas/hotlists. Señal operativa: el contador "bids / views / hotlists" de la ficha mide la demanda en vivo.
- **A29 (hipótesis):** pujar pronto delata el interés (el jugador pasa a mostrar puja y postor; N.K. Quaternik pone 1,000 en decenas). Mejor una sola puja manual en los últimos 5–10 minutos sobre listados con ≤1 puja, ≤5 visitas y 0 hotlists.
- **A30 (dato):** de 6 compras baratas (≤13,000), 2 subieron en 1–2 entrenamientos (Ferrán, Petri), 2 van bien (Lang, Cociorvă) y 2 flojas (Heinloth, Kijanowski). La subida rápida tiene parte de azar (subnivel oculto); el negocio funciona por volumen y por costo bajo, no por acertar siempre.
- **A31 (confirmado con datos, 12-dic):** la especialidad decide la reventa tal cual. PM7+P6 ≤70d: sin especialidad mediana ~8,500; con especialidad ~76,000. PM7+D6: ~1,500 vs ~33,000 (Powerful 89,000–129,500). PM7+P7: ~47,000 vs 76,500–238,000. → Los que tienen especialidad se pueden revender sin entrenar; los que no, solo valen entrenados.
- **A32 (regla, 12-dic):** tope justo por encima del racimo de cierres (17,700 / 29,700), no por debajo (11,700–13,700): con el tope bajo ganábamos ~35 % y perdíamos muchas por 1,000–2,000.
- **A33 (confirmado, 13-dic):** la edad pesa más que la habilidad en el precio de los de 17 años: PM7+D6 vale 36k–1.2M con 3–7 días, 24–46k con 32–37 días y 11–22k con 53–64 días.
- **A34 (regla, 13-dic):** tope reducido a 15,700 para 56–62 días (salvo Powerful/Technical y Defensa 7); desde 63 días solo se anota el precio.
- **O9 (operación, 13-dic):** la sesión de Hattrick también se pierde cuando su servidor se reinicia (www85 dio 404 y pidió login). Keep-alive cada 150–200 min. Tras cada login cambia el host y se pierde sessionStorage: recrear scripts PG/ROWS/SR/TH/CL.
- **A35 (dato, 18-dic):** con dos semanas al 50 % un PM7 puede subir (Cociorvă). Sandbo subió en su 2.º entrenamiento al 100 %.
- **A36 (corrección, 18-dic):** el 14-dic concluí que el tope duro de 35,700 estaba por debajo del mercado. Era prematuro: de 17 subastas seguidas, 8 cerraron por debajo de nuestro tope (6,000–32,000). Los topes sirven si se puja por todos.
- **A37 (dato, 18-dic):** el precio a T−3 minutos no es el final (Basagot 38,000 → 138,720).
- **A38 (costo de la pausa, 18-dic):** en cuatro días sin pujar cerraron 8 jugadores bajo tope, entre ellos Danino (Pases 6 Technical) en 15,000 y Amaro Manuel (Defensa 7) en 20,000.

- **A39 (dato, 19-dic) — dos mercados distintos según la edad.** 41 cierres leídos (12–19 dic), Jugadas 7 con Pases/Defensa 6–7 y carácter limpio:
  - Menores de 30 días: mediana ~150,000 (Heuss 40,000 · Isidoro 59,000 · Håkansson 70,380 con TSI 980 · Plöckinger 100,000 · Mayeux 198,000 · Moyo 213,180 · Dalmo 263,000 · Vogt 299,000 · Aubert 792,000 · Välitalo 1,170,000). Excepciones baratas: Høy 17,000, Danino 15,000.
  - 30–58 días: muy disperso (6,000 a 147,900; mediana ~32,000).
  - 59–76 días: mediana ~14,000 (Joorits 2,000 · Fauerby 4,000 · Heinen 9,999 · Polićević 13,000 · Nobre 14,000 · Viart 15,000 · Köhle 22,000 · Yanogo 33,000 · van den Brink 52,035 · Hughes 53,000 · Vu 58,140; fuera de rango Lhakpa Om 308,000 y Soares 384,000).
  - Dos Pases 7 con TSI alto y 68–70 días se vendieron en 9,999 y 15,000 (Heinen TSI 2,040; Viart TSI 2,740), cuando PM8+Pases 7 se vende en 167,000–320,000 incluso con 80–107 días. Es la clase T: ahí está el margen, no en los recién salidos de cantera.
  - Consecuencia: nuestra puja en Dalmo (38,000) estaba a 1/7 del cierre. No perseguir menores de 30 días salvo que a T−4 sigan bajo tope.
- **A40 (dato, 19-dic):** el club retiene 87.45 % de una venta con 14 días de antigüedad del jugador (sube hasta 93 % a las 16 semanas), no 85 % fijo. La ficha propia muestra "Estimated Value" (Cociorvă PM8+D6: 261,800). La ficha de venta permite "Schedule Sale".

## Aprendizajes del 20–21 dic-2026

- **A41 (corrección propia, 21-dic) — Transfer Compare ya era regla y dejé de aplicarla.** La herramienta está documentada desde el 28-nov y `docs/reglas.md` §2.4 manda fijar el tope contra ella. Entre el 13 y el 20-dic propuse topes y precios de venta solo con nuestros cierres y con "Estimated Value". Regla reforzada: ningún tope ni precio de venta se propone sin leer la mediana de Transfer Compare ese mismo día. Cómo se abre y se lee: `docs/guia-web-hattrick.md` §2; método completo: `docs/precios.md`.
- **A42 (dato, 21-dic):** "Estimated Value" de la ficha es la MEDIA de las 10 ventas de Transfer Compare (Petri y Sandbo 170,682; Bodos 211,660; Malezieux 139,050). Por eso no dependía de edad ni TSI. Usar la mediana.
- **A43 (dato, 21-dic):** medianas ≥25 días: Jugadas 8+Pases 6 129,000 · Jugadas 8+Defensa 6 59,120 · Jugadas 7+Defensa 7 139,500 · Jugadas 7+Pases 6 16,000. Subir de 7 a 8 con Pases 6 multiplica por ocho; Pases 6 vale el doble que Defensa 6 en nivel 8. Serie completa en `data/medianas-perfil.csv`.
- **A44 (dato, 21-dic):** las medianas de nivel 8 con secundaria 6 bajaron ~40 % entre el 28-nov y el 21-dic (Jugadas 8+Pases 6: 246,000 → 129,000). No proyectar ventas con medianas viejas.
- **A45 (dato, 20-dic):** el domingo por la tarde paga 3–10 veces nuestros topes: Al-Meslmani (Pases 7, 69 d) 306,000; Bucur (65 d) pasó de 4,000 a 60,000 en las dos últimas horas. Es la mejor franja para vender y la peor para comprar.
- **A46 (dato, 21-dic):** de 18 a 58 días el mercado se parte en dos (bajo 40,000 o sobre 130,000). Los cierres de lunes 17–20 h HT del perfil Jugadas 7+Pases 6 fueron 36,000–39,001: un tope de 29,700 pierde por poco; 40,400 los cubre.
- **A47 (error propio, 20-dic):** Kolotilin (Defensa 6, 18 d) cerró en 24,000, bajo su tope de 27,700, y no pujamos porque había quedado en `solo-info` tras comprar a Kolczak. Al cambiar de plan hay que revisar los `solo-info` que encajan en el plan nuevo.
- **A48 (regla del juego, 21-dic) [oficial]:** un jugador solo se puede listar si jugó al menos un partido con nosotros, y no más veces que partidos haya jugado. Afecta a las reventas: una compra para revender tiene que jugar un partido antes de listarse. Deuda máxima por pujas más sueldos: 200,000.
- **A49 (dato, 21-dic):** la cuenta tiene Supporter Gold hasta el 23-dic-2026; no sabemos qué páginas dependen de él (`docs/guia-web-hattrick.md` §8).
- **A50 (mercado, 21-dic) [juego]:** el salto de valor al subir de Jugadas 7 a 8 es mayor en perfiles "baratos" de lo que suponíamos (A27 decía PM8 mono ≈ 13,000): medianas ≥25 d leídas con Transfer Compare usando de "proxy" a un jugador ya listado con el perfil destino: PM8+Pases 5 = 34,000; +Lateral 3–5 = 41,000; +Defensa 3–5 = 80,500; +Anotación 3–5 = 77,000; PM8+P6+Defensa 3–5 = 246,000; PM8+D6+Lateral 3–5 = 117,000. Los mismos perfiles en Jugadas 7 valen 1,500–4,500. Truco: Transfer Compare acepta cualquier playerId, así que la mediana del perfil DESTINO se lee con un jugador que ya lo tenga.
- **A51 (mercado, 21-dic) [juego + inferencia]:** los menores de 25 días se pagan 300,000+ sin importar el subnivel (Laurent 399,000; Miró 334,000+). El mercado también descuenta parcialmente el TSI alto en los baratos (Acton, mediana de perfil 2,000, iba en 16,000 a 2 h del cierre). El cuello de botella del "flip" no son los candidatos sino los puestos de entrenamiento: solo hay 2 al 50 % libres (Yangki, MacDonald) hasta el 8-ene.
- **A52 (fuente nueva, 21-dic) [comunidad]:** Hattrick Codex (hattrickcodex.com) resume estudios del foro; resumen y diferencias con lo nuestro en `docs/referencia/10-hattrick-codex.md`. Lo accionable: amistoso juvenil entrena 80 %; varias promociones por semana desde 2024 (verificar); cada traspaso arriesga ánimo; Technical/Support reforzadas el 10-nov-2026.
- **A53 (herramienta, 21-dic) [comunidad + inferencia]:** el sueldo es una foto de las habilidades el día del cumpleaños; con la fórmula del Manual no escrito se saca el subnivel de Jugadas de ese día (`tools/sueldo.py`). Saracco: 7.82–8.00 a los 17a0d, coincide con el TSI → dos estimadores independientes.
- **A54 (regla del juego, 21-dic) [comunidad]:** riesgo de baja de ánimo al comprar: sympathetic/popular 0 %, pleasant 30 %, controversial 47 %, nasty 69 %; al vender es al revés (popular 27 %, sympathetic 22 %, pleasant 12 %, controversial/nasty 0 %). Las reservas de la junta no retienen ventas de mediocampistas normales.
- **A55 (venta, 22-dic) [juego]:** Cociorvă (Jugadas 8 + Defensa 6, 45 d) listado con salida 1,000 y cierre martes 19:51 HT dejó solo 22,737 netos, con mediana de perfil 59,120. Una sola puja hasta la última hora. En adelante: precio de salida cerca del punto de equilibrio (o ~60 % de la mediana) y cierre en domingo por la tarde HT.
- **A56 (operación, 22-dic):** el login de Hattrick en el navegador integrado se pierde cuando la app/panel se reinicia (dos veces en 24 h; costó la puja de Saracco, que cerró en 30,000 con tope 39,700). Para cierres importantes: comprobar sesión 2–3 h antes y avisar a Joan con margen, no 15 min antes.
- **A57 (precios, 22-dic) [juego]:** las medianas de Transfer Compare se mueven rápido (PM8+P6: 129,000 → 97,500 en 24 h) y mezclan TSI muy distintos. Para estimar una venta hay que mirar los comparables de TSI y edad parecidos, no la mediana: para Jugadas 8 + Pases 6 con TSI ~1,800 y 65–85 días, 60,000–62,000. Corrige a la baja la expectativa de Malezieux (~+9,000) y el tope de cualquier reventa.
- **A58 (precios, 22-dic) [juego]:** el mismo perfil visible (Jugadas 7 + Pases 6) cerró entre 3,000 y 213,000 el mismo día; lo que separa es el TSI (subnivel) y la edad. Gris (PM7+D6+W5, subnivel ~7.8) se fue a 116,000, la mediana de su perfil ya subido. Los jugadores a punto de subir con TSI alto no se compran baratos; las gangas reales son los de TSI bajo, que son justo los que no nos sirven.
- **A59 (pujas, 23-dic) [juego]:** Geurts se perdió en 14,000 con tope 14,700: como pujamos en miles cerrados, los 700 del tope no sirvieron (el mínimo siguiente era 15,000). Para aprovechar el tope entero, la primera puja debe ser mínimo+700; así nuestra escalera cae en X,700 y la última puja posible coincide con el tope.

## A60 — Listar solo para cierre en fin de semana; una subasta sin pujas se puede cancelar (26-dic-2026)
- Regla de Joan: una venta se lista únicamente si su cierre (72 h exactas) cae en sábado o domingo entre 18:00 y 22:00 HT. Si la fecha aprobada se corre, se pregunta antes de listar; nunca "listar en cuanto haya sesión".
- Una subasta propia sin pujas se puede cancelar desde el juego (lo hizo Joan con Lang). [juego]
- Cuando la sesión no está garantizada al cierre de una compra aprobada, poner la primera puja (mínimo+700) con horas de margen: Vandervorst se ganó así con una sola puja (40,700; tope 73,700).

## A61 — Topes en miles redondos (regla de Joan, 26-dic-2026)
- Los topes se fijan en miles redondos (21,000; 23,000; 33,000), nunca en decenas de miles exactas (20,000 → 21,000) y ya no en X,700. Corrige A59 en lo que toca a topes.
- Al responder una puja se usa el mínimo que pide el juego; no se suma 700.
- Antes de proponer un tope, comparar con los comparables de la MISMA franja de edad, no con la mediana del perfil (Scigliano: mediana 76,220 pero los de 67–110 días cerraron 30,000–79,000 → 39,700 no era ganga).

## A62 — Calidad primero: no proponer candidatos que incumplan reglas sin prioridad declarada (27-dic-2026)
Joan: "no tiene sentido saltarse las reglas y comprar jugadores de mala calidad al menos que asignemos la compra como prioridad alta o urgente". Error mío: propuse a Scigliano (controversial) apoyándome en la relajación del 21-dic, cuando no había urgencia. Regla: ver docs/reglas.md O-02, O-03 y C-02. Los barridos solo proponen pleasant o mejor.
