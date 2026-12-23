# Guía · Práctica 3 · Parte 2 — Resultados de HEC-HMS: calibrar y analizar

[← Índice de guías](README.md) · Cuaderno: [`P3_analisis_resultados_hec_hms.ipynb`](../notebooks/P3_analisis_resultados_hec_hms.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P3_analisis_resultados_hec_hms.ipynb)

**Pregunta que responde:** ¿qué dicen mis simulaciones de HEC-HMS sobre las crecidas de mi cuenca, y qué tan bien reproduce el modelo una crecida real?
**Alimenta:** capítulo 3, apartados 3.1 a 3.7, en su versión final y en el proyecto integrador. **No cambia la formativa**, que se entrega como dice su [guía](formativa_U3_hec_hms.md).
**Empieza cuando** terminaste la [parte 1](P3_insumos_hec_hms.md) y tienes corridas las tres tormentas y el evento inicial.
**Tiempo aproximado:** 3 minutos por ejecución, más 30 a 60 minutos de corridas en HEC-HMS.

---

## 1. Antes de empezar

- La **carpeta de tu proyecto de HEC-HMS** (la que contiene el archivo `.hms`) comprimida en ZIP. Cierra HEC-HMS antes de comprimirla. **No hay que copiar nada a Excel.**
- Tu tiempo de concentración (capítulo 1) y tu lluvia de diseño P24 de 10, 25 y 100 años (capítulo 2).
- Opcional: el `.gpkg` de tu cuenca (Práctica 1, paso 2), para que la lluvia del evento sea la de tu cuenca y no la de la cuenca oficial.
- **A mano:** escribe cuántas veces mayor crees que será el pico de 100 años que el de 10 años.

## 2. Cómo correrlo

1. Guarda una copia en Drive. En el bloque 1 llena `ESTUDIANTE`, `CUENCA`, `TC_H` y `P24`.
2. Ejecuta las celdas en orden y, en **Elegir archivos**, sube el ZIP (y el `.gpkg` si lo tienes).
3. Revisa la tabla del bloque 2: qué **papel** le dio a cada corrida. Si uno está mal, corrígelo en `PAPEL`, por ejemplo `{"Run_3": "T25"}`, y vuelve a ejecutar.
4. Mira la lista **¿Qué corridas tengo y cuáles me faltan?** y haz las que faltan con los valores que te da el cuaderno (sección 2.1).
5. Vuelve a comprimir y a subir la carpeta **completa** del proyecto. Repite hasta que la lista diga «nada obligatorio».
6. Descarga el ZIP del último bloque.

### 2.1 Qué valores usas y en qué corrida

Son **siete corridas nuevas**. La calibración usa **solo el evento**; la sensibilidad usa **solo la tormenta de 25 años**.

| Para qué | Corrida nueva | Tormenta | Copias este Basin Model | Qué cambias | Qué dejas igual | De dónde sale el valor |
|---|---|---|---|---|---|---|
| **Calibrar** | `P5_calib_1` | Evento | `Semidistribuido_Evento` | CN, con su Ia | Retardo | Bloque 5B: comparar con el caudal observado |
| **Calibrar** | `P5_calib_2` | Evento | `Evento_Calib_1` | Retardo | CN e Ia de `P5_calib_1` | Bloque 5B: comparar con el caudal observado |
| **Aplicar** | `P5_T25_calibrado` | T25 | `Semidistribuido` | CN, Ia y retardo calibrados | Todo lo demás | Bloque 5C |
| **Sensibilidad** | `P6_CN_menos10` | T25 | `Semidistribuido` | CN **−10 %**, con su Ia | Retardo original | Paso 6 |
| **Sensibilidad** | `P6_CN_mas10` | T25 | `Semidistribuido` | CN **+10 %**, con su Ia | Retardo original | Paso 6 |
| **Sensibilidad** | `P6_Lag_menos20` | T25 | `Semidistribuido` | Retardo **−20 %** | CN e Ia originales | Paso 6 |
| **Sensibilidad** | `P6_Lag_mas20` | T25 | `Semidistribuido` | Retardo **+20 %** | CN e Ia originales | Paso 6 |

- **Los porcentajes fijos (CN ±10 %, retardo ±20 %) son solo para la sensibilidad.** Al calibrar, el valor sale de comparar con el río.
- **El Ia no tiene corrida propia.** Se recalcula con cada CN: Ia = 0,2 · (25 400 / CN − 254). Si el CN baja, el Ia sube.
- **La sensibilidad parte de los valores originales**, no de los calibrados, y cambia una cosa a la vez.
- **No se repiten** `P4_T10`, `P4_T100` ni `P3_T25_agregado`.
- **No calculas nada a mano:** la **hoja de valores**, al final del paso 6 del cuaderno, trae el CN, el Ia y el retardo de cada
  subcuenca para cada corrida, listos para copiar.

#### Qué valor, dónde está

| Valor | Para qué corrida | Dónde está |
|---|---|---|
| CN, Ia y retardo **originales** | `P4_T10`, `P4_T25`, `P4_T100` | Excel de insumos, hoja **Subcuencas** |
| CN e Ia **del evento** (según la humedad del suelo) | `P5_evento_inicial` | Excel de insumos, hoja **Subcuencas**, columnas *CN evento* e *Ia evento* |
| CN e Ia de la **calibración 1** y retardo de la **calibración 2** | `P5_calib_1`, `P5_calib_2` | **No están en el Excel.** Cuaderno de la parte 2, bloque 5B |
| CN, Ia y retardo **calibrados** | `P5_T25_calibrado` | **No están en el Excel.** Cuaderno de la parte 2, bloque 5C |
| CN ±10 % (con su Ia) y retardo ±20 % | Las cuatro `P6_…` | Excel de insumos, hoja **Sensibilidad**; también en el cuaderno de la parte 2, paso 6 |

Los de calibración no pueden estar en el Excel de insumos: ese libro se genera **antes** de correr HEC-HMS, y ellos salen de comparar tu corrida del
evento con el caudal del río. El cuaderno de la parte 2 los reúne todos en la **hoja de valores**, al final del paso 6.

**Orden.** Primera vuelta: corre las dos calibraciones y las cuatro de sensibilidad, y sube el ZIP. Segunda vuelta: con tu
calibración final, el bloque 5C te da los valores de `P5_T25_calibrado`; córrela y sube el ZIP por última vez.

### 2.2 Paso a paso en HEC-HMS, para cada corrida nueva

1. Clic derecho en el Basin Model de la columna «Copias» → *Create Copy*. Ponle el nombre que da el cuaderno (`Evento_Calib_1`, `Sens_CN_menos10`…).
2. En cada subcuenca de la copia escribe los valores de la hoja de valores: *Loss* → **Curve Number** e **Initial Abstraction**; *Transform* → **Lag Time**.
3. En el Meteorologic Model (`Evento` para calibrar, `Diseno_T25` para las demás), pestaña *Basins*: **Include Subbasins: Yes** para la copia.
4. *Compute → Create Compute → Simulation Run*: el nombre de la corrida, la copia, ese Meteorologic Model y `Control_Evento` o `Control_Diseno`.
5. *Compute Run*. Para la siguiente corrida vuelve a copiar el modelo de la tabla, no el que acabas de cambiar.

Una **copia por corrida**: si editas el mismo modelo, HEC-HMS borra los valores anteriores y el cuaderno ya no puede leer tu retardo.

### 2.3 Cómo se comparan el CN y el retardo

El CN cambia ±10 % y el retardo ±20 %. Como el empujón es distinto, no compares el largo de las barras: compara el
**índice de sensibilidad**, IS = (cambio del pico en %) / (cambio del parámetro en %). El de mayor valor absoluto es el más sensible.
*Ejemplo inventado:* si el CN sube 10 % y el pico sube 30 %, IS = 3,0; si el retardo sube 20 % y el pico baja 10 %, IS = −0,5. Manda el CN.

La **hora** del pico sale en pasos del intervalo de cálculo: con 1 hora puede no moverse, aunque sí cambie el **caudal** pico.

### 2.4 Mis datos son diarios: ¿por qué el cálculo va cada 15 minutos o 1 hora?

Cada cuánto **mides** y cada cuánto **calcula** el modelo son cosas distintas. Los datos siguen siendo diarios; solo cambia el paso de cálculo.

| Qué | Intervalo | Dónde está | ¿Lo cambias? |
|---|---|---|---|
| Lluvia del evento | 1 día | Pluviómetro `P_evento` | **No** |
| Caudal observado | 1 día | `Q_observado`, o el que descarga el cuaderno | **No** |
| Cálculo de HEC-HMS | 15 minutos o 1 hora | `Control_Evento`, *Time Interval* | **Sí**, si está en 1 día |

- **No inventas datos:** HEC-HMS reparte la lluvia de cada día en partes iguales. *Ejemplo inventado:* 24 mm en un día son 1 mm cada hora.
- **Hace falta** porque la cuenca responde en pocas horas: con un paso de 1 día el modelo no puede dibujar la subida ni la bajada de la crecida.
  El paso debe ser de hasta 0,29 veces el retardo. En el Carrizal, el retardo menor es 208,6 minutos: 0,29 × 208,6 = 60 minutos.
- **Se compara por día:** el cuaderno promedia el caudal simulado de cada día antes de calcular NSE, RMSE y PBIAS.
- **Límite:** no sabes a qué hora llovió, así que la hora del pico y el pico instantáneo del evento no se pueden comprobar. Decláralo en 3.4.

**Para practicar sin proyecto propio:** pon `EJEMPLO = True`. El cuaderno descarga las corridas del Carrizal que hizo el docente (sección 5).

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 2 | Registro de simulaciones y revisión de la lluvia | Si HEC-HMS recibió menos lluvia que la de tu capítulo 2, la columna se pegó desde las 00:00, fila que HEC-HMS no usa (sección 6) | Anexo (TAC) |
| Pasos 1 y 2 | Parámetros de cada subcuenca y del tramo | El **CN efectivo** se despeja de la lluvia y el exceso: debe ser igual al que escribiste | 3.1 |
| Paso 3 | `P3r_01`: HEC-HMS frente al triangular | Misma área, CN y lluvia: la diferencia es del método | 3.2 |
| Paso 4 | Tabla 3.2, aporte por subcuenca, tramo; `P3r_02` a `P3r_04` | Compara cuánto crece la lluvia, el volumen y el pico. Los picos de las subcuencas no se suman: llegan a horas distintas | 3.3 |
| Paso 5 | `P3r_05`: evento observado frente a simulado; NSE, RMSE, PBIAS | PBIAS **negativo** = el modelo da agua de más. Mira el NSE **y** el PBIAS: uno puede ser bueno y el otro no | 3.4 |
| 5B | Tabla «de dónde sale el CN» y valores de `P5_calib_1` y `P5_calib_2` | El CN se busca para que el volumen simulado sea el observado; el retardo, según si tu pico llega tarde, temprano, alto o bajo. Son puntos de partida: puedes seguir calibrando | 3.4 |
| 5C | Parámetros de diseño calibrados y `P3r_08`: diseño antes y después | Si el CN calibrado queda entre el de diseño y el del evento, lo explica la humedad del suelo y el diseño no cambia. Presenta los dos picos: es una extrapolación | 3.4 |
| Paso 6 | Valores de las cuatro corridas, **hoja de valores** y `P3r_06`: sensibilidad | Si \|IS\| > 1, el pico cambia más que el parámetro | 3.5 |
| Sesión 3.4 | `P3r_07`: flujo base, BFI y recesión | BFI cerca de 0: el río vive de la lluvia; cerca de 1: del agua subterránea | 3.6 |

Sin los `.dss` salen las tablas, pero no los hidrogramas ni el NSE. Los pasos que no has corrido se saltan.

## 4. Cómo usarlo en el capítulo

Debajo de cada figura escribe un párrafo con cuatro partes: **dato, comparación, por qué y límite**. El expediente
`expediente_P3_resultados_….csv` trae cada número con su apartado y su unidad.

## 5. Ejemplo resuelto: cuenca del Carrizal

Corridas del docente en HEC-HMS 4.14: tres subcuencas, un tramo, 1 040,4 km², CN medio 71,0. Salen con `EJEMPLO = True`.

| T (años) | P24 (mm) | Qp (m³/s) | Hora del pico | V (mm) | C | q (m³/s/km²) |
|---|---|---|---|---|---|---|
| 10 | 94,35 | 825 | 17 | 30,6 | 0,32 | 0,79 |
| 25 | 110,75 | 1 146 | 17 | 41,9 | 0,38 | 1,10 |
| 100 | 135,01 | 1 667 | 17 | 59,9 | 0,44 | 1,60 |
| Razón 100/10 | 1,43 | 2,02 | — | 1,96 | — | — |

**HEC-HMS frente al triangular (3.2).** Para 25 años, HEC-HMS da 1 146 m³/s y el triangular 478 m³/s, 2,4 veces menos,
con la misma área, CN y lluvia. El triangular solo cuenta la lluvia de su duración en exceso (6,6 h: 80 mm, de los que
escurren 22) y la reparte de forma pareja. HEC-HMS usa las 24 h (escurren 42 mm) y una tormenta con 51 mm en una sola hora.
*Límite:* ese bloque de una hora es un supuesto de diseño, no una tormenta medida, y el pico depende mucho de él.

**Crecimiento con el periodo de retorno (3.3).** La lluvia de 100 años es 1,43 veces la de 10 años, pero el pico es 2,02 veces
mayor y C sube de 0,32 a 0,44. Cada subcuenca retiene primero su abstracción inicial (17,5 a 23,4 mm) en cualquier tormenta:
la lluvia adicional cae cuando esa retención ya se llenó y escurre en mayor proporción.
*Límite:* el CN es el de humedad media (AMC II); con suelo saturado el pico sería mayor.

**Quién aporta y qué hace el tramo (3.3).** Con 25 años, la subcuenca alta da el pico más grande (512 m³/s) porque tiene la mitad
del área, pero la baja y la Mosca rinden más por km² (1,57 y 1,55 frente a 0,97 m³/s/km²): su CN es mayor y su retardo menor. El
tramo solo atenúa 3,9 % (de 820 a 788 m³/s) porque su K es corto (1,56 h). *Límite:* K viene de una velocidad supuesta, no medida.

**Evento de marzo de 1990 (3.4).** El pico simulado (87,6 m³/s) casi iguala al provisto (85,4 m³/s, media diaria) y cae el
mismo día; NSE = 0,71. Pero el PBIAS es −35 %: el modelo da 27,0 mm y el río 20,0. Por eso el resultado **no es satisfactorio**
aunque el NSE sea alto. El modelo sube desde el día 21, cuando el río aún no responde, y crea una segunda crecida hacia el
31 de marzo que el río no muestra. *Límites:* el caudal es provisto (GEOGloWS corregido), no medido; solo hay una corrida,
así que todavía no es una calibración; y se corrió con un intervalo de 1 día, mayor que 0,29 veces el retardo.

### Ejemplo: los valores de las corridas nuevas del Carrizal

Estas corridas **aún no están hechas** en HEC-HMS: la tabla dice con qué valores hacerlas. Cada celda trae Baja / Alta / Mosca. En negrita, lo que cambia.

| Corrida | Tormenta | CN | Ia (mm) | Retardo (min) |
|---|---|---|---|---|
| *Valores originales* | — | 74,38 / 68,45 / 72,59 | 17,50 / 23,41 / 19,18 | 235,7 / 312,8 / 208,6 |
| `P5_calib_1` | Evento | **68,82 / 63,34 / 67,17** | **23,02 / 29,40 / 24,83** | 235,7 / 312,8 / 208,6 |
| `P5_calib_2` | Evento | 68,82 / 63,34 / 67,17 | 23,02 / 29,40 / 24,83 | **188,6 / 250,2 / 166,8** |
| `P6_CN_menos10` | T25 | **66,94 / 61,60 / 65,33** | **25,09 / 31,67 / 26,96** | 235,7 / 312,8 / 208,6 |
| `P6_CN_mas10` | T25 | **81,82 / 75,30 / 79,85** | **11,29 / 16,66 / 12,82** | 235,7 / 312,8 / 208,6 |
| `P6_Lag_menos20` | T25 | 74,38 / 68,45 / 72,59 | 17,50 / 23,41 / 19,18 | **188,6 / 250,2 / 166,8** |
| `P6_Lag_mas20` | T25 | 74,38 / 68,45 / 72,59 | 17,50 / 23,41 / 19,18 | **282,9 / 375,4 / 250,3** |

**De dónde sale el CN de `P5_calib_1`, paso a paso.** No es el CN original porque calibrar es cambiarlo hasta que el modelo dé el volumen del río.

1. **Comparar el volumen.** El modelo dio 27,0 mm y el río 20,0: sobran 7,0 mm (35 %). Para que escurra menos, el CN tiene que bajar.
2. **Buscar un solo factor** para las tres subcuencas. El cuaderno prueba valores hasta que el volumen de toda la cuenca cierra: **0,9253**, es decir, −7,5 %.
3. **Calcular el CN nuevo.** En la Baja: 74,38 × 0,9253 = 68,82.
4. **Recalcular el Ia y comprobar.** S = 25 400 / 68,82 − 254 = 115,1 mm; Ia = 0,2 × 115,1 = 23,02 mm; con 88,63 mm de lluvia,
   Pe = (88,63 − 23,02)² / (88,63 + 0,8 × 115,1) = 23,8 mm.

| Subcuenca | CN original | Factor | CN nuevo | Escorrentía antes (mm) | Escorrentía después (mm) |
|---|---|---|---|---|---|
| Baja | 74,38 | 0,9253 | 68,82 | 31,9 | 23,8 |
| Alta | 68,45 | 0,9253 | 63,34 | 23,3 | 17,0 |
| Mosca | 72,59 | 0,9253 | 67,17 | 29,2 | 21,7 |
| **Toda la cuenca** (media por área) | 70,96 | 0,9253 | 65,66 | 26,9 | **19,9** |

El río dio 20,0 mm: el volumen queda cerrado. **No es el −10 % de la sensibilidad** (66,94 / 61,60 / 65,33): ese porcentaje es fijo y solo sirve
para ver cuánto se mueve el pico de T25. El −7,5 % es lo que pidió este evento; en otra cuenca saldrá otro número.

**¿Y si el evento parte de otro CN?** El factor multiplica el CN que tenía **tu corrida del evento inicial**. El evento del Carrizal se corrió
con el CN de diseño (AMC II). El Excel de insumos trae además el *CN evento*, más alto, porque los 5 días previos fueron húmedos (AMC III). El factor cambia,
pero se llega casi al mismo CN, porque lo fija el volumen del río. Es un cálculo con la fórmula del CN, no una corrida de HEC-HMS:

| Si el evento inicial parte del… | CN medio de partida | Escorrentía (mm) | Factor | CN medio al que llega |
|---|---|---|---|---|
| CN de diseño (AMC II), como en este ejemplo | 71,0 | 26,9 | 0,925 | 65,7 |
| CN del evento (AMC III), el de la columna *CN evento* | 84,9 | 50,8 | 0,774 | 65,7 |

Para el apartado 3.4: la lluvia previa sugería un CN alto y el río pidió uno bajo. En este evento la humedad antecedente no explica el volumen.

**De dónde sale lo demás.** *Retardo de `P5_calib_2`:* baja 20 %, porque con ese CN el pico quedaría bajo. Ese segundo valor es **provisional**: el
evento se corrió con un intervalo de 1 día y hay que repetirlo con 15 minutos o 1 hora. *Sensibilidad, a mano para la subcuenca Baja:*
CN = 74,38 × 0,90 = 66,94; Ia = 0,2 × (25 400 / 66,94 − 254) = 25,09 mm; retardo = 235,7 min, sin cambio.
`P5_T25_calibrado` no está en la tabla porque sus valores salen después de correr las calibraciones.

**Dos cosas que este ejemplo enseña a revisar**
1. **Lluvia:** HEC-HMS recibió 94,35 mm y no 95,4 en T = 10 (tampoco completa en 25 y 100). Es una regla
   de HEC-HMS: cada valor pertenece a la hora en que **termina**, así que la fila de las 00:00 no se usa. Aquí la columna se pegó desde esa
   fila: faltó el primer valor y la tormenta quedó una hora antes. Se pega completa desde las 01:00.
2. **Intervalo:** el evento necesita `Control_Evento` con 15 minutos o 1 hora, aunque la lluvia sea diaria.

## 6. Señales de alerta y qué pasa después

| Lo que ves | Qué hacer |
|---|---|
| «No hay archivos .results» | Corre las simulaciones (*Compute*) y sube la carpeta completa |
| «Falta el .dss» | Subiste solo los `.results`: sube el ZIP de toda la carpeta |
| «No reconozco para qué sirve…» | Escribe el papel de esa corrida en `PAPEL` |
| «HEC-HMS recibió … mm y tu capítulo 2 dice …» | HEC-HMS no usa la fila de las 00:00: pega la columna completa desde las 01:00. Para la **sensibilidad** puedes dejarla como está, si `P4_T25` y las cuatro `P6_…` usan la misma lluvia. Para el **trabajo final**, corrígela y repite las tormentas |
| «Varias corridas del evento usan el mismo Basin Model» | Haz una copia por corrida y repite la que se perdió |
| La hora del pico no cambia en la sensibilidad | HEC-HMS la da en pasos del intervalo de cálculo: mira el caudal pico |
| «Es un cambio grande» (más de 15 % en el CN) | La humedad antecedente supuesta quizá no representa ese día: discútelo en 3.4 |
| «Se corrió con Δt = 24 h» | Cambia *Time Interval* en `Control_Evento` y repite la corrida. El pluviómetro sigue diario (sección 2.4) |

El expediente del capítulo 3 se une al de los capítulos 1 y 2 para el proyecto integrador; la Unidad IV parte del BFI de la sesión 3.4.
