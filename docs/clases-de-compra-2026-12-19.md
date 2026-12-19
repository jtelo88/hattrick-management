# Clases de compra y topes — APROBADAS por Joan el 19-dic-2026 ("sí, acepto la clase nueva")
Sustituye la regla de edad de tools/precios.py desde el 19-dic. Tope duro 35,700 sin cambios. Carácter limpio siempre.

## Lo aprendido que la motiva (lista 12–16 dic contra lista 19-dic)
- Bajo tope el 12–16 dic: 8 de 19, todos de 23–58 días, TSI 880–1,800, cierres lun–mié. Menores de 10 días: 0 de 5 bajo tope (Heuss 40,000; Vogt 252,000, Isidoro 51,000, Plöckinger 59,000, Prates 49,000 vistos antes del cierre).
- TSI de referencia (data/mercado-subastas.csv, Jugadas 7, lateral y anotación ≤5, forma ≥5): Pases 6 mediana 1,370 / p75 1,645 (n=61); Defensa 6 1,320 / 1,562 (n=80); Defensa 7 1,780 / 2,240 (n=41); Pases 7 2,035 / 2,197 (n=46).
- Subidas propias: TSI ≥1,240 con perfil simple subió en 1–2 entrenamientos (5 de 5: Ferrán, Petri, Sandbo, Mascort, Cociorvă). TSI inflado por secundarias no (Choi, Lang, Brunello: 0 de 3 en 2–3). TSI ≤1,110: 0 de 4 en 2–3 semanas al 50 %.
- El mercado paga el TSI alto en perfiles de 55–67 d: Lhakpa Om 308,000, Flek 143,000, Basagot 138,720, Giannousopoulos 128,000. Los baratos de esa edad fueron los de TSI normal (Sonsuz 32,000, Fadero 36,000, Spanhaak 22,000).

## Valor de venta usado (conservador, comparables de 60–95 días)
PM8+Pases 6: 100,000 · PM8+Defensa 6: 60,000 · PM8+Defensa 7: 150,000 · PM8+Pases 7: 170,000. Si no sube y se vende con ~88 días: 5,000. Neto = 85 %.
Tope = mitad del valor esperado neto (deja margen por el puesto ocupado y por el error de la estimación).

## Clases
| Clase | Qué es | Edad | TSI | Entrena | Prob. de subir usada | Tope P6 | Tope D6 | Tope D7 | Tope P7 |
|---|---|---|---|---|---|---|---|---|---|
| J — joven (vigente) | margen largo | ≤40 d | cualquiera (≤1,100: 9,700) | 100 % o 50 % | — | 29,700–35,700 | 17,700–27,700 | 33,700–35,700 | 33,700–35,700 |
| M — edad media (NUEVA) | tiempo justo para una subida | 41–55 d | ≥ mediana del perfil | 100 %, hasta 5 entrenamientos | 70 % | 25,700 | 15,700 | 33,700 | 33,700 |
| T — TSI alto, subida rápida (NUEVA) | 2–3 entrenamientos y se vende | 41–72 d | ≥ p75 del perfil con lateral y anotación ≤5 | 100 %, máximo 3 | 60 % | 25,700 | 15,700 | 35,700 | 35,700 |
| V — viejo normal | solo si sale regalado | 56–70 d | < p75 | 100 %, máximo 3 | 30 % | 11,700 | 7,700 | 19,700 | 19,700 |
| fuera | ≥73 d, o TSI inflado por lateral/anotación ≥6, o controversial/nasty | | | | | 0 | 0 | 0 | 0 |
Regla de salida para M, T y V: se lista como máximo con 90 días, suba o no. T que no sube en 3 entrenamientos se vende.
Capacidad: T y M necesitan puesto del 100 %. Hoy hay 1 (el de Petri al venderlo); el 1-ene se libera el de Choi y el 8-ene los de Mascort y Brunello.

## Cálculo (ejemplo Pases 6, clase T)
0.60 × 0.85 × 100,000 + 0.40 × 0.85 × 5,000 = 52,700 esperado → tope 25,700.
Defensa 7, clase T: 0.60 × 0.85 × 150,000 + 0.40 × 4,250 = 78,200 → 39,100 → tope duro 35,700.
Limitación: las probabilidades salen de 9–12 casos propios; revisar cuando haya 10 compras por clase.

## Lista de compras al 19-dic 16:30 HT (carácter verificado en todos)
| Cierre HT | Jugador | Clase | Perfil | Edad | TSI | Visto | Tope | Estado |
|---|---|---|---|---|---|---|---|---|
| sáb 19 16:49 | Genovski | M | P6 | 49 d | 1,430 | 2,000 | 11,700 aprobado (25,700 propuesto) | seguimiento |
| sáb 19 17:13 | Mayeux | J | D7 | 6 d | 1,280 | 32,000 | 33,700 | seguimiento (casi fuera) |
| sáb 19 18:04 | Dalmo | J | P7 | 2 d | 2,180 | 22,000 | 33,700 | seguimiento |
| sáb 19 20:00 | Håkansson | J | P6 | 2 d | 980 | 1,000 | 9,700 | seguimiento |
| sáb 19 22:27 | Kolczak | M | P6 | 45 d | 1,460 | sin pujas | 11,700 aprobado (25,700 propuesto) | seguimiento |
| sáb 19 23:19 | Jansse | J | D6 | 3 d | 1,850 | 13,000 | 17,700 | seguimiento |
| sáb 19 23:36 | Appen | J | P6 | 3 d | 1,110 | 3,000 | 9,700 | seguimiento |
| dom 20 07:17 | Johansen | T | P6 (D5) | 71 d | 1,770 | sin pujas, salida 1,000 | 9,700 propuesto (máx. 2 entrenamientos) | espera-aprobacion |
| dom 20 08:42 | Tran | J | P6 Technical | 2 d | 1,120 | 27,000 | 35,700 | seguimiento |
| dom 20 09:22 | Fröhlich | J | D6 Technical | 2 d | 1,440 | 7,000 | 27,700 | seguimiento |
| dom 20 13:02 | Wegener | J | P7 | 2 d | 2,210 | 7,000 | 33,700 | seguimiento |
| dom 20 15:21 | Goicolejea | J | P6 | 16 d | 1,230 | 5,000 | 33,700 | seguimiento |
| dom 20 18:30 | Dinççınar | J | D7 | 5 d | 1,830 | 3,000 | 33,700 | seguimiento |
| dom 20 18:32 | Al-Meslmani | T | D7 Head | 68 d | 2,500 | 8,000 | 35,700 propuesto | espera-aprobacion |
| dom 20 19:15 | Kolotilin | J | D6 Powerful | 17 d | 1,220 | 5,000 | 27,700 | seguimiento |
| dom 20 19:48 | Kemna | J | D6 Quick | 9 d | 1,390 | 11,000 | 19,700 | seguimiento |

## Evaluación de la lista enfocada — 19-dic 16:58 HT (precios vistos en ficha)
Ganancia esperada = prob. de subir × 85 % × venta − precio previsto (si no sube, venta ~5,000–10,000). Todo [inferencia] salvo los precios vistos.
| Jugador | Visto | Tope | Cierre previsto | Prob. de comprarlo | Venta si sube | Prob. de subir | Ganancia esperada si se compra |
|---|---|---|---|---|---|---|---|
| Kolczak (P6, 45 d, TSI 1,460) | sin pujas | 25,700 | 3,000–15,000 | ~80 % | 100,000 | 70 % | ~+50,000 |
| Johansen (P6, 71 d, TSI 1,770) | sin pujas | 9,700 | 1,000–5,000 | ~85 % | 100,000 | 40 % (2 entrenamientos) | ~+33,000 |
| Goicolejea (P6, 16 d, TSI 1,230) | 5,000 | 33,700 | 15,000–45,000 | ~55 % | 120,000 | 85 % | ~+57,000 |
| Al-Meslmani (D7, 68 d, TSI 2,500) | 8,000 | 42,700 | 30,000–120,000 | ~35 % | 150,000 | 45 % | +22,000 a 40,000; +42,000 a 20,000 |
| Dalmo (P7, 2 d, TSI 2,180) | 24,000 (24 pujas) | 40,400 | 50,000–120,000 | ~15 % | 200,000 | 90 % | ~+113,000 |
| Wegener (P7, 2 d, TSI 2,210) | 10,000 | 40,400 | 50,000–150,000 | ~15 % | 200,000 | 90 % | ~+113,000 |
| Dinççınar (D7, 5 d, TSI 1,830) | 4,000 | 40,400 | 50,000–120,000 | ~15 % | 150,000 | 85 % | ~+70,000 |
| Tran (P6 Technical, 2 d) | 100,980 (65 pujas) | 35,700 | fuera | 0 | | | |
Notas: (1) Choi es Defensa 7 con lateral 5 y TSI 2,570 y sigue en nivel 7 tras 3 entrenamientos: el TSI 2,500 de Al-Meslmani (mismo perfil) no prueba que esté cerca de subir; por eso su prob. baja a 45 % y se recomienda tope 29,700. (2) Los recién salidos de cantera se van a 40,000–250,000 (Mayeux 42,000+, Isidoro 51,000+, Plöckinger 59,000+, Tran 100,980, Vogt 252,000): subir el tope a 59,700 tampoco los alcanza con seguridad. (3) Kolczak y Johansen necesitan puesto del 100 %: Petri se vende y Sandbo (29 d, con margen) bajaría al 50 % dos semanas.
