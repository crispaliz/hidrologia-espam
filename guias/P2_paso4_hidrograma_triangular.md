# Guía · Práctica 2, paso 4 — Caudal pico e hidrograma triangular

[← Índice de guías](README.md) · Cuaderno: [`P2_paso4_hidrograma_triangular.ipynb`](../notebooks/P2_paso4_hidrograma_triangular.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso4_hidrograma_triangular.ipynb) ·
Hoja a mano: [`P2_paso4_hoja_hidrograma.pdf`](../hojas/P2_paso4_hoja_hidrograma.pdf)

**Pregunta que responde:** ¿qué caudal pico debe resistir una obra en la salida de mi cuenca para 10, 25 y 100 años, y en cuántas horas llega?
**Alimenta:** capítulo 2, apartado 2.6 (caudal pico e hidrograma triangular).
**Tiempo aproximado:** 1 hora con la hoja a mano; 5 minutos de ejecución.

---

## 1. Antes de empezar

| Necesitas | De dónde sale |
|---|---|
| **tc (Kirpich) en horas** | Capítulo 1, apartado 1.3 (`expediente_P2`) |
| Área, CN y P₂₄ de 10, 25 y 100 años | Expedientes de los pasos 1, 2 y 3 |
| La **hoja de cálculo** impresa y calculadora | `hojas/P2_paso4_hoja_hidrograma.pdf` |

Este paso **se resuelve a mano**; el cuaderno **revisa** tu hoja. Usa el ejemplo resuelto del inicio del cuaderno
(cuenca ficticia de 250 km²) para guiarte con las siete cuentas.

## 2. Cómo correrlo

1. **Guardar una copia en Drive**, llenar la **celda 1** (`CUENCA`, `USAR_MI_CUENCA`, `RADIO_KM` iguales a los pasos
   anteriores) y ejecutar hasta el **bloque 3**. Sube el `.gpkg`.
2. **Bloque 3 (formulario):** escribe tu **tc en horas** y, si quieres, A, CN y P₂₄ de tus expedientes. Pulsa **«Guardar datos»**.
   Copia la tabla en la sección 1 de tu hoja.
3. Resuelve la hoja con calculadora (de, tp, tb, P_de, S, Ia, Pe y Qp para cada T).
4. **Bloque 4 (formulario):** escribe tus resultados y pulsa **«Revisar mi hoja»**. Acepta hasta 5 % de diferencia y te da
   una pista donde no coincide. **Corrige de arriba abajo**: un error en tp se arrastra a Qp.
5. **Entorno de ejecución → Ejecutar las celdas posteriores** y descarga el ZIP (bloque 10).

> Si ejecutas todo de una vez, el cuaderno se detiene en el bloque 3 hasta que guardes tu tc: es normal.

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 3 · Datos de entrada | Tabla A, tc, CN, P₂₄ con ✅/⚠️ | ⚠️ = lo que copiaste no coincide con lo recalculado. Un tc enorme suele ser un tc en **minutos** | 2.6 |
| 4 · Revisión de la hoja | `hoja_P2p4_….csv`, «n de m valores coinciden» | La meta es que todo coincida. Lo que no coincide y no pudiste corregir, se explica en el capítulo | 2.6 |
| 4b · Tiempos | de, tr, tp, tb | **tp** = horas desde que empieza la lluvia efectiva hasta el pico: el tiempo de reacción para una alerta. **tb** = duración de la crecida | 2.6 |
| 5 · Caudal pico | Tabla de Qp y volumen para cada T, verificación ½·Qp·tb = Pe·A | Si el volumen del triángulo no coincide con Pe·A hay un error de unidades | 2.6 |
| 6 · Hidrogramas | `P2p4_01_hidrogramas_triangulares.png` | La figura principal del apartado | 2.6 |
| 7 · Comparación 1 | `P2p4_02_convolucion.png`: tormenta de 24 h | Con la lluvia repartida en 24 h, el pico cambia (× factor) y se desplaza. Es la idea del hidrograma unitario y lo que hará HEC-HMS | 2.6 |
| 8 · Comparación 2 | Método racional | Da otro valor porque supone que toda la cuenca aporta a la vez: **no vale** para cientos de km² | 2.6 |
| 9 · Comparación 3 | `P2p4_03_crecidas_vs_diseno.png`, Gumbel de caudales máximos con factor de Fuller | ¿Tu Qp₁₀₀ es mayor que la mayor crecida registrada (1997–98)? Si no, el método o los datos subestiman; discútelo | 2.6 |
| 10 · Expediente | `expediente_P2p4_…`, `hidrogramas_24h_…` | Si el formulario 4 quedó vacío, el expediente lo avisa | Ficha cap. 2 |

**Ejemplo de lectura (Carrizal, cuenca completa, valores del curso):** A = 1205 km², tc = 10,8 h, CN = 72,5 → Qp triangular
de 25 años ≈ 576 m³/s. Úsalo solo como orden de magnitud: tu cuenca de trabajo tiene sus propios valores.

## 4. Cómo usarlo en el capítulo 2

Guion del apartado 2.6: tu hoja escaneada y la tabla de Qp (¿coincidió? ¿dónde estuvo el error?); cuántas horas tarda el pico
y cuánto dura la crecida (alerta temprana); las tres comparaciones; y **dos supuestos del método** que no se cumplen del todo
en tu cuenca (lluvia uniforme, triángulo del SCS, CN único…).

## 5. Qué pasa después

En la Práctica 3, paso 3, HEC-HMS simula la misma tormenta de 25 años y la compara con tu triangular y con la convolución
de 24 h (hoja *Referencia_U2*). Sigue con el [paso 5](P2_paso5_balance_hidrico.md).
