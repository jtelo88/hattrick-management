# `tools/venta.py` — neto de una venta y hora de listado

**Para qué:** saber cuánto queda de una venta, cuál es el precio de tablas de una compra y cuándo hay que listar para cerrar a la hora buena.

**Origen:** Apéndice 4 del manual de Hattrick (comisiones), leído el 21-dic-2026. HO! calcula lo mismo en su módulo de traspasos.

## Comisiones [oficial]
- Agente según tiempo en el club: 12 % (día 0) · 9.59 % (3 días) · 8.62 % (1 semana) · 7.55 % (2) · 6.76 % (3) · 6.12 % (4) · 4.24 % (8) · 2.88 % (12) · 2 % (16 semanas).
- Club de origen 2 % y club anterior 3 %, siempre.
- Listado: 1,000, no reembolsable.
- Como club anterior cobramos de ventas futuras: 0.25 % con 1 partido jugado, 1 % con 3, 2 % con 5, 3 % con 10.

## Uso
```
python3 tools/venta.py neto --precio 129000 --dias-en-club 22 --costo 1000
python3 tools/venta.py minimo --costo 73000 --dias-en-club 30
python3 tools/venta.py listar --cierre "2026-12-27 20:30"
```
`listar` recibe la hora de cierre deseada en HT y devuelve cuándo listar en HT, Florida y UTC. Avisa si el cierre cae fuera de sábado o domingo 18:00–22:00 HT o si el listado sería de madrugada.

## Comprobación
Con 14 días en el club da 87.45 % retenido, igual que la ficha de venta de Cociorvă en el juego.
