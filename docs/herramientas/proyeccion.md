# `tools/proyeccion.py` — subnivel y fecha de subida

**Para qué:** saber cuánto le falta a cada medio para subir de nivel según el puesto que le demos, y evaluar a un candidato antes de pujar.

**Origen:** fórmula de Schum de velocidad de entrenamiento (HO!, `WeeklyTrainingType.java`), ya portada en `tools/entrenamiento.py`, cruzada con la estimación del propio juego.

## Datos que necesita
- `data/estimacion-juego.csv`: una fila por jugador y lectura. Se llena desde `/Club/Training/TeamEstimation.aspx?teamId=3524617&trainingType=8` (columnas "Full training" y "Partial training", en semanas HT; "Week 1 (97)" de la temporada siguiente se anota como 17).
- `data/medianas-perfil.csv`: para el precio de venta en el modo `scout`.

## Uso
```
python3 tools/proyeccion.py equipo
python3 tools/proyeccion.py scout --nivel 7 --edad-dias 22 --sub 0.0 --plan 50,50,100 --perfil PM8+P6
```
- `--sub`: subnivel de partida. Sin dato, 0.0 (peor caso). Con TSI, usar el de `tools/tsi.py`.
- `--plan`: porcentaje de puesto semana a semana; el último valor se repite.
- `--semana` y `--hoy`: semana HT del primer entrenamiento que recibiría y fecha de hoy.

## Cómo leer la salida
- **Subnivel (rango):** intervalo compatible con las dos estimaciones del juego. Para comprados que aún no subieron con nosotros es un **mínimo**.
- **Faltan al 100 % / al 50 %:** entrenamientos que quedan. Cada uno es un viernes.
- **Aviso "pasa de 100 d":** con ese puesto no llega a tiempo para venderse a los 17 años.

## Velocidades con nuestro staff (entrenador 3, asistentes 3+3, 100 % de intensidad, 10 % de resistencia)
Nivel 7: +0.206 por entrenamiento al 100 % (5 para subir desde cero). Nivel 8: +0.179 (6 para subir).

## Límites
- Depende de que la estimación del juego esté al día: releerla cada viernes.
- No conoce subniveles ocultos de jugadores recién comprados (usar `tsi.py` como segunda opinión).
