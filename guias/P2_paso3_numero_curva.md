# Guía · Práctica 2, paso 3 — Número de curva y lluvia efectiva

[← Índice de guías](README.md) · Cuaderno: [`P2_paso3_numero_curva.ipynb`](../notebooks/P2_paso3_numero_curva.ipynb) ·
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/hidrologia-espam/blob/main/notebooks/P2_paso3_numero_curva.ipynb)

**Pregunta que responde:** de la lluvia de 10, 25 y 100 años, ¿cuántos milímetros escurren por la superficie de mi cuenca?
**Alimenta:** capítulo 2, apartado 2.5 (número de curva y lluvia efectiva).
**Tiempo aproximado:** 5 a 8 minutos de ejecución.

---

## 1. Antes de empezar

- El mismo `.gpkg` y la misma configuración de los pasos 1 y 2.
- Calculadora para **dos cuentas a mano**: el CN ponderado con las seis combinaciones de mayor área (bloque 6) y
  **Pe₂₅** con S, Ia y la ecuación del SCS (bloque 7).

## 2. Cómo correrlo

1. **Guardar una copia en Drive**, llenar la **celda 1** (`LAMBDA = 0,2` es el método clásico) y **Reiniciar sesión y ejecutar todo**.
2. Bloque 6: con la tabla resumida, calcula el CN de las 6 primeras filas → `CN_MANO`.
3. Bloque 7: con tu CN y la P₂₄ de 25 años, calcula S, Ia y Pe₂₅ → `PE25_MANO`.
4. Vuelve a ejecutar desde el bloque 6 y descarga el ZIP (bloque 9).

## 3. Qué obtienes en cada bloque y cómo leerlo

| Bloque | Resultado | Cómo leerlo | Va a |
|---|---|---|---|
| 2 · Lluvia de diseño | P₂₄ de 10, 25 y 100 años | **Deben ser las de tu `expediente_P2p2`** | — |
| 3 · Grupos de suelo | `P2p3_01_grupos_suelo.png` | Grupo A–B: el agua entra rápido; C–D: escurre más. La regla textura + drenaje es **de trabajo**: decláralo | 2.5 |
| 4 · Cobertura | `P2p3_02_cobertura.png` | Bosque y matorral bajan el CN; cultivos de ciclo corto, pastos y poblados lo suben | 2.5 |
| 5 · Mapa de CN | `P2p3_03_mapa_cn.png`, % del área cruzada | El área cruzada debe ser casi 100 %; si no, hay zonas sin dato | 2.5 |
| 6 · CN ponderado | CN AMC II, AMC I y AMC III; coberturas que más aportan | CN 60–70: cuenca que retiene bastante; 75–85: escurre mucho. **AMC III** es la condición de un invierno con El Niño (suelo saturado) | 2.5 |
| 7 · Lluvia efectiva | `P2p3_04_pe_vs_p.png`, S, Ia, Pe y coeficiente Pe/P para cada T | Pe/P dice qué fracción de la tormenta escurre. Sube con T: cuanto más llueve, mayor proporción escurre | 2.5 |
| 8 · Hietogramas efectivos | `P2p3_05_hietogramas_efectivos.png` | Las primeras horas se pierden enteras (Ia); el escurrimiento empieza después y se concentra en el pico | 2.5 |
| 9 · Expediente | `expediente_P2p3_…`, `hietogramas_efectivos_…`, `cn_combinaciones_…` | El CN y los hietogramas efectivos son la entrada del paso 4 y de HEC-HMS | Ficha cap. 2 |

## 4. Cómo usarlo en el capítulo 2

Guion del apartado 2.5: qué grupo de suelo domina y el límite de la regla usada; qué coberturas suben el CN y cuánto
subiría si el bosque pasara a pasto (cámbialo en la tabla y vuelve a ejecutar); qué % de la lluvia de 25 años escurre y si
coincidió tu cálculo; **cuánto cambia Pe entre AMC II y AMC III** y qué significa para diseñar en un año con El Niño.

## 5. Qué pasa después

El CN (AMC II) va al [paso 4](P2_paso4_hidrograma_triangular.md) y, por subcuenca, a la pestaña *Loss* de HEC-HMS en la Práctica 3.
El CN AMC III ayuda a explicar la amplificación del caudal con El Niño en el paso 5.
