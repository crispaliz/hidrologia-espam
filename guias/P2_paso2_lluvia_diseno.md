# Guía · Práctica 2, paso 2 — Lluvia de diseño para 10, 25 y 100 años

[← Índice de guías](README.md) · Cuaderno: [`P2_paso2_lluvia_diseno.ipynb`](../notebooks/P2_paso2_lluvia_diseno.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso2_lluvia_diseno.ipynb)

**Pregunta que responde:** ¿cuánta lluvia debe soportar una obra en mi cuenca para T = 10, 25 y 100 años, y cómo se reparte en 24 horas?
**Alimenta:** capítulo 2, apartado 2.4 (lluvia de diseño: Gumbel, IDF, hietogramas).
**Tiempo aproximado:** 5 minutos de ejecución.

---

## 1. Antes de empezar

- El mismo `.gpkg` y la misma configuración (`CUENCA`, `USAR_MI_CUENCA`, `RADIO_KM`) del paso 1.
- Calculadora para **P₁₀ a mano** con la fórmula de Gumbel (P₁₀ = x̄ + 1,305·s).

## 2. Cómo correrlo

1. **Guardar una copia en Drive**, llenar la **celda 1** y **Reiniciar sesión y ejecutar todo**; sube el `.gpkg`.
2. En el bloque 5 el cuaderno imprime **x̄** y **s** de los máximos anuales. Calcula P₁₀, escríbela en `P10_MANO` y
   vuelve a ejecutar el bloque 5.
3. Descarga el ZIP (bloque 10).

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 2 · Pesos de Thiessen | Lista de pesos | **Deben ser los del paso 1.** Si no, revisa la celda 1 | — |
| 3 · Máximos anuales | `P2p2_01_maximos_anuales.png`, mes de cada máximo, factor de reducción por área | Los máximos suelen caer de enero a abril. El factor cuenca/punto (< 1) dice cuánto menor es la lluvia media de la cuenca que la de una estación: las tormentas no cubren toda la cuenca | 2.4 |
| 4 · Weibull | T empírico de cada máximo | Con 20 años, el dato mayor tiene T ≈ 21 años: **ningún dato observado dice nada directo de 100 años** | 2.4 |
| 5 · Gumbel | `P2p2_02_gumbel.png`, α y u, comparación con tu P₁₀ | Los puntos deben seguir la recta en el papel de Gumbel. Si los mayores se despegan hacia arriba, hay eventos extraordinarios (El Niño) | 2.4 |
| 6 · KS e incertidumbre | D frente a D crítico; P₁₀₀ con ±2·S_T | **D < D crítico** → no se rechaza Gumbel. El intervalo de P₁₀₀ es la forma honesta de decir que estás extrapolando | 2.4 |
| 7 · Lluvia de 24 h | P₂₄ = 1,13 · P diaria; cambio sin El Niño y con 55 años | Muestra cuánto pesa un solo evento en la lluvia de diseño | 2.4 |
| 8 · IDF | `P2p2_03_idf.png` y ecuación I = K·Tᵐ/Dⁿ | Lee la intensidad de 1 h para T = 25. Es una desagregación aproximada (Dyck–Peschke), no medida en Manabí | 2.4 |
| 9 · Hietogramas de diseño | `P2p2_04_hietogramas_diseno.png` | Bloque mayor en la hora 12. Las 3 horas centrales concentran buena parte de la lluvia | 2.4 |
| 10 · Expediente | `expediente_P2p2_…`, `hietogramas_diseno_…`, `idf_…`, `maximos_anuales_…` | Los hietogramas son la entrada de los pasos 3 y 4 y de HEC-HMS | Ficha cap. 2 |

## 4. Cómo usarlo en el capítulo 2

Guion del apartado 2.4 (preguntas del final del cuaderno): meses y años de los máximos; si tu P₁₀ coincidió y qué dice KS;
**entre qué valores puede estar P₁₀₀** y qué valor recomendarías para una obra; intensidad de 1 h para T = 25 y el límite
de la desagregación.

## 5. Qué pasa después

Las P₂₄ y los hietogramas de 24 h pasan al [paso 3](P2_paso3_numero_curva.md) (lluvia efectiva), al paso 4 (caudal pico) y,
sin cambios, a los pluviómetros `P_T10`, `P_T25` y `P_T100` de HEC-HMS en la Práctica 3.
