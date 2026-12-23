# Guía · Práctica 1, paso 3 — Curva de gasto, serie de caudales y curva de duración

[← Índice de guías](README.md) · Cuaderno: [`P1_paso3_curvas.ipynb`](../notebooks/P1_paso3_curvas.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P1_paso3_curvas.ipynb)

**Pregunta que responde:** ¿cuánta agua pasa por la salida de mi cuenca, cómo varía y con cuánta puedo contar en estiaje?
**Alimenta:** capítulo 1, apartado 1.6 (hidrometría: curva de gasto, serie de caudales y curva de duración).
**Tiempo aproximado:** 5 a 10 minutos de ejecución.

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| `CUENCA`, `EXUTORIO` y el **área** de tu cuenca | Paso 2 (tabla morfométrica) |
| Tu estimación a mano de **h₀** | La harás mirando la gráfica nivel–caudal del bloque 4 |
| (Opcional) un CSV propio de aforos `fecha, nivel_m, caudal_m3s` | Solo si tienes aforos propios |

## 2. Cómo correrlo

1. **Guardar una copia en Drive** y llenar la **celda 1**: `ESTUDIANTE`, `CUENCA`, `EXUTORIO` (el mismo del paso 2),
   `AREA_PASO2_KM2` y `ESTACION = None` (usa la estación de referencia de tu cuenca).
2. Ejecuta hasta el bloque 4. Mira la nube de puntos nivel–caudal, **estima h₀** (el nivel donde el caudal se haría cero),
   escríbelo en `H0_MANO` y vuelve a ejecutar desde el bloque 4.
3. Sigue hasta el final y descarga el ZIP (bloque 9).

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 3 · Estación | `P3_00_estacion.png`, días con caudal, KGE/NSE de la corrección | Si la estación **no está en tu cuenca** o la corrección «no es confiable», aparece un aviso ⚠️: cópialo como limitación | 1.6 |
| 4 · Curva de gasto | `P3_01_curva_gasto.png`, ecuación Q = a (h − h₀)ᵇ y R² | **b ≈ 1,5** → cauce ancho y rectangular; **b = 2–3** → cauce en V. Si la nube se abre en dos ramas o el R² del periodo completo es mucho menor que el de los últimos 3 años, **el cauce cambió** (socavación o sedimentación) | 1.6 |
| 5 · Serie observada | `P3_02_hidrograma_observado.png`, % de días fuera del rango de la curva | Huecos = días sin dato. Muchos días por encima del rango de la curva = los caudales altos son extrapolados y poco seguros | 1.6 |
| 6 · Modelo vs. observado | `P3_03_modelo_vs_observado.png` con KGE y NSE | KGE y NSE = 1 es perfecto; **NSE < 0** = la media observada predice mejor que el modelo. Mira si la corrección acerca la curva de GEOGloWS a la observada, sobre todo en estiaje | 1.6 |
| 7 · Caudal en tu salida | `P3_04_serie_salida.png`, razón salida/estación | Razón ≈ 1: estación en tu salida. Razón muy distinta de 1 o estación de otra cuenca: la serie tiene más incertidumbre; decláralo | 1.6 |
| 8 · Curva de duración | `P3_05_curva_duracion.png`, Q10, Q50, Q90, Q95 y Q90/Q50 | Ver tabla de abajo | 1.6 |
| 9 · Expediente | `expediente_P3_….csv`, `serie_caudal_salida_….csv` | No se edita; lo usan la ficha del cap. 1 y la Práctica 2 | Ficha cap. 1 |

### Cómo leer la curva de duración

| Indicador | Lectura práctica |
|---|---|
| **Q10** | Caudal alto: solo se supera 1 de cada 10 días |
| **Q50** | Caudal «típico». En ríos de la costa es mucho menor que el caudal medio porque pocas crecidas suben la media |
| **Q90** | Caudal con el que se puede contar 9 de cada 10 días: base para abastecimiento o riego |
| **Q95** | Referencia habitual del caudal ecológico |
| **Q90/Q50** | ≥ 0,5 regular · 0,2–0,5 estacional · < 0,2 muy estacional (el río casi se seca) |

## 4. Cómo usarlo en el capítulo 1

En el apartado **1.6** van tres figuras (curva de gasto, modelo vs. observado y curva de duración) con cinco líneas cada una.
Las preguntas del final del cuaderno son el guion:

1. Tu h₀ a mano frente al ajustado y si la curva cambió entre periodos.
2. Cuánto sesgo tenía GEOGloWS antes y después de corregir; si hay represa aguas arriba (La Esperanza, Poza Honda), qué parte de la curva no reproduce el modelo.
3. Por qué para diseñar un abastecimiento usarías Q90 o Q95 y no el caudal medio.
4. Si el río es regular o estacional, y cómo se relaciona con la forma y el relieve del paso 2.

## 5. Señales de alerta

| Lo que ves | Qué significa | Qué hacer |
|---|---|---|
| «Menos de tres años» | La curva de duración no es representativa | Decláralo; usa la de la estación |
| Estación de otra cuenca | El caudal se trasladó con el modelo | Decláralo como fuente de incertidumbre |
| «La corrección de GEOGloWS no es confiable» | Se usan solo años observados | Menciona el periodo real usado |

## 6. Qué pasa después

La serie de caudal en tu salida vuelve en la Práctica 2 (paso 4: crecidas registradas; paso 5: balance hídrico) y en la
Práctica 3 (evento de calibración y flujo base). Sigue con la [guía de la ficha del capítulo 1](P1_ficha_capitulo1.md).
