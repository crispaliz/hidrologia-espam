# Guía · Práctica 2, paso 5 — Balance hídrico y señal de El Niño

[← Índice de guías](README.md) · Cuaderno: [`P2_paso5_balance_hidrico.ipynb`](../notebooks/P2_paso5_balance_hidrico.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso5_balance_hidrico.ipynb)

**Pregunta que responde:** de cada 100 mm que llueven sobre mi cuenca, ¿cuántos salen por el río y cuántos se evaporan o se almacenan? ¿Qué cambia con El Niño?
**Alimenta:** capítulo 2, apartado 2.7 (balance hídrico y El Niño).
**Tiempo aproximado:** 5 minutos de ejecución.

---

## 1. Antes de empezar

- El mismo `.gpkg` y configuración de los pasos anteriores.
- (Opcional) tu **bitácora de El Niño** en CSV: `fecha, fuente, variable, valor, observacion`. Si no la tienes, el cuaderno
  genera la plantilla.

## 2. Cómo correrlo

1. **Guardar una copia en Drive**, llenar la **celda 1** (`ESTACION_Q = None` usa la estación del paso 3 de la Práctica 1;
   `SUBIR_BITACORA = True` si la tienes) y ejecutar.
2. Bloque 4: con la fila **Media** de la tabla anual calcula **C = Q/P** a mano → `C_MANO`; vuelve a ejecutar la celda.
3. Descarga el ZIP (bloque 8).

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 2 · Datos | Origen del caudal (corregido o no) | «Caudal SIN corregir» → los resultados son más inciertos; decláralo | 2.7 |
| 3 · Lluvia y caudal en mm | `P2p5_01_series_mensuales.png` | El caudal pasa a lámina (mm) para poder restarlo de la lluvia | 2.7 |
| 4 · Balance anual | Tabla P, Q, P − Q, Q/P; `P2p5_02_balance_anual.png` | **Q/P** = coeficiente de escorrentía. **P − Q** ≈ evapotranspiración real (compárala con un valor de referencia citado). **Años con Q > P son físicamente imposibles**: revelan errores de datos | 2.7 |
| 4 · Correlación | P anual vs. Q/P | r > 0,3: en años lluviosos escurre una fracción mayor (suelo saturado) | 2.7 |
| 5 · Balance mensual | `P2p5_03_balance_mensual.png`, % del caudal de junio a noviembre | Meses con P − Q grande: la cuenca «ahorra» (recarga). En estiaje P − Q < 0: el río vive del agua almacenada. Enlaza con Q90 del capítulo 1 | 2.7 |
| 6 · El Niño | `P2p5_04_senal_el_nino.png`, anomalías dic–may de 1982–83, 1997–98, 2015–16 | Anomalía 2,0 = el doble de lo normal. El **caudal se amplifica más que la lluvia** porque el suelo saturado (AMC III) deja escurrir casi todo | 2.7 |
| 7 · Bitácora | Tus entradas ordenadas y referencia de 1997–98 | Compara lo que dicen hoy tus fuentes (ONI, INAMHI, CIIFEN) con lo que pasó en 1997–98 | 2.7 |
| 8 · Expediente | `expediente_P2p5_…`, `balance_mensual_…` | No se edita | Ficha cap. 2 |

## 4. Cómo usarlo en el capítulo 2

Guion del apartado 2.7: cuántos de cada 100 mm salen por el río y si la ET real es razonable; años imposibles y su causa;
en qué meses la cuenca ahorra y en cuáles gasta; cuántas veces lo normal llovió y escurrió en 1997–98 y por qué (enlaza con
el CN AMC III del paso 3); qué esperarías hoy según tu bitácora.

## 5. Qué pasa después

Cierra la Unidad II con la [ficha del capítulo 2](P2_ficha_capitulo2.md). El balance y la recesión vuelven en la sesión 3.4
(flujo base) y en la Unidad IV (agua subterránea).
