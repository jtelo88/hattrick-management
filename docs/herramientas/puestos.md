# `tools/puestos.py` — reparto de puestos de entrenamiento

**Para qué:** decidir cada semana quién ocupa los 6 puestos al 100 % y los 4 al 50 %, ver cuándo quedan puestos vacíos y medir si una compra cabe.

**Origen:** idea del "Future Training" de HO! (planificar semanas futuras por jugador), con una regla de prioridad nuestra.

## Datos que necesita
- `data/estimacion-juego.csv` (subnivel y edad).
- `data/plan-puestos.csv`: por jugador, `estado` (`entrena` o `venta`), `nivel_objetivo`, `valor_hoy` y `valor_objetivo` (medianas de Transfer Compare) y de dónde salió cada valor. Actualizar los valores cuando se relea Transfer Compare.

## Uso
```
python3 tools/puestos.py
python3 tools/puestos.py --con "Maier,7,0.0,22,16000,129000" --sin Yangki --sin MacDonald
```
`--con "Nombre,nivel,subnivel,edad_dias,valor_hoy,valor_objetivo"` añade una compra hipotética; `--sin` quita a alguien.

## Regla de prioridad
1. Quien no llega a su objetivo antes de los 100 días ni al 100 % no recibe puesto completo.
2. Entre los que llegan: más valor ganado por entrenamiento restante; ventaja de 1.5× al que va justo de tiempo.
3. Seis primeros al 100 %, cuatro siguientes al 50 %. Al llegar al objetivo se vende y libera el puesto.

## Cómo leer la salida
- Tabla semanal: a quién alinear de interior (100 %) y de extremo hacia el medio (50 %).
- Tabla final: cuándo sube cada uno, con qué edad y a qué valor; suma de la cartera.
- **Semanas con menos de 10 nombres = puestos vacíos**: es la señal para comprar.

## Lectura del 21-dic-2026
- Sin compras, desde el 15-ene quedan puestos libres y el 29-ene solo entrena Sandbo.
- Con Maier y Rochhausen en lugar de Yangki y MacDonald, la suma esperada pasa de ~1,173,000 a ~1,386,000.

## Límites
- **No sabe qué partidos ya se jugaron esta semana.** Para la semana en curso hay que respetar los puestos ya usados (la liga del domingo consume tres del 100 % y dos del 50 %).
- Es una heurística, no un óptimo. Los valores objetivo de nivel 9 y de Defensa 7 en nivel 8 son estimaciones marcadas como [inferencia] en el CSV.
- No modela que un mismo jugador no puede repetir puesto en la semana ni las reglas de porteros; eso se respeta al alinear.
