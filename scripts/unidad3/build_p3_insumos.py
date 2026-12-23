"""Genera notebooks/P3_insumos_hec_hms.ipynb (Práctica 3: insumos del modelo de crecidas en HEC-HMS).

Uso:  python scripts/unidad3/build_p3_insumos.py notebooks/P3_insumos_hec_hms.ipynb
"""
import os, sys, textwrap
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unidad2"))
from common import md, code, save, GUMBEL, CNB, CAUDAL


md(r"""
# Práctica 3 · Parte 1 · Insumos para correr tu cuenca en HEC-HMS
### Hidrología (1CIA-502) · Ingeniería Ambiental · ESPAM MFL · Unidad III (modelación)
**Docente:** Ing. Cristian Paliz Acosta, MSc.

HEC-HMS no calcula parámetros: **tú se los das**. Este cuaderno prepara y ordena **todo** lo que vas a escribir en
HEC-HMS para simular las crecidas de tu cuenca de trabajo (la misma de las Unidades I y II), y lo entrega en un
libro de Excel que también es tu **registro de simulaciones**.

**La Práctica 3 tiene dos partes, cada una con su cuaderno:**

| Parte | Cuaderno | Empieza con | Termina con |
|---|---|---|---|
| **1 · Insumos** (este) | `P3_insumos_hec_hms` | Tu cuenca de la Práctica 1 | **Cinco corridas en HEC-HMS:** `P3_T25_agregado`, `P4_T10`, `P4_T25`, `P4_T100` y `P5_evento_inicial` |
| **2 · Resultados** | `P3_analisis_resultados_hec_hms` | El ZIP de la carpeta de tu proyecto de HEC-HMS | Dos calibraciones del evento, la tormenta de 25 años con el modelo calibrado, la sensibilidad y el análisis |

**Cuándo se ejecuta:** una sola vez, en la **sesión 3.1**, antes de abrir HEC-HMS. Después solo abres el libro de Excel
y sigues la **guía de HEC-HMS** del final de este cuaderno, que llega hasta la corrida inicial del evento.

**Necesitas:** el ZIP (o el `.gpkg`) del paso 2 de la Práctica 1. Opcional: el expediente del capítulo 2, para
comparar con lo que calculaste en la Unidad II.

## Los pasos de la Práctica 3, tal como están en el aula virtual
| Sesión | Paso (aula virtual) | En este cuaderno (parte 1) | En HEC-HMS | Cuaderno de resultados (parte 2) |
|---|---|---|---|---|
| 3.1 | **Paso 1.** Esquema conceptual de la cuenca (subcuencas, tramos y punto de salida) y reconocimiento de HEC-HMS | Paso 1: subcuencas, tramos y esquema | Reconocer las piezas de HEC-HMS | — |
| 3.1 | **Paso 2.** Configuración del proyecto de la cuenca con los parámetros del capítulo 2 | Paso 2: CN, Ia, retardo, tormentas y control | Proyecto, pluviómetros, modelo agregado, control | — |
| 3.2 | **Paso 3.** Simulación de la tormenta de 25 años y contraste con el hidrograma triangular del capítulo 2 | Paso 3: hidrogramas del capítulo 2 | Correr `P3_T25_agregado` | Paso 3 |
| 3.2 | **Paso 4.** Tránsito por el cauce principal en HEC-HMS y simulación de las tormentas de 10 y 100 años | Paso 4: Muskingum K, X y subtramos | Modelo semidistribuido; `P4_T10`, `P4_T100` y `P4_T25` (base del paso 6) | Paso 4 |
| 3.3 | **Paso 5.** Calibración del modelo con un evento observado o provisto, ajustando el número de curva y el tiempo de retardo | Paso 5: evento, humedad antecedente y flujo base | Parte 1: `P5_evento_inicial`. Parte 2: `P5_calib_1`, `P5_calib_2` y `P5_T25_calibrado` | Paso 5: te da los valores de cada calibración |
| 3.3 | **Paso 6.** Sensibilidad del caudal pico de 25 años al número de curva y al tiempo de retardo | Paso 6: CN ±10 % y retardo ±20 % | Parte 2: `P6_CN_menos10`, `P6_CN_mas10`, `P6_Lag_menos20`, `P6_Lag_mas20` | Paso 6 |
| 3.4 | Separación del flujo base en un hidrograma real de la cuenca y cierre del capítulo 3 | Hoja `Caudal_diario` del libro | — | Sesión 3.4 y cierre |

**Formativa de la Unidad III:** se entrega como dice su [guía](https://github.com/crispaliz/hidrologia-espam/blob/main/guias/formativa_U3_hec_hms.md). Esta práctica no la cambia.

**Proyecto de apoyo:** en [`datos/hms_proyectos`](https://github.com/crispaliz/hidrologia-espam/tree/main/datos/hms_proyectos) hay un proyecto de
HEC-HMS por cada cuenca completa, armado con este cuaderno y **sin correr**. Úsalo para comparar con el tuyo o para continuar
si no pudiste armarlo. Si trabajas una subcuenca propia, tus valores son los de tu libro, no los de ese proyecto.

Los bloques **A a D** preparan tu cuenca (librerías, configuración, datos y relieve). Después, el cuaderno sigue
el orden de los pasos 1 a 6 y termina con el libro de Excel y la guía de HEC-HMS.
""")

md(r"""
## Cómo se organiza un modelo en HEC-HMS
Un proyecto de HEC-HMS tiene **cuatro piezas**. Una simulación (*Simulation Run*) combina una de cada:

| Pieza en HEC-HMS | Qué es | Qué le das |
|---|---|---|
| **Basin Model** (modelo de cuenca) | La cuenca dibujada como elementos conectados | Subcuencas (*Subbasin*), tramos de río (*Reach*) y uniones (*Junction*), con sus parámetros |
| **Meteorologic Model** (modelo meteorológico) | Cuánta lluvia cae y cuándo | Una tormenta: el hietograma de un pluviómetro (*Precipitation Gage*) |
| **Control Specifications** (especificaciones de control) | Cuándo empieza y termina la simulación | Fecha y hora de inicio y fin, intervalo de cálculo |
| **Time-Series Data** (series de tiempo) | Los datos que usan las demás piezas | Lluvia de cada tormenta y caudal observado |

Dentro de cada subcuenca, HEC-HMS hace lo mismo que hiciste a mano en la Unidad II, pero hora a hora:

```
lluvia ──► PÉRDIDAS (número de curva) ──► lluvia efectiva ──► TRANSFORMACIÓN (hidrograma unitario SCS) ──► caudal
                                                                                                         │
                                       FLUJO BASE (recesión, solo en el evento real) ──────────────────► + │
                                                                                                         ▼
                           TRÁNSITO en el tramo (Muskingum): el hidrograma viaja por el río y se aplana ──► salida
```

> **Analogía.** Una subcuenca es un embudo: el número de curva decide cuánta agua entra al embudo y el tiempo de
> retardo, cuánto tarda en salir. El tramo es una manguera larga: el agua llega más tarde y con menos fuerza.
""")

md(r"""
## A · Instalar librerías
Solo una vez por sesión (≈ 1 minuto).
""")
code(r'''
!pip install -q pysheds
import numpy as np
if not hasattr(np, "in1d"):      # compatibilidad de pysheds con NumPy 2.x
    np.in1d = np.isin
print("✅ Librerías listas")
''')

md(r"""
## B · CONFIGURACIÓN ✍️ (única celda que editas)
- **ESTUDIANTE, CUENCA, RADIO_KM:** los mismos de las Prácticas 1 y 2.
- **CONFLUENCIAS:** cuántos afluentes grandes se separan como subcuencas propias. Con `1` el modelo tiene
  3 subcuencas (alta, afluente y baja), 1 tramo y 2 uniones: es lo recomendado. Con `2` o `3` el modelo crece.
- **AFLUENTE_MIN_PCT:** un afluente solo se separa si drena al menos este porcentaje del área de tu cuenca. Además,
  la confluencia debe quedar a más del 15 % de la longitud del cauce desde la salida, para que haya un tramo que transitar.
- **VELOCIDAD_ONDA_MS:** velocidad a la que viaja la crecida por el cauce (m/s). Da el Muskingum K del tramo.
  Es un valor fijo: en la calibración (paso 5) solo se ajustan el número de curva y el tiempo de retardo.
- **X_MUSKINGUM:** 0,2 es el valor típico de un río natural (0 = embalse, 0,5 = no se aplana nada).
- **EVENTO:** `None` elige, entre las crecidas que pasan los controles de calidad, la que mejor se puede calibrar
  («NSE alcanzable» más alto); o escribe una fecha, como `"1998-02-10"`, de la tabla de eventos candidatos del paso 5.
- **FUENTE_EVENTO:** `"auto"` prueba el caudal medido por el INAMHI (si hay estación en tu cuenca) y el de GEOGloWS.
  Con `"observado"` o `"geoglows"` fuerzas una de las dos.
- **ESTACION_Q:** estación de caudal (None = la de la Práctica 1, paso 3).
""")
code(r'''
ESTUDIANTE = "Apellidos Nombres"
CUENCA     = "Carrizal"      # Ayampe · Carrizal · Chone · Jama · Jipijapa · Portoviejo
RADIO_KM   = 20              # el mismo de la Práctica 2
PERIODO    = (1995, 2014)    # el mismo de la Práctica 2 (lluvia de diseño)
T_DISENO   = (10, 25, 100)

CONFLUENCIAS      = 1        # 0 a 3 afluentes separados como subcuencas
AFLUENTE_MIN_PCT  = 10       # % mínimo del área de tu cuenca que debe drenar un afluente para separarlo
VELOCIDAD_ONDA_MS = 2.0      # m/s, para el Muskingum K inicial
X_MUSKINGUM       = 0.2

EVENTO     = None            # None = la crecida que mejor se calibra; o "AAAA-MM-DD" de la tabla del paso 5
FUENTE_EVENTO = "auto"       # "auto" (prueba medido y GEOGloWS) · "observado" · "geoglows"
ESTACION_Q = None

# Igual que en la Práctica 1 (no cambiar salvo indicación del docente)
FACTOR_REMUESTREO = 3
QUEMAR_CAUCES = True
PROF_QUEMA = 20.0
DATOS = "https://raw.githubusercontent.com/crispaliz/datos-manabi/main"
DATOS_REPO, DATOS_TAG = "crispaliz/datos-manabi", "v1"
''')

md(r"""
## C · Tu cuenca de trabajo y los datos del curso
1. Al ejecutar, aparece un botón **Elegir archivos**: sube el **ZIP del paso 2 de la Práctica 1** (o solo el
   `cuenca_<cuenca>_<estudiante>.gpkg`). Si tienes el **expediente del capítulo 2** (`expediente_<cuenca>_<estudiante>.csv`
   o `expediente_P2p4_….csv`), súbelo en la misma ventana: se usa para comparar.
2. El cuaderno descarga el MDE de tu cuenca oficial (≈ 50 MB) y la lluvia diaria del INAMHI.
""")
code(r'''
import os, io, glob, zipfile, unicodedata, urllib.request, warnings
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import MultiPoint, LineString, Point, shape
from shapely.ops import voronoi_diagram
warnings.filterwarnings("ignore")
SLUG = unicodedata.normalize("NFKD", ESTUDIANTE).encode("ascii", "ignore").decode().replace(" ", "_")
for d in ("salidas", "entradas"): os.makedirs(d, exist_ok=True)
UNIR = lambda g: g.union_all() if hasattr(g, "union_all") else g.unary_union   # compatible con geopandas < 1.0

try:
    from google.colab import files
    print("Sube el ZIP del paso 2 de la Práctica 1 (o el .gpkg) y, si lo tienes, el expediente del capítulo 2:")
    for nombre, contenido in files.upload().items():
        open(os.path.join("entradas", nombre), "wb").write(contenido)
except ImportError:
    print("Fuera de Colab: se leen los archivos que ya estén en la carpeta 'entradas/'.")
for z in glob.glob("entradas/*.zip"):
    with zipfile.ZipFile(z) as zf:
        for n in zf.namelist():
            if n.lower().endswith(".gpkg") or os.path.basename(n).startswith("expediente_"):
                open(os.path.join("entradas", os.path.basename(n)), "wb").write(zf.read(n))
gp = sorted(glob.glob("entradas/*.gpkg"))
if not gp:
    raise SystemExit("❌ No subiste tu cuenca de trabajo: está en el ZIP del paso 2 de la Práctica 1 (cuenca_<cuenca>_<estudiante>.gpkg).")
cuenca = gpd.read_file(gp[-1], layer="cuenca").to_crs(32717)
CU = UNIR(cuenca.geometry); A_gpkg = CU.area / 1e6
print(f"✅ Cuenca de trabajo: {os.path.basename(gp[-1])} · {A_gpkg:,.1f} km²".replace(",", " "))

# MDE y cauce principal oficial (mismo release que la Práctica 1)
BASE = f"/content/insumos_{CUENCA}" if os.path.isdir("/content") else os.path.abspath(f"insumos_{CUENCA}")
R_DEM = f"{BASE}/DEM_Cuencas_Manabi/DEM_{CUENCA}_limpio.tif"; R_CAUCE = f"{BASE}/Cauces_Manabi/cauce_principal_{CUENCA}.shp"
if not os.path.exists(R_DEM):
    url = f"https://github.com/{DATOS_REPO}/releases/download/{DATOS_TAG}/insumos_{CUENCA}.zip"
    print("Descargando", url)
    try:
        urllib.request.urlretrieve(url, "insumos.zip")
        with zipfile.ZipFile("insumos.zip") as z: z.extractall(BASE)
        os.remove("insumos.zip")
    except Exception as e:
        raise SystemExit(f"❌ Falló la descarga ({e}). Revisa el nombre de la cuenca en el bloque B (configuración).")

# Lluvia diaria y pesos de Thiessen (igual que en la Práctica 2)
EST = pd.read_csv(f"{DATOS}/precipitacion/estaciones_lluvia_diaria.csv")
LL  = pd.read_csv(f"{DATOS}/precipitacion/lluvia_diaria_1964_2018.csv", parse_dates=["fecha"], index_col="fecha")
gest = gpd.GeoDataFrame(EST, geometry=gpd.points_from_xy(EST.x_utm, EST.y_utm), crs=32717)
usa = gest[gest.within(CU) | (gest.distance(CU) <= RADIO_KM * 1000)]
vor = voronoi_diagram(MultiPoint(list(usa.geometry)), envelope=CU.buffer(RADIO_KM * 2000))
pol = []
for celda in vor.geoms:
    k = usa.geometry.apply(lambda p: celda.contains(p)).values.nonzero()[0]
    if len(k): pol.append((usa.iloc[k[0]].codigo, celda.intersection(CU).area))
W = pd.DataFrame(pol, columns=["codigo", "a"]).query("a > 0").set_index("codigo").a
W = W / W.sum()
Pd_all = (LL[W.index] * W).sum(axis=1)
Pd_all[LL[W.index].isna().all(axis=1)] = np.nan          # días sin ningún dato
Pd = Pd_all.loc[f"{PERIODO[0]}-01-01":f"{PERIODO[1]}-12-31"]          # igual que la Práctica 2 (lluvia de diseño)
# Para el evento: los pesos se reparten solo entre las estaciones con dato ese día
COBERTURA = LL[W.index].notna().mul(W).sum(axis=1)
P_ev = (LL[W.index] * W).sum(axis=1) / COBERTURA.where(COBERTURA > 0)
A_km2 = A_gpkg
print(f"✅ Lluvia media diaria de la cuenca 1964–2018 · {len(W)} estaciones en Thiessen")

# Expediente del capítulo 2 (opcional)
CAP2 = None
for f in sorted(glob.glob("entradas/expediente_*.csv")):
    df = pd.read_csv(f, dtype=str).fillna("")
    if (df.capitulo == "2").any(): CAP2 = df[df.capitulo == "2"]; print("✅ Expediente del capítulo 2:", os.path.basename(f))
if CAP2 is None: print("ℹ️  Sin expediente del capítulo 2: no se hará la comparación con la Unidad II (no es obligatorio).")
''')

md(r"""
## D · Relieve y dirección de flujo (igual que en la Práctica 1)
Se repite el acondicionamiento del MDE de la Práctica 1 (quemado del cauce, relleno de depresiones y D8) para
recuperar la red de drenaje **dentro de tu cuenca**. El área debe coincidir con la de tu `.gpkg`.
""")
code(r'''
import rasterio
from rasterio import features
from rasterio.enums import Resampling
from pysheds.grid import Grid
from pysheds.sview import Raster

with rasterio.open(R_DEM) as s:
    h, w = s.height // FACTOR_REMUESTREO, s.width // FACTOR_REMUESTREO
    Z = s.read(1, out_shape=(h, w), resampling=Resampling.average, masked=True).astype("float32").filled(np.nan)
    TR = s.transform * s.transform.scale(s.width / w, s.height / h); CRS = s.crs
Z[Z <= 0] = np.nan
CELDA = abs(TR.a); A_CELDA = CELDA**2 / 1e6
EXT = (TR.c, TR.c + w * TR.a, TR.f + h * TR.e, TR.f)
cauce_of = gpd.read_file(R_CAUCE).to_crs(CRS)
QUEMA = features.rasterize([(g, 1) for g in cauce_of.geometry], out_shape=Z.shape, transform=TR, fill=0,
                           all_touched=True).astype(bool) & np.isfinite(Z)
ZQ = np.where(QUEMA, Z - PROF_QUEMA, Z) if QUEMAR_CAUCES else Z.copy()
with rasterio.open("salidas/dem_acondicionado_entrada.tif", "w", driver="GTiff", height=h, width=w, count=1,
                   dtype="float32", crs=CRS, transform=TR, nodata=-9999.0) as d:
    d.write(np.where(np.isnan(ZQ), -9999.0, ZQ), 1)
grid = Grid.from_raster("salidas/dem_acondicionado_entrada.tif")
dem = grid.read_raster("salidas/dem_acondicionado_entrada.tif")
dem_h = grid.resolve_flats(grid.fill_depressions(grid.fill_pits(dem)))
DIRMAP = (64, 128, 1, 2, 4, 8, 16, 32)
fdir = grid.flowdir(dem_h, dirmap=DIRMAP); acc = grid.accumulation(fdir, dirmap=DIRMAP)
ACC = np.asarray(acc, dtype="float64"); ACC[np.isnan(Z)] = np.nan
FD = np.asarray(fdir)
MOV = {64: (-1, 0), 128: (-1, 1), 1: (0, 1), 2: (1, 1), 4: (1, 0), 8: (1, -1), 16: (0, -1), 32: (-1, -1)}
PASO = np.zeros(FD.shape)
for k_, (dr, dc) in MOV.items(): PASO[FD == k_] = CELDA * (np.sqrt(2) if dr and dc else 1.0)
PESOS = Raster(PASO, viewfinder=fdir.viewfinder)

# Salida: la celda de mayor acumulación dentro de tu cuenca de trabajo
DENTRO = features.rasterize([(CU.buffer(CELDA), 1)], out_shape=Z.shape, transform=TR, fill=0).astype(bool)
r0, c0 = np.unravel_index(np.nanargmax(np.where(DENTRO, ACC, -1)), ACC.shape)
def xy(rc): return TR * (rc[1] + 0.5, rc[0] + 0.5)
def cuenca_de(rc):     # rc = (fila, columna)
    return np.asarray(grid.catchment(x=int(rc[1]), y=int(rc[0]), fdir=fdir, dirmap=DIRMAP, xytype="index")).astype(bool)
CM = cuenca_de((r0, c0)); A_dem = CM.sum() * A_CELDA
print(f"Salida en E {xy((r0, c0))[0]:,.0f} · N {xy((r0, c0))[1]:,.0f} · área desde el MDE {A_dem:,.1f} km² "
      f"(tu .gpkg: {A_gpkg:,.1f} km², diferencia {100 * (A_dem / A_gpkg - 1):+.1f} %)".replace(",", " "))
if abs(A_dem / A_gpkg - 1) > 0.05:
    print("⚠️  Más de 5 % de diferencia: revisa que CUENCA y la configuración del MDE sean las de la Práctica 1.")
''')

md(r"""
---
# Paso 1 · Esquema conceptual de la cuenca · Sesión 3.1
> **Aula virtual:** *Práctica 3. Paso 1: esquema conceptual de la cuenca (subcuencas, tramos y punto de salida) y reconocimiento de HEC-HMS.*

| Dónde | Qué haces |
|---|---|
| Este cuaderno | 1A subcuencas, uniones y punto de salida · 1B tramos · 1C esquema del modelo |
| HEC-HMS | Paso 1 de la guía: reconocer las piezas del programa y copiar el esquema |
| Cuaderno de resultados (parte 2) | — |
""")

md(r"""
## 1A · Subcuencas, uniones y punto de salida
Un modelo **agregado** trata toda la cuenca como un solo embudo. Un modelo **semidistribuido** la divide en
subcuencas unidas por tramos de río: así el modelo «sabe» que la lluvia de la parte alta tarda más en llegar.

El cuaderno recorre el **cauce principal** desde la salida hacia arriba, busca los **afluentes más grandes** que
llegan a él y corta la cuenca en cada confluencia:

```
     W_Alta ──►( J_Union1 )◄── W_Afluente1          W_ = subcuenca (Subbasin)
                    │                                J_ = unión (Junction)
                R_Tramo1   (Muskingum)               R_ = tramo (Reach)
                    ▼
     W_Baja ──►(  Salida  )
```
""")
code(r'''
def recorrido_mas_largo(rc_salida, mascara):
    """Celdas del recorrido de flujo más largo dentro de la máscara, de la cabecera a la salida."""
    dist = np.asarray(grid.distance_to_outlet(x=int(rc_salida[1]), y=int(rc_salida[0]), fdir=fdir, weights=PESOS,
                                              dirmap=DIRMAP, xytype="index"), float)
    dist[~mascara] = np.nan
    r, c = np.unravel_index(np.nanargmax(dist), dist.shape); camino = [(r, c)]
    while (r, c) != tuple(rc_salida) and len(camino) < Z.size:
        dr, dc = MOV[int(FD[r, c])]; r, c = r + dr, c + dc; camino.append((r, c))
    return camino, float(np.nanmax(dist))

CAMINO, L_PRINC = recorrido_mas_largo((r0, c0), CM)
EN_CAMINO = {p: i for i, p in enumerate(CAMINO)}
# Afluentes: celdas que desaguan en el cauce principal y no son parte de él
cand = []
for i, (r, c) in enumerate(CAMINO[1:], start=1):
    for k_, (dr, dc) in MOV.items():
        rr, cc = r - dr, c - dc
        if 0 <= rr < h and 0 <= cc < w and FD[rr, cc] == k_ and (rr, cc) != CAMINO[i - 1] and CM[rr, cc]:
            a = ACC[rr, cc] * A_CELDA
            if a >= AFLUENTE_MIN_PCT / 100 * A_dem: cand.append((a, i, (rr, cc)))
cand.sort(reverse=True)
# Distancia por el cauce desde cada celda del cauce principal hasta la salida
D_SAL = np.r_[np.cumsum([PASO[p] for p in CAMINO[:-1]][::-1])[::-1], 0.0]
def sirve(i, elegidos, f):
    """La confluencia deja un tramo y una subcuenca baja razonables, y no queda pegada a otra."""
    lejos_salida = D_SAL[i] >= f * L_PRINC                                # tramo de al menos f·L hasta la salida
    arriba = ACC[CAMINO[i - 1]] * A_CELDA >= f * A_dem                     # cuenca alta de al menos f·A
    separada = all(abs(D_SAL[i] - D_SAL[j]) >= f * L_PRINC for _, j, _ in elegidos)
    return lejos_salida and arriba and separada
ELEGIDOS = []
for f in (0.15, 0.05):                                                    # si no alcanza, se relaja el criterio
    for a, i, rc in cand:
        if len(ELEGIDOS) < CONFLUENCIAS and all(i != j for _, j, _ in ELEGIDOS) and sirve(i, ELEGIDOS, f):
            ELEGIDOS.append((a, i, rc))
ELEGIDOS.sort(key=lambda e: e[1])                       # de aguas arriba hacia aguas abajo
NC = len(ELEGIDOS)
if NC < CONFLUENCIAS:
    print(f"⚠️  Solo se encontraron {NC} afluentes que drenan ≥ {AFLUENTE_MIN_PCT} % de la cuenca. Baja AFLUENTE_MIN_PCT si necesitas más.")

# Etiquetas de cada celda: de aguas abajo hacia aguas arriba, la subcuenca de más arriba sobrescribe
LAB = np.full(Z.shape, "", dtype=object); LAB[CM] = "W_Baja" if NC else "W_Cuenca"
SAL_SUB = {("W_Baja" if NC else "W_Cuenca"): (r0, c0)}
for k in range(NC, 0, -1):
    a, i, rc_t = ELEGIDOS[k - 1]
    nombre_arriba = "W_Alta" if k == 1 else f"W_Intermedia{k - 1}"
    LAB[cuenca_de(CAMINO[i - 1])] = nombre_arriba; SAL_SUB[nombre_arriba] = CAMINO[i - 1]
    LAB[cuenca_de(rc_t)] = f"W_Afluente{k}"; SAL_SUB[f"W_Afluente{k}"] = rc_t
LAB[~CM] = ""
UNIONES = [(f"J_Union{k}", CAMINO[ELEGIDOS[k - 1][1]]) for k in range(1, NC + 1)] + [("Salida", (r0, c0))]

# Topología (quién descarga en quién), en el formato de HEC-HMS
ABAJO = {}
for k in range(1, NC + 1):
    ABAJO["W_Alta" if k == 1 else f"W_Intermedia{k - 1}"] = f"J_Union{k}"
    ABAJO[f"W_Afluente{k}"] = f"J_Union{k}"
    ABAJO[f"J_Union{k}"] = f"R_Tramo{k}"
    ABAJO[f"R_Tramo{k}"] = f"J_Union{k + 1}" if k < NC else "Salida"
ABAJO["W_Baja" if NC else "W_Cuenca"] = "Salida"
ABAJO["Salida"] = ""

# Polígonos de las subcuencas
codigos = {n: i + 1 for i, n in enumerate(sorted(set(LAB[CM])))}
ras = np.zeros(Z.shape, "int32")
for n, i in codigos.items(): ras[LAB == n] = i
geoms = []
for g, v in features.shapes(ras, mask=ras > 0, transform=TR):
    geoms.append((int(v), shape(g)))
SUBC = gpd.GeoDataFrame([(n, UNIR(gpd.GeoSeries([g for v, g in geoms if v == i])).simplify(CELDA)) for n, i in codigos.items()],
                        columns=["nombre", "geometry"], crs=CRS)
SUBC["area_km2"] = [(LAB == n).sum() * A_CELDA for n in SUBC.nombre]
orden_sub = (["W_Alta"] if NC else []) + [f"W_Afluente{k}" for k in range(1, NC + 1)] + [f"W_Intermedia{k}" for k in range(1, NC)] + ["W_Baja" if NC else "W_Cuenca"]
SUBC = SUBC.set_index("nombre").loc[orden_sub].reset_index()

# Tramos: cauce principal entre uniones
TRAMOS = []
for k in range(1, NC + 1):
    i0 = ELEGIDOS[k - 1][1]; i1 = ELEGIDOS[k][1] if k < NC else len(CAMINO) - 1
    celdas = CAMINO[i0:i1 + 1]
    TRAMOS.append((f"R_Tramo{k}", celdas, LineString([xy(p) for p in celdas])))
UNI = gpd.GeoDataFrame([(n, Point(xy(rc))) for n, rc in UNIONES], columns=["nombre", "geometry"], crs=CRS)
TRA = gpd.GeoDataFrame([(n, g) for n, _, g in TRAMOS], columns=["nombre", "geometry"], crs=CRS)
CAUCE = gpd.GeoDataFrame([("cauce principal", LineString([xy(p) for p in CAMINO]))], columns=["nombre", "geometry"], crs=CRS)

COLORES = dict(zip(SUBC.nombre, ["#8FB9A8", "#F4C095", "#B5A8D5", "#F2A7A7", "#A8C8E8", "#E8D8A8", "#C8E8A8"]))
def sombreado(a, az=315, alt=45):
    gy, gx = np.gradient(a, CELDA); pend = np.pi / 2 - np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
    azr, altr = np.radians(360 - az + 90), np.radians(alt)
    return np.sin(altr) * np.sin(pend) + np.cos(altr) * np.cos(pend) * np.cos(azr - asp)
fig, ax = plt.subplots(figsize=(9, 8))
ax.imshow(sombreado(np.where(CM, Z, np.nan)), extent=EXT, cmap="gray", alpha=0.55)
for _, s in SUBC.iterrows():
    gpd.GeoSeries([s.geometry], crs=CRS).plot(ax=ax, color=COLORES[s.nombre], alpha=0.55, edgecolor="k", lw=0.8)
    p = s.geometry.representative_point()
    ax.text(p.x, p.y, f"{s.nombre}\n{s.area_km2:.0f} km²", ha="center", va="center", fontsize=9, fontweight="bold")
CAUCE.plot(ax=ax, color="#1F6F8B", lw=1, ls=":")
TRA.plot(ax=ax, color="#0B3C5D", lw=3)
for _, t in TRA.iterrows():
    p = t.geometry.interpolate(0.5, normalized=True); ax.text(p.x, p.y, "  " + t.nombre, color="#0B3C5D", fontsize=9, fontweight="bold")
UNI.plot(ax=ax, color="crimson", markersize=70, edgecolor="k", zorder=5)
for _, u in UNI.iterrows(): ax.annotate(u.nombre, (u.geometry.x, u.geometry.y), xytext=(6, -12), textcoords="offset points", color="crimson", fontsize=9, fontweight="bold")
b = SUBC.total_bounds; ax.set_xlim(b[0] - 2000, b[2] + 2000); ax.set_ylim(b[1] - 2000, b[3] + 2000)
ax.set_title(f"Subcuencas, tramos y uniones del modelo · {CUENCA}", fontweight="bold")
ax.set_xlabel("Este (m) · UTM 17S"); ax.set_ylabel("Norte (m)"); ax.ticklabel_format(style="plain")
plt.tight_layout(); plt.savefig("salidas/P3_01_subcuencas.png", dpi=150); plt.show()
display(SUBC[["nombre", "area_km2"]].assign(pct=lambda d: 100 * d.area_km2 / d.area_km2.sum()).round(1)
        .rename(columns={"nombre": "Subcuenca", "area_km2": "Área (km²)", "pct": "% de la cuenca"}))
''')

md(r"""
## 1B · Tramos del cauce principal
Un tramo (*Reach*) es el pedazo del cauce principal que va de una unión a la siguiente. Aquí se mide su **longitud**
y su **pendiente**. También se calcula su **K inicial de Muskingum** ($K = L/v$, con $v$ = `VELOCIDAD_ONDA_MS`):
el método se explica en el paso 4, que es donde lo usarás.
""")

code(r'''
filas = []
for n, celdas, g in TRAMOS:
    L = sum(PASO[p] for p in celdas[:-1]); z0, z1 = float(Z[celdas[0]]), float(Z[celdas[-1]])
    filas.append((n, ABAJO[n], L / 1000, z0, z1, max((z0 - z1) / L, 1e-4), L / VELOCIDAD_ONDA_MS / 3600, X_MUSKINGUM))
TRAM = pd.DataFrame(filas, columns=["Tramo", "Aguas abajo", "L (km)", "Cota inicio (m)", "Cota fin (m)", "S (m/m)", "Muskingum K (h)", "Muskingum X"])
if len(TRAM): display(TRAM.round({"L (km)": 2, "Cota inicio (m)": 0, "Cota fin (m)": 0, "S (m/m)": 4, "Muskingum K (h)": 2}))
else: print("⚠️  El modelo no tiene tramos (CONFLUENCIAS = 0): no podrás hacer el paso 4. Pon CONFLUENCIAS = 1.")
''')

md(r"""
## 1C · Esquema del modelo (producto del paso 1)
Este es el dibujo que vas a reproducir en HEC-HMS. Cópialo también a mano en tu cuaderno: **cada flecha es un
«Downstream»** que tendrás que elegir en el editor de cada elemento. El CN y el retardo de cada subcuenca se
calculan en el paso 2.
""")
code(r'''
from matplotlib.patches import FancyBboxPatch, Circle
POS = {}; yj = 0
nodos_j = [n for n, _ in UNIONES]
for idx, j in enumerate(nodos_j):                      # uniones en una columna, de arriba (aguas arriba) a abajo
    POS[j] = (0, -idx * 3)
for n in SUBC.nombre:
    j = ABAJO[n]; x0, y0 = POS[j]
    lado = -1 if (n.startswith("W_Alta") or n.startswith("W_Intermedia") or n in ("W_Baja", "W_Cuenca")) else 1
    POS[n] = (lado * 3.2, y0 + (0.9 if n.startswith("W_Alta") or n.startswith("W_Intermedia") else 0))
fig, ax = plt.subplots(figsize=(8.5, 2.6 + 2.4 * len(nodos_j)))
for k, (n, _, _) in enumerate(TRAMOS):
    (xa, ya), (xb, yb) = POS[f"J_Union{k + 1}"], POS[ABAJO[n]]
    ax.annotate("", (xb, yb + 0.35), (xa, ya - 0.35), arrowprops=dict(arrowstyle="-|>", lw=3, color="#0B3C5D"))
    r_ = TRAM.set_index("Tramo").loc[n]
    ax.text(xa + 0.25, (ya + yb) / 2, f"{n}\nL = {r_['L (km)']:.1f} km · S = {r_['S (m/m)']:.4f} m/m", fontsize=9, va="center", color="#0B3C5D")
for n in SUBC.nombre:
    (x, y), (xj, yj) = POS[n], POS[ABAJO[n]]
    r_ = SUBC.set_index("nombre").loc[n]
    ax.add_patch(FancyBboxPatch((x - 1.35, y - 0.55), 2.7, 1.1, boxstyle="round,pad=0.05", fc=COLORES[n], ec="k"))
    ax.text(x, y, f"{n}\n{r_['area_km2']:.0f} km²", ha="center", va="center", fontsize=9)
    ax.annotate("", (xj + (0.4 if x > xj else -0.4), yj), (x + (-1.4 if x > xj else 1.4), y), arrowprops=dict(arrowstyle="-|>", lw=1.5))
for j in nodos_j:
    x, y = POS[j]; ax.add_patch(Circle((x, y), 0.38, fc="crimson" if j != "Salida" else "#12263A", ec="k", zorder=3))
    ax.text(x, y - 0.65, j, ha="center", va="top", fontsize=9, fontweight="bold")
ax.set_xlim(-5, 6.5); ax.set_ylim(-3 * (len(nodos_j) - 1) - 1.6, 2.0); ax.set_aspect("equal"); ax.axis("off")
ax.set_title(f"Esquema del modelo en HEC-HMS · {CUENCA} · {len(SUBC)} subcuencas, {len(TRAMOS)} tramo(s)", fontweight="bold")
plt.tight_layout(); plt.savefig("salidas/P3_02_esquema_modelo.png", dpi=150); plt.show()
ELEM = pd.DataFrame([("Subbasin", n, ABAJO[n]) for n in SUBC.nombre] + [("Reach", n, ABAJO[n]) for n, _, _ in TRAMOS]
                    + [("Junction", n, ABAJO[n]) for n in nodos_j], columns=["Tipo en HEC-HMS", "Nombre", "Downstream (aguas abajo)"])
ELEM
''')

md(r"""
---
# Paso 2 · Configuración del proyecto con los parámetros del capítulo 2 · Sesión 3.1
> **Aula virtual:** *Práctica 3. Paso 2: configuración del proyecto de la cuenca con los parámetros del capítulo 2.*

| Dónde | Qué haces |
|---|---|
| Este cuaderno | 2A área, CN, Ia y retardo de cada subcuenca · 2B tormentas de diseño · 2C control e intervalo de cálculo |
| HEC-HMS | Paso 2 de la guía: proyecto, pluviómetros, modelo agregado, modelos meteorológicos y control |
| Cuaderno de resultados (parte 2) | — |
""")

md(r"""
## 2A · Parámetros de las subcuencas (los métodos del capítulo 2)
Para cada subcuenca, con los **mismos métodos de la Unidad II**:

| Parámetro de HEC-HMS | Cómo se obtiene |
|---|---|
| *Area* (km²) | Celdas de la subcuenca en el MDE |
| *Curve Number* | CN ponderado por área con suelos y cobertura (igual que el paso 3 de la Práctica 2), AMC II |
| *Initial Abstraction* (mm) | $I_a = 0{,}2\,S$, con $S = 25\,400/CN - 254$ |
| *Impervious* (%) | 0: las zonas urbanas ya están en el CN |
| *Lag Time* (min) | $t_{lag} = 0{,}6\,t_c$, con $t_c$ de Kirpich sobre el recorrido más largo **de esa subcuenca** |

**Ejemplo a mano.** Subcuenca con recorrido de 25 km que baja de 400 a 60 m: S = 340/25 000 = 0,0136 m/m.
Kirpich: tc = 0,0195 · 25 000^0,77 · 0,0136^−0,385 = 0,0195 · 2 437 · 5,23 ≈ 249 min. Retardo: 0,6 · 249 ≈ **149 min**.
""")
code(CNB.replace("print(f\"CN ponderado (AMC II) = {CN2:.1f} · AMC III = {CN3:.1f}\")", "") + r'''
X["area"] = X.area
def kirpich_min(L_m, S): return 0.0195 * L_m**0.77 * max(S, 1e-4) ** -0.385
filas = []
for n in SUBC.nombre:
    mask = LAB == n
    camino, L = recorrido_mas_largo(SAL_SUB[n], mask)
    z0, z1 = float(Z[camino[0]]), float(Z[camino[-1]]); S = max((z0 - z1) / L, 1e-4)
    tc = kirpich_min(L, S)
    poly = SUBC.set_index("nombre").loc[n, "geometry"]
    xi = gpd.overlay(X[["CN", "geometry"]], gpd.GeoDataFrame(geometry=[poly], crs=CRS), how="intersection")
    cn = float(np.average(xi.CN, weights=xi.area)) if len(xi) else CN2
    s_ = 25400 / cn - 254
    filas.append((n, SUBC.set_index("nombre").loc[n, "area_km2"], ABAJO[n], cn, 0.2 * s_, 0.0, L / 1000, z0, z1, S, tc, 0.6 * tc))
SUB = pd.DataFrame(filas, columns=["Subcuenca", "Área (km²)", "Aguas abajo", "CN", "Ia (mm)", "Impermeable (%)",
                                   "L recorrido (km)", "Cota cabecera (m)", "Cota salida (m)", "S (m/m)", "tc (min)", "Lag (min)"])
# Modelo agregado: toda la cuenca, para el paso 3
caminoT, LT = recorrido_mas_largo((r0, c0), CM)
ST = max((float(Z[caminoT[0]]) - float(Z[caminoT[-1]])) / LT, 1e-4); TC_MIN = kirpich_min(LT, ST)
CN_AG = float(np.average(SUB.CN, weights=SUB["Área (km²)"]))
AGR = pd.DataFrame([("W_Cuenca", A_dem, "Salida", CN_AG, 0.2 * (25400 / CN_AG - 254), 0.0, LT / 1000,
                     float(Z[caminoT[0]]), float(Z[caminoT[-1]]), ST, TC_MIN, 0.6 * TC_MIN)], columns=SUB.columns)
TC_H = TC_MIN / 60
print("MODELO SEMIDISTRIBUIDO (pasos 4 a 6)")
display(SUB.round({"Área (km²)": 1, "CN": 1, "Ia (mm)": 1, "L recorrido (km)": 2, "Cota cabecera (m)": 0, "Cota salida (m)": 0, "S (m/m)": 4, "tc (min)": 0, "Lag (min)": 0}))
print("MODELO AGREGADO (pasos 2 y 3): toda la cuenca como una sola subcuenca")
display(AGR.round({"Área (km²)": 1, "CN": 1, "Ia (mm)": 1, "L recorrido (km)": 2, "Cota cabecera (m)": 0, "Cota salida (m)": 0, "S (m/m)": 4, "tc (min)": 0, "Lag (min)": 0}))
print(f"tc de la cuenca completa = {TC_H:.2f} h · CN ponderado = {CN_AG:.1f} (AMC II) · área = {A_dem:.1f} km²")
''')

md(r"""
## 2B · Tormentas de diseño de 24 horas (se usan en los pasos 3, 4 y 6)
Las mismas de la Práctica 2: Gumbel sobre las máximas diarias de la lluvia media de la cuenca (1995–2014),
factor 1,13 para pasar de lluvia diaria a 24 h, curva de Dyck–Peschke y **bloques alternos** de 1 hora
(el bloque más intenso en la hora 12). En HEC-HMS cada tormenta es un **pluviómetro** (*Precipitation Gage*)
con 24 valores de lluvia **incremental** en mm.
""")
code(GUMBEL + r'''
HIET = pd.DataFrame({f"T{T}": hietograma(T).values for T in T_DISENO}, index=pd.Index(range(1, 25), name="hora"))
HIET.insert(0, "Hora (fin del intervalo)", [f"{hh:02d}:00" for hh in range(1, 25)])
fig, axs = plt.subplots(1, len(T_DISENO), figsize=(13, 3.6), sharey=True)
for ax, T in zip(axs, T_DISENO):
    ax.bar(HIET.index - 0.5, HIET[f"T{T}"], width=1, color="#1F6F8B", edgecolor="w")
    ax.set_title(f"T = {T} años · P24 = {HIET[f'T{T}'].sum():.0f} mm", fontsize=10); ax.set_xlabel("Hora"); ax.grid(axis="y", alpha=0.3)
axs[0].set_ylabel("Lluvia en la hora (mm)")
fig.suptitle(f"Hietogramas de diseño (bloques alternos, 1 h) · {CUENCA}", fontweight="bold")
plt.tight_layout(); plt.savefig("salidas/P3_03_hietogramas_diseno.png", dpi=150); plt.show()
# Opcional: tabla lluvia–duración para el método «Frequency Storm» de HEC-HMS
DUR = [("5 min", 5 / 60), ("15 min", 0.25), ("1 hr", 1), ("2 hr", 2), ("3 hr", 3), ("6 hr", 6), ("12 hr", 12), ("1 day", 24)]
FREQ = pd.DataFrame({"Duración": [d for d, _ in DUR], **{f"T{T} (mm)": [float(P_D(x, T)) for _, x in DUR] for T in T_DISENO}})
HIET.round(2)
''')

md(r"""
## 2C · Especificaciones de control e intervalo de cálculo
- **Intervalo de cálculo Δt:** el hidrograma unitario SCS necesita $\Delta t \le 0{,}29\,t_{lag}$ (manual técnico de
  HEC-HMS). Se usa el mayor intervalo de HEC-HMS que cumple con la subcuenca más rápida.
- **Muskingum:** con n subtramos, cada uno con $K/n$, se debe cumplir $2\,(K/n)\,X \le \Delta t \le 2\,(K/n)(1 - X)$.
- **Duración:** la tormenta dura 24 h; la simulación sigue hasta que la crecida pasa por la salida.
""")
code(r'''
INTERVALOS = [60, 30, 20, 15, 10, 6, 5, 4, 3, 2, 1]                 # minutos que acepta HEC-HMS
lag_min = min(SUB["Lag (min)"].min(), AGR["Lag (min)"].iloc[0])
def subtramos(K_h, dt_min):
    n = max(1, int(round(K_h * 60 / dt_min))); Ks = K_h * 60 / n
    return n, (2 * Ks * X_MUSKINGUM <= dt_min <= 2 * Ks * (1 - X_MUSKINGUM))
DT = next((d for d in INTERVALOS if d <= 0.29 * lag_min and all(subtramos(K, d)[1] for K in TRAM["Muskingum K (h)"])), 1)
TRAM["Subtramos"] = [subtramos(K, DT)[0] for K in TRAM["Muskingum K (h)"]]
TRAM["Estable con Δt"] = ["sí" if subtramos(K, DT)[1] else "no: usa Lag o sube K" for K in TRAM["Muskingum K (h)"]]
H_FIN = 24 + 5 * max(SUB["Lag (min)"].max(), AGR["Lag (min)"].iloc[0]) / 60 + TRAM["Muskingum K (h)"].sum()
DIAS = max(2, int(np.ceil(H_FIN / 24)))
INICIO = pd.Timestamp("2026-01-01 00:00")
MESES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
hms = lambda t: f"{t.day:02d}{MESES_EN[t.month - 1]}{t.year}"          # formato de fecha de HEC-HMS
CONTROL = [("Control_Diseno", hms(INICIO), "00:00", hms(INICIO + pd.Timedelta(days=DIAS)), "00:00", f"{DT} Minutes" if DT < 60 else "1 Hour",
            "Tormentas de diseño T10, T25 y T100 (pasos 3, 4 y 6)")]
print(f"Retardo más corto: {lag_min:.0f} min → Δt = {DT} min (≤ 0,29 · {lag_min:.0f} = {0.29 * lag_min:.0f} min)")
print(f"Simulación de diseño: {DIAS} días, desde el {hms(INICIO)} 00:00 (la fecha es ficticia: solo importa la duración)")
if len(TRAM): display(TRAM[["Tramo", "Muskingum K (h)", "Muskingum X", "Subtramos", "Estable con Δt"]].round(2))
''')

md(r"""
---
# Paso 3 · Tormenta de 25 años frente al hidrograma triangular del capítulo 2 · Sesión 3.2
> **Aula virtual:** *Práctica 3. Paso 3: simulación de la tormenta de 25 años y contraste con el hidrograma triangular del capítulo 2.*

| Dónde | Qué haces |
|---|---|
| Este cuaderno | 3A recalcula tu triangular y tu tormenta de 24 h del capítulo 2 (hoja Referencia_U2) |
| HEC-HMS | Paso 3 de la guía: correr `P3_T25_agregado` y pegar la tabla |
| Cuaderno de resultados (parte 2) | Paso 3: la figura de los tres hidrogramas |
""")

md(r"""
## 3A · Hidrogramas de referencia del capítulo 2
Con el área, el CN y el tc de la cuenca completa se recalculan los dos hidrogramas de la Práctica 2, paso 4:
el **triangular a mano** (un bloque de lluvia de duración $d_e = 2\sqrt{t_c}$) y el de la **tormenta de 24 h** por
convolución con un hidrograma unitario triangular de 1 h. En el paso 3 los comparas con el de HEC-HMS.
""")
code(r'''
de = 2 * np.sqrt(TC_H); tr = 0.6 * TC_H; tp = de / 2 + tr; tb = 2.67 * tp
S_ = 25400 / CN_AG - 254
def Pe(P, CN, lam=0.2):
    S = 25400 / CN - 254; Ia = lam * S; P = np.asarray(P, float)
    return np.where(P > Ia, (P - Ia) ** 2 / (P - Ia + S), 0.0)
REFS = []; CONV = {}
tp1 = 0.5 + tr; tb1 = 2.67 * tp1; qp1 = 0.208 * A_dem / tp1
HU = np.interp(np.arange(0, np.ceil(tb1) + 1), [0, tp1, tb1], [0, qp1, 0])
for T in T_DISENO:
    pe = float(Pe(P_D(de, T), CN_AG)); qp = 0.208 * A_dem * pe / tp
    pe_h = np.diff(np.r_[0, Pe(hietograma(T).cumsum().values, CN_AG)]); CONV[T] = np.convolve(pe_h, HU)
    REFS.append((T, PT24(T), pe, qp, tp, CONV[T].max(), float(np.argmax(CONV[T]))))
REF_U2 = pd.DataFrame(REFS, columns=["T (años)", "P24 (mm)", "Pe triangular (mm)", "Qp triangular (m³/s)", "tp triangular (h)",
                                  "Qp tormenta 24 h (m³/s)", "Hora del pico 24 h"])
display(REF_U2.round(1))
HREF = pd.DataFrame({f"Q24h_T{T} (m³/s)": CONV[T] for T in T_DISENO}); HREF.index.name = "hora"
for T in T_DISENO:
    q = REF_U2.set_index("T (años)").loc[T, "Qp triangular (m³/s)"]; t0 = 12 - de / 2
    HREF[f"Qtri_T{T} (m³/s)"] = np.interp(HREF.index, [t0, t0 + tp, t0 + tb], [0, q, 0], left=0, right=0)
if CAP2 is not None:
    def v2(txt):
        m = CAP2[CAP2.campo.str.contains(txt, regex=False)]
        try: return float(str(m.valor.iloc[0]).replace(",", ".")) if len(m) else np.nan
        except ValueError: return np.nan
    COMP = pd.DataFrame([("Área (km²)", v2("Área A"), A_dem), ("CN (AMC II)", v2("CN (AMC II)"), CN_AG),
                         ("tc (h)", v2("Tiempo de concentración tc"), TC_H), ("Qp triangular T=25 (m³/s)", v2("Qp triangular T=25"),
                          REF_U2.set_index("T (años)").loc[25, "Qp triangular (m³/s)"] if 25 in T_DISENO else np.nan)],
                        columns=["Dato", "Capítulo 2", "Este cuaderno"])
    COMP["Diferencia (%)"] = 100 * (COMP["Este cuaderno"] / COMP["Capítulo 2"] - 1)
    print("Comparación con tu capítulo 2 (deben parecerse; si difieren más de 10 %, explica por qué):"); display(COMP.round(2))
''')

md(r"""
---
# Paso 4 · Tránsito por el cauce principal y tormentas de 10 y 100 años · Sesión 3.2
> **Aula virtual:** *Práctica 3. Paso 4: tránsito por el cauce principal en HEC-HMS y simulación de las tormentas de 10 y 100 años.*

| Dónde | Qué haces |
|---|---|
| Este cuaderno | 4A Muskingum: K, X y subtramos de cada tramo (hoja Tramos) |
| HEC-HMS | Paso 4 de la guía: modelo semidistribuido; `P4_T10`, `P4_T25`, `P4_T100` y `P4_tramo_T25` |
| Cuaderno de resultados (parte 2) | Paso 4: hidrogramas de diseño y atenuación en el tramo |
""")

md(r"""
## 4A · Muskingum: K, X y subtramos
El método de **Muskingum** guarda agua en el tramo como un embalse alargado:

- **K (h):** tiempo que tarda la crecida en recorrer el tramo. Valor inicial: $K = L / v$, con $v$ = `VELOCIDAD_ONDA_MS`.
- **X:** cuánto pesa el caudal de entrada frente al de salida (0,2 en ríos naturales).
- **Subtramos:** HEC-HMS divide el tramo para que cada parte se recorra en un intervalo de cálculo
  (n ≈ K/Δt). Se fijó en el paso 2 (bloque 2C), junto con Δt, para que el cálculo sea estable.

**Ejemplo a mano (subtramos).** Tramo de 18 km con v = 2 m/s: K = 18 000 / 2 / 3 600 = **2,5 h**. Con Δt = 30 min:
n = 2,5 / 0,5 = **5 subtramos**.

**Tránsito corto resuelto a mano (sesión 3.2).** La salida del tramo en cada intervalo es
$O_t = C_0\,I_t + C_1\,I_{t-1} + C_2\,O_{t-1}$, con

$$C_0 = \frac{\Delta t - 2KX}{2K(1-X) + \Delta t}, \qquad C_1 = \frac{\Delta t + 2KX}{2K(1-X) + \Delta t}, \qquad C_2 = \frac{2K(1-X) - \Delta t}{2K(1-X) + \Delta t}$$

Con K = 2,5 h, X = 0,2 y Δt = 1 h (un solo tramo): denominador = 2 · 2,5 · 0,8 + 1 = 5; C0 = (1 − 1)/5 = **0**,
C1 = (1 + 1)/5 = **0,4**, C2 = (4 − 1)/5 = **0,6** (suman 1). Se cumple 2KX = 1 h ≤ Δt = 1 h ≤ 2K(1 − X) = 4 h.

| t (h) | Entrada I (m³/s) | Salida O (m³/s) | Cálculo |
|---|---|---|---|
| 0 | 10 | 10,0 | al inicio O = I |
| 1 | 30 | 10,0 | 0 · 30 + 0,4 · 10 + 0,6 · 10 |
| 2 | 70 | 18,0 | 0 · 70 + 0,4 · 30 + 0,6 · 10 |
| 3 | 50 | 38,8 | 0 · 50 + 0,4 · 70 + 0,6 · 18,0 |
| 4 | 30 | 43,3 | 0 · 30 + 0,4 · 50 + 0,6 · 38,8 |
| 5 | 20 | 38,0 | 0 · 20 + 0,4 · 30 + 0,6 · 43,3 |

El pico entra con 70 m³/s a la hora 2 y sale con 43,3 m³/s a la hora 4: el tramo lo **atenúa** 38 % y lo **retrasa** 2 h.
Es lo mismo que hace HEC-HMS en tu tramo, con tu K, tu X y tus subtramos.
""")

code(r'''
if len(TRAM):
    print(f"Intervalo de cálculo Δt = {DT} min (bloque 2C)")
    display(TRAM[["Tramo", "Aguas abajo", "L (km)", "S (m/m)", "Muskingum K (h)", "Muskingum X", "Subtramos", "Estable con Δt"]].round(4))
    for _, r in TRAM.iterrows():
        print(f"{r.Tramo}: K = {r['L (km)']:.2f} km ÷ {VELOCIDAD_ONDA_MS} m/s = {r['Muskingum K (h)']:.2f} h → "
              f"{r.Subtramos} subtramos de {r['Muskingum K (h)'] * 60 / r.Subtramos:.0f} min cada uno (Δt = {DT} min)")
else:
    print("⚠️  El modelo no tiene tramos (CONFLUENCIAS = 0): no podrás hacer el paso 4. Pon CONFLUENCIAS = 1.")
''')

md(r"""
---
# Paso 5 · Calibración con un evento observado o provisto · Sesión 3.3
> **Aula virtual:** *Práctica 3. Paso 5: calibración del modelo con un evento observado o provisto, ajustando el número de curva y el tiempo de retardo.*

| Dónde | Qué haces |
|---|---|
| Este cuaderno | 5A evento real: lluvia y caudal diarios, humedad antecedente, CN del evento y flujo base (hoja Evento) |
| HEC-HMS | Paso 5 de la guía: `P5_evento_inicial`. Las calibraciones se corren en la parte 2 |
| Cuaderno de resultados (parte 2) | Paso 5: indicadores, valores de `P5_calib_1` y `P5_calib_2`, y tormentas con el modelo calibrado |
""")

md(r"""
## 5A · Evento de calibración
Para calibrar se necesita una crecida **real**: lluvia y caudal del mismo evento.

- **Caudal:** se prueban dos fuentes. Si hay una estación del INAMHI con caudales medidos (1993–2013) **dentro de tu
  cuenca**, su serie se lleva a tu salida por proporción de áreas. Además, el caudal de GEOGloWS de la Práctica 1,
  paso 3 (corregido con una estación cuando la corrección es aceptable): es un **evento provisto**, no medido en tu
  río, y así debes declararlo.
- **Lluvia:** media diaria de la cuenca (Thiessen). En HEC-HMS se escribe como pluviómetro **diario**; HEC-HMS la
  reparte en partes iguales dentro de cada día.
- **Humedad antecedente (AMC):** lluvia de los 5 días anteriores al evento. Seco (AMC I) si < 36 mm, húmedo (AMC III)
  si > 53 mm (SCS, temporada de crecimiento). Cambia el CN del evento.
- **Flujo base (Recession):** caudal inicial por km², constante de recesión *k* medida en la bajada del hidrograma
  observado, y umbral de 0,3 del pico.

Los datos son **diarios**: el pico diario siempre es menor que el instantáneo. Por eso la calibración compara medias diarias.

**Cómo se elige el evento.** Se toma la mayor crecida de cada año y se descartan las que no pasan tres controles
(estaciones de lluvia con dato, volumen de la crecida menor que el de la lluvia, serie sin saltos). Con las que
quedan se hace una **prueba rápida de calibración**: un modelo igual al tuyo de HEC-HMS se corre muchas veces cambiando
solo el CN y el retardo, y se anota el mejor Nash-Sutcliffe (NSE) que se puede lograr. Se elige el evento con el
**NSE alcanzable** más alto. Ese valor queda en la hoja *Datos*: es tu referencia en el paso 5.
""")
code((r'''
# 1) Fuentes de caudal: estación observada dentro de la cuenca (si existe) y GEOGloWS corregido
DQ = f"{DATOS}/caudales"
FUENTES = {}
ESTQ_ALL = pd.read_csv(f"{DQ}/estaciones_hidrologicas.csv").dropna(subset=["latitud"])
gq = gpd.GeoDataFrame(ESTQ_ALL, geometry=gpd.points_from_xy(ESTQ_ALL.longitud, ESTQ_ALL.latitud), crs=4326).to_crs(CRS)
gq = gq[(gq.dias_caudal > 300) & gq.within(CU.buffer(1000))]
if len(gq) and FUENTE_EVENTO in ("auto", "observado"):
    SER = pd.read_csv(f"{DQ}/observados/manabi_series_1993_2013.csv", parse_dates=["fecha"])
    mejores = []
    for _, e in gq.iterrows():
        x_, y_ = grid.snap_to_mask(acc > 10 / A_CELDA, np.array([[e.geometry.x, e.geometry.y]]))[0]
        cc_, rr_ = ~TR * (x_, y_); a_est = cuenca_de((int(rr_), int(cc_))).sum() * A_CELDA
        mejores.append((a_est, e.estacion_id, e.estacion))
    a_est, cod, nom = max(mejores)
    if a_est / A_dem >= 0.3:
        s_ = SER.query("codigo == @cod and variable == 'caudal' and estado_mes != 'discrepa'").set_index("fecha").valor
        FUENTES["observado"] = ((s_ * A_dem / a_est).rename("Q_m3s"),
                                f"caudal medido INAMHI {cod} {nom} ({a_est:.0f} km²), llevado a la salida ×{A_dem / a_est:.2f} por áreas")
if FUENTE_EVENTO in ("auto", "geoglows"):
@@CAUDAL@@
    FUENTES["geoglows"] = (Q_all, "evento provisto: " + ORIGEN_Q)

# 2) Eventos candidatos: el máximo de cada año, con controles de calidad
ANTES, DESPUES = 4, 8
def ventana(p): return pd.date_range(p - pd.Timedelta(days=ANTES), p + pd.Timedelta(days=DESPUES))
def coef_escorrentia(q, ven):
    q = q.reindex(ven); vd = (q - q.iloc[0]).clip(lower=0).sum() * 86400          # volumen directo (m³), sobre el caudal inicial
    return vd / (P_ev.reindex(ven).sum() / 1000 * A_dem * 1e6)
def zigzag(q, ven):                     # n.º de cambios entre subida y bajada: una crecida real tiene pocos
    d = np.sign(np.diff(q.reindex(ven).values)); d = d[d != 0]
    return int((d[1:] != d[:-1]).sum())
filas_c = []
for fuente, (Q_, origen) in FUENTES.items():
    comun = P_ev.dropna().index.intersection(Q_.dropna().index); Qc = Q_.loc[comun]
    for y_, g_ in Qc.groupby(Qc.index.year):
        p = g_.idxmax(); ven = ventana(p)
        if ven.isin(comun).all():
            filas_c.append((fuente, p.date(), g_.max(), P_ev.loc[ven].sum(), COBERTURA.loc[ven].min(), coef_escorrentia(Q_, ven), zigzag(Q_, ven)))
CAND = pd.DataFrame(filas_c, columns=["Fuente", "Fecha del pico", "Q pico diario (m³/s)", "Lluvia del evento (mm)",
                                      "Cobertura mínima de Thiessen", "C = escorrentía/lluvia", "Cambios de dirección"])
if CAND.empty: raise SystemExit("❌ No hay eventos con lluvia y caudal completos. Avisa al docente.")
CAND["¿Usable?"] = np.select([CAND["Cobertura mínima de Thiessen"] < 0.6, ~CAND["C = escorrentía/lluvia"].between(0.03, 1.0),
                              CAND["Cambios de dirección"] > 4],
                             ["no: faltan estaciones de lluvia", "no: la lluvia no explica el caudal", "no: serie irregular"], "sí")

# Prueba rápida de calibración: ¿cuánto NSE se puede alcanzar en cada evento cambiando SOLO el CN y el retardo?
# Es un modelo igual al de HEC-HMS (CN, hidrograma unitario SCS, Muskingum, recesión), pero sin abrir HEC-HMS.
from scipy.signal import lfilter
UH_T = np.array([0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.2, 2.4, 2.6, 2.8, 3, 3.2, 3.4, 3.6, 3.8, 4, 4.5, 5])
UH_Q = np.array([0, .03, .1, .19, .31, .47, .66, .82, .93, .99, 1, .99, .93, .86, .78, .68, .56, .46, .39, .33, .28, .207, .147, .107, .077, .055, .04, .029, .021, .015, .011, .005, 0])
_dt = DT / 60; _paso = int(round(60 / DT))
def _hu(A, lag_h):
    tp = _dt / 2 + lag_h; t = np.arange(0, 5 * tp + _dt, _dt); return np.interp(t / tp, UH_T, UH_Q) * 0.208 * A / tp
def _pe(p, cn):
    S = 25400 / cn - 254; P = np.cumsum(p); return np.diff(np.r_[0, np.where(P > 0.2 * S, (P - 0.2 * S) ** 2 / (P + 0.8 * S), 0)])
def _musk(I, K, X, n):
    for _ in range(int(n)):
        k = K / n; d = 2 * k * (1 - X) + _dt; c0, c1, c2 = (_dt - 2 * k * X) / d, (_dt + 2 * k * X) / d, (2 * k * (1 - X) - _dt) / d
        I = lfilter([c0, c1], [1, -c2], I - I[0]) + I[0]
    return I
def _amc(cn2, amc):
    return 4.2 * cn2 / (10 - 0.058 * cn2) if amc == "I" else (23 * cn2 / (10 + 0.13 * cn2) if amc == "III" else cn2)
def _simular_dia(P_d, q0, amc, f_cn, f_lag):
    nt = len(P_d) * 24 * _paso; ph = np.repeat(P_d / (24 * _paso), 24 * _paso); J = {}
    for _, r in SUB.iterrows():
        q = np.convolve(_pe(ph, min(98, _amc(r.CN, amc) * f_cn)), _hu(r["Área (km²)"], r["Lag (min)"] * f_lag / 60))[:nt]
        q = np.r_[q, np.zeros(nt - len(q))] + q0 / A_dem * r["Área (km²)"] * 0.85 ** (np.arange(nt) * _dt / 24)
        J.setdefault(r["Aguas abajo"], []).append(q)
    for _, t in TRAM.iterrows():
        J.setdefault(t["Aguas abajo"], []).append(_musk(sum(J[t.Tramo.replace("R_Tramo", "J_Union")]), t["Muskingum K (h)"], t["Muskingum X"], t.Subtramos))
    return sum(J["Salida"]).reshape(len(P_d), -1).mean(axis=1)
def nse_alcanzable(fuente, fecha):
    Q_ = FUENTES[fuente][0]; ven = ventana(pd.Timestamp(fecha)); P_d = P_ev.reindex(ven).values; qo = Q_.reindex(ven).values
    p5 = float(P_ev.loc[ven[0] - pd.Timedelta(days=5):ven[0] - pd.Timedelta(days=1)].sum()); amc = "I" if p5 < 36 else ("III" if p5 > 53 else "II")
    return max(1 - ((qo - _simular_dia(P_d, qo[0], amc, a, b)) ** 2).sum() / ((qo - qo.mean()) ** 2).sum()
               for a in np.arange(0.5, 1.21, 0.05) for b in (0.5, 1, 2, 4))
print("Probando cuánto se puede calibrar cada evento (≈ 1 minuto)…")
CAND["NSE alcanzable"] = [nse_alcanzable(f, d) if u == "sí" else np.nan for f, d, u in zip(CAND.Fuente, CAND["Fecha del pico"], CAND["¿Usable?"])]
CAND = CAND.sort_values(["NSE alcanzable", "Q pico diario (m³/s)"], ascending=[False, False], na_position="last").reset_index(drop=True)
print("Eventos candidatos (máximo de cada año). «Usable» exige estaciones de lluvia con dato, que el volumen de la crecida")
print("no supere al de la lluvia y una serie sin saltos de un día a otro. «NSE alcanzable» es el mejor Nash-Sutcliffe diario")
print("que se logra en ese evento cambiando solo el CN y el retardo (prueba rápida; tu calibración en HEC-HMS dará algo parecido):")
display(CAND.head(10).round(2))
if EVENTO:
    fila = CAND[CAND["Fecha del pico"] == pd.Timestamp(EVENTO).date()]
    if fila.empty: raise SystemExit(f"❌ {EVENTO} no está en la tabla de candidatos. Elige una fecha de la tabla.")
    fila = fila.iloc[0]
elif (CAND["¿Usable?"] == "sí").any(): fila = CAND[CAND["¿Usable?"] == "sí"].iloc[0]
else:
    fila = CAND.iloc[0]; print("⚠️  Ningún evento pasa los controles: se usa el mayor. Discútelo en el capítulo 3.")
NSE_ALC = fila["NSE alcanzable"] if not pd.isna(fila["NSE alcanzable"]) else nse_alcanzable(fila.Fuente, fila["Fecha del pico"])
if NSE_ALC < 0.5:
    print(f"ℹ️  En este evento el NSE diario no pasa de {NSE_ALC:.2f}: con datos diarios la lluvia explica solo en parte al caudal.")
    print("    No es un error tuyo. En el capítulo 3 compara tu NSE con este valor y explica qué limita a los datos.")
PICO = pd.Timestamp(fila["Fecha del pico"]); OBS, ORIGEN_EV = FUENTES[fila.Fuente]
print(f"Evento elegido: pico el {PICO.date()} · {ORIGEN_EV}")
VEN = ventana(PICO); C_EV = coef_escorrentia(OBS, VEN)
EV = pd.DataFrame({"P (mm)": P_ev.loc[VEN].values, "Q observado (m³/s)": OBS.reindex(VEN).values}, index=VEN.rename("fecha"))

# 3) Humedad antecedente y CN del evento
P5 = float(P_ev.loc[VEN[0] - pd.Timedelta(days=5):VEN[0] - pd.Timedelta(days=1)].sum())
AMC = "I (seca)" if P5 < 36 else ("III (húmeda)" if P5 > 53 else "II (normal)")
def cn_amc(cn2):
    return 4.2 * cn2 / (10 - 0.058 * cn2) if AMC.startswith("I ") else (23 * cn2 / (10 + 0.13 * cn2) if AMC.startswith("III") else cn2)
SUB["CN evento"] = [cn_amc(c) for c in SUB.CN]; SUB["Ia evento (mm)"] = 0.2 * (25400 / SUB["CN evento"] - 254)

# 4) Flujo base: caudal inicial por km² y constante de recesión de la bajada observada
Q0 = float(EV["Q observado (m³/s)"].iloc[0])
# k se mide en la cola de la bajada (caudal < 30 % del pico), en días sin lluvia importante
baj = EV.loc[PICO:]; qb = baj["Q observado (m³/s)"]
r_ = (qb.shift(-1) / qb).iloc[:-1]
r_ = r_[(r_ < 1) & (qb.iloc[:-1] < 0.3 * qb.max()) & (baj["P (mm)"].shift(-1).iloc[:-1] < 10)]
K_REC = float(np.clip(r_.median(), 0.6, 0.98)) if len(r_) else 0.85
SUB["q0 (m³/s/km²)"] = Q0 / A_dem; SUB["Recesión k"] = K_REC; SUB["Umbral (ratio al pico)"] = 0.3
CONTROL.append(("Control_Evento", hms(VEN[0]), "00:00", hms(VEN[-1] + pd.Timedelta(days=1)), "00:00", f"{DT} Minutes" if DT < 60 else "1 Hour",
                f"Evento real del {PICO.date()} (paso 5)"))
CTRL = pd.DataFrame(CONTROL, columns=["Nombre", "Start Date", "Start Time", "End Date", "End Time", "Time Interval", "Uso"])

fig, ax = plt.subplots(figsize=(11, 4.5)); ax2 = ax.twinx()
ax2.bar(EV.index, EV["P (mm)"], color="#5B9BB5", width=0.8, alpha=0.7); ax2.set_ylim(EV["P (mm)"].max() * 3, 0); ax2.set_ylabel("Lluvia diaria (mm)")
ax.plot(EV.index, EV["Q observado (m³/s)"], "o-", color="#12263A", lw=2, label="Caudal medio diario")
ax.set_ylabel("Caudal (m³/s)"); ax.set_ylim(0, EV["Q observado (m³/s)"].max() * 1.6); ax.grid(alpha=0.3); ax.legend(loc="upper left", frameon=False)
ax.set_title(f"Evento de calibración · pico el {PICO.date()} · {ORIGEN_EV}", fontsize=9.5, fontweight="bold")
plt.tight_layout(); plt.savefig("salidas/P3_04_evento_calibracion.png", dpi=150); plt.show()
print(f"Lluvia de los 5 días previos: {P5:.1f} mm → AMC {AMC} · CN del evento: " + ", ".join(f"{n} {c:.1f}" for n, c in zip(SUB.Subcuenca, SUB["CN evento"])))
print(f"Coeficiente de escorrentía del evento C = {C_EV:.2f} (volumen directo / volumen de lluvia)")
print(f"Flujo base: Q inicial {Q0:.2f} m³/s → {Q0 / A_dem:.4f} m³/s/km² · constante de recesión k = {K_REC:.2f} (por día)")
EV.round(2)
''').replace("@@CAUDAL@@", textwrap.indent(CAUDAL.strip("\n"), "    ")))

md(r"""
---
# Paso 6 · Sensibilidad del caudal pico de 25 años · Sesión 3.3
> **Aula virtual:** *Práctica 3. Paso 6: sensibilidad del caudal pico de 25 años al número de curva y al tiempo de retardo.*

| Dónde | Qué haces |
|---|---|
| Este cuaderno | 6A valores del CN ±10 % y del retardo ±20 % (hoja Sensibilidad) |
| HEC-HMS | Se corre en la parte 2: `P6_CN_menos10`, `P6_CN_mas10`, `P6_Lag_menos20`, `P6_Lag_mas20` |
| Cuaderno de resultados (parte 2) | Paso 6: índice de sensibilidad y gráfico de tornado |
""")

md(r"""
## 6A · Valores para la sensibilidad
Se cambia **un parámetro a la vez** en el modelo semidistribuido con la tormenta de 25 años: el CN ±10 % (máximo 98)
y el retardo ±20 %, siempre a partir de los valores originales. El Ia se recalcula con cada CN: no tiene corrida propia.
Estos valores **no** son para calibrar: se calibra solo con el evento, y esos valores los da la parte 2. Así sabrás cuál de los dos manda en el caudal pico de tu cuenca.
""")
code(r'''
SENS = SUB[["Subcuenca", "CN", "Lag (min)"]].copy()
SENS["CN −10 %"] = SENS.CN * 0.9; SENS["CN +10 %"] = np.minimum(SENS.CN * 1.1, 98)
SENS["Ia con CN −10 % (mm)"] = 0.2 * (25400 / SENS["CN −10 %"] - 254); SENS["Ia con CN +10 % (mm)"] = 0.2 * (25400 / SENS["CN +10 %"] - 254)
SENS["Lag −20 % (min)"] = SENS["Lag (min)"] * 0.8; SENS["Lag +20 % (min)"] = SENS["Lag (min)"] * 1.2
SENS.round(1)
''')

md(r"""
---
# Libro de Excel, mapas para HEC-HMS y ZIP (todos los pasos)
Se descarga un ZIP con:

| Archivo | Qué contiene |
|---|---|
| `HMS_<cuenca>_<estudiante>.xlsx` | **Todos los valores para HEC-HMS** (una hoja por pieza), la hoja **Registro**, las hojas donde pegarás los resultados y la hoja **Caudal_diario** (sesión 3.4) |
| `mapa_hms_<cuenca>.zip` | Subcuencas, tramos, uniones y cauce en *shapefile* (UTM 17S), para usarlos como mapa de fondo en HEC-HMS |
| `modelo_<cuenca>_<estudiante>.gpkg` | Lo mismo en GeoPackage, para QGIS |
| `P3_0*.png` | Mapa de subcuencas, esquema del modelo, hietogramas y evento |
| `expediente_P3_insumos_….csv` | Los datos del modelo para el capítulo 3 |
""")
code(r'''
import shutil
from openpyxl.utils import get_column_letter
LIBRO = f"salidas/HMS_{CUENCA}_{SLUG}.xlsx"
# El pluviómetro debe cubrir toda la simulación: después de la hora 24 la lluvia es cero
_t = [INICIO + pd.Timedelta(hours=k) for k in range(1, DIAS * 24 + 1)]
HIET_HMS = pd.DataFrame({"Fecha HEC-HMS": [hms(t - pd.Timedelta(minutes=1)) for t in _t],
                         "Hora (fin del intervalo)": [f"{(t - pd.Timedelta(minutes=1)).hour + 1:02d}:00" for t in _t]})
for T in T_DISENO: HIET_HMS[f"T{T}"] = np.r_[HIET[f"T{T}"].values, np.zeros(DIAS * 24 - 24)]
GUIA = pd.DataFrame({"Sesión": ["3.1", "3.1", "3.1", "3.2", "3.2", "3.3", "3.3", "3.3", "3.3", "3.4"], "Paso": [
    "Paso 1. Abre HEC-HMS y reconoce sus piezas (Basin Model, Meteorologic Model, Control Specifications, Time-Series Data). Copia a mano el esquema de la hoja Elementos.",
    "Paso 2. File → New (P3_" + CUENCA + ", Metric). Pluviómetros P_T10, P_T25 y P_T100 (hoja Lluvia_diseno). Basin Model Agregado con W_Cuenca (hoja Subcuencas, fila AGREGADO).",
    "Paso 2. Meteorologic Models Diseno_T10, Diseno_T25 y Diseno_T100 (Specified Hyetograph) y Control Specifications Control_Diseno (hoja Control).",
    "Paso 3. Simulation Run P3_T25_agregado. Pega la tabla de la unión Salida en la hoja P3_T25_agregado y llena el Registro.",
    "Paso 4. Basin Model Semidistribuido (hojas Elementos, Subcuencas y Tramos). Corre P4_T10, P4_T25 y P4_T100; opcional P4_tramo_T25.",
    "Paso 5. Pluviómetro P_evento, caudal Q_observado (hoja Evento), Control_Evento y Basin Model Semidistribuido_Evento con flujo base.",
    "Paso 5. Corre P5_evento_inicial: aquí termina la parte 1. En la parte 2 (cuaderno de resultados) calibras P5_calib_1, P5_calib_2… cambiando solo el CN y el lag. Marca con «sí» la final en el Registro.",
    "Paso 6. Con Diseno_T25: P6_CN_menos10, P6_CN_mas10, P6_Lag_menos20 y P6_Lag_mas20 (hoja Sensibilidad). Se corre en la parte 2.",
    "DÓNDE ESTÁ CADA VALOR. En este libro: originales, hoja Subcuencas; CN e Ia del evento inicial, hoja Subcuencas (columnas CN evento e Ia evento); sensibilidad, hoja Sensibilidad. NO están en este libro los de P5_calib_1, P5_calib_2 y P5_T25_calibrado: los da el cuaderno de resultados (bloques 5B y 5C), porque dependen de tu corrida del evento.",
    "Sesión 3.4. El cuaderno de resultados separa el flujo base de la hoja Caudal_diario y calcula el BFI para cerrar el capítulo 3."]})
NOMBRES_HMS = {"Subcuenca": "Nombre (Subbasin)", "Área (km²)": "Area (KM2)", "Aguas abajo": "Downstream", "CN": "Curve Number",
               "Ia (mm)": "Initial Abstraction (MM)", "Impermeable (%)": "Impervious (%)", "Lag (min)": "Lag Time (MIN)"}
SUBH = SUB.rename(columns=NOMBRES_HMS); AGRH = AGR.rename(columns=NOMBRES_HMS)
AGRH.insert(0, "Modelo", "AGREGADO (pasos 2 y 3)"); SUBH.insert(0, "Modelo", "SEMIDISTRIBUIDO (pasos 4–6)")
SUBH = pd.concat([AGRH, SUBH], ignore_index=True)
TRAH = TRAM.rename(columns={"Tramo": "Nombre (Reach)", "Aguas abajo": "Downstream", "Muskingum K (h)": "Muskingum K (HR)", "Subtramos": "Number of Subreaches"})
QD = pd.concat([OBS.rename("Q (m³/s)"), P_ev.rename("P media de la cuenca (mm)")], axis=1)
QD = QD[QD["Q (m³/s)"].notna()]; QD = QD[QD.index >= QD.index.max() - pd.DateOffset(years=30)]   # hasta 30 años
QD.index.name = "fecha"; QDH = QD.reset_index(); QDH["fecha"] = QDH.fecha.dt.date
EVH = EV.reset_index(); EVH.insert(0, "Fecha HEC-HMS", [hms(t) for t in EVH.fecha]); EVH["fecha"] = EVH.fecha.dt.date
REGISTRO = [
    ("P3_T25_agregado", "3", "3.2", "Agregado", "Diseno_T25", "Control_Diseno", "Tormenta de 25 años, modelo agregado"),
    ("P4_T10", "4", "3.2", "Semidistribuido", "Diseno_T10", "Control_Diseno", "Tormenta de 10 años"),
    ("P4_T25", "4", "3.2", "Semidistribuido", "Diseno_T25", "Control_Diseno", "Tormenta de 25 años (base de la sensibilidad)"),
    ("P4_T100", "4", "3.2", "Semidistribuido", "Diseno_T100", "Control_Diseno", "Tormenta de 100 años"),
    ("P4_tramo_T25", "4", "3.2", "Semidistribuido", "Diseno_T25", "Control_Diseno", "Opcional: tabla del tramo R_Tramo1 (entrada y salida)"),
    ("P5_evento_inicial", "5", "3.3", "Semidistribuido_Evento", "Evento", "Control_Evento", "Parámetros a priori (CN evento, lag inicial)"),
    ("P5_calib_1", "5", "3.3", "Semidistribuido_Evento", "Evento", "Control_Evento", ""),
    ("P5_calib_2", "5", "3.3", "Semidistribuido_Evento", "Evento", "Control_Evento", ""),
    ("P5_calib_3", "5", "3.3", "Semidistribuido_Evento", "Evento", "Control_Evento", ""),
    ("P5_calib_4", "5", "3.3", "Semidistribuido_Evento", "Evento", "Control_Evento", ""),
    ("P6_CN_menos10", "6", "3.3", "Semidistribuido", "Diseno_T25", "Control_Diseno", "CN −10 % en todas las subcuencas"),
    ("P6_CN_mas10", "6", "3.3", "Semidistribuido", "Diseno_T25", "Control_Diseno", "CN +10 % en todas las subcuencas"),
    ("P6_Lag_menos20", "6", "3.3", "Semidistribuido", "Diseno_T25", "Control_Diseno", "Lag −20 % en todas las subcuencas"),
    ("P6_Lag_mas20", "6", "3.3", "Semidistribuido", "Diseno_T25", "Control_Diseno", "Lag +20 % en todas las subcuencas")]
REG = pd.DataFrame(REGISTRO, columns=["Simulación (hoja)", "Paso", "Sesión", "Basin Model", "Meteorologic Model", "Control Specifications", "Qué cambiaste / descripción"])
for c in ["Fecha en que la corriste", "Caudal pico HEC-HMS (m³/s)", "Hora del pico (dd/mm hh:mm)", "Volumen (mm)", "¿Calibración final? (sí)", "Qué observaste"]:
    REG[c] = ""
HOJAS = {"Guia": GUIA, "Elementos": ELEM, "Subcuencas": SUBH.round(3), "Tramos": TRAH.round(3), "Control": CTRL,
         "Lluvia_diseno": HIET_HMS.round(2), "Lluvia_duracion": FREQ.round(2), "Evento": EVH.round(3),
         "Sensibilidad": SENS.round(2), "Referencia_U2": REF_U2.round(2), "Referencia_U2_hidrogramas": HREF.reset_index().round(2), "Registro": REG, "Caudal_diario": QDH.round(3)}
META = pd.DataFrame([("Estudiante", ESTUDIANTE), ("Cuenca", CUENCA), ("Área de la cuenca (km²)", round(A_dem, 2)),
                     ("tc de la cuenca (h)", round(TC_H, 3)), ("CN de la cuenca (AMC II)", round(CN_AG, 2)), ("Δt (min)", DT),
                     ("Inicio de la simulación de diseño", str(INICIO)), ("Evento de calibración: pico", str(PICO.date())),
                     ("Evento: origen del caudal", ORIGEN_EV), ("Evento: coeficiente de escorrentía C", round(C_EV, 3)), ("NSE alcanzable del evento (prueba rápida)", round(float(NSE_ALC), 2)), ("AMC del evento", AMC), ("Lluvia de los 5 días previos (mm)", round(P5, 1)),
                     ("Caudal diario (hoja Caudal_diario): origen", ORIGEN_EV), ("Constante de recesión del evento k (1/día)", round(K_REC, 3))],
                    columns=["Dato", "Valor"])
HOJAS = {"Datos": META, **HOJAS}
with pd.ExcelWriter(LIBRO, engine="openpyxl") as xw:
    for nombre, df in HOJAS.items():
        df.to_excel(xw, sheet_name=nombre, index=False)
    for sim in REG["Simulación (hoja)"]:
        pd.DataFrame({"Pega en la celda A1 la tabla de resultados de HEC-HMS (unión Salida) de la simulación " + sim: []}).to_excel(xw, sheet_name=sim, index=False)
    from openpyxl.styles import PatternFill, Font
    for ws in xw.book.worksheets:
        ws.freeze_panes = "A2"
        for i, col in enumerate(ws.iter_cols(min_row=1, max_row=min(ws.max_row, 40)), start=1):
            largo = max(len(str(c.value)) if c.value is not None else 0 for c in col)
            ws.column_dimensions[get_column_letter(i)].width = min(max(10, largo + 2), 60 if ws.title != "Guia" else 160)
        for c in ws[1]: c.font = Font(bold=True)
    amarillo = PatternFill("solid", fgColor="FFF2B3")
    ws = xw.book["Registro"]
    for j in range(8, 14):
        for i in range(1, ws.max_row + 1): ws.cell(i, j).fill = amarillo

# Mapas para HEC-HMS (shapefile) y GeoPackage para QGIS
GPKG = f"salidas/modelo_{CUENCA}_{SLUG}.gpkg"
SUBC.merge(SUB[["Subcuenca", "CN", "Lag (min)"]].rename(columns={"Subcuenca": "nombre", "Lag (min)": "lag_min"}), on="nombre").to_file(GPKG, layer="subcuencas", driver="GPKG")
TRA.to_file(GPKG, layer="tramos", driver="GPKG"); UNI.to_file(GPKG, layer="uniones", driver="GPKG"); CAUCE.to_file(GPKG, layer="cauce_principal", driver="GPKG")
os.makedirs("mapa_hms", exist_ok=True)
for capa, gdf in [("subcuencas", SUBC[["nombre", "area_km2", "geometry"]]), ("tramos", TRA), ("uniones", UNI), ("cauce_principal", CAUCE)]:
    gdf.to_file(f"mapa_hms/{capa}_{CUENCA}.shp")
shutil.make_archive(f"salidas/mapa_hms_{CUENCA}", "zip", "mapa_hms")

# Expediente del capítulo 3 (insumos)
fu = "P3 · insumos para HEC-HMS"
exp = [("3.1", "Área de la cuenca (MDE)", round(A_dem, 1), "km²", fu), ("3.1", "Subcuencas del modelo", len(SUBC), "n.º", fu),
       ("3.1", "Tramos del modelo", len(TRAMOS), "n.º", fu), ("3.1", "tc de la cuenca (Kirpich)", round(TC_H, 2), "h", fu),
       ("3.1", "CN de la cuenca (AMC II)", round(CN_AG, 1), "—", fu), ("3.1", "Intervalo de cálculo Δt", DT, "min", fu)]
for _, r in SUB.iterrows():
    exp += [("3.1", f"{r.Subcuenca} · área", round(r['Área (km²)'], 1), "km²", fu), ("3.1", f"{r.Subcuenca} · CN", round(r.CN, 1), "—", fu),
            ("3.1", f"{r.Subcuenca} · lag", round(r['Lag (min)'], 0), "min", fu)]
for _, r in TRAM.iterrows():
    exp += [("3.1", f"{r.Tramo} · longitud", round(r['L (km)'], 2), "km", fu), ("3.1", f"{r.Tramo} · Muskingum K inicial", round(r['Muskingum K (h)'], 2), "h", fu)]
exp += [("3.4", "Evento de calibración (pico diario)", str(PICO.date()), "", ORIGEN_EV), ("3.4", "AMC del evento", AMC, "", f"P5 = {P5:.0f} mm"),
        ("3.4", "Constante de recesión observada", round(K_REC, 2), "1/día", fu)]
for _, r in REF_U2.iterrows():
    exp += [("3.2", f"Qp triangular de referencia T={int(r['T (años)'])}", round(r["Qp triangular (m³/s)"], 0), "m³/s", "método de la Unidad II")]
EXP = pd.DataFrame([("3",) + x for x in exp], columns=["capitulo", "apartado", "campo", "valor", "unidad", "fuente"])
EXP.to_csv(f"salidas/expediente_P3_insumos_{CUENCA}_{SLUG}.csv", index=False, encoding="utf-8-sig")
for f in ("salidas/dem_acondicionado_entrada.tif",):
    if os.path.exists(f): os.remove(f)
paquete = shutil.make_archive(f"Practica3_Insumos_{CUENCA}_{SLUG}", "zip", "salidas")
print("✅ Libro de HEC-HMS:", LIBRO); print("✅ Paquete:", paquete)
try:
    from google.colab import files; files.download(paquete)
except ImportError:
    print("Descárgalo desde el panel de archivos de Colab.")
''')

md(r"""
---
# Guía de HEC-HMS · Parte 1: de cero a la corrida inicial
Trabaja con el libro `HMS_<cuenca>_<estudiante>.xlsx` abierto al lado. Los nombres de los menús son los de
HEC-HMS 4.x en inglés; si tu versión cambia un nombre, busca el más parecido. Guarda seguido con **File → Save**.

| Paso | Sesión | Simulaciones que corres | Hojas del libro que usas |
|---|---|---|---|
| 1 | 3.1 | — | Elementos |
| 2 | 3.1 | — | Lluvia_diseno, Subcuencas (fila AGREGADO), Control |
| 3 | 3.2 | `P3_T25_agregado` | Referencia_U2, Registro |
| 4 | 3.2 | `P4_T10`, `P4_T25`, `P4_T100`, `P4_tramo_T25` (opcional) | Elementos, Subcuencas, Tramos, Registro |
| 5 (inicio) | 3.3 | `P5_evento_inicial` | Evento, Subcuencas, Control, Registro |
| 5 (calibración) y 6 | 3.3 | Van en la **parte 2** (cuaderno de resultados) | — |

### Paso 1 · Esquema conceptual y reconocimiento de HEC-HMS (sesión 3.1)
1. Abre HEC-HMS. A la izquierda está el **explorador** con tres pestañas: *Components* (las piezas del modelo),
   *Compute* (las simulaciones) y *Results* (los resultados). En el centro, el **mapa** donde se dibuja la cuenca;
   abajo, el **editor** del elemento que selecciones; y al pie, los **mensajes** (errores y avisos).
2. Abre el menú **Components → Create Component** y ubica las cuatro piezas de un proyecto: **Basin Model**,
   **Meteorologic Model**, **Control Specifications** y **Time-Series Data** (tabla «Cómo se organiza un modelo en
   HEC-HMS», al inicio de este cuaderno).
3. En la barra de herramientas, ubica las herramientas para dibujar **Subbasin**, **Reach** y **Junction**.
4. Copia a mano en tu cuaderno el esquema `P3_02_esquema_modelo.png`, con los nombres de la hoja **Elementos**:
   cada subcuenca, cada tramo, cada unión y el punto de salida (`Salida`). Cada flecha es un *Downstream*.

**Producto del paso 1:** el esquema del modelo.

### Paso 2 · Configuración del proyecto con los parámetros del capítulo 2 (sesión 3.1)
5. **File → New…** Nombre: `P3_<Cuenca>_<Apellido>`. Carpeta: una tuya (no el escritorio). **Default unit system: Metric**.
6. **Components → Create Component → Time-Series Data**. Tipo **Precipitation Gages**, nombre `P_T25`. En el árbol de
   la izquierda abre *Time-Series Data → Precipitation Gages → P_T25*:
   - Pestaña *Time-Series Gage*: **Data Source: Manual Entry**, **Units: Incremental Millimeters**, **Time Interval: 1 Hour**.
   - Pestaña *Time Window*: el mismo inicio y fin de la hoja **Control**, fila `Control_Diseno` (el pluviómetro debe
     cubrir toda la simulación).
   - Pestaña *Table*: pega la columna **T25** de la hoja **Lluvia_diseno**, completa, desde la fila de las **01:00**. Es una
     regla de HEC-HMS: cada valor pertenece a la hora en que **termina** (el de las 01:00 es lo que llovió de 00:00 a 01:00), así que
     la fila de las 00:00 no se usa. La hoja ya viene con esas horas. Solo las primeras 24 horas tienen lluvia; el resto son ceros y
     también se pegan.
7. Repite para `P_T10` y `P_T100`.
8. **Components → Create Component → Basin Model**, nombre `Agregado`. Con la herramienta **Subbasin Creation Tool**
   haz clic en el mapa y nómbrala `W_Cuenca`. Con **Junction Creation Tool** crea `Salida`.
9. Selecciona `W_Cuenca` y en el editor de abajo escribe los valores de la hoja **Subcuencas**, fila **AGREGADO**
   (son los de tu capítulo 2):
   - *Subbasin*: **Area**, **Downstream: Salida**, **Loss: SCS Curve Number**, **Transform: SCS Unit Hydrograph**,
     **Baseflow: None**.
   - Pestaña *Loss*: **Initial Abstraction (MM)**, **Curve Number**, **Impervious (%)** = 0.
   - Pestaña *Transform*: **Graph Type: Standard**, **Lag Time (MIN)**.
10. **Components → Create Component → Meteorologic Model**, nombre `Diseno_T25`. Método de precipitación:
    **Specified Hyetograph**. En su pestaña *Basins*, pon **Include Subbasins: Yes** para `Agregado`. En
    *Specified Hyetograph*, asigna el pluviómetro `P_T25` a `W_Cuenca`. Repite para `Diseno_T10` y `Diseno_T100`.
11. **Components → Create Component → Control Specifications**: `Control_Diseno`, con fechas, horas e intervalo
    de la hoja **Control**.

**Producto del paso 2:** el proyecto configurado (guárdalo).

### Paso 3 · Tormenta de 25 años frente al triangular del capítulo 2 (sesión 3.2)
**Antes de simular — mano antes que modelo.** Escribe en tu cuaderno: ¿el pico de HEC-HMS para T = 25 años será
mayor o menor que tu triangular a mano (hoja *Referencia_U2*)? ¿Por qué?

12. **Compute → Create Compute → Simulation Run**, nombre `P3_T25_agregado`, con `Agregado`, `Diseno_T25` y `Control_Diseno`.
13. **Compute → Compute Run** (o el botón del rayo). Si sale un error, lee el mensaje: casi siempre falta un
    *Downstream* o un valor.
14. Pestaña *Results* → `P3_T25_agregado` → `Salida` → **Summary Table**: copia en la hoja **Registro** el caudal pico,
    la hora del pico y el volumen (columnas amarillas).
15. Abre **Time-Series Table** de `Salida`, haz clic dentro de la tabla, **Ctrl+A** y **Ctrl+C**, y pega con **Ctrl+V**
    en la celda **A1** de la hoja `P3_T25_agregado`.
16. Compara ese pico con tu predicción y con la hoja *Referencia_U2*. El análisis completo se hace en la parte 2.

### Paso 4 · Tránsito por el cauce principal y tormentas de 10 y 100 años (sesión 3.2)
17. Crea el Basin Model `Semidistribuido`. Si quieres ver el relieve, añade como mapa de fondo los *shapefiles* de
    `mapa_hms_<cuenca>.zip` (opción *Background Maps* o *Map Layers*, según tu versión).
18. Dibuja **todos** los elementos de la hoja **Elementos**, con esos nombres exactos, como en tu esquema del paso 1.
    Dibuja primero las uniones y el tramo, y luego las subcuencas.
19. En cada subcuenca escribe los valores de la hoja **Subcuencas** (filas SEMIDISTRIBUIDO), igual que en el punto 9.
20. En cada tramo: **Downstream** de la hoja, **Routing: Muskingum**; en la pestaña *Routing*: **Initial Type:
    Inflow = Outflow**, **Muskingum K (HR)**, **Muskingum X** y **Number of Subreaches** (hoja **Tramos**).
21. Revisa que cada elemento tenga su *Downstream*: el agua de todas las subcuencas debe terminar en `Salida`.
22. En los Meteorologic Models `Diseno_T10`, `Diseno_T25` y `Diseno_T100`: pestaña *Basins*, **Include Subbasins: Yes**
    para `Semidistribuido`; en *Specified Hyetograph*, asigna el pluviómetro a **todas** las subcuencas.
23. Crea y corre `P4_T10`, `P4_T25` y `P4_T100` (Basin Model `Semidistribuido`, `Control_Diseno`). Copia cada tabla de
    `Salida` en su hoja y llena el **Registro**, como en los puntos 14 y 15.
24. Opcional: de `P4_T25`, copia la **Time-Series Table** del tramo `R_Tramo1` (entrada y salida) en la hoja `P4_tramo_T25`.
25. Mira el *Summary* de `P4_T100`: ¿el pico es el doble del de `P4_T10`? Anótalo; lo revisas en la parte 2.

### Paso 5 · Corrida inicial del evento (sesión 3.3)
26. Crea el pluviómetro `P_evento` con **Time Interval: 1 Day**, ventana igual a `Control_Evento` (hoja **Control**),
    valores de **P (mm)** de la hoja **Evento**. Aunque la lluvia sea diaria, el
    **intervalo de cálculo** de `Control_Evento` es el de la hoja **Control** (minutos), nunca 1 día. Luego, en **Discharge Gages**, `Q_observado`, **1 Day**, valores de
    **Q observado (m³/s)**. Crea las Control Specifications `Control_Evento` (hoja **Control**).
27. Copia el Basin Model `Semidistribuido` (clic derecho → *Create Copy*) como `Semidistribuido_Evento`. En cada subcuenca:
    **CN evento** e **Ia evento** de la hoja **Subcuencas**; **Baseflow: Recession** con **Initial Type: Discharge Per
    Area**, **Initial Discharge** = columna **q0 (m³/s/km²)**, **Recession Constant** = columna **Recesión k** y
    **Threshold Type: Ratio To Peak** con la columna **Umbral (ratio al pico)**.
28. En la unión `Salida`, pestaña *Options*: **Observed Flow: Q_observado**.
29. Crea el Meteorologic Model `Evento` (Specified Hyetograph, pluviómetro `P_evento` en todas las subcuencas; en *Basins*,
    **Include Subbasins: Yes** para `Semidistribuido_Evento`). Crea y corre la Simulation Run `P5_evento_inicial` con
    `Semidistribuido_Evento`, `Evento` y `Control_Evento`.

### Fin de la parte 1 · Revisa y comprime tu proyecto
| Corrida | Basin Model | Meteorologic Model | Control | ¿Lista? |
|---|---|---|---|---|
| `P3_T25_agregado` | `Agregado` | `Diseno_T25` | `Control_Diseno` | ☐ |
| `P4_T10` | `Semidistribuido` | `Diseno_T10` | `Control_Diseno` | ☐ |
| `P4_T25` | `Semidistribuido` | `Diseno_T25` | `Control_Diseno` | ☐ |
| `P4_T100` | `Semidistribuido` | `Diseno_T100` | `Control_Diseno` | ☐ |
| `P5_evento_inicial` | `Semidistribuido_Evento` | `Evento` | `Control_Evento` | ☐ |

30. En el *Summary* de cada subcuenca, **Total Precipitation** debe ser la lluvia que escribiste. Si falta un poco, la
    columna se pegó desde las 00:00, fila que HEC-HMS no usa: pégala desde las 01:00 (punto 6).
31. **File → Save**, **cierra** HEC-HMS y comprime en ZIP la carpeta del proyecto (la que contiene el archivo `.hms`).
32. Abre el cuaderno de la **parte 2**, `P3_analisis_resultados_hec_hms.ipynb`, y sube ese ZIP. Te dirá con qué valores correr
    `P5_calib_1` y `P5_calib_2`, las cuatro de sensibilidad (hoja **Sensibilidad**, solo con la tormenta de 25 años) y, al final, `P5_T25_calibrado`.
    Si calibras sin ese cuaderno, haz una **copia del Basin Model por cada calibración**, cambia primero el CN (con su Ia) y
    después el retardo, y anota cada cambio en la hoja **Registro**.
""")
save(sys.argv[1] if len(sys.argv) > 1 else "P3_insumos_hec_hms.ipynb")

