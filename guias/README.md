# Guías prácticas de los cuadernos

Una guía por cuaderno. Cada una dice, en el mismo orden:

1. **Para qué sirve** el cuaderno y qué apartado del capítulo alimenta.
2. **Antes de empezar:** qué archivos y qué cálculos a mano necesitas.
3. **Cómo correrlo:** qué escribir en la celda de configuración y en qué orden ejecutar.
4. **Qué obtienes en cada bloque y cómo leerlo:** cada figura, tabla o número, qué buscar en él y a qué apartado va.
5. **Cómo usarlo en el capítulo:** qué figura va dónde y qué preguntas responder debajo.
6. **Señales de alerta** y **qué pasa después** (a qué cuaderno pasan tus resultados).

Léela con el cuaderno abierto al lado. Regla del curso: **mano antes que modelo**.

## Unidad I · Hidrometría → Capítulo 1

| Orden | Guía | Cuaderno | Apartados |
|---|---|---|---|
| 1 | [Delimitación, morfometría y estación](P1_paso2_delimitacion_morfometria.md) | `P1_paso2_delimitacion_morfometria` | 1.1–1.4 |
| 2 | [Curva de gasto, caudales y curva de duración](P1_paso3_curvas.md) | `P1_paso3_curvas` | 1.6 |
| 3 | [Ficha de síntesis del capítulo 1](P1_ficha_capitulo1.md) | `P1_ficha_capitulo1` | 1.5 y cierre |

## Unidad II · Precipitación y escorrentía → Capítulo 2

| Orden | Guía | Cuaderno | Apartados |
|---|---|---|---|
| 1 | [Precipitación media](P2_paso1_precipitacion_media.md) | `P2_paso1_precipitacion_media` | 2.1–2.3 |
| 2 | [Lluvia de diseño](P2_paso2_lluvia_diseno.md) | `P2_paso2_lluvia_diseno` | 2.4 |
| 3 | [Número de curva y lluvia efectiva](P2_paso3_numero_curva.md) | `P2_paso3_numero_curva` | 2.5 |
| 4 | [Caudal pico e hidrograma triangular](P2_paso4_hidrograma_triangular.md) | `P2_paso4_hidrograma_triangular` | 2.6 |
| 5 | [Balance hídrico y El Niño](P2_paso5_balance_hidrico.md) | `P2_paso5_balance_hidrico` | 2.7 |
| 6 | [Ficha de síntesis del capítulo 2](P2_ficha_capitulo2.md) | `P2_ficha_capitulo2` | Cierre |

## Unidad III · Modelación → Capítulo 3

| Orden | Guía | Cuaderno | Apartados |
|---|---|---|---|
| 1 | [Parte 1 · Insumos de HEC-HMS (sesión 3.1)](P3_insumos_hec_hms.md) | `P3_insumos_hec_hms` | 3.1 |
| 2 | [Parte 2 · Resultados: calibrar y analizar (sesiones 3.2 a 3.4)](P3_analisis_resultados_hec_hms.md) | `P3_analisis_resultados_hec_hms` | 3.2–3.7 |
| — | [Trabajo formativo de la Unidad III](formativa_U3_hec_hms.md) | Se hace en HEC-HMS | 3.1–3.5 |

## Cómo viajan los resultados entre cuadernos

```
P1 paso 2 ──► cuenca .gpkg, área, tc ─────────────┬──► todos los cuadernos de P2 y P3
P1 paso 3 ──► caudal en tu salida ────────────────┼──► P2 paso 4 y 5, P3 (evento y flujo base)
P1 cierre ──► expediente (cap. 1) ──┐              │
P2 pasos 1–5 ──► P, P24, CN, Qp ────┼──► P2 cierre ──► expediente (cap. 1 + 2) ──► P3 insumos (comparación)
P3 insumos ──► libro HMS_….xlsx ──► HEC-HMS ──► libro con resultados ──► P3 análisis ──► expediente (cap. 3)
```
