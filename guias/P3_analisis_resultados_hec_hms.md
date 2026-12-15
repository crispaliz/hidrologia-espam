# Guía · Práctica 3 — Análisis de los resultados de HEC-HMS

[← Índice de guías](README.md) · Cuaderno: [`P3_analisis_resultados_hec_hms.ipynb`](../notebooks/P3_analisis_resultados_hec_hms.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P3_analisis_resultados_hec_hms.ipynb)

**Pregunta que responde:** ¿qué dicen mis simulaciones de HEC-HMS sobre las crecidas de mi cuenca, qué tan bien reproduce el modelo una crecida real y qué parte del caudal viene del agua subterránea?
**Alimenta:** capítulo 3, apartados 3.2 a 3.7 y el expediente del capítulo 3.
**Cuándo:** **al final de cada sesión** (3.2, 3.3 y 3.4), con lo que lleves: las hojas vacías se saltan.
**Tiempo aproximado:** 2 a 3 minutos por ejecución.

---

## 1. Antes de empezar

- El libro `HMS_<cuenca>_<estudiante>.xlsx` del [cuaderno de insumos](P3_insumos_hec_hms.md), con:
  - la **Time-Series Table** de `Salida` de cada simulación pegada en la celda **A1** de la hoja del mismo nombre;
  - la hoja **Registro** con las columnas amarillas llenas (pico, hora, volumen del *Summary Table*, qué cambiaste, qué observaste).
- Guarda el libro como `.xlsx` (en Google Sheets: *Archivo → Descargar → Microsoft Excel*).

## 2. Cómo correrlo

1. **Guardar una copia en Drive.** En la **celda 1**: `ESTUDIANTE`, `CUENCA` y `SIM_FINAL` (`None` = la que marcaste «sí» en
   el Registro o, si no marcaste, la de mejor NSE).
2. Ejecuta y sube el libro cuando aparezca **Elegir archivos**.
3. Lee el bloque 2: por cada hoja dice ✅ (leída, cuántas filas, qué columna usó) o · (vacía). Revisa también que lo que
   copiaste en el Registro coincida con la tabla pegada.
4. Al final descarga el ZIP del bloque «Expediente del capítulo 3 y descarga».

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque (sesión) | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| Paso 3 (3.2) | `P3r_01_hms_vs_unidad2.png`: triangular a mano, convolución de 24 h y HEC-HMS agregado | Si HEC-HMS y la convolución se parecen, **tu modelo está bien armado**; la diferencia viene del hidrograma unitario curvilíneo (PRF 484) y del Δt. Si difiere mucho, revisa área, CN, retardo o el pluviómetro | 3.2 |
| Paso 4 (3.2) | `P3r_02_hidrogramas_diseno.png`, % de cambio semidistribuido vs. agregado, caudal específico | El semidistribuido suele dar un pico **más bajo y más tarde**: la parte alta llega después y aplanada. El **caudal específico** (m³/s/km²) permite comparar con otras cuencas | 3.3 |
| Paso 4, tramo | `P3r_03_transito_tramo.png`, atenuación y retraso | Atenuación = 1 − Qp salida/Qp entrada. Es la misma idea del ejemplo a mano con C0, C1, C2 | 3.3 |
| Paso 5 (3.3) | `P3r_04_calibracion.png`; tabla con NSE, RMSE, PBIAS y error en el pico de cada corrida | Ver la tabla de interpretación de abajo. Compara tu NSE con el **NSE alcanzable** de la hoja *Datos* | 3.4 |
| Paso 6 (3.3) | `P3r_05_sensibilidad.png` (tornado), índice de sensibilidad IS | **|IS| > 1**: el pico reacciona más que el parámetro → hay que medir ese dato con más cuidado. Dice cuál «manda» en tu cuenca: CN o retardo | 3.5 |
| Sesión 3.4 | `P3r_06_flujo_base.png`; BFI por Lyne–Hollick; caudal constante y línea recta sobre tu evento; k de recesión de la serie | **BFI cerca de 0**: río que vive de las lluvias; **cerca de 1**: río alimentado por acuífero. La k de la serie suele ser **mayor** que la del evento del paso 5 (medida aún con escorrentía) | 3.6 |
| Expediente | `expediente_P3_resultados_…`, `registro_simulaciones_…`, `calibracion_…` | El ZIP que se entrega en la formativa | 3.7 |

### Cómo leer los indicadores de calibración (Moriasi et al., 2007)

| Indicador | Ideal | Satisfactorio | Qué te dice |
|---|---|---|---|
| NSE | 1 | > 0,50 | Qué tan bien sigue la forma del hidrograma. < 0: peor que la media |
| RMSE | 0 m³/s | lo más bajo | Error típico en m³/s |
| PBIAS | 0 % | ±25 % | **Positivo = el modelo subestima** el volumen |
| Error en el pico | 0 % | ±20 % | Si el pico está bien pero el NSE es bajo, el problema es el momento (retardo) |

**Regla de calibración:** un parámetro a la vez. El **CN** mueve el volumen y el pico; el **retardo** mueve el momento y la
forma. Con datos diarios, «satisfactorio» no siempre es posible: lo que se evalúa es acercarse al NSE alcanzable con una
calibración **ordenada y registrada**.

## 4. Cómo usarlo en el capítulo 3

El cuaderno termina con el guion (cinco líneas por figura) y la **lista de cierre**:

| Apartado | Figura o tabla | Pregunta guía |
|---|---|---|
| 3.1 Modelo | Esquema y tabla de parámetros (cuaderno de insumos) | ¿Por qué dividiste la cuenca así? |
| 3.2 HEC-HMS vs. Unidad II | `P3r_01` | ¿Se cumplió tu predicción? ¿Por qué el curvilíneo da otro pico? |
| 3.3 Diseño y tránsito | `P3r_02`, `P3r_03` | ¿En cuántas horas llega el pico de 100 años? ¿Cuánto atenúa el tramo? Alerta temprana |
| 3.4 Calibración | `P3r_04` y tabla de indicadores | Qué cambiaste en cada corrida y por qué; límites de un evento provisto o de datos diarios |
| 3.5 Sensibilidad | `P3r_05` | ¿Qué parámetro manda? ¿Qué medirías mejor con presupuesto? |
| 3.6 Flujo base | `P3r_06` | ¿Qué parte del caudal viene del agua subterránea? ¿Coinciden los métodos? |
| 3.7 Cierre | — | Para qué sirve tu modelo, qué tan confiable es y cómo lo mejorarías |

Agrega al final el **registro de simulaciones** como evidencia.

## 5. Señales de alerta

| Lo que ves | Qué hacer |
|---|---|
| «Sin la hoja P3_T25_agregado» | Corre la simulación y pega la tabla en A1 |
| «El libro es de la cuenca X, pero pusiste Y» | Corrige `CUENCA` en la celda 1 |
| «Menos de 3 corridas del evento» | Una calibración necesita varias pruebas registradas |
| «Falta P4_T25» | Es la base de la sensibilidad: córrela primero |
| «Tu libro no tiene la hoja Caudal_diario» | Vuelve a ejecutar el cuaderno de insumos con la versión actual |

## 6. Qué pasa después

El expediente del capítulo 3 se suma al de los capítulos 1 y 2; la Unidad IV (agua subterránea) parte del flujo base y
del BFI de la sesión 3.4.
