# `tools/estadio.py` — dimensionador de estadio

**Para qué:** evaluar si conviene ampliar, reducir o cambiar el reparto de localidades.

**Origen:** ArenaSizer de HO! (capacidad ideal = socios × 20; reparto 60 / 23.5 / 14 / 2.5 %; precios, mantenimiento y obra por tipo de asiento).

## Uso
```
python3 tools/estadio.py --socios 594 --gradas 8000 --asientos 3000 --techo 1000 --palcos 0 --ocupacion 0.80
```
Datos de entrada: `/Club/Stadium/` (localidades) y `/Club/Fans/` (socios). La ocupación sale de los últimos partidos de liga en casa (9,649 de 12,000 el 13-dic).

## Comprobación
Con nuestro estadio reproduce exactamente el mantenimiento (7,100) y la taquilla potencial (105,000) que muestra el juego.

## Lectura del 21-dic-2026
- 594 socios → capacidad ideal 11,880. Tenemos 12,000: **el tamaño ya es el correcto.**
- Cambiar el reparto (más techo y palcos) costaría unos 167,000 y, con supuestos optimistas, tardaría ~30 semanas en recuperarse. **No es prioridad.**

## Límites
- Supone que los espectadores se reparten igual que los asientos; el juego llena primero unas zonas que otras. Tomar el retorno como orden de magnitud. [inferencia]
- La asistencia depende de socios, ánimo, posición y clima; no lo modela.
