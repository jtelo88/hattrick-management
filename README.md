# hattrick-management

Control y documentación de **Satoshian FC** (Hattrick.org, TeamID 3524617, serie VI.78 USA), gestionado por Joan con apoyo de Claude.

## Cómo está organizado

| Ruta | Qué contiene |
|---|---|
| `snapshots/` | Levantamientos completos del club con fecha (finanzas, estadio, serie, staff, plantilla). Uno nuevo cada vez que cambie algo importante; no se editan los anteriores. |
| `docs/estrategia.md` | Estrategia deportiva y de entrenamiento vigente, con su justificación. |
| `docs/plantilla.md` | Plantilla completa, prioridad de entrenamiento y alineaciones propuestas. |
| `docs/presupuesto.md` | Presupuesto semanal recurrente y palancas financieras. |
| `docs/competencia.md` | Rivales de la serie: calificaciones por línea, reglas de ascenso y lectura. |
| `docs/referencia/` | **Base de conocimiento del juego**, por área, con fuente y nivel de confianza por dato. Empezar por `00-indice-y-fuentes.md`. Incluye `data/contribuciones.csv` y `tools/aporte.py`. |
| `docs/estrategia-inversion.md` | En qué invertir la caja disponible y por qué. |
| `docs/base-de-precios.md` + `data/` | Base de precios de transferencias: ventas cerradas (`data/ventas.csv`) y subastas seguidas (`data/subastas-seguidas.csv`). |
| `docs/historico/` | Documentos de trabajo del 25–26 nov; ya no son referencia. |
| `docs/cantera-plantilla.md` | Plantilla de la cantera. |
| `docs/cantera-optimizacion.md` | Hallazgos (manual, comunidad, r/hattrick) y plan de optimización de la cantera (8-dic). |
| `docs/reglas.md` | **Reglas vigentes** (compras, ventas, entrenamiento, cantera, operación), cada una con su origen. Manda sobre apuntes viejos. |
| `docs/aprendizajes.md` | **Registro único de aprendizajes e hipótesis** con evidencia y estado (hipótesis → en prueba → confirmado/refutado). Lo confirmado pasa a `docs/reglas.md`. |
| `docs/tesis-de-compras.md` + `data/tesis.csv` | Por cada compra: por qué creemos que da dinero, expectativa y, al vender, resultado y aprendizaje. |
| `docs/evaluacion-compras.md` | Registro de compras, ventas y subastas perdidas. |
| `docs/revision-2026-12-12.md` | Revisión de resultados: qué dio cada compra, qué pasó con las subastas perdidas y qué aprendimos. |
| `docs/entrenamiento-semanal.md` + `data/entrenamientos.csv` | **Registro semana a semana** de cada entrenamiento (puesto, nivel, TSI, estimación del juego). |
| `docs/plan-pujas-baratas.md` + `data/auditoria-mercado.csv` | Programa de pujas baratas (propuesto) y auditoría diaria de mercado sin comprar. |
| `data/tesis-bitacora.csv` | Historial fechado de cómo cambia la expectativa de venta de cada jugador. |
| `data/trafico.csv` | Usuarios conectados por día y hora (para elegir horas de cierre de venta y de puja). |
| `data/plantilla.csv` | Plantilla cruda leída del juego (habilidades, TSI, sueldos). |
| `docs/operacion.md` | Reglas de operación: aprobaciones, acceso, límites y riesgos. |
| `log/decisiones.md` | Bitácora cronológica de decisiones y cambios ejecutados en el juego. |
| `pendientes.md` | Lo que falta verificar o decidir. |

## Estado actual (12-dic-2026, 09:00 HT)

- Temporada 96, semana 5 de 16. Posición: 2.º en VI.78 con 7 puntos (no buscamos ascender: prioridad entrenar y vender).
- Caja: 143,770 US$. Operación sin traspasos: +85,674 en dos semanas.
- **Estrategia:** comprar PM7 de 17 años con una buena secundaria y TSI alto, entrenar Jugadas en 3-5-2 (6 puestos al 100 % + 4 al 50 % por semana) y vender al subir.
- **Dos carriles:** LARGO (objetivo PM9): Mascort (PM8), Petri (PM8), Sandbo. RÁPIDO (vender al llegar a PM8): Choi, Brunello, Lang. ESPERA al 50 %: Cociorvă, Kijanowski, Heinloth.
- **Resultados:** Ferrán vendido (+43,196). Mascort y Petri subieron a PM8 (Petri costó 1,000). 253,060 invertidos en 11 jugadores; valor de venta hoy ≈ 370,000–420,000 neto [inferencia].
- **Compras en pausa** desde el 9-dic. Propuesto: programa de pujas baratas + auditoría de mercado (`docs/plan-pujas-baratas.md`), pendiente de aprobación.
- Plantilla: 28 (despedidos Matthes y Algeier el 12-dic).
- Cantera: plan de revelado dirigido en marcha; decisión de continuidad el 6-ene-2027.
- Próximos: liga dom 13-dic (casa, Michigan Samurais), amistoso mié 16-dic (Muggers), entrenamiento vie 18-dic 03:30 HT.
- **Por dónde empezar a leer:** `pendientes.md` (estado vivo) → `docs/reglas.md` → `docs/aprendizajes.md` → `docs/revision-2026-12-12.md`.

## Convenciones

- Etiquetas de fiabilidad: **[juego]** leído en pantalla · **[oficial]** manual de Hattrick · **[comunidad]** guías y foros · **[pack]** hattrick-context-pack (no oficial) · **[inferencia]** cálculo o juicio · **[incierto]/[sin verificar]**.
- Montos en US$ del juego. Horas en hora del servidor Hattrick (HT).
- Este repo no guarda contraseñas, cookies ni tokens.
