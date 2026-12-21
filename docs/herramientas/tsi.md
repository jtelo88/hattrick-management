# `tools/tsi.py` — TSI esperado y subnivel por TSI

**Para qué:** distinguir, entre jugadores del mismo nivel visible, cuál está más cerca de subir. Es la segunda opinión sobre el subnivel cuando el juego no lo sabe (jugadores recién comprados o en venta).

**Origen:** `Player.calculateTSI` de HO! (fórmula de Schum):
`TSI = (1.034·Def³ + 1.031·Jug³ + 1.038·Ano³ + 1.035·Pas³ + 0.826·Ext³)² · √Res · √Forma / 1000`, con cada habilidad = nivel − 1 + subnivel.

## Uso
```
python3 tools/tsi.py --jug 7 --def 4 --pas 6 --ext 5 --ano 2 --res 4 --forma 6 --tsi 1460
python3 tools/tsi.py equipo
```
Los valores de un candidato salen de la tabla de resultados del mercado (`ROWS2`): defensa, jugadas, lateral, pases, anotación, resistencia, forma y TSI.

## Cómo leer la salida
- **TSI mínimo / medio / máximo:** con todos los subniveles en 0, 0.5 y 0.99.
- **Índice TSI:** posición del TSI real en ese rango. Por debajo de ~25 % el jugador acaba de subir en casi todo; por encima de ~45 % está alto.
- **Subnivel de Jugadas estimado:** suponiendo los demás subniveles en 0.5.
- En `equipo`, la columna "Lectura" compara con el juego: "puede subir antes" marca a los comprados con TSI alto.

## Validación (21-dic-2026, 12 jugadores propios)
El TSI real cayó dentro del rango del modelo en los 12. En los cuatro cuyo subnivel conocemos con certeza (subieron con nosotros), el error fue de 0.03 a 0.21. Precisión práctica: **±0.2–0.3**.

## Límites
- No separa el subnivel de Jugadas del de las secundarias: un TSI alto puede venir de Pases o Defensa a punto de subir.
- La forma cambia el TSI semana a semana; comparar siempre con la forma del mismo día.
- Sirve para ordenar candidatos, no para prometer una fecha de subida.
