# Reglas de operación

## Aprobaciones
- Claude propone el plan y **ejecuta solo con aprobación de Joan**.
- En subastas, Joan aprueba criterios y topes por adelantado; Claude puja dentro del tope y se detiene al alcanzarlo. Subir un tope requiere nueva aprobación.
- Solo hay **un autobid ("Max bid") gratis a la vez**; los adicionales cuestan 2 Credits (dinero real) y no se compran. El resto son pujas manuales.
- Pelear contra el autobid de un rival solo revela su techo subiendo el precio: decidir el tope antes y no perseguir (caso Stas, 26-nov).
- Mensajes a otros mánagers: nunca se envían sin texto aprobado por Joan. Al ojeador de Bután Sub-21 se decidió no responder.
- Acciones irreversibles (despedir, vender, romper contratos) siempre se confirman antes.

## Acceso
- Navegador integrado de la app de escritorio de Claude, con la sesión iniciada por Joan. Claude no escribe contraseñas.
- La sesión caduca sola tras unas horas y al volver a entrar puede cambiar de servidor (www84 el 25-nov; www84 el 26-nov). Antes de navegar, leer el host de la pestaña activa.
- La sesión vive en un servidor concreto (`www84.hattrick.org` el 25-nov). Navegar a otro `wwwNN` la cierra: usar siempre el host de la sesión activa.
- Para alineaciones, la versión simple (`/Club/Matches/MatchOrder/Simple.aspx?MatchID=…`) usa menús desplegables y es la más fiable.
- Ritmo humano: pocas páginas, sin scraping masivo.

## Seguimiento programado
- Las revisiones se programan como mensajes diferidos a esta sesión. **Solo funcionan con la app de escritorio abierta y la sesión de Hattrick activa** (el 25-nov se perdió a Conor Ross por sesión cerrada).
- Un clasificador de seguridad bloqueó el clic de "Add your team to pool"; no se rodea: Joan hace ese clic.
- No se ingresan credenciales de Hattrick en sitios externos (p. ej. trackers).

## Riesgos
- El editorial del 10-nov-2026 anuncia una revisión de los acuerdos CHPP "adding better privacy and AI use protection for end users". Se refiere a desarrolladores de aplicaciones; qué implica para un asistente de IA por navegador sigue sin verificar.
- La prueba de Supporter vence el 23-dic-2026; varias herramientas que usamos dependen de ella.
- Hattrick negó a Joan el acceso a la API CHPP.
- El manual de CHPP prohíbe la puja automática para apps aprobadas. La política sobre un asistente de IA operando por navegador **no está verificada**; hay riesgo para la cuenta.
- Recomendación pendiente: pedir confirmación escrita a soporte o a un GameMaster.

## Horarios clave (HT)
- Órdenes de partido: hasta 20 minutos antes del inicio.
- Partidos del equipo: 23:20.
- Actualización de entrenamiento: viernes 03:30.

## Fuentes de conocimiento
- Reglamento y guía oficial de Hattrick.
- hattrick-context-pack (https://github.com/rmagasi/hattrick-context-pack): útil pero no oficial; su tabla numérica de habilidades está desfasada en 1 respecto al juego y sus cifras están en €.

## Mantener viva la sesión de Hattrick (desde 28-nov-2026)
- La sesión del navegador integrado expira tras unas horas sin actividad (el 28-nov cayó entre las 10:08 y las 16:00 HT).
- Hay un recordatorio encadenado "Hattrick: mantener sesión viva": cada 170–290 minutos visita 1–2 páginas del club, comprueba que la sesión sigue abierta y se reprograma a sí mismo con un intervalo distinto.
- Si encuentra la sesión cerrada, avisa a Joan para que inicie sesión en el panel del navegador (Claude no escribe contraseñas).
- Requisitos: la app de escritorio de Claude abierta y el equipo encendido y con red. Si el equipo duerme, la cadena se retrasa y la sesión puede expirar.
- Leer siempre el host con tabs_context: cambió de www84 a www84 al volver a iniciar sesión.

## Aprendizajes operativos 3–7 dic 2026
- Hosts de sesión vistos: www84 → www83 → www87 → www88. Leer siempre con tabs_context.
- La sesión se cayó con el panel cerrado y también con el panel abierto tras ~1 h (probable inicio de sesión de Joan en otro dispositivo). Avisar una vez por caída.
- Trabajar en pestaña de fondo propia (tabs_create) para no chocar con la navegación de Joan.
- Páginas con datos fiables: `/Club/Players/` (tabla oculta `#playersTable` con todas las columnas), `/Club/Transfers/` (pujas vivas y cerradas con precio), `/Club/Finances/`, `/Club/Specialists/?teamId=` (staff), `/Club/Training/` (app que tarda ~4 s en cargar), `/Club/Players/YouthPlayers.aspx?YouthTeamID=` (tabla con actual/potencial), `/Club/Transfers/TransferCompare.aspx?playerId=` (10 últimas ventas del perfil).
- Buscador de transferencias: máximo 100 resultados (4 páginas) ordenados por cierre; usar un segundo filtro de habilidad para no perder cierres lejanos.
- Botones "Send Orders" / "Change Training" / "Call scouts": localizar por captura y comprobar el texto de confirmación; el primer clic a veces no entra.
- "reveal!" de juveniles son enlaces GET (`actiontype=unlock`), solo muestran información.
- Tarifa por listar jugador: 1,000. Cancelación posible solo 10 minutos.
- Hattrick puede devolver 503 unos minutos; reintentar a los 20 min.
- La cabecera muestra "N online"; registrarlo en `data/trafico.csv` en cada visita.

## Reglas de la casa sobre automatización — VERIFICADO 13-dic-2026 [oficial]
Fuente: https://www.hattrick.org/en-us/Help/Rules/HRBeh.aspx (leído vía resumen de WebFetch, copia del 12-dic; no vi el texto completo).
- Prohíbe crear, usar o distribuir aplicaciones que automaticen partes del juego, salvo autorización de los desarrolladores.
- Prohíbe "escanear" el sitio. El acceso permitido es por navegador o por aplicación aprobada CHPP.
- Prohíbe dejar que amigos o familiares entren a la cuenta.
- Sanción: quien rompa las reglas puede ser baneado de inmediato; los GM deciden.
- No menciona la compra-venta rápida (day trading); sí prohíbe comprar a amigos a precios inflados.
Consecuencia: las pujas programadas y los barridos caen dentro de lo que la regla describe. El riesgo de baneo deja de ser "no verificado" y pasa a ser real. Claude NO aplica técnicas para disfrazar la automatización como humana (tiempos aleatorios para evadir detección, etc.); sí mantiene volumen bajo. Decisión de Joan pendiente (ver docs/historico/propuesta-base-de-mercado-2026-12-13.md).

## Autorización de Hattrick — 18-dic-2026 [dicho por Joan; el correo no está en el repo]
- Joan informó el 18-dic que Hattrick respondió a su correo: no tienen problema con la forma en que navegamos, **siempre que se use un navegador con pantalla y no un navegador headless**.
- Cómo se cumple: todo se hace en el panel de navegador de la app de Claude en la Mac de Joan (ventana real, visible), con navegación normal página a página. No se usa fetch dentro de la página, ni scripts fuera del navegador, ni navegadores headless.
- Efecto: se levanta el tope de ~45 páginas al día; se abren las fichas que haga falta para verificar (carácter, precios finales, historial).
- Pendiente: pegar aquí el texto literal del correo para tener la condición exacta.

## Supporter y herramientas (21-dic-2026)
- Supporter Gold vence el 23-dic-2026. Renovar es compra de Joan. Qué puede dejar de funcionar: `docs/guia-web-hattrick.md` §8. El 24-dic hay que comprobar las páginas una por una.
- Mapa de lo que se puede hacer en la web: `docs/guia-web-hattrick.md`. Herramientas externas y condiciones: `docs/herramientas-externas.md`.
