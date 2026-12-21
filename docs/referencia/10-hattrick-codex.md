# Hattrick Codex — revisión del 21-dic-2026

Fuente: https://hattrickcodex.com/ (no oficial; Dema_Jr y Kriptico; 18 capítulos, calculadoras; cita mensajes del foro de Hattrick, sobre todo el "Manual no escrito", hilo 17665541). Leído: inicio, capítulos 1 (jugadores), 4 (espíritu), 15 (entrenamiento), 16 (staff), 17 (finanzas), 18 (cantera), calculadoras, fuentes y noticias. NO leídos a fondo: 2, 3, 5–14 (motor del partido). Todo lo de abajo es [comunidad] salvo que se indique.

## Nuevo para nosotros
- **Cantera:** el amistoso juvenil entrena al 80 % de un partido de liga (antes de 2023, 50 %). Desde 2024 se pueden promover varios juveniles por semana (nuestro `08-cantera.md` decía uno: verificar en el juego). Primario = secundario da 133 % en esa habilidad pero no revela potencial. Jugadas + Pases es la combinación más eficiente (167 %). Pedir al ojeador "cualquier jugador". El valor de mercado del promovido cae mucho pasados los 17 años y ~10 días.
- **Club materno:** +0.5 en todas las habilidades para quien nunca salió de su club de origen; con lealtad divina, +1.5 en total. Se pierde al vender. Lealtad = √(días/336), máximo +1.
- **Traspasos y ánimo:** cada compra o venta puede bajar el espíritu de equipo (se habla de ~5 %, sin estudio); el riesgo depende del eje de simpatía del jugador (nasty … beloved). Relevante para el plan de flips (muchas operaciones por semana).
- **Fichaje nuevo:** en resistencia cuenta 0 minutos su primera semana (50 % del entrenamiento de resistencia).
- **Sueldo:** solo se actualiza en el cumpleaños del jugador.
- **Entrenador (sólido = 100 %):** excelente 105.3 %, aceptable 90.9 %, inadecuado 83.3 %, débil 76.9 %. Nuestro `entrenamiento.py` usa 0.92 para aceptable (diferencia ~1 %).
- **TSI (Manual no escrito):** coeficientes 1.03 Def, 1.03 Jug, 1.03 Anot, 1.0 Pases, 0.84 Lat. Con ellos nuestras estimaciones de subnivel cambian +0.01 a +0.05 (Saracco 8.30→8.32, Ramberg 7.68→7.73): no cambia ninguna decisión.
- **Experiencia:** liga 3.5 puntos/90', amistoso 0.35; ~100 puntos por nivel.
- **Cambio del juego del 10-nov-2026:** las especialidades Technical y Support se reforzaron (Technical–Head convierte 38 % vs 31 %; eventos de Support ~3.6 veces más frecuentes). Hipótesis [inferencia]: pueden revalorizarse en el mercado; no medido.
- **Psicólogo:** +0.1 de ánimo y +0.24 de confianza por nivel. PIC ×1.33 al ánimo tras el partido; MOTS ×0.5.

## Ya lo teníamos (confirma)
Puestos al 100 %/50 %/ósmosis ~16 %; tope de 90 minutos semanales; forma de fondo; intensidad × (1 − % resistencia); promoción a los 112 días; no comprar nasty/controversial.

## No lo cubre
Precios y mercado de traspasos, comisiones, estimación de subniveles, velocidad de entrenamiento por nivel. En eso nuestras herramientas van más lejos.

## Herramientas que enlaza
- ts-predictor.vercel.app (Aggo85/MrSabotino): planifica PIC/MOTS por temporada; tiene botón "Connect Hattrick" opcional. Poco útil para nosotros (no buscamos ascenso).
- hattrickportal.online ("HT Portal"): curva de pérdida por edad; no se pudo abrir. neropillcalculator.vercel.app: no se pudo abrir.
- hattrickoracle.com (MrSabotino): "taberna de herramientas"; la portada no dice qué hace ni si pide CHPP.
- Hattrick Youthclub y Scoutrick (ya en `docs/herramientas-externas.md`).
- El Codex se instala como app en el teléfono (PWA) con avisos de estudios nuevos.

## Pendiente
Leer en el foro del juego el Manual no escrito (hilo 17665541, mensajes .19–.25: entrenamiento y economía), que es la fuente primaria de casi todo.
