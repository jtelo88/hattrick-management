# Comparativa: herramientas de código abierto para Hattrick y qué tomamos de cada una

Investigado el 21-dic-2026 clonando los repositorios y buscando en la web. "Clonado" = portado a Python en `tools/` con nuestros datos.

## Proyectos revisados

| Proyecto | Qué es | Licencia | Qué tomamos | Qué queda |
|---|---|---|---|---|
| **Hattrick Organizer** (`ho-dev/HattrickOrganizer`, commit 42716f8 del 13-dic-2026) | Asistente de escritorio en Java, el más completo | LGPL | Velocidad de entrenamiento, fórmula de TSI, calificaciones por sector, dimensionador de estadio, idea de planificar entrenamientos | Simulador de partido, análisis de rivales, cantera, pronóstico de espíritu, lesiones |
| **Foxtrick** (`minj/foxtrick`, commit 10158d1 de feb-2024) | Extensión de navegador que añade datos a la web del juego | GPL (PsicoTSI: MIT) | PsicoTSI, puntos HTMS | Estimación de series juveniles, ingresos de partido, filtros de búsqueda, "ataque contra defensa" |
| **pyCHPP** (PyPI `pychpp`) | Librería Python para la API oficial CHPP | Apache 2.0 | Nada todavía | Sería la base si Hattrick nos da licencia de desarrollador: leer plantilla, entrenamiento y partidos sin navegador |
| **hattrick_libs** (PyPI `hattrick-libs`) | Librería Python básica para la misma API | Apache 2.0 | Nada | Alternativa más simple a pyCHPP |
| **htstatus** (`kvarak/htstatus`) | Aplicación web Flask + PostgreSQL sobre CHPP | sin revisar | Nada | Ejemplo de app autoalojada sobre CHPP |
| **HTMS predictor** (fantamondi.it/HTMS) | Servicio web que da probabilidades de victoria a partir de calificaciones | servicio, no código | Nada | Foxtrick lo consulta por URL; se podría usar a mano con las calificaciones de `calificaciones.py` y las del rival |
| **Mattricks**, SYLScanner y otros de SourceForge | Asistentes antiguos | varias | Nada | Abandonados |

## Qué tenemos nosotros frente a HO! y Foxtrick

| Función | HO! | Foxtrick | Nosotros |
|---|---|---|---|
| Subnivel por entrenamiento recibido | sí (con historial CHPP) | no | sí, vía estimación del juego (`proyeccion.py`) |
| Subnivel por TSI | fórmula de TSI | PsicoTSI | **los dos** (`tsi.py`, `psicotsi.py`) y los contrastamos |
| Predicción de entrenamiento | sí | no | sí (`proyeccion.py`) |
| Reparto de puestos por valor de venta | no (planifica, no optimiza por precio) | no | **sí** (`puestos.py`) |
| Calificaciones por sector | sí | no | sí (`calificaciones.py`), validado en 1 partido |
| Mejor alineación | sí (asistente) | no | sí, por fuerza bruta en los puestos libres |
| Simulación de resultado | sí | vía HTMS | **no** |
| Índice HTMS | no | sí | sí (`htms.py`) |
| Base de precios de mercado y horas de cierre | no (quitaron el valor de mercado) | muestra Transfer Compare | **sí** (`mercado.py`, `precios.py`, medianas, 800 subastas) |
| Neto de venta y hora de listado | parcial | no | sí (`venta.py`) |
| Estadio | sí | no | sí (`estadio.py`) |
| Cantera (potenciales) | sí | sí (estimaciones) | manual |
| Lectura automática de datos | CHPP | lee la página | navegador con pantalla |

## Conclusiones
1. Para comprar, vender y entrenar ya cubrimos lo que ofrecen HO! y Foxtrick, y añadimos lo que ninguno tiene: precios reales por edad y hora, y reparto de puestos por valor.
2. Lo que nos falta de verdad es **simular resultados** y **cantera**. Ninguno es prioridad mientras no busquemos ascender y la cantera esté en duda.
3. La mejora de fondo sería **CHPP propio**: con una licencia de desarrollador y pyCHPP los scripts leerían los datos solos. Requiere solicitud a Hattrick. [incierto: requisitos y plazos sin verificar]

## Licencias
Los puertos conservan la atribución en cada script y en los JSON de parámetros. El repositorio es privado y de uso propio; si algún día se publica, revisar las obligaciones de LGPL y GPL.
