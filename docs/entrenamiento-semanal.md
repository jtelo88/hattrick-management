# Entrenamiento semana a semana

Datos crudos: `data/entrenamientos.csv` (una fila por jugador y entrenamiento). Se actualiza **cada viernes después de las 03:30 HT** con: puesto de la semana, minutos, nivel antes/después, TSI antes/después, forma y la estimación del juego.
Fuente de la estimación: Training → **Team training estimation** (`/Club/Training/TeamEstimation.aspx?teamId=3524617&trainingType=8`). El juego calcula la semana en que sube cada jugador suponiendo que NO traía entrenamiento previo: es el **peor caso**; puede subir antes, nunca después (si juega 90' cada semana).

Nota de honestidad (12-dic): hasta hoy el registro semanal estaba repartido entre `pendientes.md` y la bitácora de tesis, sin tabla. Las semanas del 27-nov y 4-dic se reconstruyeron con lo que quedó escrito; por eso llevan "sin registro" en puesto/partido. Desde el 11-dic el registro es completo.

## Resumen por entrenamiento

| Fecha | Subidas | Al 100 % | Al 50 % | Observación |
|---|---|---|---|---|
| 4-dic (S4) | Mascort PM7→8, Ferrán PM7→8 | Mascort, Ferrán, Choi, Lang, Petri | sin registro | Dos subidas en el primer entrenamiento tras comprarlos |
| 11-dic (S5) | Petri PM7→8 | Choi, Mascort, Lang, Petri, Sandbo, Brunello | Cociorvă, Heinloth, Kijanowski, MacDonald | Choi no sube pese a TSI 2,220→2,380 |

## Estimación del juego al 12-dic (semana actual: S5; S6 = 18-dic, S7 = 25-dic, S8 = 1-ene, S9 = 8-ene, S10 = 15-ene, S11 = 22-ene)

| Jugador | Nivel | Próximo nivel a puesto completo (peor caso) | A medio puesto | Edad al subir (peor caso) | Límite 17a100d |
|---|---|---|---|---|---|
| Choi | PM7 | S8 (1-ene) | S10 | 89d | 12-ene ✔ |
| Lang | PM7 | S8 (1-ene) | S10 | 60d | 10-feb ✔ |
| Brunello | PM7 | S9 (8-ene) | S12 | 93d | 15-ene ✔ justo |
| Sandbo | PM7 | S9 (8-ene) | S12 | 50d | 27-feb ✔ |
| Mascort | PM8 | PM9 en S9 (8-ene) | S12 | 65d | 12-feb ✔ |
| Petri | PM8 | PM9 en S11 (22-ene) | S16 | 78d | 13-feb ✔ |
| Heinloth | PM7 | S9 | S11 (22-ene) | 61d a medio puesto | 2-mar ✔ |
| Cociorvă | PM7 | S10 | S14 (12-feb) | 97d a medio puesto | 15-feb ⚠ necesita puesto completo |
| Kijanowski | PM7 | S10 | S13 (5-feb) | 102d a medio puesto | 3-feb ✘ a medio puesto no llega |
| MacDonald | PM7 | S9 | S12 | — | sin valor |
| Yangki | PM7 | S8 | S10 | — | sin valor |

## Qué hemos aprendido de los entrenamientos
1. **3 subidas en 2 entrenamientos** (Mascort, Ferrán, Petri): las tres eran compras con TSI alto para su perfil; dos subieron en su primer entrenamiento.
2. **El TSI no predice la semana exacta.** Antes de subir: Ferrán 1,240 (PM7+D6, forma 5), Petri 1,540 (PM7+P6), Mascort 1,880 (PM7+P6+Sc5). Pero Cociorvă (PM7+D6) tiene 1,770 y Lang (PM7+D6+Sc6) 2,080 sin subir, y Choi (PM7+D7) 2,380. La forma y las secundarias mueven el TSI tanto como el subnivel de jugadas.
3. **Un entrenamiento al 100 % sube el TSI entre +140 y +320**; al 50 %, +60 a +150; una caída de forma (Kijanowski 6→4) lo baja aunque entrene.
4. **La estimación del juego es el mejor reloj disponible**: da la fecha tope de subida. Usarla para decidir compras por edad (regla: edad + semanas de la estimación × 7 < 100 días) y para ordenar los puestos.
5. **Medio puesto es lento de verdad**: 3–4 semanas más por nivel. Kijanowski no llega a tiempo al 50 %; Cociorvă llega justo. Quien tenga fecha límite cercana va a puesto completo.
6. Con nuestro cuerpo técnico, PM8→PM9 son 5 semanas según el juego (la fórmula daba 5.6).
