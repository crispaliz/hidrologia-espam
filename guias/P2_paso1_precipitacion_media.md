# Guía · Práctica 2, paso 1 — Precipitación media de la cuenca, 1995–2014

[← Índice de guías](README.md) · Cuaderno: [`P2_paso1_precipitacion_media.ipynb`](../notebooks/P2_paso1_precipitacion_media.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso1_precipitacion_media.ipynb)

**Pregunta que responde:** ¿cuánta lluvia cae, en promedio, sobre toda mi cuenca, cómo varía de un año a otro y cómo se reparte en el tiempo?
**Alimenta:** capítulo 2, apartados 2.1 (precipitación media), 2.2 (variabilidad y régimen) y 2.3 (tormenta mayor).
**Tiempo aproximado:** 5 minutos de ejecución.

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| `cuenca_<cuenca>_<estudiante>.gpkg` (tu cuenca de trabajo) | ZIP de la Práctica 1, paso 2 |
| Una calculadora y la tabla de estaciones del bloque 3 | Para la media aritmética a mano |

## 2. Cómo correrlo

1. **Guardar una copia en Drive.** En la **celda 1**: `ESTUDIANTE`, `CUENCA` (la oficial que contiene tu cuenca),
   `USAR_MI_CUENCA = True`, `RADIO_KM = 20` (estaciones vecinas que también cuentan), `INTERVALO_ISOYETAS = 200`.
2. **Entorno de ejecución → Reiniciar sesión y ejecutar todo.** Sube el `.gpkg` cuando lo pida.
3. Al llegar al bloque 4, calcula la **media aritmética a mano** con las estaciones marcadas `True` en *Dentro*,
   escríbela en `P_MEDIA_MANO` y vuelve a ejecutar ese bloque.
4. Descarga el ZIP (bloque 11).

> **Importante:** `CUENCA`, `USAR_MI_CUENCA` y `RADIO_KM` deben ser **iguales en los pasos 1 a 5**: así los pesos de Thiessen coinciden.

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 3 · Estaciones | `P2p1_01_estaciones.png` y tabla | ¿Cuántas estaciones hay **dentro**? ¿Qué zona queda sin estación (normalmente la cabecera)? Con 0 o 1 estación dentro, la media aritmética no representa la cuenca | 2.1 |
| 4 · Media aritmética | P media 1 y tu diferencia a mano | Todas las estaciones pesan igual: sirve solo si están repartidas parejo | 2.1 |
| 5 · Thiessen | `P2p1_02_thiessen.png`, pesos y P media 2 | Los pesos suman 1. Si las estaciones de **fuera** pesan mucho, tu cuenca depende de datos vecinos | 2.1 |
| 6 · Isoyetas | `P2p1_03_isoyetas.png` y P media 3 | Es el que mejor recoge el relieve si hay estaciones en las partes altas | 2.1 |
| 7 · Comparación | `P2p1_04_comparacion.png` y rango entre métodos | **< 10 %**: red pareja y lluvia homogénea. **> 10 %**: hay un gradiente (costa–montaña) o estaciones amontonadas; elige y justifica un método | 2.1 |
| 8 · Serie anual | `P2p1_05_serie_anual.png`, año más lluvioso y más seco, CV | Cuántas veces la media llovió en el año más lluvioso. Busca 1997–98 (El Niño) | 2.2 |
| 9 · Hietograma mensual | `P2p1_06_hietograma_mensual.png`, % de enero a mayo, meses secos | En Manabí la mayor parte cae de enero a mayo; los meses < 60 mm son estiaje | 2.2 |
| 10 · Tormenta mayor | `P2p1_07_hietograma_tormenta.png` y curva de masa | Si casi toda la lluvia cayó en 1–2 días (curva de masa empinada) y el tc es corto, la crecida es violenta | 2.3 |
| 11 · Expediente | `expediente_P2p1_….csv`, `pesos_thiessen_….csv`, `lluvia_media_diaria_….csv` | No se edita | Ficha cap. 2 |

## 4. Cómo usarlo en el capítulo 2

Las cuatro preguntas del final del cuaderno («Para tu capítulo 2») son el guion de cinco líneas debajo de cada figura:
red de estaciones, comparación de los tres métodos (¿cuál usarías y por qué?), variabilidad y El Niño, y hietogramas
relacionados con el tc del capítulo 1.

**Aviso para el texto:** las series del INAMHI 1964–2018 tienen relleno (Climatol con CHIRPS); los días rellenados no se
distinguen. Decláralo como limitación.

## 5. Qué pasa después

Los **pesos de Thiessen** se recalculan igual en los pasos 2 a 5 y en la Práctica 3. Sigue con la [guía del paso 2](P2_paso2_lluvia_diseno.md).
