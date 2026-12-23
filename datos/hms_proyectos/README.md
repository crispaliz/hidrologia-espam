# Proyectos de HEC-HMS de las seis cuencas (sin correr)

Un proyecto por cuenca, armado con el cuaderno de la [parte 1](../../guias/P3_insumos_hec_hms.md) para la cuenca completa que da la Práctica 1 (paso 2)
sin mover el exutorio. Trae parámetros, tormentas y evento. **No trae resultados:** las corridas las haces tú.

| Cuenca | Proyecto | Área (km²) | CN (AMC II) | tc (h) | P24 de 10 / 25 / 100 años (mm) | Pico del evento | Caudal del evento | AMC | NSE alcanzable |
|---|---|---|---|---|---|---|---|---|---|
| Ayampe | [hms_ayampe.zip](hms_ayampe.zip) | 567,0 | 71,4 | 9,6 | 56,4 / 68,4 / 86,1 | 1994-03-29 | provisto | I | 0,60 |
| Carrizal | [hms_carrizal.zip](hms_carrizal.zip) | 1 040,5 | 71,0 | 10,8 | 95,4 / 112,0 / 136,5 | 1990-03-24 | provisto | III | 0,76 |
| Chone | [hms_chone.zip](hms_chone.zip) | 1 357,0 | 76,2 | 14,1 | 88,7 / 105,8 / 130,8 | 2015-03-21 | provisto | III | 0,67 |
| Jama | [hms_jama.zip](hms_jama.zip) | 1 355,3 | 75,3 | 15,2 | 61,3 / 70,7 / 84,7 | 2012-02-16 | medido, H206 | III | 0,49 |
| Jipijapa | [hms_jipijapa.zip](hms_jipijapa.zip) | 227,0 | 74,0 | 4,6 | 82,5 / 101,7 / 130,1 | 2016-01-26 | provisto | III | 0,14 |
| Portoviejo | [hms_portoviejo.zip](hms_portoviejo.zip) | 2 107,4 | 72,2 | 23,9 | 82,5 / 98,2 / 121,3 | 2002-04-09 | provisto | III | 0,60 |

«Provisto» = GEOGloWS corregido, no medido: decláralo. «NSE alcanzable» viene de la prueba rápida del cuaderno, no de HEC-HMS.

## Cómo usarlo
1. Descarga el ZIP y **descomprímelo** en una carpeta tuya. HEC-HMS no abre proyectos dentro de un ZIP.
2. En HEC-HMS **4.14**: *File → Open* y elige `P3_<Cuenca>.hms`. Con una versión anterior puede no abrir.
3. Revisa los modelos contra `HMS_<Cuenca>.xlsx`, que está en la misma carpeta.
4. En *Compute* corre las cinco simulaciones: `P3_T25_agregado`, `P4_T10`, `P4_T25`, `P4_T100` y `P5_evento_inicial`.
5. Comprueba en el *Summary* que la lluvia total sea la P24 de la tabla. Guarda, cierra, comprime la carpeta y pasa a la
   [parte 2](../../guias/P3_analisis_resultados_hec_hms.md).

## Lo que debes saber
- **Estado:** los archivos siguen el mismo formato de un proyecto guardado por HEC-HMS 4.14 y se revisó su contenido, pero **todavía no se han abierto en
  HEC-HMS**. Si uno no abre o no corre, avisa al docente y arma el tuyo con la guía de la parte 1.
- **Flujo base y caudal observado no vienen cargados.** Si los quieres, añádelos con el paso 5 de la guía del cuaderno (hojas *Subcuencas* y *Evento*).
  La parte 2 descarga sola el caudal del evento.
- **Mapas de fondo:** están en `maps/`; añádelos con *Map Layers* si quieres ver las subcuencas.
- **Subcuenca propia:** si moviste el exutorio en la Práctica 1, tus parámetros son los de tu libro, no los de aquí.
- **Chone:** el exutorio automático cae en el estuario y la cuenca delimitada (1 357 km²) no incluye el Carrizal, que sí está en el límite oficial (2 173,9 km²).
- **Jipijapa:** con datos diarios, el evento casi no se puede ajustar (NSE alcanzable 0,14). Se evalúa el procedimiento, no el número.

Se generan con `scripts/unidad3/build_proyectos_hms.py`.
