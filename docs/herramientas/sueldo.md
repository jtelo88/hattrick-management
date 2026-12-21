# `tools/sueldo.py` — subnivel de Jugadas el día del cumpleaños, a partir del sueldo

**Para qué:** segundo estimador de subnivel, independiente del TSI. El sueldo solo se recalcula cuando el jugador cumple años, así que es una foto de sus habilidades a los 17 años y 0 días. `tsi.py`/`psicotsi.py` miden el estado de hoy; `sueldo.py` mide el punto de partida. Si los dos apuntan alto, la compra es mucho más segura.

**Fuente:** fórmula de sueldos del Manual no escrito (foro de Hattrick, hilo 17665541, mensajes 22–23) [comunidad]. Validación: mínimos de la tabla del manual para Jugadas 7/8/9 = 330/510/850; la fórmula da 347/512/869.

**Uso:**
```
python3 tools/sueldo.py --sueldo 530 --jug 7 --def 6 --pas 5 --ext 3 --ano 5 --bp 1
python3 tools/sueldo.py --sueldo 490 --jug 7 --def 3 --pas 5 --ext 6 --ano 3 --especialidad
```
Devuelve central y rango (secundarias en .99 → mínimo; en .0 → máximo).

**Cómo leerlo:** es una cota inferior de hoy (lo entrenado después del cumpleaños no aparece). Si el máximo sale por debajo del nivel visible, el jugador subió de nivel después del cumpleaños.

**Límites:** [incierto] si el jugador fue promovido de cantera después de cumplir 17, el sueldo es del día de la promoción. Se asume +10 % por especialidad. El sueldo se redondea a decenas. Error de la fórmula en Jugadas 7: ~5 %.

**Resultados 21-dic-2026 (cumpleaños → hoy según TSI):** Saracco 7.94 (7.82–8.00) → ≥8.3 · Geurts 7.59 → 7.91 · Zanetti 7.52 → 7.79 · Soykök 7.06 → 7.88 · Ramberg 7.27 → 7.68 · Malezieux 7.00 → ya es 8.

**Obligatorio** en toda propuesta de compra "cerca de subir", junto con TSI y Transfer Compare.
