<!-- Generado por scripts/unidad3/build_formativa_u3.js; edita formativa_u3_contenido.js -->
# Guía · Trabajo formativo de la Unidad III — Capítulo 3 con HEC-HMS

[← Índice de guías](README.md) · Se hace en **HEC-HMS** con el libro `HMS_<cuenca>_<estudiante>.xlsx` del [cuaderno de insumos](P3_insumos_hec_hms.md) · Hidrología (1CIA-502), ESPAM MFL · Docente: Ing. Cristian Paliz Acosta, MSc.

**Pregunta que responde:** ¿qué crecidas produce mi cuenca para 10, 25 y 100 años, qué tan bien reproduce el modelo una crecida real y por qué salen esos resultados?

**Alimenta:** capítulo 3, apartados 3.1 a 3.5.

**Entrega:** **miércoles 23 de diciembre de 2026, 23:59**, en la tarea «Trabajo Formativo 1 [RC]» del aula virtual. **Vale:** 2 puntos, formativo (vuelve con observaciones). **Tiempo aproximado:** 2 a 3 horas para sacar resultados y escribir, con las corridas ya hechas.

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| HEC-HMS 4.x con tu proyecto armado (modelos `Agregado`, `Semidistribuido` y `Semidistribuido_Evento`) | Pasos 1 a 5 de la Práctica 3 en clase, con la guía del final del [cuaderno de insumos](P3_insumos_hec_hms.md) |
| Libro `HMS_<cuenca>_<estudiante>.xlsx` (hojas Datos, Subcuencas, Tramos, Lluvia_diseno, Evento, Referencia_U2, Registro) | ZIP del [cuaderno de insumos](P3_insumos_hec_hms.md) |
| Tu capítulo 2: P24 de 10, 25 y 100 años y Qp del hidrograma triangular | [Lluvia de diseño](P2_paso2_lluvia_diseno.md) e [hidrograma triangular](P2_paso4_hidrograma_triangular.md); también en la hoja Referencia_U2 |
| Excel o Google Sheets | Para la tabla de síntesis, los indicadores del evento y los gráficos conjuntos |

### Qué entregas

Entregas el **borrador del capítulo 3 de tu cuenca**: las gráficas y tablas que salen de tus corridas en HEC-HMS, una tabla que resume e interpreta esas salidas y tu análisis debajo de cada una. Vale **2 puntos** y es formativo: el docente lo devuelve con observaciones para que las corrijas en el capítulo final.

**Fecha límite: miércoles 23 de diciembre de 2026, 23:59**, en la tarea «Trabajo Formativo 1 [RC]» del aula virtual.

| Qué subes | Formato y nombre | Para qué sirve |
|---|---|---|
| Borrador del capítulo 3 (apartados 3.1 a 3.5) | PDF: `Cap3_<Cuenca>_<Apellido>.pdf` | Es lo que se califica con la rúbrica |
| Libro de Excel de la práctica, con la hoja **Registro** llena y las tablas de HEC-HMS pegadas en sus hojas | `HMS_<cuenca>_<estudiante>.xlsx` | Permite revisar que tus números salen de tus corridas |
| Carpeta del proyecto de HEC-HMS comprimida (toda la carpeta, con el archivo `.hms` y las subcarpetas) | ZIP: `HMS_<Cuenca>_<Apellido>.zip` | Evidencia del trabajo con la herramienta (TAC) |

Si trabajas en pareja, sube **una sola entrega** con los nombres de los dos en la portada y en el nombre del archivo.

> **Qué cambió respecto a lo anunciado.** El segundo cuaderno de Colab (`P3_analisis_resultados_hec_hms`) **ya no se pide** y no resta puntos. Todo lo que hacía ese cuaderno lo sacas ahora directamente de HEC-HMS y del libro de Excel, con los pasos de esta guía. La fecha de entrega se adelantó al **23 de diciembre**.

### Las corridas que necesitas

Usa los nombres exactos de la hoja **Registro** de tu libro. Si alguna corrida no la tienes, hazla antes de escribir: cada una toma pocos minutos una vez armado el modelo.

| Simulación (Simulation Run) | Basin Model · Meteorologic Model · Control | Para qué apartado | ¿Obligatoria? |
|---|---|---|---|
| `P4_T10`, `P4_T25`, `P4_T100` | `Semidistribuido` · `Diseno_T10`, `Diseno_T25`, `Diseno_T100` · `Control_Diseno` | 3.3 (y `P4_T25` también en 3.2) | Sí, las tres |
| `P5_evento_inicial` | `Semidistribuido_Evento` · `Evento` · `Control_Evento` | 3.4 | Sí |
| `P5_calib_1`, `P5_calib_2` (hasta `P5_calib_4`) | Las mismas del evento, cambiando **solo** el CN o el retardo (Lag) | 3.4 | Sí, al menos dos |
| `P3_T25_agregado` | `Agregado` · `Diseno_T25` · `Control_Diseno` | 3.2 | Recomendada: mejora el contraste del 3.2 |
| `P4_tramo_T25` (tabla del tramo `R_Tramo1`) | La misma corrida `P4_T25`, elemento del tramo | 3.3 | Opcional |
| `P6_CN_menos10`, `P6_CN_mas10`, `P6_Lag_menos20`, `P6_Lag_mas20` | `Semidistribuido` · `Diseno_T25` · `Control_Diseno` | Recuadro opcional en 3.5 | Opcional: no suma ni resta |

## 2. Cómo sacar los resultados de HEC-HMS

Todo sale de la pestaña **Results** del panel izquierdo de HEC-HMS. Para cada corrida haz siempre lo mismo:

1. Abre **Results** → la corrida (por ejemplo `P4_T25`) → el elemento **`Salida`**.
2. **Graph** (gráfica): muestra el hidrograma de salida. Si el elemento tiene caudal observado, aparece también la curva observada. Guárdala como imagen: clic derecho sobre la gráfica y la opción de guardar o copiar la imagen (según tu versión); si no aparece, usa una captura de pantalla (**Windows + Shift + S**) y recórtala solo a la gráfica.
3. **Summary Table** (tabla resumen): copia en la hoja **Registro** el **caudal pico** (*Peak Discharge*), la **fecha y hora del pico** (*Date/Time of Peak*) y el **volumen** (*Volume*, en mm). En las corridas del evento también aparecen el pico y el volumen **observados**: anótalos en la columna «Qué observaste».
4. **Time-Series Table** (tabla de series): clic dentro de la tabla, **Ctrl + A**, **Ctrl + C**, y pega con **Ctrl + V** en la celda **A1** de la hoja con el mismo nombre de la corrida en tu libro.
5. **Global Summary** (clic derecho sobre el nombre de la corrida, o el botón de resumen global): tabla con el pico, la hora del pico y el volumen de **cada** subcuenca, tramo y unión. Sirve para ver qué subcuenca aporta más y cuánto atenúa el tramo.
6. En una subcuenca, su **Graph** muestra arriba la lluvia y las pérdidas (*Loss*) y abajo el caudal: es la mejor figura para explicar por qué sale lo que sale.

> **Mano antes que modelo.** Antes de abrir cada resultado escribe una predicción en una línea (por ejemplo: «el pico de 100 años será menos del doble del de 10 años»). En el capítulo, compara tu predicción con lo que salió. Acertar no da puntos; explicar por qué fallaste, sí.

### Gráficas que debe tener el capítulo

| Figura | De dónde sale | Cómo se arma |
|---|---|---|
| Esquema del modelo (Basin Model `Semidistribuido`) | Ventana del mapa de la cuenca en HEC-HMS | Captura con las subcuencas, el tramo y la `Salida` visibles y sus nombres legibles |
| Hidrograma T25 de HEC-HMS frente al triangular del capítulo 2 | Hoja `P4_T25` (o `P3_T25_agregado`) y hoja `Referencia_U2_hidrogramas` | En Excel: gráfico de dispersión con líneas, eje X en horas desde el inicio de la lluvia, las dos curvas en el mismo gráfico |
| Hidrogramas T10, T25 y T100 juntos | Hojas `P4_T10`, `P4_T25` y `P4_T100` | En Excel: un solo gráfico con las tres series de caudal de salida (Outflow), con leyenda |
| Lluvia, pérdidas y caudal de una subcuenca (T25) | **Graph** de una subcuenca en `P4_T25` | Captura directa de HEC-HMS |
| Entrada y salida del tramo (opcional) | Hoja `P4_tramo_T25` o **Graph** del tramo | Las dos curvas en un gráfico: se ve la atenuación y el retraso |
| Evento: observado frente a simulado (inicial y final) | **Graph** de `Salida` en `P5_evento_inicial` y en tu calibración final | Dos capturas lado a lado, o en Excel las tres curvas: observado, inicial y final |

**Cómo hacer el gráfico en Excel en 5 pasos:** (1) en la hoja de la corrida, inserta una columna nueva con las **horas desde el inicio** (`=(fila − primera fila)·Δt/60`, con Δt en minutos de la hoja **Datos**); (2) selecciona esa columna y la de *Outflow*; (3) **Insertar → Dispersión con líneas**; (4) para añadir otra corrida: clic derecho en el gráfico → **Seleccionar datos → Agregar**, y eliges las columnas de la otra hoja; (5) pon títulos de ejes con unidades: «Tiempo desde el inicio de la lluvia (h)» y «Caudal (m³/s)».

## 3. Qué obtienes de cada corrida y cómo leerlo

| Corrida | Resultado de HEC-HMS | Cómo leerlo | Va a |
|---|---|---|---|
| Modelo (`Semidistribuido`) | Esquema del Basin Model y parámetros de cada elemento | Cada subcuenca tiene su CN y su retardo; el tramo retrasa y aplana. Revisa que todo termine en `Salida` | 3.1 |
| `P3_T25_agregado` y `P4_T25` | Hidrograma de `Salida`; Qp, hora del pico y volumen | Compáralos con el triangular de la hoja Referencia_U2: la diferencia sale de la forma de la tormenta y del hidrograma unitario, no de un error | 3.2 |
| `P4_T10`, `P4_T25`, `P4_T100` | Tres hidrogramas; Summary Table de cada uno | El pico crece más rápido que la lluvia y C aumenta con T: lo explica la abstracción inicial Ia del CN | 3.3 (Tabla 3.2) |
| `P4_T25`, una subcuenca | Graph con lluvia, pérdidas y caudal | Al inicio casi toda la lluvia se pierde; cuando se agota Ia, escurre la mayor parte. Ahí se ve el CN trabajando | 3.3 |
| `P4_T25`, Global Summary y tramo | Pico y hora en cada subcuenca, tramo y unión | Qué subcuenca aporta más al pico; cuánto atenúa y retrasa el tramo (entrada frente a salida) | 3.3 |
| `P5_evento_inicial` | Graph de `Salida` con el caudal observado; pico y volumen observados y simulados | Con parámetros a priori: ¿el modelo exagera o se queda corto? ¿El error está en el volumen o en el momento del pico? | 3.4 |
| `P5_calib_1` en adelante | Lo mismo para cada cambio de CN o retardo | El CN mueve sobre todo el volumen; el retardo mueve el momento y la forma del pico, no el volumen | 3.4 |
| `P6_…` (opcional) | Qp de 25 años con CN ±10 % y retardo ±20 % | ¿A cuál parámetro es más sensible el pico? Ese es el que más conviene medir bien | Recuadro en 3.5 |

### La tabla que resume e interpreta tus corridas (Tabla 3.2)

Esta tabla es el centro del capítulo: junta las salidas de HEC-HMS con cuatro números **que calculas tú** y que obligan a interpretar. Va en el apartado 3.3 (Tabla 3.2). Los datos de lluvia (P24) están en la hoja **Lluvia_diseno** o en tu capítulo 2; el área en la hoja **Datos**.

| Dato | De dónde sale | Fórmula en Excel (ejemplo) | Qué pregunta responde |
|---|---|---|---|
| Caudal pico Qp (m³/s) | Summary Table de `Salida` | — | ¿Cuánta agua pasa en el peor momento? |
| Tiempo al pico tp (h) | Hora del pico menos hora de inicio de la lluvia | `=(Hora_pico − Hora_inicio)*24` | ¿Cuánto tiempo hay para avisar a la gente aguas abajo? |
| Volumen de escorrentía V (mm) | Summary Table de `Salida` | — | ¿Cuánta lámina de agua salió por el río? |
| Coeficiente de escorrentía C | V ÷ P24 | `=V/P24` | ¿Qué fracción de la lluvia se convirtió en crecida? |
| Caudal específico q (m³/s/km²) | Qp ÷ área | `=Qp/Area` | ¿Mi cuenca produce mucho o poco caudal por km²? Sirve para comparar con otras cuencas |
| Diferencia con el capítulo 2 (%) | (Qp HEC-HMS − Qp triangular) ÷ Qp triangular | `=(Qp_hms−Qp_tri)/Qp_tri*100` | ¿Cuánto cambia el resultado al cambiar de método? |
| Razón entre periodos | Qp100 ÷ Qp10 y P100 ÷ P10 | `=Qp100/Qp10` y `=P100/P10` | ¿La crecida crece al mismo ritmo que la lluvia? |

**Ejemplo de la tabla llena** (cuenca del Carrizal, 1 204,7 km², CN 72,5; **valores ilustrativos**, no son los de tu cuenca):

| Periodo de retorno | P24 (mm) | Qp (m³/s) | tp (h) | V (mm) | C | q (m³/s/km²) |
|---|---|---|---|---|---|---|
| 10 años | 92 | 610 | 19,0 | 31 | 0,34 | 0,51 |
| 25 años | 107 | 860 | 18,5 | 42 | 0,39 | 0,71 |
| 100 años | 131 | 1 290 | 18,0 | 60 | 0,46 | 1,07 |
| Razón 100/10 | 1,42 | 2,11 | — | 1,94 | — | — |

Fíjate en la última fila: la lluvia de 100 años es 1,42 veces la de 10 años, pero el caudal pico es 2,11 veces. Eso es lo que tu análisis debe explicar (pista: el número de curva descuenta primero la abstracción inicial Ia, que es la misma para las tres tormentas).

### Indicadores del evento observado (apartado 3.4)

Para cada corrida del evento (`P5_evento_inicial` y tus calibraciones) arma una fila con estos datos. Si tu versión de HEC-HMS muestra en los resultados de `Salida` una tabla de estadísticos con **Nash-Sutcliffe**, **RMSE** y **Percent Bias**, copia esos valores. Si no, calcúlalos en Excel como se indica.

| Indicador | Cómo se calcula | Ideal | Cómo leerlo |
|---|---|---|---|
| Error en el pico (%) | `=(Qp_sim − Qp_obs)/Qp_obs*100` | 0 % | Positivo: el modelo exagera la crecida |
| Error en el volumen (%) | `=(V_sim − V_obs)/V_obs*100` | 0 % | Positivo: el modelo genera más escorrentía que la real → el CN está alto |
| Desfase del pico (días u horas) | Fecha del pico simulado − fecha del pico observado | 0 | Positivo: el modelo llega tarde → el retardo (Lag) está alto |
| Nash-Sutcliffe (NSE) | `=1−SUMAXMENOSY2(Qobs;Qsim)/DESVIA2(Qobs)` (en inglés: `=1-SUMXMY2(Qobs,Qsim)/DEVSQ(Qobs)`) | 1 | 0 = el modelo no es mejor que el promedio; mayor que 0,5 es satisfactorio |
| Sesgo (PBIAS, %) | `=100*(SUMA(Qobs)−SUMA(Qsim))/SUMA(Qobs)` | 0 % | Positivo: el modelo subestima; aceptable entre −25 % y +25 % |

**Para el NSE a mano:** el caudal observado es diario. Haz una tabla pequeña con una fila por día del evento: en una columna el caudal observado de ese día (hoja **Evento**) y en otra el **promedio** del caudal simulado de ese mismo día (promedia las filas de la hoja de la corrida que caen en esa fecha; con `=PROMEDIO(...)` sobre ese rango). Con 8 a 15 días basta.

> **No se califica llegar a un NSE alto.** Con caudales diarios, un NSE mayor que 0,5 muchas veces no es posible. Se califica el **procedimiento**: que cambies una cosa a la vez, que anotes qué cambiaste y qué pasó, y que expliques por qué el modelo no puede acercarse más.

## 4. Cómo usarlo en el capítulo 3

### Estructura del capítulo

Entre **8 y 12 páginas** con figuras. El capítulo sigue a los capítulos 1 y 2 de la misma cuenca: usa sus mismos números (área, tc, CN, P24, Qp triangular).

| Apartado | Qué va | Pregunta que responde tu análisis |
|---|---|---|
| Entrada (5 a 8 líneas) | Qué pregunta responde el capítulo, con qué herramienta (HEC-HMS, versión) y con qué datos (lluvia de diseño del capítulo 2, evento observado y su fuente) | ¿Para qué sirve modelar esta cuenca? |
| 3.1 El modelo de la cuenca en HEC-HMS | Esquema (captura del Basin Model); tabla de parámetros por subcuenca (área, CN, Ia, Lag) y del tramo (Muskingum K, X, subtramos); métodos elegidos (pérdidas: SCS Curve Number; transformación: hidrograma unitario SCS; tránsito: Muskingum) | ¿Cómo representé la cuenca y de dónde salen sus parámetros? |
| 3.2 La crecida de 25 años: HEC-HMS frente al capítulo 2 | Gráfico T25 de HEC-HMS con el triangular del capítulo 2; Qp, tp y volumen de cada uno; diferencia en % | ¿Por qué dos métodos con los mismos datos dan picos distintos, y cuál usaría para una obra? |
| 3.3 Tormentas de 10, 25 y 100 años y tránsito por el cauce | Gráfico de los tres hidrogramas; **Tabla 3.2** de síntesis (sección 4); gráfico de lluvia y pérdidas de una subcuenca; atenuación en el tramo (Global Summary o gráfico del tramo) | ¿Cómo crece la crecida con el periodo de retorno y por qué no crece igual que la lluvia? |
| 3.4 Evento observado y calibración | Datos del evento (fecha, lluvia, origen del caudal); gráfico observado frente a simulado inicial y final; tabla de corridas con qué cambiaste y sus indicadores; calibración final elegida | ¿Qué tan bien reproduce el modelo una crecida real y qué parámetro lo explica? |
| 3.5 Síntesis | Tres frases para un técnico municipal o un agricultor; recuadro opcional con la sensibilidad (paso 6); declaración de uso de IA | ¿Qué crecida debe esperar la gente de esta cuenca y cuánto confío en ese número? |

**Referencias** en APA 7: HEC-HMS (U.S. Army Corps of Engineers, Hydrologic Engineering Center), NRCS (número de curva e hidrograma unitario), el método de Muskingum (Chow, Maidment y Mays, *Hidrología aplicada*) y la fuente del caudal observado.

### Cómo escribir el análisis: dato, comparación, por qué y límite

El análisis va **debajo de cada figura o tabla**, nunca todo junto al final. Cada párrafo tiene de 4 a 7 líneas y cuatro movimientos, en este orden:

1. **Dato:** el número con su unidad, copiado de tu tabla (no de memoria).
2. **Comparación:** con otro periodo de retorno, con el capítulo 2, con lo observado o con lo que predijiste.
3. **Por qué:** el proceso físico o el supuesto del modelo que explica el resultado. Es la parte que más pesa.
4. **Límite:** qué dato o supuesto hace incierto el número.

Los ejemplos usan la cuenca del Carrizal con **números ilustrativos**. En tu cuenca los números y la explicación serán otros: un párrafo copiado con los números cambiados se nota y se califica como Inicial.

### Apartado 3.2 · debajo del gráfico T25 frente al triangular

> ❌ **Así no:** «El caudal pico de HEC-HMS fue 860 m³/s y el del triangular 574 m³/s, como se observa en la figura. HEC-HMS es más preciso.»

> ✅ **Así sí:** «Para 25 años, HEC-HMS da un pico de 860 m³/s a las 18,5 h, un 50 % más que el triangular del capítulo 2 (574 m³/s a las 9,8 h). La diferencia no es un error: el triangular reparte la lluvia en exceso de forma uniforme durante la duración en exceso, mientras que HEC-HMS usa la tormenta de 24 h, cuyo núcleo concentra buena parte de la lluvia en pocas horas; esa lluvia intensa cae sobre un suelo que ya agotó la abstracción inicial y escurre casi toda. El pico llega más tarde porque la tormenta empieza con lluvia débil y el núcleo cae a mitad del día. Para una obra usaría el valor de HEC-HMS, por ser el más desfavorable y por respetar la forma real de la tormenta. Límite: la forma de la tormenta es un supuesto de diseño, no una tormenta medida en la cuenca.»

### Apartado 3.3 · debajo de la Tabla 3.2

> ❌ **Así no:** «A mayor periodo de retorno, mayor caudal. El caudal de 100 años es el más alto.»

> ✅ **Así sí:** «La lluvia de 100 años es solo 1,42 veces la de 10 años, pero el pico crece 2,11 veces (de 610 a 1 290 m³/s) y el coeficiente de escorrentía pasa de 0,34 a 0,46. La razón está en el número de curva: los primeros 19 mm de cada tormenta (Ia) se quedan en la cuenca sin importar el periodo de retorno, así que toda la lluvia adicional de la tormenta de 100 años cae sobre un suelo ya húmedo y una fracción mayor escurre. En la práctica, un error del 10 % en la lluvia de diseño se convierte en un error mayor en el caudal. Expresado por área, 1,07 m³/s por km²: es el número que usaría para comparar mi cuenca con la de un compañero. Límite: el CN es el de condición media (AMC II); en un año de El Niño, con el suelo saturado, el caudal sería mayor.»

### Apartado 3.3 · sobre el tránsito por el cauce

> ❌ **Así no:** «El método de Muskingum transita el caudal por el río.»

> ✅ **Así sí:** «En el tramo `R_Tramo1` (K = 4,2 h, X = 0,2), el pico de 25 años entra con 540 m³/s y sale con 495 m³/s, 2,5 horas después: el cauce atenúa el pico un 8 % porque almacena agua mientras sube la crecida y la devuelve en la recesión. El volumen que entra y el que sale son iguales; solo cambia la forma. Por eso el modelo semidistribuido da un pico menor que el agregado (860 frente a 1 040 m³/s): las subcuencas no descargan su pico al mismo tiempo y el tramo aplana lo que viene de aguas arriba. Límite: K sale de una velocidad de onda supuesta de 2 m/s, no medida.»

### Apartado 3.4 · debajo del gráfico observado frente a simulado

> ❌ **Así no:** «Se calibró el modelo y se obtuvo un NSE de 0,64, que es satisfactorio.»

> ✅ **Así sí:** «Con los parámetros de diseño, el modelo exageró el evento de marzo de 1990: pico simulado de 455 m³/s frente a 312 observados (+46 %) y volumen de 52 mm frente a 38 (+37 %), con NSE = 0,21. Como el exceso estaba en el volumen, primero bajé el CN un 8 % (`P5_calib_1`): el volumen cayó a 41 mm y el NSE subió a 0,52, pero el pico seguía llegando un día antes. Luego subí el retardo 1,5 veces (`P5_calib_2`): el pico se retrasó y se aplanó a 331 m³/s, con NSE = 0,64 y PBIAS = −9 %. Bajar más el CN (`P5_calib_3`) empeoró el NSE a 0,61, así que mi calibración final es `P5_calib_2`. Que hiciera falta bajar el CN dice que, antes de este evento, el suelo estaba más seco que la condición media. Límite: el caudal observado es diario y el pico real dentro del día fue mayor, así que ningún ajuste puede reproducirlo bien.»

### Preguntas para pensar por qué salieron así tus resultados

Responde en tu análisis al menos una pregunta de cada grupo. No necesitas copiar la pregunta: la respuesta debe notarse en el párrafo.

| Apartado | Preguntas | Por dónde buscar la respuesta |
|---|---|---|
| 3.2 | ¿Por qué el pico de HEC-HMS no coincide con el triangular? ¿Por qué el tiempo al pico es distinto? ¿Cuál de los dos usarías para diseñar una alcantarilla y cuál para un aviso de crecida? | Forma de la tormenta (24 h frente a lluvia uniforme), hidrograma unitario curvilíneo frente a triangular, Δt del cálculo |
| 3.3 | ¿Por qué el caudal crece más rápido que la lluvia? ¿Por qué C aumenta con el periodo de retorno? ¿Qué subcuenca aporta más al pico y por qué (área, CN, retardo)? ¿Cuánto atenúa el tramo? | Ia y S del CN, Global Summary por subcuenca, gráfico de lluvia y pérdidas, K y X del tramo |
| 3.4 | ¿El modelo exagera o se queda corto? ¿El error está en el volumen (CN) o en la forma y el momento (retardo)? ¿Por qué cambiar el CN mueve el volumen y cambiar el retardo no? ¿Qué decía la humedad antecedente del evento? | Error en volumen frente a error en el pico, desfase, lluvia de los 5 días previos (hoja **Datos**), origen del caudal (medido o GEOGloWS) |
| 3.5 | ¿Qué número le darías a un técnico municipal y con qué advertencia? ¿Qué dato mejorarías primero para confiar más en el modelo? | Tabla 3.2, NSE final, origen de los datos |

## 5. Señales de alerta

| Señal | Qué significa y qué hacer |
|---|---|
| HEC-HMS no corre: error de *Downstream* o de un valor faltante | Un elemento no está conectado o le falta un parámetro. Lee el mensaje de la ventana de mensajes y revisa ese elemento con la hoja Elementos |
| El pico de 100 años es menor que el de 25 años, o los tres hidrogramas son iguales | La corrida usó otro Meteorologic Model: revisa en la Simulation Run que cada una tenga su `Diseno_T…` |
| El volumen de salida (mm) es mayor que la lluvia P24 | Imposible sin flujo base: revisa el área de las subcuencas y que la lluvia esté en mm |
| El hidrograma se corta antes de bajar | La simulación termina antes de tiempo: alarga la hora final de `Control_Diseno` |
| Tu Qp de 25 años difiere más del 100 % del triangular | Revisa que CN, área y retardo sean los de la hoja Subcuencas; si lo son, la diferencia es real y se explica en 3.2 |
| En el evento no aparece la curva observada | Falta asignar **Observed Flow: Q_observado** en la unión `Salida` (pestaña *Options*) |
| Calibrando, el NSE baja | El último cambio fue en la dirección equivocada o fue demasiado grande: vuelve al anterior y prueba un cambio menor. Anótalo igual: también es evidencia |
| Los números del texto no coinciden con el Registro | Copia siempre desde el Registro, no de la pantalla ni de memoria |

## 6. Qué pasa después

- El docente devuelve el borrador con observaciones codificadas (por ejemplo, 3.4-a). Las corriges en el capítulo 3 final del Compendio hidrológico.
- En la sesión 3.4 se añaden los apartados de flujo base y el cierre del capítulo 3, con la hoja **Caudal_diario** de tu libro.
- Lo que aprendiste aquí (CN, retardo, tránsito, calibración) entra en la lección escrita de la unidad.

## 7. Reglas de forma y lista de control

- **Números:** coma decimal, espacio para los miles (1 204,7 km²), unidad en cada valor, redondeo coherente (caudal en m³/s enteros, volumen en mm enteros, C y NSE con dos decimales).
- **Figuras y tablas:** numeradas por apartado (Figura 3.4, Tabla 3.2), con un título que diga el hallazgo («Figura 3.4. El pico de 100 años duplica al de 10 años con solo 42 % más lluvia») y la fuente debajo («Fuente: elaboración propia con HEC-HMS 4.x, corrida `P4_T100`»).
- **Capturas de HEC-HMS:** recortadas a la gráfica, legibles, con ejes y unidades visibles. Una captura de toda la pantalla no cuenta como figura.
- **Una figura sin análisis debajo se cuenta como ausente.** No hace falta poner todas: van las que tu análisis usa.
- **Coherencia:** los números del texto deben coincidir con la hoja **Registro** y con las tablas pegadas en tu libro.
- **Inteligencia artificial:** puedes usarla para redactar mejor, no para inventar números ni explicaciones que no salgan de tus corridas. Declara al final del capítulo para qué la usaste.
- **Copia entre compañeros:** dos capítulos de la misma cuenca pueden tener números parecidos, pero no el mismo análisis. Párrafos iguales se califican con cero en el criterio correspondiente para ambos.

### Lista de control antes de entregar

- Corrí `P4_T10`, `P4_T25`, `P4_T100`, `P5_evento_inicial` y al menos dos calibraciones, y cada una tiene su fila llena en **Registro**.
- Pegué la Time-Series Table de cada corrida en su hoja del libro.
- Mi capítulo tiene el gráfico T25 frente al triangular, el de los tres periodos de retorno y el del evento observado frente a simulado.
- La Tabla 3.2 tiene Qp, tp, V, C, q y las razones 100/10, y la tabla del evento tiene los indicadores de cada corrida.
- Debajo de cada figura hay un párrafo con dato, comparación, por qué y límite.
- Escribí las tres frases de la síntesis y la declaración de uso de IA.
- Comprimí la carpeta completa del proyecto de HEC-HMS y la subí con el PDF y el libro.

## 8. Rúbrica del trabajo formativo (2 puntos)

Seis criterios. Cada nivel tiene un puntaje fijo: **Logrado** = 100 %, **Satisfactorio** = 75 %, **En desarrollo** = 40 %, **Inicial** = 0. La nota es la suma. Cada criterio vuelve con al menos una observación concreta. Cuando un trabajo queda entre dos niveles, se asigna el superior.

| Criterio (puntaje) | Logrado | Satisfactorio | En desarrollo | Inicial |
|---|---|---|---|---|
| 1. Corridas y evidencia en HEC-HMS (0,30) | 0,30 · Las corridas obligatorias hechas con los nombres de la guía; Registro completo; tablas pegadas en el libro; proyecto de HEC-HMS entregado; los números del capítulo coinciden con el libro | 0,22 · Todo entregado, pero falta una fila del Registro o una tabla pegada, o hay una diferencia menor entre el capítulo y el libro | 0,12 · Falta una corrida obligatoria, o falta el proyecto de HEC-HMS o el libro, o varios números no coinciden | 0 · Sin evidencia de haber corrido el modelo, o resultados de otra cuenca o de un compañero |
| 2. Modelo y tormentas de 10, 25 y 100 años (3.1 y 3.3) (0,40) | 0,40 · Esquema y tabla de parámetros con su origen; gráfico de los tres hidrogramas; Tabla 3.2 completa (Qp, tp, V, C, q, razones 100/10) con unidades; gráfico de lluvia y pérdidas de una subcuenca | 0,30 · Todo presente, pero la Tabla 3.2 está incompleta (falta C, q o las razones) o los parámetros no dicen de dónde salen | 0,16 · Solo los valores de Qp, sin tabla de síntesis ni gráfico conjunto, o falta el esquema del modelo | 0 · Apartado ausente o con números sin relación con la cuenca |
| 3. Contraste con el capítulo 2 y efecto del tránsito (3.2 y 3.3) (0,30) | 0,30 · Gráfico T25 de HEC-HMS con el triangular; diferencia en % de Qp y tp; explicación física de la diferencia; atenuación del tramo o diferencia agregado–semidistribuido cuantificada y explicada; elige qué valor usaría para diseño y por qué | 0,22 · Comparación presente y cuantificada, pero la explicación es incompleta o falta la parte del tránsito | 0,12 · Se mencionan los dos valores sin gráfico ni explicación de la diferencia | 0 · Sin contraste con el capítulo 2 |
| 4. Evento observado y calibración (3.4) (0,50) | 0,50 · Datos del evento declarados; gráfico observado frente a simulado inicial y final; al menos dos calibraciones, cambiando una cosa a la vez; tabla con qué cambió y error en pico, volumen, NSE y PBIAS; calibración final justificada; explica qué dice el ajuste sobre la cuenca o los datos | 0,37 · Procedimiento completo, pero falta un indicador o la explicación de por qué el modelo no se acerca más | 0,20 · Solo la corrida inicial y una calibración, o calibraciones cambiando varios parámetros a la vez sin registro, o sin indicadores | 0 · Sin corrida del evento |
| 5. Interpretación: por qué salen esos resultados (todo el capítulo) (0,30) | 0,30 · Cada figura y tabla tiene debajo un párrafo con dato, comparación, por qué y límite; responde al menos una pregunta guía por apartado con procesos físicos (Ia, CN, forma de la tormenta, almacenamiento en el cauce, humedad antecedente); compara con sus predicciones | 0,22 · La mayoría de las figuras con análisis completo; en algunas falta el por qué o el límite | 0,12 · El análisis describe la figura («se observa que…») sin explicar por qué, o va todo junto al final | 0 · Sin análisis propio, o párrafos copiados |
| 6. Forma y síntesis (0,20) | 0,20 · Figuras y tablas numeradas con título-hallazgo y fuente; capturas recortadas y legibles; reglas de números cumplidas; síntesis 3.5 útil para un no especialista; IA declarada; referencias en APA 7 | 0,15 · Fallas menores de forma (unidades, fuentes, títulos) o síntesis poco concreta | 0,08 · Capturas ilegibles o de pantalla completa, figuras sin numerar, o sin síntesis | 0 · Sin formato de capítulo |

**Total: 2,00 puntos.** El docente marca cada observación con un código (por ejemplo, 3.4-a) en el PDF; en el capítulo final respondes a cada código.
