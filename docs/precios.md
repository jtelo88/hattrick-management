# Precios — cómo estimamos cuánto pagar y en cuánto vender

Documento único de precios (21-dic-2026). Sustituye a `docs/historico/base-de-precios.md` y `docs/historico/inteligencia-de-precios.md`.
Topes vigentes por clase: `docs/clases-de-compra-2026-12-19.md`. Procedimiento de barrido y pujas: `docs/procedimiento-mercado.md`.

## 1. Método en cuatro pasos

1. **Transfer Compare del jugador** (cómo se abre: `docs/guia-web-hattrick.md` §2). Tomar la **mediana**, no la media ni el "Estimated Value".
2. **Corregir por edad.** La tabla mezcla 25–111 días. Un jugador de menos de ~45 días queda por encima de la mediana; desde ~70 días, descontar alrededor de 35 %. Los de ≤24 días van en otra tabla, mucho más cara.
3. **Corregir por hora de cierre** (§4). Es lo que más mueve el precio dentro de un mismo perfil.
4. **Decidir.**
   - Compra: tope = lo que cubre el racimo de cierres baratos de ese perfil y franja, terminado en cifra no redonda, y nunca por encima del tope duro de su clase.
   - Venta: esperar la mediana corregida; neto ≈ 87.45 % con 14 días en el club, hasta 93 % a las 16 semanas. Listar para cerrar en franja alta.

Registrar cada lectura en `data/medianas-perfil.csv`.

## 2. Medianas por perfil (17 años, Transfer Compare, 10 ventas) [juego]

Lectura del 21-dic-2026, tramo ≥25 días:

| Perfil | Mediana | Media | Rango |
|---|---|---|---|
| Jugadas 8 + Pases 6 + Anotación | 165,500 | 174,398 | 3,000 – 345,000 |
| Jugadas 7 + Defensa 7 | 139,500 | 214,900 | 13,000 – 991,000 |
| Jugadas 8 + Pases 6 | 129,000 | 170,682 | 3,000 – 398,820 |
| Jugadas 7 + Pases 6 + Defensa 6 + Lateral | 126,450 | 211,660 | 1,000 – 714,000 |
| Jugadas 8 + Pases 6 + Lateral | 109,750 | 139,050 | 8,000 – 389,000 |
| Jugadas 7 + Pases 6 + Defensa 6 | 102,000 | 218,960 | 1,000 – 714,000 |
| Jugadas 7 + Defensa 7 + Lateral | 89,500 | 93,100 | 13,000 – 200,000 |
| Jugadas 8 + Defensa 6 | 59,120 | 102,467 | 11,000 – 260,100 |
| Jugadas 7 + Pases 6 + Lateral | 16,000 | 49,500 | 1,000 – 250,000 |
| Jugadas 7 + Defensa 6 + Anotación | 12,500 | 26,620 | 3,000 – 82,000 |

Tramo ≤24 días: Jugadas 7 + Pases 6 → 95,500 · Jugadas 7 + Defensa 6 → 149,500.

### Tendencia (misma herramienta, fechas anteriores)
| Perfil | 28-nov | 1-dic | 4-dic | 7-dic | 21-dic |
|---|---|---|---|---|---|
| Jugadas 8 + Pases 6 | 246,000 | 189,500 | 168,000* | — | 129,000 |
| Jugadas 8 + Defensa 6 | — | 99,500 | — | — | 59,120 |
| Jugadas 7 + Defensa 7 | — | 142,500 | — | — | 139,500 |
| Jugadas 7 + Pases 6 | 63,503 | 19,000 | — | 35,000* | 16,000** |
| Jugadas 8 + Pases 7 | — | — | — | 303,000 | — |
| Jugadas 9 + Pases 6 | — | — | 393,500* | — | — |

\* con Anotación 4–6 · \*\* con Lateral 5.
**Los niveles 8 con secundaria 6 han bajado cerca de 40 % en tres semanas.** Puede ser el avance de la temporada (más oferta de jugadores ya entrenados) o ruido de muestras de 10. [inferencia] Consecuencia práctica: no proyectar ventas con medianas viejas; releer el perfil la semana en que se vende.

## 3. Lo que enseñan las medianas

- **Subir de Jugadas 7 a 8 con Pases 6 multiplica la mediana por ocho** (16,000 → 129,000). Con Defensa 6, por cinco (12,500 → 59,120).
- **En nivel 8, Pases 6 vale el doble que Defensa 6** (129,000 contra 59,120). Preferir Pases 6 al comprar.
- **Defensa 7 vale por sí sola:** Jugadas 7 + Defensa 7 ya se vende en ~139,500 sin subir.
- **Doble secundaria en 6** (Pases y Defensa) sube mucho la mediana aun en Jugadas 7 (102,000–126,450), aunque esas tablas incluyen jugadores de TSI muy alto.
- Con especialidad el mismo perfil vale 1.5–3 veces más; comparar siempre con ventas del mismo estado de especialidad.
- Precipicio de los 18 años: Jugadas 9 + Pases 6 pasa de ~393,500 a ~66,000. Todo se vende antes de 17 años y 100 días.

## 4. Nuestros propios cierres: edad y hora [juego, `data/mercado-subastas.csv`]

44 subastas de Jugadas 7 seguidas hasta el final (12–20 dic):

| Edad | Secundaria | Cierres | Mediana | Rango |
|---|---|---|---|---|
| <18 días | 6 | 13 | 101,000 | 24,000 – 1,189,000 |
| <18 días | 7 | 5 | 263,000 | 119,000 – 293,000 |
| 18–45 días | 6 | 8 | 39,000 | 3,000 – 213,180 |
| 46–58 días | 6 | 3 | 36,000 | 12,000 – 138,720 |
| 59–76 días | 6 | 5 | 13,000 | 7,000 – 308,000 |
| 59–76 días | 7 | 8 | 42,500 | 9,999 – 306,000 |

- **Mercado partido en dos:** de 18 a 58 días se cierra por debajo de 40,000 o por encima de 130,000; casi nada en medio. Subir un tope 10–20 % rara vez cambia el resultado.
- **La hora separa lo barato de lo caro.** Cierres de 3,000–24,000: madrugada, mañana o noche tarde (sáb 22:27, mar 07:52, lun 21:09, vie 23:37 HT). Lunes 17:00–20:00 HT: 36,000, 39,000 y 39,001.
- **Domingo por la tarde es la franja más cara:** el 20-dic cerraron Al-Meslmani (Pases 7, 69 días) en 306,000, Bucur (65 días) en 60,000 y seis menores de 18 días entre 119,000 y 309,000.
- Menores de 18 días: 1 de 18 cerró bajo nuestros topes. No se persiguen.
- Tráfico medido 18–22 h HT: sábado 13,500–15,000; martes 11,500; domingo 11,100–11,700; lunes 9,000; viernes 8,500 (`data/trafico.csv`).

## 5. Reglas prácticas

**Comprar**
- Preferir cierres fuera de franja alta; ahí salieron todas nuestras gangas (Petri, Cociorvă, Kolczak, Ferrán).
- Tope justo por encima del racimo de cierres del perfil y franja, no por debajo. Para Jugadas 7 + Pases 6 de 18–45 días en tarde de lunes: 40,400.
- Nunca decenas de mil redondas. Tope duro 42,700 salvo aprobación de Joan por nombre.
- El precio visible horas antes no indica el final (Bucur: 4,000 → 60,000 en dos horas).

**Vender**
- Listar para cerrar sábado o domingo entre 18:00 y 22:00 HT. La subasta dura 72 horas exactas: se lista a la misma hora tres días antes.
- Salida en 1,000; el mercado pone el precio.
- Releer Transfer Compare la semana de la venta y anotar el cierre real frente a la mediana.

## 6. Datos y herramientas

| Archivo | Contenido |
|---|---|
| `data/medianas-perfil.csv` | Lecturas de Transfer Compare por perfil y fecha |
| `data/mercado-subastas.csv` | Todas las subastas vistas en barridos, con precio final cuando se leyó |
| `data/watchlist.csv` | Seguimiento con tope, estado y resultado |
| `data/comparables.csv` | Ventas individuales por perfil (alimenta `tools/precios.py`) |
| `data/ventas.csv`, `data/subastas-seguidas.csv` | Bases anteriores al 13-dic (histórico) |
| `data/trafico.csv` | Conectados por día y hora |
| `tools/mercado.py`, `tools/precios.py` | Ingesta, cierres, seguimiento y resúmenes |

Lecturas detalladas anteriores (ventas una por una, 28-nov a 7-dic): `docs/historico/base-de-precios.md`.
