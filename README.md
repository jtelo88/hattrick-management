# hattrick-management

Control y documentación de **Satoshian FC** (Hattrick.org, TeamID 3524617, serie VI.78 USA; cantera Satoshian Academy 3296580), gestionado por Joan con apoyo de Claude.

## Por dónde empezar

1. `pendientes.md` — estado vivo, decisiones recientes y próximos cierres.
2. `docs/reglas.md` — reglas vigentes. Manda sobre cualquier apunte viejo.
3. `docs/precios.md` — cómo se decide cuánto pagar y en cuánto vender.
4. `docs/guia-web-hattrick.md` — qué se puede hacer en la web del juego y dónde.
5. `docs/herramientas/README.md` — herramientas propias y cuándo es obligatorio usarlas.

## Mapa del repositorio

### Cómo jugamos (vigente)
| Archivo | Contenido |
|---|---|
| `docs/reglas.md` | Reglas de compras, ventas, entrenamiento, cantera y operación, con su origen |
| `docs/estrategia.md` | Estrategia deportiva y de entrenamiento, con justificación |
| `docs/regla-puestos-entrenamiento.md` | Cómo se reparten los puestos del 100 % y del 50 % |
| `docs/precios.md` | Método de precios, medianas por perfil, efecto de edad y hora |
| `docs/clases-de-compra-2026-12-19.md` | Clases de compra y topes aprobados |
| `docs/procedimiento-mercado.md` | Barridos, cierres, pujas y reporte diario |
| `docs/operacion.md` | Aprobaciones, acceso, automatización permitida, sesión |

### Conocimiento del juego y herramientas
| Archivo | Contenido |
|---|---|
| `docs/guia-web-hattrick.md` | Páginas útiles del juego, Transfer Compare, reglas del mercado, Supporter |
| `docs/herramientas-externas.md` | CHPP, catálogo de herramientas, evaluación y recomendación |
| `docs/referencia/` | Base de conocimiento del juego por área (empezar por `00-indice-y-fuentes.md`) |
| `tools/navegador-scripts.md` | Scripts de lectura para el navegador (búsqueda, fichas, pujas, Transfer Compare) |
| `tools/mercado.py`, `tools/precios.py` | Ingesta de barridos, cierres, seguimiento, resúmenes |
| `docs/herramientas/` | **Una ficha por script**: para qué sirve, cómo se usa, cómo leerlo y sus límites |
| `tools/proyeccion.py` + `data/estimacion-juego.csv` | Subnivel de cada jugador, fecha de subida al 100 % y al 50 %, y ojeador de candidatos |
| `tools/tsi.py` | TSI esperado de un perfil y subnivel estimado por TSI |
| `tools/puestos.py` + `data/plan-puestos.csv` | Reparto semanal de puestos de entrenamiento y valor esperado de la cartera |
| `tools/psicotsi.py`, `tools/htms.py` | Subnivel por TSI (PsicoTSI) y puntos HTMS, portados de Foxtrick |
| `tools/calificaciones.py` | Calificaciones por sector y mejor alineación, portado de Hattrick Organizer |
| `tools/venta.py` | Neto de una venta, precio de tablas y hora de listado |
| `tools/estadio.py` | Capacidad y reparto ideal del estadio |
| `tools/aporte.py`, `tools/entrenamiento.py` | Aporte por puesto y fórmula de velocidad de entrenamiento |

### Estado del club
| Archivo | Contenido |
|---|---|
| `docs/cartera.md` | Medios en entrenamiento: costo, plan y venta esperada |
| `docs/tesis-de-compras.md` + `data/tesis.csv`, `data/tesis-bitacora.csv` | Por qué se compró cada jugador y si acertamos |
| `docs/plantilla.md` + `data/plantilla.csv` | Plantilla completa |
| `docs/entrenamiento-semanal.md` + `data/entrenamientos.csv` | Registro semana a semana |
| `docs/presupuesto.md` | Presupuesto semanal y palancas |
| `docs/competencia.md` | Rivales de la serie |
| `docs/cantera-optimizacion.md`, `docs/cantera-plantilla.md` | Cantera: plan y bitácora |

### Aprendizaje y revisiones
| Archivo | Contenido |
|---|---|
| `docs/aprendizajes.md` | Registro único de aprendizajes e hipótesis (A1–A49); lo confirmado pasa a reglas |
| `docs/revision-2026-12-18.md`, `docs/proyeccion-2026-12-18.md` | Última revisión semanal y proyección de la tanda |
| `log/decisiones.md` | Bitácora de decisiones ejecutadas en el juego |

### Datos (`data/`)
| Archivo | Contenido |
|---|---|
| `mercado-subastas.csv` | Todas las subastas vistas en barridos, con precio final cuando se leyó |
| `watchlist.csv` | Jugadores en seguimiento: tope, estado, resultado |
| `medianas-perfil.csv` | Lecturas de Transfer Compare por perfil y fecha |
| `comparables.csv` | Ventas individuales por perfil |
| `trafico.csv` | Conectados por día y hora |
| `ventas.csv`, `subastas-seguidas.csv`, `auditoria-mercado.csv` | Bases anteriores al 13-dic (histórico) |
| `contribuciones.csv` | Tabla de aporte por puesto |

### Histórico (`docs/historico/`, `snapshots/`)
Documentos fechados o sustituidos: propuestas viejas, barridos de candidatos, revisiones anteriores, bitácoras de pendientes archivadas y lecturas detalladas de precios. No son referencia vigente.

## Estado actual (lun 21-dic-2026, 06:30 HT)

- Temporada 96, semana 7. Caja 222,071. Plantilla 29. No buscamos ascender: entrenar y vender.
- **Estrategia:** comprar Jugadas 7 de 17 años con buena secundaria, entrenar Jugadas en 3-5-2 (6 puestos al 100 % y 4 al 50 % por semana) y vender al subir.
- **Cartera:** 8 medios con valor de mercado; suma de medianas de venta ~740,000 bruto (~647,000 neto). Invertido: 255,060.
- **En venta:** Cociorvă (cierra mar 22-dic). Petri se lista el mié 23-dic.
- **Comprando:** plan de los puestos del 50 % (máximo 2 compras entre cinco candidatos) y una reventa; topes en `pendientes.md`.
- **Atención:** Supporter Gold vence el 23-dic.

## Convenciones

- Fiabilidad: **[juego]** leído en pantalla · **[oficial]** manual de Hattrick · **[comunidad]** guías y foros · **[pack]** hattrick-context-pack · **[inferencia]** cálculo o juicio · **[incierto]** sin verificar.
- Montos en US$ del juego. Horas en hora del servidor (HT = UTC+1 = Florida + 6 h).
- Un tema, un documento: si algo ya está escrito, se enlaza, no se copia.
- Este repo no guarda contraseñas, cookies ni tokens.
