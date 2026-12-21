# Herramientas externas para Hattrick

Investigado el 21-dic-2026: catálogo CHPP dentro del juego **[juego]**, manual **[oficial]** y sitios de las herramientas **[comunidad]**.
Hoy no usamos ninguna. Este documento dice cuáles existen, qué piden y cuáles valdría la pena probar.

## 1. Cómo funciona CHPP

- CHPP ("Certified Hattrick Product Provider") es la red oficial de aplicaciones de terceros que leen datos del juego por su API. El catálogo está en `/Community/CHPP/` (120 productos al 21-dic). [juego]
- **Autorización:** la herramienta redirige a `https://chpp.hattrick.org/`, ahí el mánager inicia sesión y pulsa "Allow". La herramienta recibe un permiso, **no** el usuario ni la contraseña. El permiso se revoca en las preferencias de la cuenta. [juego]
- **Encaje con las reglas de Joan:** la regla es no meter credenciales en sitios externos. Con CHPP la contraseña solo se escribe en el dominio de Hattrick, así que es compatible **si Joan hace él mismo la autorización**. Claude no escribe contraseñas ni pulsa "Allow".
- La API de CHPP da datos propios (plantilla, entrenamiento, partidos, finanzas). **No hemos verificado que exponga búsqueda del mercado ni Transfer Compare**; para precios seguimos dependiendo de la web. [incierto]

## 2. Catálogo: las más usadas

| Herramienta | Usuarios | Tipo | Qué hace | ¿Nos sirve? |
|---|---|---|---|---|
| Hattrick Portal Tracker | 75,987 | web | Base de seguimiento de selecciones nacionales y sub-20 | No (salvo vender a ojeadores de selección) |
| Foxtrick | 61,364 | extensión de navegador | Añade datos y atajos sobre la propia web del juego | Sí, pero ver §3 |
| Hattrick Youthclub | 59,433 | web | Gestión y análisis de cantera | Sí, para la cantera |
| Hattrick Organizer (HO!) | 49,321 | programa de escritorio, código abierto | Asistente completo: evolución de jugadores, predicción de entrenamiento y de calificaciones, análisis de rival | **Sí: la mejor candidata** |
| Scoutrick | 42,469 | web | Puntúa juveniles y detecta especialidades ocultas por eventos de partido | Sí, para la cantera |
| Tomattrick | 26,725 | web | Asistente de mánager en línea | Alternativa a HO! en la nube |
| Mercattrick | 9,255 | web | Promociona nuestros jugadores en venta ante otros mánagers y avisa de jugadores que encajan con una búsqueda | **Sí: para vender mejor** |
| HT Training Tracker | 1,680 | web | Sigue el desarrollo y el progreso de entrenamiento | Quizá; duplica lo que ya registramos |
| SquadTrick | 1,468 | web | Plantilla, cantera, partidos y traspasos en un tablero | Quizá |
| HTScore | 2,591 | web | Base pública de partidos y simulador del motor | No es prioridad (no competimos) |
| Hattrick Control, Hattid, hattline, Hattrick Radar, Easy Hattrick Manager | 500–5,900 | web/escritorio | Asistentes y estadísticas varias | Sin evaluar |
| Apps oficiales Android / iPhone | 15,244 / 13,823 | móvil | El juego en el teléfono, con notificaciones | Útil para que Joan apruebe o vea cierres |

## 3. Evaluación de las candidatas

### Hattrick Organizer (HO!) — recomendada
- Programa de escritorio en Java, **local y de código abierto** (repositorio `ho-dev/HattrickOrganizer`). Guarda su base de datos en el equipo. Encaja con la preferencia de Joan por soluciones locales.
- Descarga los datos del club por CHPP y los acumula semana a semana.
- Lo que aportaría: **subniveles estimados** de cada jugador (hoy los inferimos por TSI), **predicción de entrenamiento** jugador por jugador, historial automático de la plantilla, y un "Transfer Scout" para pegar la ficha de un jugador en venta y simular cuánto tardaría en subir con nuestro entrenamiento.
- Limitaciones: el Transfer Scout se alimenta copiando la ficha a mano; no estima precios de mercado (una versión antigua quitó esa función).
- Qué haría falta: Joan lo instala en su Mac y autoriza CHPP una vez. Claude podría leer sus exportaciones si quedan en una carpeta conectada.

### Mercattrick — recomendada para ventas
- Promociona jugadores listados y notifica a mánagers que buscan ese perfil. Más ojos sobre la subasta debería subir el precio final, que es justo donde más varianza tenemos.
- Qué haría falta: autorización CHPP de Joan. **Sin verificar:** costo, si publicar requiere acción manual por cada venta y cuánta audiencia real tiene.

### Hattrick Youthclub y Scoutrick — para la cantera
- Ya estaban identificadas en `docs/cantera-optimizacion.md`. Detectan potenciales y especialidades con menos partidos que nuestro revelado manual.
- Valen la pena solo si el 6-ene se decide continuar la cantera.

### Foxtrick — útil pero no aplicable a nuestro flujo
- Es una extensión para Chrome y Firefox. Muestra, entre otras cosas, datos extra en fichas y listas.
- El navegador integrado de la app de Claude, hasta donde sabemos, no admite extensiones, así que Claude no la vería. [inferencia] Serviría a Joan cuando entra él mismo desde su Chrome.

### Extensiones de cálculo de subnivel (por ejemplo "SkillValue")
- Estiman el subnivel de la habilidad principal a partir del sueldo. Pocos usuarios y sin sello CHPP visible. No recomendada; el mismo cálculo lo podemos hacer nosotros con los sueldos que ya leemos. [inferencia]

## 4. Qué se puede y qué no

| Permitido | No permitido |
|---|---|
| Herramientas del catálogo CHPP autorizadas por Joan en `chpp.hattrick.org` | Dar usuario o contraseña a un sitio que no sea Hattrick |
| Programas locales que usan CHPP (HO!) | Automatización sin pantalla (navegador headless), según la respuesta de Hattrick a Joan del 18-dic |
| Leer la web con el navegador con pantalla, navegación normal | Peticiones ocultas desde la página (`fetch`), saltar Cloudflare o disfrazar la automatización |

Fuente de las reglas de automatización: `docs/operacion.md`.

## 5. Herramienta propia (decisión de Joan, 21-dic: no instalar HO! en su Mac)

Hattrick Organizer es de código abierto y su fórmula de entrenamiento (Schum) ya estaba portada en `tools/entrenamiento.py`. Sobre eso construimos lo que necesitábamos de HO!, sin instalar nada ni pedir permisos:

- **`tools/proyeccion.py equipo`** — cruza la estimación del juego (`data/estimacion-juego.csv`, leída de Training estimation) con la fórmula y devuelve el **subnivel de cada jugador como rango**, cuántos entrenamientos faltan al 100 % y al 50 %, la fecha de subida y la edad que tendrá. Avisa si pasaría de 100 días.
- **`tools/proyeccion.py scout --nivel 7 --edad-dias 22 --plan 50,50,100 --perfil PM8+P6`** — para un candidato del mercado: cuándo subiría con cada plan de puestos y la mediana de venta del perfil al que llegaría.
- Mantenimiento: cada viernes, tras el entrenamiento, se relee Training estimation y se añade a `data/estimacion-juego.csv`.

Desde el 21-dic hay además `tsi.py`, `puestos.py`, `venta.py` y `estadio.py`. Inventario, fichas de uso y qué módulos de HO! faltan por clonar: `docs/herramientas/README.md`.

Límites: para un jugador comprado que aún no subió con nosotros, el juego supone que nunca entrenó, así que el subnivel calculado es un mínimo. Afinarlo con el TSI es el siguiente paso (tenemos TSI antes y después de cada subida en `data/entrenamientos.csv`).

Otra vía, sin evaluar: pedir una licencia de desarrollador CHPP para leer nuestros datos por la API en vez de por pantalla. Requiere solicitud y aprobación de Hattrick. [incierto]

## 6. Recomendación

1. **Herramienta propia en lugar de HO!** (§5): ya da subnivel y fechas de subida con datos del juego.
2. **Mercattrick para la próxima venta** (Petri), como prueba medible: comparar su cierre con la mediana de Transfer Compare.
3. Cantera: decidir después del 6-ene.

Nada de esto se instala ni se autoriza sin el sí de Joan.


## Hattrick Codex y lo que enlaza (21-dic-2026)
Ver `docs/referencia/10-hattrick-codex.md`. Sitio de referencia (no pide login). Enlaza TS Predictor, HT Portal, Hattrick Oracle; ninguno autorizado ni necesario por ahora.
