# Herramientas propias de decisión

Scripts en Python que clonan, con nuestros datos, las funciones útiles de **Hattrick Organizer** (HO!, código abierto, LGPL; repositorio `ho-dev/HattrickOrganizer`, revisado en su commit `42716f8` del 13-dic-2026). No usan CHPP ni instalan nada: se alimentan de lo que leemos en pantalla y guardamos en `data/`.

## Cuándo es obligatorio usarlas

| Decisión | Antes de decidir se corre | Documento |
|---|---|---|
| Proponer un tope de compra | Transfer Compare (mediana) → `tsi.py` y `psicotsi.py` del candidato (subnivel) → `htms.py` (competencia esperada) → `proyeccion.py scout` → `puestos.py --con …` | [tsi](tsi.md) · [psicotsi](psicotsi.md) · [htms](htms.md) · [proyeccion](proyeccion.md) · [puestos](puestos.md) |
| Repartir puestos de entrenamiento | `proyeccion.py equipo` → `puestos.py` | [proyeccion](proyeccion.md) · [puestos](puestos.md) |
| Alinear un partido de liga | puestos de entrenamiento de `puestos.py` → `calificaciones.py optimizar` para el resto; tras el partido, `predecir --real` | [calificaciones](calificaciones.md) |
| Vender (cuándo listar y cuánto queda) | Transfer Compare (mediana) → `venta.py listar` y `venta.py neto` | [venta](venta.md) |
| Decidir si una compra cara puede salir en tablas | `venta.py minimo` | [venta](venta.md) |
| Tocar el estadio | `estadio.py` | [estadio](estadio.md) |
| Cada viernes tras el entrenamiento | releer Training estimation → `data/estimacion-juego.csv` → `proyeccion.py equipo`, `tsi.py equipo`, `psicotsi.py equipo`, `puestos.py` | [proyeccion](proyeccion.md) |

Toda propuesta a Joan que toque compras, ventas o puestos debe citar el resultado de estas herramientas. Si una no se pudo correr, se dice.

## Inventario

| Script | Qué hace | Equivalente en HO! | Estado |
|---|---|---|---|
| `tools/proyeccion.py` | Subnivel por rango, fecha de subida al 100 % y al 50 %, ojeador de candidatos | Training (predicción) + Transfer Scout | en uso |
| `tools/tsi.py` | TSI esperado de un perfil y subnivel de Jugadas estimado por TSI | `Player.calculateTSI` | en uso |
| `tools/puestos.py` | Reparto semanal de los 6 puestos al 100 % y 4 al 50 % | Future Training | en uso (heurística) |
| `tools/psicotsi.py` | Subnivel de la habilidad principal por TSI (red de PsicoTSI) | PsicoTSI (Foxtrick) | en uso |
| `tools/htms.py` | Puntos HTMS actuales y potenciales | HTMS (Foxtrick) | en uso |
| `tools/calificaciones.py` | Calificaciones por sector y mejor alineación | Rating Prediction + Lineup Assistant | en uso (validado en 1 partido) |
| `tools/venta.py` | Neto de una venta, precio de tablas, hora de listado | comisiones de Transfers | en uso |
| `tools/estadio.py` | Capacidad y reparto ideal del estadio, retorno de una obra | ArenaSizer | disponible (aproximado) |
| `tools/entrenamiento.py` | Fórmula de velocidad de entrenamiento (base de los anteriores) | `WeeklyTrainingType` | en uso |
| `tools/aporte.py` | Aporte de un jugador por puesto y orden individual | tabla de contribuciones | en uso |
| `tools/mercado.py`, `tools/precios.py` | Base de subastas, seguimiento y comparables | no existe en HO! | en uso |

## Lo que HO! tiene y no clonamos (y por qué)

| Módulo de HO! | Qué hace | Decisión |
|---|---|---|
| Match prediction | Simula el resultado contra un rival | Siguiente candidato si queremos competir; hoy se puede usar a mano el predictor HTMS con nuestras calificaciones |
| Team Analyzer / Opponent Spy | Analiza alineaciones de rivales | No prioritario |
| Youth | Estima potenciales de juveniles a partir de entrenamientos e informes | Clonar solo si el 6-ene se decide seguir con la cantera |
| Skill drops | Caída de habilidades por edad | No aplica: vendemos antes de los 18 |
| TS Forecast | Pronóstico de espíritu de equipo | No prioritario |
| Injury calculator | Semanas de recuperación según médico | Útil solo ante una lesión |
| Statistics, Series, Hall of Fame, IFA, NT | Históricos y estadísticas | No aportan a decisiones |
| Valor de mercado | HO! quitó esta función en 2017 | Lo cubrimos con Transfer Compare y nuestra base de subastas |

## Mantenimiento
- Cada lectura del juego que alimenta una herramienta se guarda con fecha en `data/` (nunca se pisa la anterior).
- Si un resultado de las herramientas contradice lo que luego pasa en el juego, se anota en `docs/aprendizajes.md` y se corrige la herramienta.

Comparación con otros proyectos de código abierto (HO!, Foxtrick, pyCHPP…): [comparativa](comparativa.md).


## Añadido 21-dic-2026
- [`sueldo.py`](sueldo.md) — subnivel de Jugadas el día del cumpleaños a partir del sueldo (segundo estimador, independiente del TSI). **Uso obligatorio** en toda compra 'cerca de subir'.
