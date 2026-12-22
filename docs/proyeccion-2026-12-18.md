# Proyección de la tanda y plan de reemplazos — vie 18-dic-2026 (temporada 96, semana 6)
Aprobado por Joan el 18-dic ("acepto tus recomendaciones"). Etiquetas: [juego] dato leído del juego, [comparables] data/comparables.csv, [inferencia], [incierto].

## 1. Subidas del entrenamiento del 18-dic [juego]
- Sandbo 7→8 (2 entrenamientos al 100 % desde la compra del 5-dic). Cociorvă 7→8 (2 entrenamientos al 50 %).
- No es ritmo normal: se compraron cerca del nivel 8 y el subnivel no se ve al comprar. [inferencia]
- Ritmo según Team training estimation: 8→9 ≈ 6 semanas al 100 % (Sandbo y Petri); 7→8 ≈ 5 semanas (Choi lleva 3 sin subir). [juego/inferencia]
- La herramienta da dos semanas por jugador (p. ej. Petri W11/W15); se usó la primera; no está verificado qué significa la segunda. [incierto]

## 2. Proyección por jugador (peor caso del juego; W7 = 25-dic, W8 = 1-ene, W9 = 8-ene, W10 = 15-ene, W11 = 22-ene, W12 = 29-ene)
| Jugador | Costo | Perfil hoy | Próxima subida | Edad ese día | Venta esperada [comparables] | Decisión aprobada |
|---|---|---|---|---|---|---|
| Cociorvă | 1,000 | PM8 D6, 41 d | ya subió | — | 60,000–100,000 (n=2) | VENDER: listar sáb 19-dic ~19:50 HT, salida 1,000 |
| Mascort | 42,000 | PM8 P6, 44 d | PM9 el 8-ene | 65 d | 200,000–300,000 (PM9+P6 n=4: 128k–430k) | aguantar hasta 8-ene |
| Sandbo | 47,000 | PM8 P6, 29 d | PM9 el 29-ene | 71 d | 130,000–300,000 | seguir al 100 % |
| Petri | 1,000 | PM8 P6, 43 d | PM9 el 22-ene | 78 d | hoy 100,000–175,000; PM9 a 78 d 130,000–225,000 | vender cuando haya reemplazo comprado |
| Choi | 54,060 | PM7 D7, 75 d | PM8 el 1-ene | 89 d | 150,000–300,000 (PM8+D7 n=6) | listar el 1-ene, suba o no |
| Brunello | 73,000 | PM7 D7, 72 d | PM8 el 8-ene | 93 d | 110,000–300,000 | si no sube el 1-ene, esperar al 8-ene (cierra con 96 d) |
| Lang | 11,000 | PM7 D6 Sc6, 46 d | PM8 el 1-ene | 60 d | 60,000–100,000 | vender al subir |
| Heinloth | 13,000 | PM7 D6 Technical, 26 d | PM8 el 8-ene | 47 d | 60,000–100,000 | vender al subir |
| Kijanowski | 7,000 | PM7 D6, 53 d | PM8 el 15-ene | 81 d | 60,000–100,000 | vender al subir |
| Yangki | 3,000 | PM7 Technical, 44 d | PM8 el 8-ene | 65 d | 1,000–25,000 | — |
| MacDonald | 1,000 | PM7 D5, 51 d | PM8 el 15-ene | 79 d | 1,000–25,000 | — |

Invertido: 253,060. Suma de rangos: 890,000–2,000,000 bruto; 760,000–1,700,000 neto (85 %). Casi todo depende de Mascort, Choi, Brunello y Sandbo. [inferencia; muestras de 1 a 10 ventas]

## 3. Hora de listado de Cociorvă
- La subasta dura 72 h: hora de listado = hora de cierre.
- Conectados medidos (data/trafico.csv): vie 19:00 HT 8,200–8,700; lun 20:20–20:45 HT 8,950; mar 19:27–19:56 HT 12,000–12,800; dom 20:41 HT 12,000; sáb 20:35 HT 15,000.
- Listar hoy viernes cerraría el lunes (~9,000). Listar el sábado 19:50 HT cierra el martes 22-dic (~12,500): +40 % de gente. [inferencia: un solo martes y un solo lunes medidos]
- Decisión: listar sáb 19-dic ~19:50 HT (tarea programada). Corrige la recomendación anterior de listar el viernes.

## 4. Puestos de entrenamiento y reemplazos
- Cociorvă ocupaba un puesto del 50 % (extremo "Toward Middle"). Ya lo cubre MacDonald, que estaba sin puesto: NO hace falta comprar por Cociorvă.
- Petri ocupa un puesto del 100 % (interior). Ese sí necesita reemplazo comprado antes de vender.
- En enero se liberan más puestos del 100 %: Choi (1-ene), Mascort (8-ene), Brunello (8-ene), Lang (al subir). Hace falta una fila de 3–4 compras en tres semanas. El segundo comprado espera al 50 % (en lugar de MacDonald) y pasa al 100 % el 1-ene.
- Perfil buscado para el 100 %: 17 años, ≤35 días, Jugadas 7, Pases 6–7 (se vende mejor: PM8+P6 100,000–175,000 contra PM8+D6 60,000–100,000) o Defensa 7; carácter limpio; precio ≤ tope de tools/precios.py.

## 5. Barrido del 18-dic 19:05 HT (181 subastas nuevas en data/mercado-subastas.csv; 8,179 conectados)
Fichas abiertas:
| Jugador | Perfil | Edad | Cierre HT | Visto | Carácter | Resultado |
|---|---|---|---|---|---|---|
| Lesage | PM7 P6 | 24 d | 18-dic 22:26 | 1,000 | controversial | descartado |
| Witowski | PM7 P6 | 20 d | 18-dic 23:37 | 1,000 | controversial | descartado |
| Doumbia | PM7 D6 | 27 d | 19-dic 20:13 | 5,000 | controversial | descartado |
| Palacín | PM7 P6 Unpredictable | 54 d | 18-dic 20:57 | 3,000 | pleasant | no se puja: a 54 d subiría con ~89 d; solo precio final |
| Croce | PM7 D6 Unpredictable | 23 d | 19-dic 11:34 | 3,000 | pleasant | SEGUIMIENTO, tope 19,700 |
| Genovski | PM7 P6 | 49 d | 19-dic 16:49 | 1,000 | pleasant | SEGUIMIENTO, tope 11,700 (por edad) |

Menores de 17 días (estado: espera aprobación de Joan; son los mejores para el 100 % por margen de edad):
| Jugador | Perfil | Edad | Cierre HT | Visto |
|---|---|---|---|---|
| Cañas | PM7 P6 | 9 d | 19-dic 00:16 | 10,000 |
| Vogt | PM7 P6 Head | 2 d | 19-dic 13:13 | 2,000 |
| Isidoro | PM7 P6 | 2 d | 19-dic 14:03 | 1,000 |
| Plöckinger | PM7 P6 Powerful | 5 d | 19-dic 17:00 | 3,000 |
| Mayeux | PM7 D7 | 6 d | 19-dic 17:13 | 5,000 |
| Pilvi | PM8 P6 | 4 d | 19-dic 17:57 | 6,000 |
| Dalmo | PM7 P7 | 2 d | 19-dic 18:04 | 6,000 |
| Håkansson | PM7 P6 | 2 d | 19-dic 20:00 | 1,000 |
| Fröhlich | PM7 D6 Technical | 1 d | 20-dic 09:22 | 1,000 |

Solo información (fuera de filtro, interesantes para la base): Piedade PM8 P7 83 d (6,000 visto; cierre 19-dic 11:33), Hausberger PM8 P8 31 d (5,000; 13:07), Kheiri PM8 D6 48 d (10,000; 14:50), Lazić PM7 P6 57 d (1,000; 11:13; sin abrir).

## 6. Preguntas abiertas a Joan
1. Menores de 17 días: ¿entran al programa con el tope normal de su perfil?
2. Controversial: 3 de los 6 abiertos hoy lo eran, incluidos los dos mejores de la noche. La regla sigue en "no" mientras no diga otra cosa.
3. Respuesta de Hattrick al correo de autorización.

## 7. ¿Domingo como mejor día de cierre? (pregunta de Joan, 18-dic)
- Conectados 18–22 h HT (data/trafico.csv, 2–4 muestras por día): sáb 13,500; mar 11,500; dom 11,100; lun 9,000; vie 8,500. Miércoles y jueves sin medir.
- Precio de cierre / mediana de su perfil, por día de cierre (data/comparables.csv, 165 ventas): lun 1.00 (n=42), mar 1.58 (15), mié 0.60 (15), jue 2.04 (17), vie 1.89 (12), sáb 0.61 (52), dom 1.18 (12). Muy confundido: las muestras vienen de pocas fechas y mezclan edades. No prueba nada, pero NO muestra premio de fin de semana; el sábado, con más gente, sale el más bajo (posible exceso de oferta). [inferencia débil]
- Decisión: Cociorvă se mantiene en martes 22-dic (domingo exigiría listar el jueves 24 y cerrar el 27, en pleno feriado y cinco días más tarde).
- Prueba: las próximas ventas se reparten entre martes y domingo para comparar con datos propios (Choi y Lang: listar jue 31-dic o vie 1-ene según toque; anotar día/hora de cierre, pujas, visitas y precio contra la mediana del perfil). La base de mercado ya guarda día y hora de cierre de cada subasta: revisar el viernes 1-ene con `mercado.py resumen`.

## 8. Ranking de candidatos para el puesto del 100 % (18-dic, pedido por Joan)
Comparación con la lista del 13–16 dic (20 subastas seguidas con precio final): mismo perfil (17 años, Jugadas 7 + Pases 6–7 o Defensa 6–7). Resultado de aquella lista: 8 cerraron bajo tope (6,000–32,000), 6 poco por encima (22,000–53,000) y 6 muy por encima (128,000–308,000). Diferencias de la lista de hoy: (a) casi todos tienen menos de 10 días (recién subidos de cantera) contra 20–58 d de la anterior; (b) los precios vistos son pujas de apertura a ~20 h del cierre, no finales.

Señal "cerca de subir": TSI alto para el perfil SIN secundarias que lo inflen (A10, A21, A22). Referencias propias: PM7+P6 con TSI 1,240–1,880 (Sandbo, Petri, Mascort) y PM7+D6 con 1,240–1,380 (Ferrán, Cociorvă) subieron en 1–2 entrenamientos (5 de 5); con TSI ≤1,110 (Heinloth, MacDonald, Yangki, Kijanowski) ninguno ha subido en 2–3 semanas al 50 %. Contraejemplos: Choi y Lang (TSI inflado por Defensa 7/lateral/anotación). Una regresión de TSI sobre habilidades con las 436 subastas de la base NO separó a los que subieron (Sandbo y Petri salían "bajos"): no se usa. [inferencia, n=9]

| # | Jugador (id) | Perfil | Edad | TSI | Cierre HT | Visto | Tope | Por qué |
|---|---|---|---|---|---|---|---|---|
| 1 | Isidoro (518701084) | PM7 P6 | 2 d | 1,420 | sáb 19 14:03 | 1,000 | 29,700 | TSI alto con secundarias bajas (lateral 1): mejor señal de subida; perfil soso = poca competencia |
| 2 | Dalmo (518705006) | PM7 P7 | 2 d | 2,180 | sáb 19 18:04 | 6,000 | 33,700 | Pases 7: PM8+P7 mediana 303,000; probable que se caliente |
| 3 | Plöckinger (518633835) | PM7 P6 Powerful | 5 d | 1,250 | sáb 19 17:00 | 3,000 | 35,700 | especialidad premium, TSI como Sandbo |
| 4 | Pilvi (518704855) | PM8 P6 | 4 d | 2,020 | sáb 19 17:57 | 6,000 | 35,700 | ya es PM8+P6 (100,000–175,000); improbable bajo tope |
| 5 | Mayeux (518704116) | PM7 D7 | 6 d | 1,280 | sáb 19 17:13 | 5,000 | 33,700 | PM8+D7 mediana 254,000; TSI bajo para D7 = subida lenta |
| 6 | Genovski (518703730) | PM7 P6 | 49 d | 1,430 | sáb 19 16:49 | 1,000 | 11,700 | TSI alto; edad justa (ya en seguimiento) |
| 7 | Croce (518698244) | PM7 D6 Unpredictable | 23 d | 1,450 | sáb 19 11:34 | 3,000 | 19,700 | limpio; TSI inflado por lateral 5 y anotación 5 (ya en seguimiento) |
| 8 | Jansse (518709467) | PM7 D6 | 3 d | 1,850 | sáb 19 23:19 | 11,000 | 17,700 | TSI muy alto para D6 (lateral 5 lo infla en parte) |
| 9 | Paksu (518448713) | PM7 D6 Quick | 15 d | 1,600 | sáb 19 21:01 | 3,000 | 19,700 | TSI alto, especialidad |
| 10 | Cañas (518693398) | PM7 P6 | 9 d | 1,220 | sáb 19 00:16 | 10,000 | 29,700 | TSI como Sandbo; cierra esta noche |
| 11 | Vogt (518697548) | PM7 P6 Head | 2 d | 1,030 | sáb 19 13:13 | 2,000 | 33,700 | TSI bajo: subida lenta |
| 12 | Håkansson (518697166) | PM7 P6 | 2 d | 980 | sáb 19 20:00 | 1,000 | 29,700 | TSI bajo |
Falta: carácter de todos menos Croce y Genovski (3 de 6 fichas abiertas hoy eran controversial). Los de menos de 17 días esperan el sí de Joan.

> **Resultado real 22-dic (primer dato propio de cierre en martes):** Cociorvă cerró en 26,000 (el juego mostraba "Estimated Value 261,800"; mediana Transfer Compare 59,120). El "Estimated Value" no sirve como previsión; la mediana tampoco se alcanza con salida 1,000 fuera de domingo.
