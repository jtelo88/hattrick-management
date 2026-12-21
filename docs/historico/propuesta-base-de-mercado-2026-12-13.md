# PROPUESTA (pendiente de aprobar por Joan) — base de datos de mercado y negocio de compra-venta de medios
Fecha: 13-dic-2026. Sustituye, cuando se apruebe, a docs/historico/base-de-precios.md y unifica docs/historico/inteligencia-de-precios.md, docs/historico/plan-pujas-baratas.md y docs/historico/estrategia-subvalorados.md en un solo procedimiento.

## Bloqueo previo
Las reglas de la casa prohíben automatizar partes del juego y escanear el sitio (docs/operacion.md, 13-dic). Opciones: (1) pedir autorización escrita a Hattrick; (2) versión ligera con el volumen actual; (3) versión completa aceptando el riesgo de baneo.

## Qué se guarda (pedido de Joan: habilidades + precio final; no la evolución de la puja)
Una fila por subasta en SQLite (`data/mercado.db`, con exportación CSV):
- Jugador: id, nombre, edad en días, TSI, forma, resistencia, 7 habilidades, especialidad, carácter (solo si se abre la ficha).
- Subasta: vendedor, fecha en que lo compró el vendedor (detecta relistados), precio de salida, cierre (día, hora HT), pujas y visitas al cierre si se vio, precio final, comprador.
- Contexto: temporada y semana, día de la semana, conectados a la hora del cierre.
- Enlace con ventas anteriores del mismo jugador: días entre ventas, cambio de TSI y de niveles, precio anterior y nuevo.
Rango: 17 años, Jugadas 7–8 (medio campo), cualquier secundaria, cualquier edad en días.

## Procedimiento estándar (se sigue al pie de la letra)
1. Barrido (2 al día en versión ligera): búsqueda → tabla de resultados (ya trae todas las habilidades) → `mercado.py ingest`. Sin abrir fichas.
2. Cierres: para cada subasta vencida, leer precio final y comprador (ficha → historial) → `mercado.py close`. En versión ligera solo las de nuestras clases; el resto por Transfer Compare.
3. Relistados: detectados por id al reaparecer en un barrido (sin páginas extra). Semanal (viernes tras el entrenamiento): TSI público de los vendidos de nuestras clases.
4. Pujas: solo 10–20 min antes del cierre, según watchlist (sin cambios).
5. Reporte semanal: precio por perfil/edad/especialidad, probabilidad de ganar por tope, efecto de hora y día, tabla de relistados, propuesta de topes.

## Negocio de compra-venta sin entrenar (solo medios)
- Margen: el club recibe ~85 % de la venta (Ferrán: 63,240 → 54,196) y listar cuesta 1,000. Punto de equilibrio: revender en (compra + 1,000) / 0.85. Comprar en 15,000 exige revender en ≥18,800.
- Qué comprar: PM7–8 de 17–55 días con especialidad o secundaria 7, cierre en hora valle, 0–2 pujas a 15 min del cierre, precio ≤ percentil 25 de su perfil.
- Cómo vender: relistar el mismo día para que cierre en hora pico 72 h después.
- Piloto: 3 operaciones, máximo 20,000 cada una y 60,000 en total; caja ≥100,000; plantilla ≤30. Si tras 5 operaciones el neto es negativo, se detiene.
- Evidencia hoy: no tenemos ningún caso limpio de reventa sin subida de nivel (Ferrán y Pecho subieron; Lazić estuvo 6 semanas). Es hipótesis hasta que el piloto la mida.

## Opciones de optimización
1. Forma baja (3–4): deprime TSI y precio y se recupera sola.
2. Vendedores que listan con salida 0–1,000 y cierre de madrugada HT.
3. Salida al relistar: 1,000 (atrae pujas) vs punto de equilibrio (no perder): probar ambas.
4. Relistados: comprar al que alguien compró barato y vuelve a listar a los pocos días.
5. Límite de edad para reventa: no tener ninguno más allá de 90 días.
6. Calendario: evitar cerrar ventas en horas de partido; medir semana de temporada.
7. Un solo autobid: se reserva para el cierre que caiga cuando no haya sesión.
