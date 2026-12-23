# Guía · Práctica 2, cierre — Ficha de síntesis del capítulo 2 y expediente acumulado

[← Índice de guías](README.md) · Cuaderno: [`P2_ficha_capitulo2.ipynb`](../notebooks/P2_ficha_capitulo2.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_ficha_capitulo2.ipynb)

**Pregunta que responde:** ¿están completos y son coherentes entre sí los cinco pasos de la Práctica 2?
**Alimenta:** el cierre del capítulo 2 (ficha de una página) y el **expediente acumulado** (capítulos 1 + 2).
**Tiempo aproximado:** 3 minutos. No calcula nada nuevo.

---

## 1. Antes de empezar

- Los **ZIP de los pasos 1 a 5** de la Práctica 2.
- Tu `expediente_<cuenca>_<estudiante>.csv` del capítulo 1 (si no lo tienes, se arma solo el capítulo 2).
- Tres frases de síntesis para un agricultor o técnico municipal.

## 2. Cómo correrlo

1. **Guardar una copia en Drive.** En la **celda 1**: `ESTUDIANTE`, `CUENCA` y `SINTESIS` (cuánta lluvia recibe la cuenca y
   con qué variabilidad; qué crecida esperar para 25 y 100 años y en cuántas horas llega; qué parte de la lluvia sale por el
   río y qué cambia con El Niño).
2. Ejecuta y sube **todos** los ZIP (y el expediente del cap. 1) en la misma ventana.
3. Descarga el ZIP final.

## 3. Qué obtienes y cómo leerlo

| Bloque | Resultado | Cómo leerlo |
|---|---|---|
| 2 · Subir | ✅/❌ por paso | ❌ = ese paso falta: ejecútalo y sube su ZIP |
| 3 · Coherencia | Campos vacíos y cruces entre pasos | **Área del paso 1 = área del paso 4** (mismo límite); **tc del cap. 1 = tc usado en el paso 4**; **Qp a mano vs. cuaderno** (±5 %); **Pe/P de la tormenta de 25 años vs. Q/P anual**: la tormenta extrema escurre una fracción mayor que el año promedio. Cada ⚠️ indica un paso corrido con otra cuenca u otra configuración |
| 4 · Ficha | `ficha_sintesis_cap2_<cuenca>_<estudiante>.png/.pdf` | Tabla de 2.1 a 2.7 con P media por los tres métodos, P₂₄, IDF, CN I/II/III, Pe, tc/tp/tb, Qp y balance |
| — | `expediente_<cuenca>_<estudiante>.csv` | Ahora con capítulos 1 y 2. **Guárdalo**: entra a la Práctica 3 |

## 4. Cómo usarlo en el capítulo 2

La ficha va al final del capítulo 2 y las frases de `SINTESIS` son su conclusión. Los ⚠️ de coherencia que no puedas
corregir se explican en el apartado correspondiente.

## 5. Qué pasa después

El cuaderno de insumos de la Práctica 3 lee este expediente para comparar HEC-HMS con lo calculado en la Unidad II.
Sigue con la [guía de insumos de HEC-HMS](P3_insumos_hec_hms.md).
