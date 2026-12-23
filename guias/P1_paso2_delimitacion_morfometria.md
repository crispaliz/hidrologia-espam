# Guía · Práctica 1, paso 2 — Delimitación, tabla morfométrica y ficha de la estación

[← Índice de guías](README.md) · Cuaderno: [`P1_paso2_delimitacion_morfometria.ipynb`](../notebooks/P1_paso2_delimitacion_morfometria.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P1_paso2_delimitacion_morfometria.ipynb)

**Pregunta que responde:** ¿cómo es mi cuenca (tamaño, forma, relieve, red de drenaje) y qué estación de lluvia la representa?
**Alimenta:** capítulo 1, apartados 1.1 (identificación), 1.2 (delimitación), 1.3 (morfometría) y 1.4 (estación pluviométrica).
**Tiempo aproximado:** 15 a 25 minutos de ejecución, más la lectura.

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| Nombre de tu cuenca oficial (`Ayampe`, `Carrizal`, `Chone`, `Jama`, `Jipijapa` o `Portoviejo`) | Asignación del curso |
| Coordenadas UTM 17S de **tu** punto de salida (exutorio) | Paso 1 (trabajo en el mapa) |
| Tus mediciones a mano: área, perímetro, longitud del cauce, cota mínima y máxima | Paso 1 (mapa impreso o QGIS) |

No necesitas descargar datos: el cuaderno los baja solo desde `datos-manabi`.

## 2. Cómo correrlo

1. Abre el cuaderno con **Open in Colab** y haz **Archivo → Guardar una copia en Drive**.
2. En la **celda 1** escribe:

   | Variable | Qué poner | Consejo |
   |---|---|---|
   | `ESTUDIANTE` | Tus apellidos y nombres | Usa el **mismo** texto en todos los cuadernos del semestre |
   | `CUENCA` | Tu cuenca oficial | Mayúscula inicial y sin tildes |
   | `EXUTORIO` | `(Este, Norte)` en metros | `None` = salida de la cuenca completa |
   | `AJUSTE_KM2` | 10 (por defecto) | Súbelo si tu punto cae en un afluente pequeño |
   | `UMBRAL_KM2` | 1,0 (por defecto) | Cambia la red de drenaje y la densidad de drenaje |
   | `MANO` | Tus cinco valores del paso 1 | Si los dejas en `None`, el bloque 10 no compara |
   | `ESTACION` | `None` | O un código INAMHI si quieres forzar otra estación |

3. Ejecuta las celdas **en orden** con `Shift + Enter`. La celda 0 instala librerías (≈ 1 min) y la 2 descarga capas.
4. Al final (bloque 13) descarga el **ZIP de resultados**. Guárdalo: lo vas a subir en la Unidad II y en la Unidad III.

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 3 · MDE de trabajo | Mapa de relieve `P2_01_mde.png` y rango de cotas | Ubica las partes altas: ahí estará la divisoria. Un rango de cotas raro (negativo, miles de metros en la costa) indica que elegiste mal la cuenca | 1.2 |
| 4 · Acondicionamiento | Número de celdas quemadas y rellenadas | Muchas celdas rellenadas = terreno plano o MDE con «diques» de vegetación. Es la razón por la que se queman los cauces | 1.2 (método) |
| 5 · Acumulación de flujo | `P2_02_acumulacion.png` | Las líneas claras son los ríos que «ve» el modelo. Deben coincidir con los ríos del mapa base | 1.2 |
| 6 · Delimitación | `P2_03_delimitacion.png`, área, perímetro, cuánto se movió el exutorio | Si el área sale **mucho** menor de lo esperado, tu exutorio cayó en un afluente: sube `AJUSTE_KM2`. Si trabajas la cuenca completa, compara con el área oficial | 1.2 |
| 7 · Red de drenaje | `P2_04_red_drenaje.png`, longitud del cauce principal, orden de Strahler | Orden alto = red ramificada, más tributarios que se juntan. La longitud y el desnivel del cauce son la base del tc | 1.3 |
| 8 · Tabla morfométrica | `tabla_morfometrica_….csv` con su columna **Lectura** | Ver la tabla de interpretación de abajo | 1.3 |
| 9 · Curva hipsométrica | `P2_05_hipsometrica.png` e integral IH | Curva convexa (IH > 0,6) = cuenca joven, mucho relieve por erosionar; cóncava (IH < 0,35) = cuenca vieja | 1.3 |
| 10 · Mano vs. modelo | Tabla de diferencias | Diferencias de 5 a 15 % son normales (escala del mapa, tamaño de celda). Más de 30 %: revisa tu medición o tu exutorio | 1.3 (discusión) |
| 11 · Estación | Ficha `P2_06_ficha_estacion_….png` y mapa `P2_07_estaciones.png` con **alertas de calidad** | Lee cada alerta: altitud distinta del MDE, serie alternativa, estación fuera de la cuenca o muy distinta de sus vecinas. Cada alerta es una limitación que debes declarar | 1.4 |
| 12 · Expediente | `expediente_P2_….csv` | No se edita. Lleva área, tc y estación a los cuadernos siguientes | Ficha del cap. 1 |

### Cómo interpretar la tabla morfométrica

| Parámetro | Valor bajo | Valor alto | Qué significa para las crecidas |
|---|---|---|---|
| **Kc** (compacidad) | ≈ 1: redonda | > 1,5: alargada | Redonda → el agua de todos los puntos llega casi a la vez → pico alto y rápido |
| **Ff** (factor de forma) | < 0,3: alargada | ≈ 1: compacta | Igual que Kc, leído al revés |
| **Re** (elongación) | < 0,7: alargada | ≈ 1: circular | Confirma lo de Kc y Ff |
| **Dd** (densidad de drenaje) | < 1 km/km²: suelos permeables o mucha vegetación | > 2,5: suelos impermeables o relieve fuerte | Alta → el agua llega rápido al cauce. **Depende del umbral**: no compares con otra cuenca sin el mismo `UMBRAL_KM2` |
| **S** (pendiente del cauce) | Plana: crecida lenta | Empinada: crecida rápida | Entra en el tc |
| **tc** (Kirpich) | Horas: cuenca pequeña o empinada | Más de 12 h: cuenca grande y plana | Es **el dato que más se reutiliza**: duración de la lluvia de diseño (U2) y retardo de HEC-HMS (U3) |
| **IH** (integral hipsométrica) | < 0,35: senil | > 0,6: joven | Cuenca joven → más erosión y arrastre de sedimentos |

## 4. Cómo usarlo en el capítulo 1

- **1.2 Delimitación:** figura `P2_03` con tu límite sobre el oficial. Di cuánto se parecen y dónde no coinciden (bloque 6 y pregunta 3 de la bitácora).
- **1.3 Morfometría:** la tabla completa más tres a cinco líneas que unan **forma + relieve + tc** en una sola idea: «mi cuenca es alargada y de pendiente media, el agua de la cabecera tarda unas X h en llegar a la salida, así que la crecida…».
- **1.4 Estación:** la ficha y un párrafo sobre si la estación representa a la cuenca (ubicación, altitud, alertas).
- **Mano antes que modelo:** la tabla del bloque 10 y la explicación de las diferencias.

Las cuatro preguntas del final del cuaderno («Para tu bitácora y la ficha») son el guion de esa redacción.

## 5. Señales de alerta y qué hacer

| Lo que ves | Causa probable | Qué hacer |
|---|---|---|
| «Falló la descarga» | Nombre de cuenca mal escrito | Mayúscula inicial y sin tildes |
| Área de pocos km² | Exutorio en un afluente | Sube `AJUSTE_KM2` o corrige las coordenadas |
| El límite se sale del oficial en una zona plana | Divisoria difusa en llanura | Normal: explícalo y compara con `QUEMAR_CAUCES = False` |
| Colab muy lento o se cae | Memoria | `FACTOR_REMUESTREO = 4` |

## 6. Qué pasa después

El `.gpkg` de tu cuenca (dentro del ZIP) es **la cuenca de trabajo de todo el semestre**: lo suben los cuadernos de la
Práctica 2 (`USAR_MI_CUENCA = True`) y el de insumos de la Práctica 3. El **tc** vuelve en el paso 4 de la Práctica 2.
Sigue con la [guía del paso 3](P1_paso3_curvas.md).
