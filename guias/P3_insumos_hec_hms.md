# Guía · Práctica 3 · Parte 1 — Insumos para correr tu cuenca en HEC-HMS

[← Índice de guías](README.md) · Cuaderno: [`P3_insumos_hec_hms.ipynb`](../notebooks/P3_insumos_hec_hms.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P3_insumos_hec_hms.ipynb)

**Pregunta que responde:** ¿qué valores debo escribir en HEC-HMS para simular las crecidas de mi cuenca, y de dónde sale cada uno?
**Alimenta:** capítulo 3, apartado 3.1 (el modelo: esquema y parámetros) y los datos de 3.2 a 3.6.
**Termina cuando** tienes cinco corridas en HEC-HMS: `P3_T25_agregado`, `P4_T10`, `P4_T25`, `P4_T100` y `P5_evento_inicial`. La calibración y el
análisis van en la [parte 2](P3_analisis_resultados_hec_hms.md).
**Cuándo:** **una sola vez**, en la sesión 3.1, antes de abrir HEC-HMS. **Tiempo aproximado:** 10 a 15 minutos (la prueba
rápida de calibración del paso 5 tarda ≈ 1 min).

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| ZIP (o `.gpkg`) del paso 2 de la Práctica 1 | [Guía P1 paso 2](P1_paso2_delimitacion_morfometria.md) |
| (Opcional) `expediente_<cuenca>_<estudiante>.csv` o `expediente_P2p4_….csv` | [Ficha cap. 2](P2_ficha_capitulo2.md): se usa para comparar con la Unidad II |
| HEC-HMS 4.x instalado (gratuito, funciona sin internet) | Página del USACE |

## 2. Cómo correrlo

1. **Guardar una copia en Drive.** En la **celda B** (configuración):

   | Variable | Valor recomendado | Qué controla |
   |---|---|---|
   | `ESTUDIANTE`, `CUENCA`, `RADIO_KM` | Los de las Prácticas 1 y 2 | Coherencia con tus capítulos anteriores |
   | `CONFLUENCIAS` | **1** | 3 subcuencas (alta, afluente, baja), 1 tramo y 2 uniones. Con 0 no hay tramo y no puedes hacer el paso 4 |
   | `AFLUENTE_MIN_PCT` | 10 | Un afluente se separa solo si drena al menos ese % del área |
   | `VELOCIDAD_ONDA_MS` | 2,0 | Da el K de Muskingum (K = L/v). No se calibra |
   | `X_MUSKINGUM` | 0,2 | Valor típico de río natural |
   | `EVENTO` | `None` | Elige la crecida con el «NSE alcanzable» más alto; o pon una fecha de la tabla del paso 5 |
   | `FUENTE_EVENTO` | `"auto"` | Prueba el caudal medido del INAMHI y el de GEOGloWS |

2. Ejecuta en orden. En el bloque **C** sube el ZIP de la Práctica 1 (y el expediente del cap. 2 en la misma ventana).
3. Al final descarga el ZIP con el **libro `HMS_<cuenca>_<estudiante>.xlsx`**. Ese libro es lo que usarás en todas las sesiones.

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| D · Relieve | Área desde el MDE | Debe diferir menos de 5 % del área de tu `.gpkg`; si no, revisa `CUENCA` | 3.1 |
| 1A · Subcuencas | `P3_01_subcuencas.png` | Cada color es una subcuenca: el modelo «sabe» que la lluvia de arriba tarda más | 3.1 |
| 1B · Tramos | Longitud, pendiente y K inicial | K (h) = tiempo que tarda la crecida en recorrer el tramo | 3.1 |
| 1C · Esquema | `P3_02_esquema_modelo.png` | **Cópialo a mano**: cada flecha es un *Downstream* que eliges en HEC-HMS | 3.1 |
| 2A · Parámetros | Tabla por subcuenca: área, CN, Ia, retardo; fila AGREGADO | El retardo es 0,6·tc de **cada** subcuenca: la más pequeña y empinada responde primero. CN e Ia salen del mismo método del cap. 2 | 3.1 |
| 2B · Tormentas | `P3_03_hietogramas_diseno.png` | Las mismas P₂₄ y bloques alternos de la Práctica 2: deben coincidir con tu `expediente_P2p2` | 3.1 |
| 2C · Control | Δt y duración de la simulación | Δt ≤ 0,29·t_lag de la subcuenca más rápida; también garantiza la estabilidad de Muskingum | 3.1 |
| 3A · Referencia U2 | Triangular a mano y convolución de 24 h recalculados (hoja *Referencia_U2*) | Si difieren más de 10 % de tu cap. 2, explica por qué (otra área o tc) | 3.2 |
| 4A · Muskingum | K, X y subtramos (hoja *Tramos*); ejemplo de tránsito a mano con C0, C1, C2 | El tramo **retrasa** y **atenúa** el pico; el ejemplo muestra 38 % de atenuación y 2 h de retraso | 3.3 |
| 5A · Evento | Tabla de eventos candidatos, `P3_04_evento_calibracion.png`, AMC, CN del evento, flujo base | **NSE alcanzable** = el mejor NSE diario posible cambiando solo CN y retardo: es tu meta realista, no 1,0. Si el caudal es de GEOGloWS, es un «evento provisto»: decláralo | 3.4 |
| 6A · Sensibilidad | CN ±10 % y retardo ±20 % (hoja *Sensibilidad*) | Valores del paso 6, solo con la tormenta de 25 años. No son para calibrar | 3.5 |
| Libro y ZIP | `HMS_….xlsx`, `mapa_hms_….zip`, `modelo_….gpkg`, `expediente_P3_insumos_….csv` | Ver tabla del libro abajo | Todo el cap. 3 |

### Las hojas del libro `HMS_<cuenca>_<estudiante>.xlsx`

| Hoja | Para qué |
|---|---|
| Datos | Resumen de la cuenca, el evento y el **NSE alcanzable** |
| Elementos | Nombres de subcuencas, tramos y uniones (esquema) |
| Subcuencas · Tramos | Parámetros por elemento (fila AGREGADO para el paso 2–3; CN e Ia del evento para el paso 5) |
| Lluvia_diseno · Control | Pluviómetros T10/T25/T100 y especificaciones de control |
| Referencia_U2 | Tus hidrogramas de la Unidad II, para el paso 3 |
| Evento | Lluvia y caudal diarios del evento de calibración |
| Sensibilidad | Valores del paso 6 |
| **Registro** | Una fila por simulación: pico, hora, volumen, qué cambiaste y qué observaste. **Es la evidencia de la TAC** |
| P3_…, P4_…, P5_…, P6_… | Vacías: ahí pegas la *Time-Series Table* de `Salida` de cada simulación |
| Caudal_diario | Serie diaria de la sesión 3.4 (flujo base) |
| Guia | Recordatorio de los pasos y de dónde está cada valor |

**Los valores de la calibración no están en este libro.** Salen en el cuaderno de la [parte 2](P3_analisis_resultados_hec_hms.md) (bloques 5B y 5C), porque dependen de tu corrida del evento.

## 4. Cómo trabajar las sesiones con el libro

La **guía de HEC-HMS** al final del cuaderno está ordenada por los pasos 1 a 6 del aula virtual:

| Sesión | Paso | Simulaciones |
|---|---|---|
| 3.1 | 1 · Esquema y reconocimiento · 2 · Proyecto y modelo agregado | — |
| 3.2 | 3 · T = 25 agregado vs. triangular · 4 · Semidistribuido y tránsito | `P3_T25_agregado` · `P4_T10`, `P4_T25`, `P4_T100`, `P4_tramo_T25` |
| 3.3 | 5 · Corrida inicial del evento | `P5_evento_inicial` |
| 3.3 y 3.4 | Calibración, diseño calibrado, sensibilidad y flujo base | Van en la [parte 2](P3_analisis_resultados_hec_hms.md) |

**Mano antes que modelo:** antes de cada corrida escribe qué esperas (¿el pico será mayor o menor que el triangular?).

**Dos reglas al escribir en HEC-HMS:**
1. **Regla de HEC-HMS: la fila de las 00:00 no se usa.** Cada valor de lluvia pertenece a la hora en que **termina** su intervalo: el de las
   01:00 es lo que llovió de 00:00 a 01:00. Por eso la simulación empieza a las 00:00 y el primer dato va a las **01:00**. La hoja
   *Lluvia_diseno* ya viene así: copia la columna completa y pégala desde la fila de las 01:00 (la lluvia ocupa 24 filas, hasta las 24:00; el resto son ceros).
   **Comprueba:** en el *Summary*, la lluvia total debe ser tu P24. Si falta el primer valor, la columna se pegó desde las 00:00.
2. **Intervalo del evento.** `Control_Evento` usa los minutos de la hoja **Control**, aunque la lluvia del evento sea diaria. Nunca 1 día.

**¿No pudiste armar el proyecto?** En [`datos/hms_proyectos`](../datos/hms_proyectos/README.md) hay uno por cuenca, sin correr. Ábrelo, compáralo con tu
libro y corre las cinco simulaciones.

**Trabajo formativo:** se entrega como dice su [guía](formativa_U3_hec_hms.md).

## 5. Señales de alerta

| Lo que ves | Qué hacer |
|---|---|
| «Solo se encontraron n afluentes…» | Baja `AFLUENTE_MIN_PCT` |
| «El modelo no tiene tramos» | `CONFLUENCIAS = 1` |
| «NSE no pasa de 0,xx» en el evento | No es error tuyo: con datos diarios la lluvia explica solo parte del caudal. Compara tu NSE con ese valor en 3.4 |
| «Ningún evento pasa los controles» | Se usa el mayor; discútelo en el capítulo |

## 6. Qué pasa después

Guarda, **cierra** HEC-HMS y comprime en ZIP la carpeta del proyecto (la que contiene el archivo `.hms`). Ese ZIP es lo único que
pide el cuaderno de la [parte 2](P3_analisis_resultados_hec_hms.md).
