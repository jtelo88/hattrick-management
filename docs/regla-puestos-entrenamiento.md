# Regla de asignación de puestos de entrenamiento

Aprobada por Joan el 29-nov-2026. Se revisa **antes de enviar cada alineación**.

## Base en las reglas del juego (ver docs/referencia/01)
- Cada jugador recibe como máximo **90 minutos** de entrenamiento por semana (de actualización a actualización, viernes 03:30 HT). [oficial]
- Si jugó en varios puestos o partidos, cuentan los 90 minutos que más entrenan; lo demás **no suma**. [oficial]
- Playmaking: interior = 100%, extremo = 50%. [oficial]
- Con 3-5-2 y dos partidos por semana (liga + amistoso) hay **6 puestos de 100% y 4 de 50%**: 10 puestos, 10 prospectos como máximo.

Consecuencia: un prospecto que ocupa dos puestos en la misma semana desperdicia uno entero. Ese puesto debió ser de otro prospecto.

## Alcance
Solo aplica a los **prospectos de entrenamiento** (jugadores comprados para entrenar Playmaking y vender) y solo a los puestos que entrenan: interior y extremo. Delanteros, defensas, portero y titulares veteranos no entran en esta regla.

## La regla
1. **Ranking.** Antes del primer partido de la semana se ordenan los prospectos por rendimiento financiero esperado: nivel de Playmaking, secundarias (pases > defensa), días hasta los 18 y TSI. El ranking se anota en `pendientes.md`.
2. **Puestos 1–6 del ranking → interior (100%), una sola vez por semana.** Tres en la liga y tres en el amistoso.
3. **Puestos 7–10 → extremo (50%), una sola vez por semana.** Dos en la liga y dos en el amistoso.
4. **Nadie repite.** Ningún prospecto aparece en dos puestos de entrenamiento en la misma semana, ni en el banco como suplente de mediocampo o extremo de un partido si ya tiene o va a tener sus 90 minutos.
5. **Reparto entre partidos.** A la liga van los interiores de mayor nivel actual (ayudan al resultado); al amistoso, los demás. Los extremos de liga son siempre prospectos del rango 7–10, nunca uno que vaya a ser interior en el amistoso.
6. **Compra nueva.** Entra en el **siguiente partido de la semana** en el puesto que le toca por ranking, sin esperar instrucción de Joan:
   - Si le toca interior y aún queda un partido con interiores por jugar, desplaza al de menor ranking de ese partido, que baja a extremo de ese mismo partido o sale si ya no hay puesto.
   - El desplazado nunca se manda a un puesto en un partido si ya jugó esta semana.
   - Si el comprado llega cuando ya se jugaron los dos partidos, entra la semana siguiente.
7. **Puestos sobrantes.** Si hay menos de 10 prospectos, los puestos que sobran los ocupan titulares no prospectos. No se rellenan repitiendo prospectos.
8. **90 minutos completos.** Los prospectos no se sustituyen por orden táctica. Suplentes de mediocampo y extremo: jugadores que no son prospecto, o un prospecto que todavía no tiene puesto esa semana.
9. **Control.** `pendientes.md` lleva un cuadro semanal (liga / amistoso × interior / extremo). Antes de enviar una alineación se comprueba contra el cuadro que ningún nombre aparezca dos veces. Después del envío se informa a Joan.

## Error que originó la regla (29-nov)
Al comprar a Lang se le puso de interior en la liga (correcto), pero MacDonald se bajó a extremo ese mismo día aunque le toca interior en el amistoso: habría gastado un puesto de 50% que era de Algeier. Corregido antes del partido: extremos de liga Bajer y Algeier; MacDonald juega solo el miércoles de interior.

## Nota 1-dic: el puesto de 50% también produce
Al 50% un PM7 tarda ~9.6 semanas (67 días) en llegar a PM8. Sirve para jugadores de **17 años y ≤ 40 días** comprados baratos (tope 12,000). No poner PM6 en puestos de 50%: tardan ~8.4 semanas solo en llegar a PM7. Plantilla objetivo: 6 al 100% + 4 al 50% (Heinloth, MacDonald y dos compras baratas); Yangki, Bajer, Algeier y Vohidov quedan a la venta o baja (requiere aprobación).
