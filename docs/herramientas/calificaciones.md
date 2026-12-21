# `tools/calificaciones.py` — calificaciones por sector y asistente de alineación

**Para qué:** predecir las siete calificaciones del equipo (mediocampo, tres de defensa, tres de ataque) para una alineación, y elegir a los jugadores de los puestos que no son de entrenamiento.

**Origen:** puerto del modelo de Hattrick Organizer (`core/rating/RatingPredictionModel.java`, commit `42716f8`; fórmulas de Schum; LGPL). Los 108 coeficientes de aporte por puesto, orden y sector se extrajeron automáticamente del código a `tools/calificaciones_parametros.json`.

## Qué modela
Aporte de cada jugador según puesto, orden individual y lado · lealtad y jugador de la casa · forma · experiencia · resistencia a lo largo del partido · penalización por tres centrales, tres interiores o tres delanteros · local o visitante · espíritu de equipo y confianza · actitud y táctica.
No modela: clima, marcaje al hombre, sustituciones, estilo del entrenador distinto de neutral.

## Uso
```
python3 tools/calificaciones.py --visitante predecir --alineacion "GK=Carey;RCD=Whitaker;MCD=Coppock;LCD=Peterson;RW=MacDonald:TM;RIM=Lang;CIM=Mascort;LIM=Choi;LW=Yangki:TM;RFW=Sanders;LFW=Atwood"
python3 tools/calificaciones.py --local optimizar --fijos "RIM=…;CIM=…;LIM=…;RW=…:TM;LW=…:TM" --excluir "Nelson"
python3 tools/calificaciones.py jugador --nombre Mascort
```
- Puestos: `GK` · `RB LB` · `RCD MCD LCD` · `RW LW` · `RIM CIM LIM` · `RFW CFW LFW`. Órdenes tras dos puntos: `O` ofensivo, `D` defensivo, `TM` hacia el medio, `TW` hacia la banda.
- `--espiritu` y `--confianza`: nivel del juego más 0.5 (composed = 4.5; decent = 4.5). Se leen en `/Club/`.
- `--sub 0.5`: subnivel supuesto de todas las habilidades (0.5 dio el mejor ajuste).
- `optimizar`: deja fijos los puestos de entrenamiento y prueba combinaciones para el resto; `--pesos mediocampo,defensa,ataque`; `--excluir` para respetar reglas (Nelson solo amistosos; Carey, Coppock y Peterson solo oficiales).
- `predecir --real "3.75,5.0,8.5,5.5,2.75,4.5,2.75"` compara con un partido jugado (orden: mediocampo, defensa derecha, central, izquierda, ataque derecho, central, izquierdo).

## Validación (liga 20-dic-2026, visitante en Massachusetts)
| Sector | Predicción | Real | Diferencia |
|---|---|---|---|
| Mediocampo | 3.87 | 3.75 | +0.12 |
| Defensa derecha | 5.14 | 5.00 | +0.14 |
| Defensa central | 8.30 | 8.50 | −0.20 |
| Defensa izquierda | 5.31 | 5.50 | −0.19 |
| Ataque derecho | 2.91 | 2.75 | +0.16 |
| Ataque central | 5.03 | 4.50 | +0.53 |
| Ataque izquierdo | 3.05 | 2.75 | +0.30 |

Cinco de siete sectores dentro de ±0.2 (menos de un cuarto de nivel). Es un solo partido: **validar con cada partido de liga** y anotar aquí el error.

## Regla de uso
Los puestos de entrenamiento los fija `tools/puestos.py`. Para el resto de la alineación de liga se corre `optimizar` y se alinea su resultado, salvo motivo anotado.

## Límites
- El ataque sale algo alto (un partido). La forma se lee después del partido, no antes.
- No predice el resultado: para eso haría falta la calificación del rival y un simulador (ver `docs/herramientas/comparativa.md`).
