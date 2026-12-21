# `tools/htms.py` — puntos HTMS (habilidad y potencial)

**Para qué:** comparar con un solo número a jugadores de perfiles distintos, como hace buena parte de los compradores. Ayuda a prever por quién habrá más competencia en una subasta.

**Origen:** puerto de `HTMSPoints.calc` de Foxtrick (`content/information-aggregation/htms-points.js`). Cada nivel de cada habilidad vale puntos fijos; el potencial añade los puntos que ganaría entrenando hasta los 28 años.

## Uso
```
python3 tools/htms.py --edad 17 --dias 22 --por 1 --def 3 --jug 7 --ext 3 --pas 6 --ano 4 --bp 1
python3 tools/htms.py equipo
```

## Cómo leerlo
- **Actual:** suma de puntos de las siete habilidades. Defensa, Jugadas y Anotación pesan más que Extremo o Portería.
- **Potencial:** actual más lo entrenable hasta los 28. Entre jugadores de 17 años casi solo depende del actual y de los días de edad.
- Lectura del 21-dic: nuestros medios van de 340 a 453 de actual. Candidatos: Bodos 488, Laurent 470, Hatim 463, Malezieux 411, Rochhausen 396, Maier 390.

## Límites
- No mira TSI, subniveles, forma ni especialidad.
- Es un índice de comparación, no un precio: para precios, Transfer Compare.
