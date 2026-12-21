# `tools/psicotsi.py` — subnivel por TSI con PsicoTSI

**Para qué:** segunda opinión, independiente de `tools/tsi.py`, sobre el subnivel de la habilidad principal de un jugador a partir de su TSI. Es la estimación que usa media comunidad de Hattrick a través de Foxtrick.

**Origen:** puerto exacto de `calcMaxSkill` y `sim` de PsicoTSI (Re4Ver, lizardopoli, LA-MJ; licencia MIT), copiado de Foxtrick (`content/lib/psico.js`, commit `10158d1`). Son redes neuronales pequeñas, una por habilidad principal; sus pesos están en `tools/psicotsi_parametros.json`.

## Uso
```
python3 tools/psicotsi.py --forma 6 --res 4 --jug 7 --ext 5 --ano 2 --pas 6 --def 4 --tsi 1460
python3 tools/psicotsi.py equipo
```
Salida: nivel con decimales de la habilidad principal (7.40 = solid con 40 % de subnivel) para subnivel de forma bajo, medio y alto. Se usa el medio.

## Validación (21-dic-2026)
En los cuatro jugadores cuyo subnivel conocemos con certeza: Sandbo 8.02 (juego 8.01–8.10), Cociorvă 8.05 (8.01–8.10), Petri 8.16 (8.19–8.28), Mascort 8.41 (8.55–8.64). Error máximo 0.18. Coincide con `tools/tsi.py` en ±0.15 en casi todos.

## Cuándo manda
- Si PsicoTSI y `tsi.py` coinciden y están por encima del mínimo del juego → el jugador puede subir antes (caso Kolczak: 7.40–7.49 contra 7.07–7.17).
- Si difieren más de 0.3 entre sí → no fiarse de ninguno.

## Límites
- **No vale con empate de habilidad principal** (Choi y Brunello tienen Jugadas 7 y Defensa 7): el script lo marca.
- No vale para porteros (no portado).
- Los pesos se ajustaron hace años; el juego puede haber cambiado detalles del TSI.
