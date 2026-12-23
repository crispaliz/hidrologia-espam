# Hidrología (1CIA-502) · Prácticas en Colab

Ingeniería Ambiental · 5.º nivel · Escuela Superior Politécnica Agropecuaria de Manabí
*Manuel Félix López* (ESPAM MFL)

Docente: Ing. Cristian Paliz Acosta, MSc. · ORCID 0000-0002-1738-8131

---

## Cómo trabajar una práctica

1. Pulsa el botón **Open in Colab** de la práctica.
2. En Colab: **Archivo → Guardar una copia en Drive**. Trabajas sobre tu copia.
3. Edita solo la **celda 1** (tu nombre, tu cuenca, tu exutorio y tus valores a mano).
   Usa el **mismo nombre y la misma cuenca** en todos los cuadernos.
4. Ejecuta las celdas en orden con **Shift + Enter**.
5. Descarga el ZIP de resultados al final.

Los datos se descargan solos desde [datos-manabi](https://github.com/crispaliz/datos-manabi):
no necesitas Drive ni bajar nada a mano.

Cada cuaderno tiene su **guía práctica** en [`guias/`](guias/README.md): cómo correrlo, qué resultado da cada bloque,
cómo leerlo y en qué apartado del capítulo se usa.

**Regla del curso: mano antes que modelo.** Antes de ejecutar, calcula a mano lo que
el cuaderno va a calcular, y al final explica la diferencia.

---

## Prácticas

### Unidad I · Hidrometría → Capítulo 1: ficha morfométrica e hidrométrica

| Práctica | Tema | Produce | Cuaderno | Guía |
|---|---|---|---|---|
| 1 · paso 2 | Delimitación desde el MDE, tabla morfométrica y ficha de la estación | `expediente_P2_….csv`, figuras `P2_…` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P1_paso2_delimitacion_morfometria.ipynb) | [Guía](guias/P1_paso2_delimitacion_morfometria.md) |
| 1 · paso 3 | Curva de gasto con datos del INAMHI, caudal observado, GEOGloWS corregido y curva de duración de tu cuenca | `expediente_P3_….csv`, figuras `P3_…` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P1_paso3_curvas.ipynb) | [Guía](guias/P1_paso3_curvas.md) |
| 1 · cierre | Ficha de síntesis del capítulo 1 y expediente de la cuenca | `expediente_<cuenca>_<estudiante>.csv`, ficha en PNG y PDF | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P1_ficha_capitulo1.ipynb) | [Guía](guias/P1_ficha_capitulo1.md) |

El aforo con flotadores (21 de octubre) se calcula a mano en la hoja de campo y se copia en la celda 1 del cuaderno de cierre.

### Unidad II · Hidrología superficial → Capítulo 2: precipitación y escorrentía

| Práctica | Tema | Produce | Cuaderno | Guía |
|---|---|---|---|---|
| 2 · paso 1 | Precipitación media 1995–2014: media aritmética, Thiessen e isoyetas; serie anual y hietogramas | `expediente_P2p1_….csv`, pesos y polígonos de Thiessen, figuras `P2p1_…` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso1_precipitacion_media.ipynb) | [Guía](guias/P2_paso1_precipitacion_media.md) |
| 2 · paso 2 | Lluvia de diseño: máximos anuales 1995–2014, Gumbel (P₁₀ a mano), Kolmogorov–Smirnov, curvas IDF y hietogramas de 24 h para T = 10, 25 y 100 años | `expediente_P2p2_….csv`, hietogramas de diseño, tabla IDF | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso2_lluvia_diseno.ipynb) | [Guía](guias/P2_paso2_lluvia_diseno.md) |
| 2 · paso 3 | Número de curva ponderado según suelos y cobertura (CN a mano), AMC I–III y lluvia efectiva para T = 10, 25 y 100 años | `expediente_P2p3_….csv`, mapa de CN, hietogramas efectivos | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso3_numero_curva.ipynb) | [Guía](guias/P2_paso3_numero_curva.md) |
| 2 · paso 4 | Caudal pico e hidrograma triangular **resueltos a mano** en la [hoja de cálculo](hojas/P2_paso4_hoja_hidrograma.pdf); el cuaderno revisa y compara con convolución, método racional y crecidas registradas | `expediente_P2p4_….csv`, hidrogramas | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso4_hidrograma_triangular.ipynb) | [Guía](guias/P2_paso4_hidrograma_triangular.md) |
| 2 · paso 5 | Balance hídrico anual y mensual (P − Q), coeficiente de escorrentía y señal de El Niño 1982–83, 1997–98 y 2015–16; lectura de la bitácora | `expediente_P2p5_….csv`, balance mensual | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso5_balance_hidrico.ipynb) | [Guía](guias/P2_paso5_balance_hidrico.md) |
| Cierre | Ficha de síntesis del capítulo 2 y expediente acumulado de la cuenca | `expediente_<cuenca>_<estudiante>.csv`, ficha PDF | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_ficha_capitulo2.ipynb) | [Guía](guias/P2_ficha_capitulo2.md) |

Los pasos 2 a 5 repiten, sin gráficos, los cálculos de los pasos anteriores (Thiessen, Gumbel, CN), así que cada
cuaderno funciona solo; usa la misma `CUENCA`, `USAR_MI_CUENCA` y `RADIO_KM` en todos. Todo se calcula sobre la **cuenca de trabajo de la Unidad I**: con `USAR_MI_CUENCA = True` (valor por defecto) el cuaderno pide subir el `.gpkg` del paso 2 de la Práctica 1, y `CUENCA` es la cuenca oficial que la contiene. El paso 4 necesita tu
tiempo de concentración del capítulo 1.

### Unidad III · Modelación → Capítulo 3: modelo de crecidas en HEC-HMS

La Práctica 3 se hace en **HEC-HMS** (gratuito, funciona sin internet) y tiene **dos partes**, cada una con su cuaderno:

| Parte | Qué hace | Termina con | Cuaderno | Guía |
|---|---|---|---|---|
| **1 · Insumos** | Divide tu cuenca en subcuencas y tramos; calcula área, CN, Ia y retardo, Muskingum, las tormentas de 10, 25 y 100 años, el intervalo de cálculo y el evento de calibración; trae la guía paso a paso para HEC-HMS | Libro `HMS_….xlsx` y **cinco corridas en HEC-HMS**: `P3_T25_agregado`, `P4_T10`, `P4_T25`, `P4_T100` y `P5_evento_inicial` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P3_insumos_hec_hms.ipynb) | [Guía](guias/P3_insumos_hec_hms.md) |
| **2 · Resultados** | Lee la carpeta de tu proyecto de HEC-HMS en ZIP, **sin Excel**; te dice qué corridas faltan y con qué valores; analiza diseño, tránsito, calibración, sensibilidad y flujo base | **Siete corridas nuevas**: dos calibraciones del evento, la tormenta de 25 años calibrada y cuatro de sensibilidad (CN ±10 % y retardo ±20 %); figuras `P3r_…` y `expediente_P3_resultados_….csv` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P3_analisis_resultados_hec_hms.ipynb) | [Guía](guias/P3_analisis_resultados_hec_hms.md) |

La parte 1 necesita el ZIP del paso 2 de la Práctica 1 (tu cuenca de trabajo). La parte 2 se ejecuta varias veces: lo que aún
no hayas corrido se salta.

**Proyectos de HEC-HMS de las seis cuencas:** [`datos/hms_proyectos`](datos/hms_proyectos/README.md) (Ayampe, Carrizal, Chone, Jama,
Jipijapa y Portoviejo), con parámetros, tormentas y evento cargados y **sin correr**. Ejemplo resuelto del docente: [Carrizal](datos/hms_carrizal.zip).

**Trabajo formativo de la Unidad III (2 puntos), hasta el sábado 26 de diciembre de 2026, 23:59:** se hace solo con las corridas
de HEC-HMS. Guía con ejemplos y rúbrica: [`guias/formativa_U3_hec_hms.md`](guias/formativa_U3_hec_hms.md).

## El expediente de tu cuenca

Cada práctica guarda sus resultados en un mismo formato (`capitulo, apartado, campo, valor, unidad, fuente`).
El cuaderno de cierre de cada unidad los une en **`expediente_<cuenca>_<estudiante>.csv`**, que crece capítulo a capítulo:

| Capítulo | Unidad | Qué añade al expediente |
|---|---|---|
| 1 | I · Hidrometría | Morfometría, estación de referencia, aforo, curva de gasto y curva de duración |
| 2 | II · Precipitación y escorrentía | Precipitación media, lluvia de diseño, número de curva, caudal pico y balance hídrico |
| 3 | III · Modelación | Eventos simulados en HEC-HMS y su desempeño |
| 4 | IV · Agua subterránea | Flujo base y parámetros del acuífero |

Guarda el expediente: es la entrada de la unidad siguiente y la base del proyecto integrador final.
Los expedientes del curso forman el *Compendio hidrológico de cuencas de Manabí*.

## Datos del curso

- **Caudales de Manabí** (los usa el paso 3): observados de las estaciones del INAMHI (anuarios hidrológicos
  1993–2013), simulación de GEOGloWS 1980–2023 y su versión corregida, y curvas de gasto por estación, en
  [datos-manabi/caudales](https://github.com/crispaliz/datos-manabi/tree/main/caudales).
- **Lluvia diaria** 1964–2018 de 80 estaciones del INAMHI (la usa la Práctica 2): [datos-manabi/precipitacion](https://github.com/crispaliz/datos-manabi/tree/main/precipitacion).
- Relieve, cuencas, cauces y estaciones de lluvia: [datos-manabi](https://github.com/crispaliz/datos-manabi).
- `datos/aforos_ejemplo.csv` y `datos/niveles_diarios_ejemplo.csv`: datos **ilustrativos** para el ejercicio
  de clase de la curva de gasto (sesión del 27 de octubre). No son de ninguna cuenca.

---

## Si algo falla

| Mensaje | Qué hacer |
|---|---|
| *Falló la descarga* | Revisa el nombre de la cuenca en la celda 1: mayúscula inicial y sin tildes |
| La cuenca sale muy pequeña | Revisa tu `EXUTORIO`; si cae en un afluente, sube `AJUSTE_KM2` |
| El cuaderno va lento | Sube `FACTOR_REMUESTREO` a 4 |
| El cuaderno de cierre dice *Falta el expediente* | Vuelve a ejecutar el paso 2 o 3 con la versión actual del repositorio y sube su ZIP |
| Se cortó la energía o la conexión | Vuelve a ejecutar desde la celda 0; tu copia en Drive conserva la celda 1 |

---

Licencia: CC BY-NC-SA 4.0 (ver `LICENSE`). Los datos tienen su propia licencia en
[datos-manabi](https://github.com/crispaliz/datos-manabi).
