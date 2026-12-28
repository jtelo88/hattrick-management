# Reglas de juego de Satoshian FC

Documento único de reglas vigentes. Si algo aquí contradice un apunte de `pendientes.md`, del log o de otro documento, **manda este archivo**.
Versión 2 — reescrita el 27-dic-2026 (aprobada por Joan). La versión anterior está en el historial de git (`git log docs/reglas.md`).

## 0. Cómo se usa y cómo se mantiene este documento (estándar)

**Identificador.** Cada regla tiene un ID fijo: letra de sección + número (`C-07`). Los IDs no se reutilizan ni se renumeran.

| Letra | Sección |
|---|---|
| O | Objetivo y prioridades |
| A | Aprobaciones y límites |
| C | Compras |
| V | Ventas |
| E | Entrenamiento y alineaciones |
| P | Plantilla y caja |
| Y | Cantera (youth) |
| X | Operación |
| H | Herramientas y registro |

**Formato de cada regla.** Una línea con: `ID · regla en imperativo · [origen, fecha] · estado`.
- Origen: `Joan` (instrucción directa), `lección: caso` (aprendida de un caso real), `oficial` (manual del juego), `comunidad`, `datos` (nuestra base).
- Estado: `firme` (se cumple siempre) o `hipótesis` (se aplica, pero está en medición y puede cambiar).

**Para agregar una regla:**
1. Elegir la sección; usar el siguiente número libre de esa letra.
2. Buscar si contradice o repite otra. Si la sustituye: mover la vieja a §10 "Sustituidas" con la fecha y el ID que la reemplaza. Nunca dejar dos reglas vigentes que se contradigan.
3. Escribirla en el formato de arriba, en una sola línea si se puede. Las cifras que cambian con el mercado (medianas, precios) NO van aquí: van en `docs/precios.md` o `pendientes.md`.
4. Añadir una línea al registro de cambios (§11).
5. Commit con el ID en el mensaje.

**Qué NO va aquí:** el estado del día (va en `pendientes.md`), los aprendizajes en prueba (van en `docs/aprendizajes.md`; pasan aquí cuando se confirman o cuando Joan los fija), y el detalle de cómo usar cada herramienta (`docs/herramientas/README.md`).

**Excepciones.** Ninguna regla `firme` se relaja por conveniencia. La única vía es O-03.

---

## 1. Objetivo y prioridades (O)

- **O-01** · Ganar el máximo dinero por semana con flips: comprar mediocampistas de 17 años a 1–3 entrenamientos de subir de nivel en Jugadas, subirlos y venderlos. No se busca el ascenso. · [Joan, 7-dic y 21-dic] · firme
- **O-02** · Comprar siempre los MEJORES jugadores al MEJOR precio, pesando tres cosas: rentabilidad (compra vs. venta esperada), cercanía a subir (1–3 entrenamientos) e impacto del carácter en el equipo. · [Joan, 27-dic] · firme
- **O-03** · No saltarse reglas para comprar jugadores de menor calidad ni "porque hay un hueco". Única excepción: que la compra esté marcada **PRIORIDAD ALTA o URGENTE** con aprobación de Joan; entonces la propuesta dice qué regla incumple y por qué compensa. · [Joan, 27-dic] · firme
- **O-04** · El entrenamiento manda sobre el resultado del partido. · [Joan, 27-nov] · firme

## 2. Aprobaciones y límites (A)

- **A-01** · Claude propone y ejecuta solo con aprobación de Joan. Excepción: alineaciones para aprovechar el entrenamiento (actuar e informar). · [Joan, 29-nov] · firme
- **A-02** · Acciones irreversibles (comprar, vender, despedir) se aprueban por nombre. Un nombre nuevo siempre necesita su sí. · [Joan] · firme
- **A-03** · No superar el tope aprobado. Excepción: un solo paso de puja de hasta 2,000 por encima cuando esa puja nos deja primeros. · [Joan, 27-nov y 25-dic] · firme
- **A-04** · Claude no escribe contraseñas ni credenciales, no compra Credits ni autobids, y no ingresa credenciales en sitios externos. · [Joan] · firme
- **A-05** · Antes de despedir a alguien, abrir su ficha y revisar para qué se fichó. · [lección: Aguilera, 6-dic] · firme
- **A-06** · No enviar mensajes a otros mánagers sin texto aprobado; no abrir el buzón sin que Joan lo pida. · [Joan] · firme

## 3. Compras (C)

### Qué se compra
- **C-01** · Perfil: 17 años, Jugadas 7, con subnivel estimado a 1–3 entrenamientos de subir (≥ ~7.4; ideal ≥ 7.8). · [Joan, 21-dic] · firme
- **C-02** · Carácter: pleasant o mejor (pleasant, sympathetic, popular, beloved). Controversial y nasty fuera, salvo O-03. A igualdad, preferir sympathetic o superior. Riesgo de baja de ánimo al llegar: pleasant 30 %, controversial 47 %, nasty 69 %; decirlo siempre en la propuesta. · [Joan, 27-dic] · firme
- **C-03** · Edad mínima: 25 días (por debajo se paga prima de edad que se pierde al entrenar). · [lección: comparables dic; Joan 27-dic] · firme
- **C-04** · Edad máxima: se decide por la **edad al cerrar la venta** (edad hoy + días hasta el domingo en que se vendería): ≤80 días ideal; 81–90 aceptable bajando el tope; >90 no se compra. Todo aprendiz se vende antes de los 17 a 100 d. · [lección: Ferrán 63,240 vs 99,500; precipicio de los 18] · firme
- **C-05** · Secundarias: suman valor Pases 6+, Defensa 6+, Extremo 6+; no pagar más por secundarias altas si el subnivel de Jugadas no está cerca de subir. · [Joan, 8-dic] · firme
- **C-06** · Nacionalidad estadounidense: solo como desempate. · [Joan, 25-nov] · firme

### Cómo se mide el subnivel
- **C-07** · Correr `tools/sueldo.py` y `tools/tsi.py`. La mejor medición es el sueldo de un jugador que llegó a su club (promovido, descubierto o comprado) o cumplió años hace ≤7 días. Si el sueldo es viejo, manda el TSI y el tope baja. Si sueldo y TSI difieren en más de 0.3, bajar el tope o descartar. · [lección: Giuliano, Künzle, 27-dic] · firme
- **C-08** · Abrir la ficha antes de proponer: carácter, fecha de llegada al club, pujas y visitas. · [lección] · firme

### Cuánto se paga
- **C-09** · El tope cumple DOS condiciones: (a) ≤ 35–40 % de la venta esperada ya subido; (b) ≤ lo que vale revendido tal cual, sin subir, según comparables de su MISMA franja de edad en Transfer Compare leídos ese día. Nunca contra la puja visible, la mediana del perfil entero ni "Estimated Value". · [lección: Sylvestre, D'Angelo, Scigliano 39,700] · firme
- **C-10** · Topes en miles redondos y nunca en decenas de mil exactas: 11,000, 13,000, 17,000, 21,000, 23,000… · [Joan, 29-nov y 26-dic] · firme
- **C-11** · Responder a una contrapuja con el mínimo que pida el juego. · [Joan, 26-dic] · firme
- **C-12** · Poner la primera puja pronto si la sesión no está garantizada para el cierre; defender en los últimos minutos (una puja en los últimos 3 minutos prorroga 3 minutos). · [lección: Tucci] · firme
- **C-13** · Preferir subastas que cierran entre semana y fuera de 18:00–23:30 HT: se compra más barato. · [datos: mediana 39,000 entre semana vs 101,000 en fin de semana, n=63, perfiles mezclados] · hipótesis

### Cuántos y cuándo
- **C-14** · Se compra solo si hay puesto de entrenamiento para el jugador en ≤1 semana, o si es ganga clara. Pujar por varios a la vez está bien; parar al llenar los puestos. · [Joan, 26-dic] · firme
- **C-15** · Jugador comprado para entrenar entra en el siguiente partido sin esperar instrucción. · [Joan, 29-nov] · firme
- **C-16** · Toda propuesta lleva: subnivel (sueldo/TSI y fecha de la medición), entrenamientos para subir, carácter, edad al vender, tope, venta esperada y regla que incumple (normalmente "ninguna"). · [Joan, 27-dic] · firme
- **C-17** · Sin tesis escrita no se puja: cada compra se registra el mismo día en `docs/tesis-de-compras.md` y `data/tesis.csv`. · [Joan, 7-dic] · firme

## 4. Ventas (V)

- **V-01** · Toda subasta nuestra cierra en **sábado o domingo, 18:00–23:30 HT**. Si no hay sesión en esa ventana para listar, NO se lista otro día: se pregunta a Joan. · [Joan, 6-dic y 26-dic; caso Petri/Malezieux dom 20:09 HT] · firme
- **V-02** · La subasta dura 72 horas exactas: para cerrar el domingo se lista el jueves a la misma hora; para el sábado, el miércoles. · [oficial] · firme
- **V-03** · Jugador que va a subir el viernes: se lista el jueves por la tarde (sube con la subasta abierta y cierra el domingo). Solo si la estimación da margen claro de subida; si no, se espera una semana. · [lección: Ferrán; plan Choi/Vandervorst] · hipótesis
- **V-04** · Solo se puede listar a quien jugó al menos un partido con nosotros. Las reventas puras se alinean una vez en un puesto que no quite entrenamiento. · [oficial] · firme
- **V-05** · Precio de salida = punto de no perder + ganancia objetivo por el tiempo entrenado: `(costo + 1,000 de tarifa + 12,000 × semanas al 100 % + 6,000 × semanas al 50 %) ÷ retención` (`tools/venta.py`), redondeado a miles y sin caer en decena de mil exacta. **Tope de cordura:** si ese número queda por encima del precio al que esperamos venderlo (comparables conservadores de su franja de edad leídos ese día), NO se usa: se sale en ~85 % del precio esperado y se anota en la tesis que el flip no alcanzó la ganancia objetivo. · [Joan, 27-dic] · firme
- **V-05b** · Parámetros de V-05: 12,000 por semana al 100 % y 6,000 al 50 %. Origen: ganancia neta por semana de entrenamiento en los flips cerrados (Ferrán +43,196 en 1 semana; Petri +50,944 en ~4; Cociorvă ~+21,600 en ~2.5; mediana ≈ 12,700). Se recalibra con cada tesis cerrada. · [datos, n=3] · hipótesis
- **V-06** · Listar cuesta 1,000 (no se devuelve) y retenemos 85–93 % según el tiempo en el club (`tools/venta.py neto`). Perfiles que se venden en ~1,000 se despiden, no se listan. · [oficial; lección: Algeier] · firme
- **V-07** · Una subasta propia sin pujas se puede cancelar (la tarifa no se devuelve). · [lección: Lang, 26-dic] · firme
- **V-08** · Al vender se cierra la tesis: precio, neto, ganancia, si acertamos y el aprendizaje. · [Joan, 7-dic] · firme

## 5. Entrenamiento y alineaciones (E)

- **E-01** · Se entrena Jugadas, 3-5-2 en liga y amistoso, intensidad 100 %. · [Joan, 28-nov] · firme
- **E-02** · 10 puestos por semana: 6 interiores al 100 % (3 por partido) y 4 extremos al 50 % (2 por partido, "Toward Middle"). Nadie repite puesto de entrenamiento en la semana. · [Joan, 29-nov] · firme
- **E-03** · Cada semana, los puestos al 100 % son para quienes más ganan con ellos (más cerca de subir y mayor venta esperada); el resto al 50 %. No hay puestos fijos por jugador. · [Joan, 21-dic; sustituye "no mover entre 100 % y 50 %"] · firme
- **E-04** · Jugador en venta: si su venta depende de subir el viernes, conserva el puesto; si se vende tal cual, lo libera. · [Joan, 19-dic, precisada 27-dic] · firme
- **E-05** · Carey, Coppock y Peterson solo juegan partidos oficiales; Nelson en amistosos. · [Joan, 2–5 dic] · firme
- **E-06** · Siempre tener amistoso reservado (primer equipo y cantera); comprobarlo cada jueves. · [Joan, 21-dic] · firme
- **E-07** · Verificar el texto "Orders have been saved" después de guardar una alineación. · [lección, 5-dic] · firme

## 6. Plantilla y caja (P)

- **P-01** · Piso de caja: 100,000. Ningún conjunto de topes abiertos puede dejarla por debajo. · [Joan, 21-dic] · firme
- **P-02** · Plantilla máxima: 30 (32 solo temporalmente con aprobación). · [Joan, 20-dic] · firme
- **P-03** · Sobrantes: despedir si su perfil se vende en ~1,000; listar solo si las ventas reales superan claramente la tarifa. Joan aprueba la lista. · [Joan, 6-dic] · firme
- **P-04** · Aguilera se conserva hasta poder convertirlo en entrenador (~20-mar-2027). · [Joan] · firme

## 7. Cantera (Y)

- **Y-01** · El marcador no importa; se alinea para revelar habilidades. · firme
- **Y-02** · Entrenamiento principal revela nivel actual; secundario, potencial. Un solo caballo: principal y secundario según el mejor prospecto. · [comunidad + datos, 6–8 dic] · firme
- **Y-03** · Revelado dirigido: en los puestos que entrenan la habilidad buscada, un solo jugador con dato desconocido. · [8-dic] · firme
- **Y-04** · Llamar al scout cada semana; aceptar 15 años con actual ≥5, o potencial ≥6, o especialidad. No contratar más ojeadores por ahora. · [Joan, 21-dic] · firme
- **Y-05** · Táctica "jugar creativamente"; amistoso juvenil siempre. · [comunidad, 8-dic] · firme
- **Y-06** · Punto de decisión ~6-ene-2027: seguir (10,000/semana) solo si aparece potencial ≥7 en una habilidad principal, o ≥6 con especialidad. · firme
- Detalle: `docs/cantera-optimizacion.md` y `docs/cantera-plantilla.md`.

## 8. Operación (X)

- **X-01** · Hattrick solo se navega con un navegador con pantalla (no headless), con navegación normal. No se evade Cloudflare ni CAPTCHAs. · [Hattrick, 18-dic; Joan] · firme
- **X-02** · Trabajar en la pestaña propia de Claude; nunca navegar las de Joan; leer el host (wwwNN) antes de navegar. · [lección] · firme
- **X-03** · Sesión: pulso cada 25 minutos. Si cae: anotar, avisar a Joan una sola vez y no pedir la tarjeta de login sin que él diga que está delante. La causa de las caídas es desconocida (han durado de 3 a 24+ horas). · [Joan; datos 25–28 dic] · firme
- **X-04** · Horas a Joan en hora de Florida (HT − 6 h). · [Joan] · firme
- **X-05** · Registrar cada evento en el repo y hacer push; `pendientes.md` es el estado vivo. · [Joan] · firme

## 9. Herramientas y registro (H)

- **H-01** · Compra: `sueldo.py` + `tsi.py` + ficha + Transfer Compare de su franja de edad (y del perfil al que llegaría). Venta: Transfer Compare del día + `venta.py listar` y `neto`. El resto de herramientas (`psicotsi`, `htms`, `puestos`, `calificaciones`) son de apoyo, no obligatorias. · [Joan, 21-dic; simplificada 27-dic] · firme
- **H-02** · Viernes tras el entrenamiento: releer la estimación del juego, añadirla a `data/estimacion-juego.csv` y correr `proyeccion.py equipo`. · [Joan, 12-dic] · firme
- **H-03** · Cada barrido de mercado se ingiere en `data/mercado-subastas.csv`; los cierres de los jugadores seguidos se registran con su precio final. · [Joan, 13-dic] · firme
- **H-04** · Si una herramienta falla o contradice al juego, se dice en el reporte y se anota en `docs/aprendizajes.md`. · firme
- **H-05** · Herramientas externas: solo las del catálogo CHPP y solo si Joan las autoriza él mismo. Preferir herramientas propias en Python en el repo. · [Joan, 21-dic] · firme

- **H-06** · Frescura de los datos de precios. Correr `python3 tools/frescura.py` (a) en el resumen diario, (b) antes de proponer una compra o un listado y (c) cada viernes tras el entrenamiento. Si marca algo VENCIDO, se actualiza antes de proponer, o se le dice a Joan qué dato está viejo. Los plazos por archivo están en el propio script. · [Joan, 27-dic] · firme
- **H-07** · Momentos que obligan a escribir un precio en el repo, el mismo día: cada lectura de Transfer Compare (las 10 ventas → `data/comparables.csv`), cada compra y cada venta propia (→ `comparables.csv`, `tesis.csv`), cada cierre de un jugador seguido (→ `watchlist.csv`, `mercado-subastas.csv`). Las medianas por perfil (`medianas-perfil.csv`, `ventas.csv`) se releen al menos cada 7 y 14 días para los perfiles que compramos y a los que llegan. · [Joan, 27-dic; lección: ventas.csv sin datos desde el 27-nov] · firme
---

## 10. Sustituidas (no vigentes; se conservan para entender el historial)

| Regla vieja | Sustituida por | Fecha |
|---|---|---|
| No comprar controversial/nasty "sin excepciones" (27-nov) → relajada "siempre alértame" (21-dic) | C-02 + O-03 | 27-dic |
| Topes en X3,000 / X7,000 y cifras tipo 19,700 | C-10 | 26-dic |
| Nunca superar el tope (sin matiz) | A-03 | 25-dic |
| Un solo autobid gratis al tope | C-12 (ya no hay Supporter) | 27-dic |
| Comprar de 25–75 días / descuento 35 % desde 70 días / menores de 18 días no se persiguen / aprobación de <17 días | C-03 + C-04 | 27-dic |
| Límite de compras por ronda (8, +2, 6, 1) | C-14 + P-01 + P-02 | 27-dic |
| Franja de venta 19:00–23:30 HT cualquier día; "listar el viernes → cierra lunes" | V-01 | 26-dic |
| Vender el mismo día en que sube | V-03 | 27-dic |
| Salida en 1,000; precios altos tipo 59,700 | V-05 | 27-dic |
| Cancelar una venta solo en los 10 minutos siguientes | V-07 | 26-dic |
| No mover jugadores entre 100 % y 50 %; al 50 % solo PM7 ≤40 días | E-03 | 21-dic |
| La sesión cae si Joan entra desde otro dispositivo | X-03 | 27-dic |
| Pipeline obligatorio de 5 herramientas por compra | H-01 | 27-dic |
| Medianas fijas en las reglas (PM8+P6 168,000, etc.) | van en `docs/precios.md` | 27-dic |

## 11. Registro de cambios

| Fecha | Cambio |
|---|---|
| 27-dic-2026 | Versión 2: reescritura completa con IDs por sección y estándar para agregar reglas (§0). Nuevas: O-02, O-03, C-02, C-04, C-07, C-09, C-16, E-04. Aprobada por Joan. |
| 27-dic-2026 | V-05 fijada por Joan: salida = no perder + ganancia por semana entrenada, con tope de cordura; V-05b parámetros (12,000 / 6,000). |
| 27-dic-2026 | H-06 y H-07: control de frescura de los datos de precios (`tools/frescura.py`). |
