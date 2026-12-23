# Guía · Práctica 1, cierre — Ficha de síntesis del capítulo 1 y expediente

[← Índice de guías](README.md) · Cuaderno: [`P1_ficha_capitulo1.ipynb`](../notebooks/P1_ficha_capitulo1.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P1_ficha_capitulo1.ipynb)

**Pregunta que responde:** ¿está completo y es coherente todo lo que medí y calculé de mi cuenca en la Unidad I?
**Alimenta:** el cierre del capítulo 1 (ficha de síntesis de una página) y el **expediente de la cuenca**, que crece capítulo a capítulo.
**Tiempo aproximado:** 3 minutos. Este cuaderno **no calcula nada nuevo**: junta y revisa.

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| ZIP del paso 2 (o `expediente_P2_….csv`) | [Guía del paso 2](P1_paso2_delimitacion_morfometria.md) |
| ZIP del paso 3 (o `expediente_P3_….csv`) | [Guía del paso 3](P1_paso3_curvas.md) |
| Tu **hoja de aforo con flotadores** del 21 de octubre | Práctica de campo en el río Carrizal |
| Los usos del agua de tu cuenca y tres frases de síntesis | Tú |

## 2. Cómo correrlo

1. **Guardar una copia en Drive.** En la **celda 1**:
   - `AFORO`: copia los valores **tal como quedaron en tu hoja** (no los rehagas): longitud del tramo, lanzamientos válidos,
     velocidad superficial, ancho, profundidad, k = 0,85, áreas y caudales mínimo, central y máximo.
   - `USOS_DEL_AGUA`: una línea (abastecimiento, riego, etc.).
   - `SINTESIS`: tres frases que entendería un agricultor de la cuenca: cómo es la cuenca, cómo responde a una lluvia intensa
     y cuánta agua hay en estiaje.
2. Ejecuta y, cuando aparezca **Elegir archivos**, sube los dos ZIP.
3. Descarga el ZIP final.

## 3. Qué obtienes y cómo leerlo

| Bloque | Resultado | Cómo leerlo |
|---|---|---|
| 2 · Subir resultados | ✅ o ❌ por cada paso | ❌ «Falta el expediente» = vuelve a correr ese paso con la versión actual del repositorio |
| 3 · Unir y revisar | Lista de **campos vacíos** y comprobaciones | Cada campo vacío es un hueco de tu capítulo: llénalo en la celda 1 o corre de nuevo el paso. Revisa también: **Kc recalculado** (debe coincidir con la tabla), **incertidumbre del aforo** (± % alrededor del caudal central), **revisión de las tres cuentas de tu hoja** (Q mínimo, central y máximo) y el **régimen** (Q90/Q50) |
| 4 · Ficha de síntesis | `ficha_sintesis_<cuenca>_<estudiante>.png` y `.pdf` | Una página con las mismas filas para todos: es la página que entra al *Compendio hidrológico de cuencas de Manabí* |
| — | `expediente_<cuenca>_<estudiante>.csv` | **El archivo más importante del semestre.** Es la entrada de la Unidad II y del proyecto integrador |

### Los avisos que debes llevar al texto

- «El caudal se llevó desde una estación de otra cuenca» → incertidumbre que se declara en 1.6.
- «La corrección de GEOGloWS no fue confiable» → la curva de duración usa solo años observados.
- Diferencia entre tu hoja de aforo y el recálculo → explica en 1.5 si usaste trapecios u otro criterio.

## 4. Cómo usarlo en el capítulo 1

- La **ficha** va al final del capítulo 1.
- El apartado **1.5 (aforo)** usa la revisión de tu hoja: caudal central, rango e incertidumbre, y por qué un aforo con
  flotadores tiene ese margen (coeficiente k, número de lanzamientos, sección irregular).
- Las tres frases de `SINTESIS` son el párrafo de cierre del capítulo.

## 5. Qué pasa después

**Guarda `expediente_<cuenca>_<estudiante>.csv`.** El cuaderno de cierre de la Unidad II le añade el capítulo 2
([guía](P2_ficha_capitulo2.md)). Sigue con la [Práctica 2, paso 1](P2_paso1_precipitacion_media.md).
