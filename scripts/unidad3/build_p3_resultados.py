"""Genera notebooks/P3_analisis_resultados_hec_hms.ipynb (Práctica 3: análisis de los resultados de HEC-HMS).

El cuaderno lee directamente la carpeta del proyecto de HEC-HMS (.results, .dss y .basin); no usa Excel.
Uso:  python scripts/unidad3/build_p3_resultados.py notebooks/P3_analisis_resultados_hec_hms.ipynb
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unidad2"))
from common import md, code, save

md(r"""
# Práctica 3 · Parte 2 · Resultados de HEC-HMS: calibrar y analizar
### Hidrología (1CIA-502) · Ingeniería Ambiental · ESPAM MFL · Unidad III (modelación)
**Docente:** Ing. Cristian Paliz Acosta, MSc.

**Empieza aquí cuando ya terminaste la parte 1** (`P3_insumos_hec_hms`): tu proyecto de HEC-HMS tiene corridas las tres
tormentas de diseño y el evento inicial. En esta parte subes ese proyecto, el cuaderno te dice **qué corridas te faltan y
con qué valores**, las haces en HEC-HMS y vuelves a subir el proyecto.

## Qué valores uso y en qué corrida
Son **siete corridas nuevas**. La calibración usa **solo el evento**; la sensibilidad usa **solo la tormenta de 25 años**.

| Para qué | Corrida nueva | Tormenta | Copias este Basin Model | Qué cambias | Qué dejas igual | De dónde sale el valor |
|---|---|---|---|---|---|---|
| **Calibrar** | `P5_calib_1` | Evento | `Semidistribuido_Evento` | CN, con su Ia | Retardo | Bloque 5B: se compara con el **caudal observado** |
| **Calibrar** | `P5_calib_2` | Evento | `Evento_Calib_1` | Retardo | CN e Ia de `P5_calib_1` | Bloque 5B: se compara con el **caudal observado** |
| **Aplicar** | `P5_T25_calibrado` | T25 | `Semidistribuido` | CN, Ia y retardo ya calibrados | Todo lo demás | Bloque 5C |
| **Sensibilidad** | `P6_CN_menos10` | T25 | `Semidistribuido` | CN **−10 %**, con su Ia | Retardo original | Paso 6 |
| **Sensibilidad** | `P6_CN_mas10` | T25 | `Semidistribuido` | CN **+10 %**, con su Ia | Retardo original | Paso 6 |
| **Sensibilidad** | `P6_Lag_menos20` | T25 | `Semidistribuido` | Retardo **−20 %** | CN e Ia originales | Paso 6 |
| **Sensibilidad** | `P6_Lag_mas20` | T25 | `Semidistribuido` | Retardo **+20 %** | CN e Ia originales | Paso 6 |

- **Los porcentajes fijos (CN ±10 %, retardo ±20 %) son solo para la sensibilidad.** Al calibrar, el valor sale de comparar con el río.
- **El Ia no tiene corrida propia.** Se recalcula con cada CN: $Ia = 0{,}2\,(25\,400/CN - 254)$. Si el CN baja, el Ia sube.
- **La sensibilidad parte de los valores originales**, no de los calibrados, y cambia una cosa a la vez.
- **No se repiten** `P4_T10`, `P4_T100` ni `P3_T25_agregado`.
- **No calculas nada a mano:** al final del paso 6 está la **hoja de valores**, con el CN, el Ia y el retardo de cada subcuenca
  para cada corrida, lista para copiar en HEC-HMS.

### Qué valor, dónde está
| Valor | Para qué corrida | Dónde está |
|---|---|---|
| CN, Ia y retardo **originales** | `P4_T10`, `P4_T25`, `P4_T100` | Excel de insumos, hoja **Subcuencas** |
| CN e Ia **del evento** (según la humedad del suelo) | `P5_evento_inicial` | Excel de insumos, hoja **Subcuencas**, columnas *CN evento* e *Ia evento* |
| CN e Ia de la **calibración 1** y retardo de la **calibración 2** | `P5_calib_1`, `P5_calib_2` | **No están en el Excel.** Cuaderno de la parte 2, bloque 5B |
| CN, Ia y retardo **calibrados** | `P5_T25_calibrado` | **No están en el Excel.** Cuaderno de la parte 2, bloque 5C |
| CN ±10 % (con su Ia) y retardo ±20 % | Las cuatro `P6_…` | Excel de insumos, hoja **Sensibilidad**; también en el cuaderno de la parte 2, paso 6 |

Los de calibración no pueden estar en el Excel de insumos: ese libro se genera **antes** de correr HEC-HMS, y ellos salen de comparar tu corrida del
evento con el caudal del río. El cuaderno de la parte 2 los reúne todos en la **hoja de valores**, al final del paso 6.

### En qué orden
| Vuelta | Subes el ZIP del proyecto con | Luego corres en HEC-HMS |
|---|---|---|
| **1** | Lo de la parte 1: `P4_T10`, `P4_T25`, `P4_T100`, `P5_evento_inicial` (y `P3_T25_agregado`) | `P5_calib_1`, `P5_calib_2` y las cuatro `P6_…` |
| **2** | Lo anterior y esas seis corridas | `P5_T25_calibrado` |
| **3** | Todo | Nada más: salen el análisis, las figuras y el expediente |

Siempre subes **un solo archivo**: la carpeta completa del proyecto en ZIP. No hace falta separar las corridas nuevas.

Este cuaderno **no corre HEC-HMS**: lee los archivos que HEC-HMS guardó al simular y los convierte en las tablas,
las figuras y el expediente del capítulo 3. **No tienes que copiar nada a Excel**: subes la carpeta de tu proyecto
comprimida en ZIP y el cuaderno encuentra tus corridas.

| Archivo de HEC-HMS | Qué trae | Qué sale en este cuaderno |
|---|---|---|
| `RUN_<corrida>.results` (carpeta `results`) | El resumen de cada elemento: pico, hora, volumen, lluvia y pérdidas | Todas las tablas: picos, C, caudal específico, aporte por subcuenca, tramo |
| `<corrida>.dss` | Las series: el caudal, la lluvia y las pérdidas en cada intervalo | Los hidrogramas, el NSE y la figura de lluvia y pérdidas |
| `<modelo>.basin` | Los parámetros que escribiste: área, CN, Ia, retardo, Muskingum | La tabla de parámetros y «qué cambiaste» entre corridas |

Si solo tienes los `.results`, súbelos sueltos: salen las tablas, pero no los hidrogramas ni el NSE.

> **Formativa de la Unidad III.** Se entrega como dice su [guía](https://github.com/crispaliz/hidrologia-espam/blob/main/guias/formativa_U3_hec_hms.md). Este cuaderno no la cambia:
> es la práctica cuyos resultados llevas después a la versión final del capítulo 3 y al proyecto integrador.

## Los pasos de la Práctica 3, tal como están en el aula virtual
| Sesión | Paso (aula virtual) | Bloque de este cuaderno | Apartado del capítulo 3 |
|---|---|---|---|
| 3.1 | **Paso 1.** Esquema conceptual de la cuenca y reconocimiento de HEC-HMS | — (cuaderno de insumos) | 3.1 |
| 3.1 | **Paso 2.** Configuración del proyecto con los parámetros del capítulo 2 | Pasos 1 y 2: tabla de parámetros | 3.1 |
| 3.2 | **Paso 3.** Simulación de la tormenta de 25 años y contraste con el hidrograma triangular del capítulo 2 | Paso 3 | 3.2 |
| 3.2 | **Paso 4.** Tránsito por el cauce principal y simulación de las tormentas de 10 y 100 años | Paso 4 | 3.3 |
| 3.3 | **Paso 5.** Calibración con un evento observado o provisto, ajustando el número de curva y el tiempo de retardo | Paso 5: 5A desempeño · 5B valores de las calibraciones · 5C tormenta de 25 años con el modelo calibrado | 3.4 |
| 3.3 | **Paso 6.** Sensibilidad del caudal pico de 25 años al número de curva y al tiempo de retardo | Paso 6: CN ±10 % y retardo ±20 % | 3.5 |
| 3.4 | Separación del flujo base en un hidrograma real de la cuenca y cierre del capítulo 3 | Sesión 3.4 | 3.6 y 3.7 |

Los pasos que aún no has corrido se saltan: puedes ejecutar el cuaderno con lo que lleves.
""")

md(r"""
## Cómo preparar el ZIP de tu proyecto
1. Guarda y **cierra** HEC-HMS (si queda abierto, los `.dss` pueden estar incompletos).
2. Busca la carpeta del proyecto: es la que contiene el archivo `.hms`.
3. Clic derecho sobre la carpeta → **Comprimir** (o *Enviar a → Carpeta comprimida*). Sube ese ZIP completo.
4. Opcional: sube también el `.gpkg` de tu cuenca (Práctica 1, paso 2). Con él, la lluvia diaria del evento se calcula
   sobre **tu** cuenca; sin él se usa la cuenca oficial.

> **Mano antes que modelo.** Antes de ejecutar cada bloque, mira el Summary de HEC-HMS y escribe qué esperas ver:
> ¿el pico de 100 años será el doble del de 10 años? ¿Qué subcuenca aportará más?
""")

md(r"""
## 1 · CONFIGURACIÓN ✍️ (única celda que editas)
- **ESTUDIANTE** y **CUENCA:** los mismos de las otras prácticas. `CUENCA` es la cuenca oficial que contiene la tuya.
- **TC_H:** tu tiempo de concentración del capítulo 1, en horas. Con él se calcula el hidrograma triangular (paso 3).
- **P24:** tu lluvia de diseño de 24 h del capítulo 2, en mm. El cuaderno revisa que sea la que recibió HEC-HMS.
- **ESTACION_Q:** estación de caudal de la Práctica 1, paso 3 (`None` = la de tu cuenca).
- **SIM_FINAL:** nombre de tu calibración final. Con `None` se usa la de mejor Nash-Sutcliffe.
- **EJEMPLO:** con `True` no subes nada: el cuaderno descarga del GitHub el proyecto de HEC-HMS del **Carrizal** que corrió
  el docente. Sirve para ver cómo se lee cada resultado antes de usar el tuyo. No es para copiarlo en tu capítulo.
- **PAPEL:** solo si el bloque 2 no reconoce una corrida. Escribe su nombre y para qué sirve, por ejemplo
  `{"Run_3": "T25", "Run_5": "evento", "Prueba": "CN+10"}`. Papeles posibles: `T10`, `T25`, `T100`, `T25 agregado`,
  `evento`, `T10 calibrado`, `T25 calibrado`, `T100 calibrado`, `CN-10`, `CN+10`, `Lag-20`, `Lag+20` y `omitir`.
""")
code(r"""
ESTUDIANTE = "Apellidos Nombres"
CUENCA     = "Carrizal"                        # Ayampe · Carrizal · Chone · Jama · Jipijapa · Portoviejo
TC_H       = None                              # horas, p. ej. 10.8
P24        = {10: None, 25: None, 100: None}   # mm, p. ej. {10: 95.4, 25: 112.0, 100: 136.5}
ESTACION_Q = None
SIM_FINAL  = None
PAPEL      = {}
EJEMPLO    = False                             # True = proyecto resuelto del Carrizal, sin subir nada
""")

md(r"""
## 2 · Subir el proyecto y leer las corridas
Al ejecutar aparece **Elegir archivos**: sube el ZIP (o los `.results` y `.dss` sueltos). La tabla dice qué corridas
encontró, **qué papel** les dio y si tienen serie. Revísala antes de seguir: si un papel está mal, corrígelo en `PAPEL`.

El papel se deduce del nombre de la corrida y de su modelo meteorológico: `Run_T25` o `Met_T25` es la tormenta de
25 años; «evento» o «calib» es una corrida del evento; una tormenta de diseño con «calib» en el nombre (`P5_T25_calibrado`) es
esa tormenta con el modelo ya calibrado; un modelo con una sola subcuenca es el agregado.
""")
code(r"""
!pip install -q hecdss
""")
code(r"""
import os, glob, re, zipfile, shutil, unicodedata, warnings, datetime as dt
import xml.etree.ElementTree as ET
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from IPython.display import display
warnings.filterwarnings("ignore")
SLUG = unicodedata.normalize("NFKD", ESTUDIANTE).encode("ascii", "ignore").decode().replace(" ", "_")
for d in ("salidas", "entradas"): os.makedirs(d, exist_ok=True)
if EJEMPLO:
    import urllib.request
    ENT = "ejemplo_carrizal"; os.makedirs(ENT, exist_ok=True)
    urllib.request.urlretrieve("https://raw.githubusercontent.com/crispaliz/hidrologia-espam/main/datos/hms_carrizal.zip", f"{ENT}/hms_carrizal.zip")
    CUENCA, TC_H, P24 = "Carrizal", 10.8, {10: 95.4, 25: 112.0, 100: 136.5}      # capítulos 1 y 2 de esa cuenca
    print("Ejemplo: proyecto de HEC-HMS del Carrizal (docente), con su tc y su lluvia de diseño.")
else:
    ENT = "entradas"
    try:
        from google.colab import files
        for nombre, contenido in files.upload().items():
            with open(os.path.join(ENT, os.path.basename(nombre)), "wb") as f_: f_.write(contenido)
    except ImportError:
        print("Fuera de Colab: se leen los archivos que estén en la carpeta 'entradas/'.")
for z in glob.glob(f"{ENT}/*.zip"):
    with zipfile.ZipFile(z) as zf: zf.extractall(os.path.join(ENT, "proyecto_" + os.path.basename(z)[:-4]))
TODOS = [f for f in glob.glob(f"{ENT}/**/*", recursive=True) if os.path.isfile(f)]
def buscar(ext): return sorted(f for f in TODOS if f.lower().endswith(ext))

MES = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())}
def fecha_hms(s):
    # '1 January 2026, 17:00' → Timestamp ; '24:00' pasa al día siguiente
    m = re.match(r"\s*(\d{1,2})\s*([A-Za-z]+)\s*(\d{4}),?\s*(\d{1,2}):(\d{2})", str(s))
    if not m or m.group(2).lower() not in MES: return pd.NaT
    return pd.Timestamp(int(m.group(3)), MES[m.group(2).lower()], int(m.group(1))) + pd.Timedelta(hours=int(m.group(4)), minutes=int(m.group(5)))

def leer_results(ruta):
    # Un archivo RUN_*.results es XML: un bloque BasinElement por cada subcuenca, tramo, unión y salida
    r = ET.parse(ruta).getroot()
    desc = r.findtext("Description") or ""
    parte = lambda c: (re.search(c + r":\s*([^,]+?)\s*(?:,|$)", desc) or [None, ""])[1]
    c = {"nombre": r.findtext("RunName"), "ruta": ruta, "basin": parte("Basin"), "met": parte("Meteorology"), "control": parte("Control"),
         "ejecutada": fecha_hms(r.findtext("ExecutionTime")), "ini": fecha_hms(r.findtext("StartTime")), "fin": fecha_hms(r.findtext("EndTime")), "elem": {}}
    for b in r.iter("BasinElement"):
        e = {"tipo": b.get("type"), "area": float(b.find("DrainageArea").get("area")), "series": {}}
        for m in b.iter("StatisticMeasure"):
            k, v = m.get("type"), m.get("value")
            if k.endswith("Time"): e[k] = fecha_hms(v)
            else:
                try: e[k] = float(v)
                except (TypeError, ValueError): pass
        for s in b.iter("TimeSeries"):
            e["series"][s.find("TimeSeriesType").get("type")] = (s.findtext("DssFileName"), s.findtext("DssPathname"))
        c["elem"][b.get("name")] = e
    c["subs"] = [n for n, e in c["elem"].items() if e["tipo"] == "Subbasin"]
    a_max = max(e["area"] for e in c["elem"].values())
    c["salida"] = [n for n, e in c["elem"].items() if abs(e["area"] - a_max) < 1e-6 * a_max][-1]     # el último que recibe toda la cuenca
    return c

def deducir_papel(c):
    n = c["nombre"]; t = n + " " + c["met"]
    if n in PAPEL: return PAPEL[n]
    tor = re.search(r"T[_ ]?(\d{2,3})(?!\d)", c["met"], re.I)
    if tor and re.search(r"calib", n + " " + c["basin"], re.I): return f"T{int(tor.group(1))} calibrado"
    if re.search(r"event|calib", t, re.I): return "evento"
    m = re.search(r"(CN|Lag).*?(menos|mas|más|-|\+)\s*_?(\d+)", n, re.I)
    if m: return ("CN" if m.group(1).lower() == "cn" else "Lag") + ("-" if m.group(2) in ("menos", "-") else "+") + m.group(3)
    m = tor or re.search(r"T[_ ]?(\d{2,3})(?!\d)", n, re.I)
    if m: return f"T{int(m.group(1))}" + (" agregado" if len(c["subs"]) == 1 else "")
    return "?"

RES = {}
for f in buscar(".results"):
    try: c = leer_results(f)
    except Exception as e: print(f"⚠️  No se pudo leer {os.path.basename(f)}: {e}"); continue
    if c["nombre"] not in RES or c["ejecutada"] > RES[c["nombre"]]["ejecutada"]: RES[c["nombre"]] = c
if not RES: raise SystemExit("❌ No hay archivos .results. Corre tus simulaciones en HEC-HMS (Compute) y sube la carpeta del proyecto en ZIP.")

# Series de los .dss
DSS = {os.path.basename(f).lower(): f for f in buscar(".dss")}
if DSS:
    from hecdss import HecDss
    HecDss.set_global_debug_level(0)
def serie(c, elemento, tipo="Outflow"):
    # Serie de un elemento, o None si falta el .dss
    archivo, ruta = c["elem"][elemento]["series"].get(tipo, (None, None))
    if not archivo or os.path.basename(archivo).lower() not in DSS: return None
    try:
        with HecDss(DSS[os.path.basename(archivo).lower()]) as d:
            r = d.get(ruta, c["ini"].to_pydatetime(), c["fin"].to_pydatetime())
        s = pd.Series(np.asarray(r.values, float), index=pd.DatetimeIndex(r.times))
        s = s[(s > -1e30) & (s.index >= c["ini"]) & (s.index <= c["fin"])]
        return s if len(s) > 1 else None
    except Exception as e:
        print(f"⚠️  No se pudo leer la serie de {elemento} en {archivo}: {e}"); return None
def intervalo_h(c):
    # Intervalo de cálculo: parte E de la ruta DSS ('1HOUR', '15MIN', '1DAY')
    ruta = c["elem"][c["salida"]]["series"].get("Outflow", ("", ""))[1]
    m = re.search(r"/(\d+)(MIN|HOUR|DAY)", ruta or "", re.I)
    return int(m.group(1)) * {"MIN": 1 / 60, "HOUR": 1, "DAY": 24}[m.group(2).upper()] if m else np.nan

for c in RES.values():
    c["papel"] = deducir_papel(c); c["Q"] = serie(c, c["salida"]); c["dt"] = intervalo_h(c)
    s = c["elem"][c["salida"]]; c["qp"], c["tpk"], c["vol"] = s["Outflow Maximum"], s["Outflow Maximum Time"], s["Outflow Depth"]
    ar = np.array([c["elem"][n]["area"] for n in c["subs"]])
    c["P"], c["Pe"] = [float(np.average([c["elem"][n].get(k, np.nan) for n in c["subs"]], weights=ar)) for k in ("Precipitation Total", "Excess Total")]
    if c["Q"] is not None and abs(c["Q"].max() / c["qp"] - 1) > 0.01:
        print(f"⚠️  {c['nombre']}: el pico del .dss ({c['Q'].max():.1f}) no es el del .results ({c['qp']:.1f}). Vuelve a correr la simulación.")

POR_PAPEL = {}
for c in sorted(RES.values(), key=lambda c: c["ejecutada"]):
    if c["papel"] in POR_PAPEL and c["papel"] not in ("evento", "?", "omitir"):
        print(f"⚠️  Hay dos corridas con el papel {c['papel']}: se usa la más reciente ({c['nombre']}).")
    POR_PAPEL[c["papel"]] = c
EVENTOS = [c for c in sorted(RES.values(), key=lambda c: c["ejecutada"]) if c["papel"] == "evento"]
INICIAL = next((c for c in EVENTOS if re.search("inicial", c["nombre"], re.I)), None) or next((c for c in EVENTOS if not re.search("calib", c["nombre"], re.I)), None)
CALIBS = [c for c in EVENTOS if c is not INICIAL]
A_KM2 = max(c["elem"][c["salida"]]["area"] for c in RES.values())

REVISION = pd.DataFrame([(c["nombre"], c["papel"], c["basin"], c["met"], c["ejecutada"], c["dt"], c["qp"], c["tpk"], c["vol"],
                          "sí" if c["Q"] is not None else "no (falta el .dss)") for c in sorted(RES.values(), key=lambda c: c["ejecutada"])],
                        columns=["Corrida", "Papel", "Basin Model", "Meteorologic Model", "Ejecutada", "Δt (h)", "Qp (m³/s)", "Hora del pico", "Volumen (mm)", "¿Hidrograma?"])
print(f"Registro de simulaciones (evidencia de TAC): {len(RES)} corridas · área en la salida {A_KM2:.1f} km²")
display(REVISION.round(2))
for c in RES.values():
    if c["papel"] == "?": print(f"⚠️  No reconozco para qué sirve «{c['nombre']}»: escríbelo en PAPEL (bloque 1).")
if any(c["Q"] is None for c in RES.values()): print("ℹ️  Sin .dss no hay hidrogramas ni NSE: sube el ZIP de toda la carpeta del proyecto.")
for T, p_ in P24.items():
    c = POR_PAPEL.get(f"T{T}")
    if p_ and c and abs(c["P"] / p_ - 1) > 0.005:
        print(f"⚠️  T = {T}: HEC-HMS recibió {c['P']:.2f} mm y tu capítulo 2 dice {p_:.1f} mm ({c['P'] - p_:+.2f} mm). "
              "HEC-HMS no usa la fila de las 00:00 (cada valor pertenece a la hora en que termina): pega la columna completa desde las 01:00. "
              "Para la sensibilidad puedes seguir así si todas las corridas de esa tormenta usan la misma lluvia; para el trabajo final, corrígela y vuelve a correr.")
""")

md(r"""
### ¿Qué corridas tengo y cuáles me faltan?
Las **obligatorias** son las de la parte 1, **dos calibraciones o más** (con el evento) y la tormenta de 25 años con el modelo
calibrado. Las cuatro de sensibilidad (con la tormenta de 25 años) completan el paso 6.
""")
code(r"""
def nombre_de(p): return POR_PAPEL[p]["nombre"] if p in POR_PAPEL else ""
LISTA = [("1", "P4_T10", "Tormenta de 10 años", nombre_de("T10"), "obligatoria", "Parte 1"), ("1", "P4_T25", "Tormenta de 25 años", nombre_de("T25"), "obligatoria", "Parte 1"),
         ("1", "P4_T100", "Tormenta de 100 años", nombre_de("T100"), "obligatoria", "Parte 1"), ("1", "P5_evento_inicial", "Evento, antes de calibrar", INICIAL["nombre"] if INICIAL else "", "obligatoria", "Parte 1"),
         ("1", "P3_T25_agregado", "Toda la cuenca como una subcuenca", nombre_de("T25 agregado"), "recomendada", "Parte 1")]
for i in range(max(2, len(CALIBS))): LISTA.append(("2", f"P5_calib_{i + 1}", "Calibración del evento", CALIBS[i]["nombre"] if i < len(CALIBS) else "", "obligatoria" if i < 2 else "adicional", "Bloque 5B"))
LISTA.append(("2", "P5_T25_calibrado", "Tormenta de 25 años con el modelo calibrado", nombre_de("T25 calibrado"), "obligatoria", "Bloque 5C"))
for p, n in (("CN-10", "P6_CN_menos10"), ("CN+10", "P6_CN_mas10"), ("Lag-20", "P6_Lag_menos20"), ("Lag+20", "P6_Lag_mas20")):
    LISTA.append(("2", n, "Sensibilidad de la tormenta de 25 años", nombre_de(p) or nombre_de(p.replace("20", "10")), "recomendada", "Paso 6"))      # también vale el retardo ±10 %
PLAN = pd.DataFrame([(a, b, c_, "✅ " + d if d else "⬜ falta", e, g) for a, b, c_, d, e, g in LISTA], columns=["Parte", "Corrida", "Para qué", "¿Está en tu proyecto?", "Tipo", "Dónde están sus valores"])
display(PLAN)
falta = [b for _, b, _, d, e, _ in LISTA if not d and e == "obligatoria"]
print("Te falta(n) por correr:", ", ".join(falta) if falta else "nada obligatorio. Puedes cerrar el capítulo 3.")
""")

md(r"""
---
## Pasos 1 y 2 · Parámetros con los que corrió el modelo · Sesión 3.1
> **Aula virtual:** *Práctica 3. Paso 1: esquema conceptual de la cuenca (subcuencas, tramos y punto de salida) y
> reconocimiento de HEC-HMS. Paso 2: configuración del proyecto de la cuenca con los parámetros del capítulo 2.*

El **CN efectivo** no se lee: se **despeja** de lo que hizo HEC-HMS. Si una subcuenca recibió $P$ y escurrió $P_e$, hay
un solo $S$ que cumple $P_e = (P-0{,}2S)^2/(P+0{,}8S)$, y $CN = 25\,400/(S+254)$. Debe coincidir con el que escribiste.
Si no coincide, tu Ia no es 0,2·S o hay un porcentaje impermeable.
""")
code(r"""
def cn_efectivo(P, Pe):
    # Despeja CN de P y Pe con Ia = 0,2 S (bisección: Pe baja cuando S sube)
    if not (0 < Pe < P): return np.nan
    a, b = 1e-6, P / 0.2
    for _ in range(80):
        m = (a + b) / 2
        if (P - 0.2 * m) ** 2 / (P + 0.8 * m) > Pe: a = m
        else: b = m
    return 25400 / ((a + b) / 2 + 254)

def leer_basin(ruta):
    # Archivo .basin: bloques 'Subbasin: nombre' … 'End:' con líneas 'Clave: valor'
    out, act = {}, None
    for ln in open(ruta, encoding="utf-8", errors="ignore"):
        k, sep, v = ln.strip().partition(":")
        if not sep: continue
        k, v = k.strip(), v.strip()
        if k in ("Basin", "Subbasin", "Reach", "Junction", "Sink", "Source", "Reservoir", "Diversion") and not ln.startswith(" "): act = out.setdefault((k, v), {})
        elif k == "End": act = None
        elif act is not None: act.setdefault(k, v)
    return out
BASIN = {}
for f in buscar(".basin"):
    b_ = leer_basin(f); BASIN[next((n for t, n in b_ if t == "Basin"), os.path.basename(f)[:-6])] = b_
def num(d, *claves):
    for k in claves:
        for kk, v in d.items():
            if kk.lower() == k.lower():
                try: return float(v)
                except ValueError: pass
    return np.nan
def parametros(c):
    b_ = BASIN.get(c["basin"], {}); f_ = []
    # El .basin guarda solo el último valor escrito: si otra corrida posterior del mismo grupo usa ese modelo, su retardo ya no se sabe
    pisado = any(o is not c and o["basin"] == c["basin"] and o["ejecutada"] > c["ejecutada"] for o in EVENTOS) if c in EVENTOS else False
    for n in c["subs"]:
        e = c["elem"][n]; p_ = b_.get(("Subbasin", n), {}); cn = cn_efectivo(e.get("Precipitation Total", 0), e.get("Excess Total", 0))
        f_.append((n, e["area"], 100 * e["area"] / A_KM2, cn, 0.2 * (25400 / cn - 254), num(p_, "Curve Number"), np.nan if pisado else num(p_, "Lag"), "sí" if e.get("Baseflow Volume", 0) > 0 else "no"))
    return pd.DataFrame(f_, columns=["Subcuenca", "Área (km²)", "% de la cuenca", "CN efectivo", "Ia (mm)", "CN en .basin", "Lag (min)", "¿Flujo base?"])

def cn_escrito(par):
    # El CN que escribiste (.basin), si es el que corrió; si no, el despejado de los resultados
    b_, e_ = par["CN en .basin"], par["CN efectivo"]
    return np.where((b_ - e_).abs() < 0.3, b_, e_).astype(float)

BASE = POR_PAPEL.get("T25") or next(iter(RES.values()))
PAR = parametros(BASE); CN_MEDIO = float(np.average(PAR["CN efectivo"], weights=PAR["Área (km²)"]))
print(f"Parámetros de {BASE['nombre']} (Basin Model {BASE['basin']}) · CN medio ponderado por área = {CN_MEDIO:.1f}")
display(PAR.dropna(axis=1, how="all").round(2))
TRA = [(n, d) for (t, n), d in BASIN.get(BASE["basin"], {}).items() if t == "Reach"]
if TRA: display(pd.DataFrame([(n, num(d, "Muskingum K"), num(d, "Muskingum x"), num(d, "Muskingum Steps", "Number of Subreaches")) for n, d in TRA],
                             columns=["Tramo", "Muskingum K (h)", "Muskingum X", "Subtramos"]))
else: print("ℹ️  Sin el archivo .basin no se leen el retardo ni el Muskingum: cópialos de HEC-HMS para tu tabla del apartado 3.1.")
""")

md(r"""
---
## Paso 3 · Tormenta de 25 años frente al hidrograma triangular del capítulo 2 · Sesión 3.2
> **Aula virtual:** *Práctica 3. Paso 3: simulación de la tormenta de 25 años y contraste con el hidrograma triangular
> del capítulo 2.*

El triangular se recalcula como en la Práctica 2, paso 4, con **la misma área, el mismo CN medio y la misma lluvia** que
usó HEC-HMS: $d_e = 2\sqrt{t_c}$, $t_p = d_e/2 + 0{,}6\,t_c$, $Q_p = 0{,}208\,A\,P_e/t_p$ y $t_b = 2{,}67\,t_p$. Así, la
diferencia sale del **método** y no de los datos: el triangular usa un solo bloque de lluvia; HEC-HMS, la tormenta de
24 h completa y el hidrograma unitario curvilíneo.
""")
code(r"""
def pe_scs(P, CN):
    S = 25400 / CN - 254; return (P - 0.2 * S) ** 2 / (P + 0.8 * S) if P > 0.2 * S else 0.0
def horas(c, t=None): return ((c["tpk"] if t is None else t) - c["ini"]) / pd.Timedelta(hours=1)
P3 = None; H25 = POR_PAPEL.get("T25 agregado") or POR_PAPEL.get("T25")
if H25 is None: print("·  Sin la corrida de 25 años: córrela en HEC-HMS (paso 3).")
elif TC_H is None: print("✍️  Escribe TC_H (tiempo de concentración del capítulo 1) en el bloque 1 para calcular el triangular.")
else:
    d_e = 2 * np.sqrt(TC_H); t_p = d_e / 2 + 0.6 * TC_H; t_b = 2.67 * t_p
    P_de = H25["P"] * (d_e / 24) ** 0.25; Pe_de = pe_scs(P_de, CN_MEDIO); Q_tri = 0.208 * A_KM2 * Pe_de / t_p
    print(f"Triangular a mano: de = {d_e:.2f} h · P(de) = {P_de:.1f} mm · Pe = {Pe_de:.1f} mm · tp = {t_p:.2f} h · Qp = {Q_tri:.0f} m³/s")
    P3 = pd.DataFrame([("Triangular a mano (U II)", Q_tri, Pe_de, f"{t_p:.1f} h desde que empieza el exceso"),
                       (f"HEC-HMS · {H25['nombre']}", H25["qp"], H25["vol"], f"{horas(H25):.1f} h desde el inicio de la simulación")],
                      columns=["Hidrograma", "Qp (m³/s)", "Volumen (mm)", "Tiempo al pico"])
    display(P3.round(1))
    print(f"HEC-HMS da {100 * (H25['qp'] / Q_tri - 1):+.0f} % de pico frente a tu triangular.")
    if H25["papel"] == "T25": print("ℹ️  Comparas con el modelo semidistribuido. Con una corrida del modelo agregado verías solo el efecto del método.")
    if H25["Q"] is not None:
        t0 = 12 - d_e / 2                                      # el bloque de lluvia, centrado en la hora 12 como en el cuaderno de insumos
        h_ = horas(H25, H25["Q"].index)
        fig, ax = plt.subplots(figsize=(11, 5))
        ax.plot(h_, H25["Q"], lw=2.4, color="crimson", label=f"HEC-HMS ({H25['nombre']}) · Qp = {H25['qp']:.0f} m³/s")
        ax.plot([t0, t0 + t_p, t0 + t_b], [0, Q_tri, 0], lw=1.6, ls="--", color="k", label=f"Triangular a mano (U II) · Qp = {Q_tri:.0f} m³/s")
        ax.set_xlabel("Horas desde el inicio de la simulación"); ax.set_ylabel("Caudal en la salida (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False)
        ax.set_title(f"Paso 3 · T = 25 años · {CUENCA}: HEC-HMS frente al triangular", fontweight="bold")
        plt.tight_layout(); plt.savefig("salidas/P3r_01_hms_vs_unidad2.png", dpi=150); plt.show()
""")

md(r"""
---
## Paso 4 · Tránsito por el cauce principal y tormentas de 10 y 100 años · Sesión 3.2
> **Aula virtual:** *Práctica 3. Paso 4: tránsito por el cauce principal en HEC-HMS y simulación de las tormentas de
> 10 y 100 años.*

- **Tabla de síntesis (Tabla 3.2 del capítulo).** $C = V/P$ dice qué fracción de la lluvia escurrió; $q = Q_p/A$ permite
  comparar tu cuenca con otras. En la última fila, compara cuánto crece la lluvia y cuánto crece el pico.
- **Quién aporta.** El pico de cada subcuenca y su caudal específico. Los picos **no se suman**: llegan a horas distintas.
- **Tramo.** El tránsito de Muskingum **atenúa** (1 − Qp salida / Qp entrada) y **retrasa** el pico; el volumen no cambia.
""")
code(r"""
COL = {10: "#5B9BB5", 25: "#1F6F8B", 100: "#12263A"}
DIS = {T: POR_PAPEL[f"T{T}"] for T in sorted(int(p[1:]) for p in POR_PAPEL if re.fullmatch(r"T\d+", p))}
P4 = SUBT = TRAMO = None
if DIS:
    P4 = pd.DataFrame([(T, c["P"], c["qp"], horas(c), c["vol"], c["vol"] / c["P"], c["qp"] / A_KM2) for T, c in DIS.items()],
                      columns=["T (años)", "P24 (mm)", "Qp (m³/s)", "Hora del pico (h)", "Volumen V (mm)", "C = V/P", "q (m³/s/km²)"])
    print("Tabla 3.2 · Síntesis de las tormentas de diseño en la salida"); display(P4.round(3))
    if len(DIS) > 1:
        T1, T2 = min(DIS), max(DIS); a_, b_ = P4.iloc[0], P4.iloc[-1]
        RAZON = {k: b_[k] / a_[k] for k in ("P24 (mm)", "Qp (m³/s)", "Volumen V (mm)")}
        print(f"Razón T{T2}/T{T1}: lluvia ×{RAZON['P24 (mm)']:.2f} · volumen ×{RAZON['Volumen V (mm)']:.2f} · pico ×{RAZON['Qp (m³/s)']:.2f}")
    f_ = []
    for T, c in DIS.items():
        for n in c["subs"]:
            e = c["elem"][n]
            f_.append((T, n, e["area"], e["Outflow Maximum"], horas(c, e["Outflow Maximum Time"]), e["Outflow Depth"], e["Outflow Depth"] / e["Precipitation Total"],
                       e["Outflow Maximum"] / e["area"], 100 * e["Outflow Volume"] / c["elem"][c["salida"]]["Outflow Volume"]))
    SUBT = pd.DataFrame(f_, columns=["T (años)", "Subcuenca", "Área (km²)", "Qp (m³/s)", "Hora del pico (h)", "Volumen (mm)", "C", "q (m³/s/km²)", "% del volumen total"])
    print("\nAporte de cada subcuenca"); display(SUBT.round(2))
    f_ = [(T, n, e["Inflow Maximum"], e["Outflow Maximum"], 100 * (1 - e["Outflow Maximum"] / e["Inflow Maximum"]),
           (e["Outflow Maximum Time"] - e["Inflow Maximum Time"]) / pd.Timedelta(hours=1), 100 * (e["Outflow Volume"] / e["Inflow Volume"] - 1))
          for T, c in DIS.items() for n, e in c["elem"].items() if e["tipo"] == "Reach"]
    if f_:
        TRAMO = pd.DataFrame(f_, columns=["T (años)", "Tramo", "Qp entrada (m³/s)", "Qp salida (m³/s)", "Atenuación (%)", "Retraso (h)", "Cambio de volumen (%)"])
        print(f"\nTránsito en el tramo (el retraso se lee en pasos de {BASE['dt']:g} h, el intervalo de cálculo)"); display(TRAMO.round(2))

    con_serie = {T: c for T, c in DIS.items() if c["Q"] is not None}
    fig, ax = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw={"width_ratios": [1.7, 1]})
    if con_serie:
        for T, c in con_serie.items(): ax[0].plot(horas(c, c["Q"].index), c["Q"], lw=2.2, color=COL.get(T), label=f"T = {T} años · Qp = {c['qp']:.0f} m³/s")
        agr = POR_PAPEL.get("T25 agregado")
        if agr and agr["Q"] is not None: ax[0].plot(horas(agr, agr["Q"].index), agr["Q"], lw=1.4, ls="--", color="crimson", label=f"Agregado T = 25 · Qp = {agr['qp']:.0f} m³/s")
        ax[0].set_xlabel("Horas desde el inicio de la simulación"); ax[0].set_ylabel("Caudal en la salida (m³/s)"); ax[0].legend(frameon=False); ax[0].set_title("Hidrogramas en la salida")
    else:                                                       # sin .dss: picos, no hidrogramas
        y_ = np.arange(len(DIS)); v = [c["qp"] for c in DIS.values()]
        ax[0].barh(y_, v, color=[COL.get(T, "#777") for T in DIS]); ax[0].set_yticks(y_, [f"T = {T} años" for T in DIS]); ax[0].set_xlim(0, max(v) * 1.25)
        for y, c in zip(y_, DIS.values()): ax[0].text(c["qp"], y, f"  {c['qp']:.0f} m³/s", va="center")
        ax[0].set_xlabel("Caudal pico en la salida (m³/s)"); ax[0].set_title("Caudal pico (sin .dss no hay hidrogramas)")
    ax[1].plot(P4["P24 (mm)"], P4["P24 (mm)"], ls=":", color="gray", label="Si toda la lluvia escurriera")
    ax[1].plot(P4["P24 (mm)"], P4["Volumen V (mm)"], "o-", color="#1F6F8B", lw=2, label="Volumen simulado")
    for _, r in P4.iterrows(): ax[1].annotate(f"T{int(r['T (años)'])} · C = {r['C = V/P']:.2f}", (r["P24 (mm)"], r["Volumen V (mm)"]), xytext=(0, -16), textcoords="offset points", fontsize=9, ha="center")
    ax[1].set_ylim(0, P4["P24 (mm)"].max() * 1.05); ax[1].margins(x=0.15); ax[1].set_xlabel("Lluvia de 24 h (mm)"); ax[1].set_ylabel("Escorrentía (mm)"); ax[1].legend(frameon=False, fontsize=9); ax[1].set_title("Lluvia y escorrentía")
    for a in ax: a.grid(alpha=0.3)
    fig.suptitle(f"Paso 4 · Tormentas de diseño · {CUENCA}", fontweight="bold"); plt.tight_layout(); plt.savefig("salidas/P3r_02_hidrogramas_diseno.png", dpi=150); plt.show()

    # Lluvia, pérdidas y caudal de la subcuenca que más aporta, y tránsito en el tramo (solo con .dss)
    c = DIS.get(25) or list(DIS.values())[-1]; n = max(c["subs"], key=lambda n: c["elem"][n]["Outflow Maximum"])
    per, exc, q_ = serie(c, n, "Precip Loss"), serie(c, n, "Precip Excess"), serie(c, n)
    if per is not None and exc is not None and q_ is not None:
        fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6), sharex=True, gridspec_kw={"height_ratios": [1, 1.6]})
        # la barra va al centro del intervalo que termina en su hora
        x_ = horas(c, per.index) - c["dt"] / 2; e_ = exc.reindex(per.index).fillna(0)
        a1.bar(x_, per, width=0.9 * c["dt"], color="#C9A58B", label="Pérdidas (se infiltra o se retiene)"); a1.bar(x_, e_, bottom=per, width=0.9 * c["dt"], color="#1F6F8B", label="Exceso (escurre)")
        a1.invert_yaxis(); a1.set_ylabel(f"Lluvia (mm en {c['dt']:g} h)"); a1.legend(frameon=False, fontsize=9)
        a2.plot(horas(c, q_.index), q_, color="#12263A", lw=2.2); a2.set_ylabel("Caudal (m³/s)"); a2.set_xlabel("Horas desde el inicio de la simulación")
        for a in (a1, a2): a.grid(alpha=0.3)
        fig.suptitle(f"{c['nombre']} · {n}: lluvia, pérdidas y caudal", fontweight="bold"); plt.tight_layout(); plt.savefig("salidas/P3r_03_lluvia_perdidas.png", dpi=150); plt.show()
    r_ = next((n for n, e in c["elem"].items() if e["tipo"] == "Reach"), None)
    qi, qo = (serie(c, r_, "Inflow"), serie(c, r_)) if r_ else (None, None)
    if qi is None and r_:                                        # si el tramo no guarda su entrada, es la salida de la unión de arriba
        u = [n for n, e in c["elem"].items() if e["tipo"] == "Junction" and abs(e["Outflow Maximum"] - c["elem"][r_]["Inflow Maximum"]) < 1e-3]
        qi = serie(c, u[0]) if u else None
    if qi is not None and qo is not None:
        fig, ax = plt.subplots(figsize=(10, 4.2))
        ax.plot(horas(c, qi.index), qi, lw=2, color="#5B9BB5", label=f"Entra al tramo · {qi.max():.0f} m³/s"); ax.plot(horas(c, qo.index), qo, lw=2, color="#12263A", label=f"Sale del tramo · {qo.max():.0f} m³/s")
        ax.set_xlabel("Horas desde el inicio de la simulación"); ax.set_ylabel("Caudal (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False); ax.set_title(f"Tránsito de Muskingum en {r_} · {c['nombre']}", fontweight="bold")
        plt.tight_layout(); plt.savefig("salidas/P3r_04_transito_tramo.png", dpi=150); plt.show()
else: print("·  Sin corridas de diseño (T10, T25, T100) todavía.")
""")

md(r"""
---
## Paso 5 · 5A · Calibración: desempeño del modelo frente al evento, ajustando el número de curva y el tiempo de retardo · Sesión 3.3
> **Aula virtual:** *Práctica 3. Paso 5: calibración del modelo con un evento observado o provisto, ajustando el número
> de curva y el tiempo de retardo.*

Los caudales observados son **medias diarias**, así que el cuaderno promedia el hidrograma de HEC-HMS por día y
compara día con día. Indicadores (Moriasi et al., 2007):

| Indicador | Fórmula | Ideal | Satisfactorio |
|---|---|---|---|
| Nash-Sutcliffe | $NSE = 1 - \dfrac{\sum (Q_{obs} - Q_{sim})^2}{\sum (Q_{obs} - \bar Q_{obs})^2}$ | 1 | > 0,50 |
| Raíz del error cuadrático medio | $RMSE = \sqrt{\overline{(Q_{obs} - Q_{sim})^2}}$ | 0 m³/s | lo más bajo posible |
| Sesgo | $PBIAS = 100\,\dfrac{\sum (Q_{obs} - Q_{sim})}{\sum Q_{obs}}$ | 0 % | ±25 % |
| Error en el pico | $100\,(Q_{p,sim} - Q_{p,obs})/Q_{p,obs}$ | 0 % | ±20 % |

**¿Por qué calculo cada hora si mis datos son diarios?** Porque son dos cosas distintas: cada cuánto **mides** y cada cuánto **calcula** el modelo.

| Qué | Intervalo | Dónde está | ¿Lo cambias? |
|---|---|---|---|
| Lluvia del evento | 1 día | Pluviómetro `P_evento` | **No** |
| Caudal observado | 1 día | `Q_observado`, o el que descarga el cuaderno | **No** |
| Cálculo de HEC-HMS | 15 minutos o 1 hora | `Control_Evento`, *Time Interval* | **Sí**, si está en 1 día |

- **No inventas datos.** HEC-HMS reparte la lluvia de cada día en partes iguales. *Ejemplo inventado:* 24 mm en un día son 1 mm cada hora.
- **Por qué hace falta.** Tu cuenca responde en pocas horas (el retardo). Con un paso de 1 día, el modelo no puede dibujar la subida
  ni la bajada de la crecida. El hidrograma unitario del SCS pide un paso de hasta 0,29 veces el retardo.
- **Cómo se compara.** El cuaderno promedia el caudal simulado de cada día y lo compara con el observado de ese día. El NSE, el RMSE y el
  PBIAS salen de esos **promedios diarios**.
- **Límite.** No sabes a qué hora llovió. Por eso la hora del pico y el pico instantáneo del evento no se pueden comprobar: decláralo en el 3.4.

**Con datos diarios, «satisfactorio» no siempre es posible.** El cuaderno de insumos imprime el **NSE alcanzable** de tu
evento (la prueba rápida). Tu meta es acercarte a ese valor con una calibración ordenada y registrada.

**De dónde sale el caudal observado.** Si en HEC-HMS asignaste `Q_observado` a la salida, se usa esa serie. Si no, el
cuaderno descarga el caudal diario de GEOGloWS corregido (el de la Práctica 1, paso 3) para los días de tu evento: es un
**evento provisto**, no medido en tu río, y así debes declararlo.

**Humedad antecedente.** Con la lluvia de los 5 días anteriores se clasifica el suelo (AMC I seco, II normal, III húmedo).
Compara el CN que usaste con el que le tocaría: si tu mejor CN es otro, eso es parte de tu discusión.

**PBIAS positivo = el modelo subestima.** Calibra **un parámetro a la vez**, ajustando el **número de curva** y el
**tiempo de retardo**: el CN mueve sobre todo el volumen y el pico; el retardo mueve el momento del pico y su forma.
""")
code(r"""
import geopandas as gpd
from shapely.geometry import MultiPoint
from shapely.ops import voronoi_diagram
DATOS = "https://raw.githubusercontent.com/crispaliz/datos-manabi/main"
UNIR = lambda g: g.union_all() if hasattr(g, "union_all") else g.unary_union
# 1) Lluvia media diaria (Thiessen, estaciones a 20 km, como en la Práctica 2)
gp = [f for f in buscar(".gpkg") if os.path.basename(f).startswith("cuenca_")]
CU = UNIR((gpd.read_file(gp[-1], layer="cuenca") if gp else gpd.read_file(f"{DATOS}/cuencas_oficiales.geojson").query("cuenca == @CUENCA")).to_crs(32717).geometry)
EST = pd.read_csv(f"{DATOS}/precipitacion/estaciones_lluvia_diaria.csv")
LL = pd.read_csv(f"{DATOS}/precipitacion/lluvia_diaria_1964_2018.csv", parse_dates=["fecha"], index_col="fecha")
gest = gpd.GeoDataFrame(EST, geometry=gpd.points_from_xy(EST.x_utm, EST.y_utm), crs=32717); usa = gest[gest.distance(CU) <= 20000]
W = {}
for celda in voronoi_diagram(MultiPoint(list(usa.geometry)), envelope=CU.buffer(40000)).geoms:
    k = usa.geometry.apply(celda.contains).values.nonzero()[0]; a = celda.intersection(CU).area
    if len(k) and a > 0: W[usa.iloc[k[0]].codigo] = a
W = pd.Series(W); W = W / W.sum(); COB = LL[W.index].notna().mul(W).sum(axis=1)
P_DIA = (LL[W.index] * W).sum(axis=1) / COB.where(COB > 0)
print(f"Lluvia diaria: {len(W)} estaciones, sobre {'tu cuenca (.gpkg)' if gp else 'la cuenca oficial (no subiste tu .gpkg)'}")
# 2) Caudal diario de GEOGloWS corregido, llevado a tu salida por área (como en la Práctica 1, paso 3)
DQ = f"{DATOS}/caudales"; SAL = pd.read_csv(f"{DQ}/salidas_cuencas.csv").set_index("cuenca"); ESTQ = pd.read_csv(f"{DQ}/estaciones_hidrologicas.csv").set_index("estacion_id")
GEO = pd.read_csv(f"{DQ}/geoglows_simulado_1980_2023.csv", parse_dates=["fecha"], index_col="fecha"); COR = pd.read_csv(f"{DQ}/geoglows_corregido_estaciones_1980_2023.csv", parse_dates=["fecha"], index_col="fecha")
EQ = ESTACION_Q or {"Carrizal": "H229", "Chone": "H229", "Portoviejo": "H1081", "Jipijapa": "H272", "Ayampe": "H267", "Jama": None}[CUENCA]
s_sal = GEO[str(int(SAL.loc[CUENCA, "comid_salida"]))]
if EQ and EQ in COR:
    s_est = GEO[str(int(ESTQ.loc[EQ, "comid_geoglows"]))]; razon = s_sal.groupby(s_sal.index.month).mean() / s_est.groupby(s_est.index.month).mean()
    Q_DIA = COR[EQ] * COR.index.month.map(razon).values; ORIGEN_QD = f"evento provisto: GEOGloWS corregido en {EQ} ({ESTQ.loc[EQ, 'calidad_correccion']}), llevado a la salida"
else: Q_DIA = s_sal.copy(); ORIGEN_QD = "evento provisto: GEOGloWS SIN corregir (úsalo con cautela y decláralo)"
Q_DIA = Q_DIA * A_KM2 / SAL.loc[CUENCA, "area_oficial_km2"]; ORIGEN_EV = ORIGEN_QD

def diario(q):
    # Media diaria; el valor de las 24:00 cuenta para el día que termina
    q = q.copy(); q.index = q.index - pd.Timedelta(seconds=1); q = q[q.index >= q.index[0].normalize() + pd.Timedelta(days=1)] if q.index[0].hour == 23 else q
    return q.groupby(q.index.normalize()).mean()
def calificar(nse, pb):
    if nse > 0.75 and abs(pb) < 10: return "muy bueno"
    if nse > 0.65 and abs(pb) < 15: return "bueno"
    if nse > 0.50 and abs(pb) < 25: return "satisfactorio"
    return "insatisfactorio"
QOBS = POBS = CAL = FINAL = P5D = None
if EVENTOS:
    e0 = EVENTOS[0]; dias = pd.date_range(e0["ini"].normalize(), (e0["fin"] - pd.Timedelta(seconds=1)).normalize())
    obs_hms = next((s for s in (serie(c, c["salida"], k) for c in EVENTOS for k in c["elem"][c["salida"]]["series"] if re.search("observed", k, re.I) and re.search("flow", k, re.I)) if s is not None), None)
    if obs_hms is not None: QOBS = diario(obs_hms).reindex(dias); ORIGEN_EV = "Q_observado de tu proyecto de HEC-HMS"
    else: QOBS = Q_DIA.reindex(dias)
    POBS = P_DIA.reindex(dias); P5D = float(P_DIA.reindex(pd.date_range(dias[0] - pd.Timedelta(days=5), periods=5)).sum())
    AMC = "I (seca)" if P5D < 36 else ("III (húmeda)" if P5D > 53 else "II (normal)")
    cn_amc = 4.2 * CN_MEDIO / (10 - 0.058 * CN_MEDIO) if AMC[:2] == "I " else (23 * CN_MEDIO / (10 + 0.13 * CN_MEDIO) if AMC[:3] == "III" else CN_MEDIO)
    print(f"Evento {dias[0]:%d/%m/%Y} a {dias[-1]:%d/%m/%Y} · caudal: {ORIGEN_EV}")
    print(f"Lluvia de los 5 días previos: {P5D:.0f} mm → AMC {AMC}: al CN medio de diseño ({CN_MEDIO:.1f}) le tocaría {cn_amc:.1f}")
    if QOBS.notna().sum() < 5: print("⚠️  No hay caudal observado para esas fechas: asigna Q_observado en HEC-HMS o revisa la ventana del evento.")
    if abs(e0["P"] / POBS.sum() - 1) > 0.05: print(f"⚠️  HEC-HMS recibió {e0['P']:.1f} mm y la lluvia de esos días suma {POBS.sum():.1f} mm: revisa el pluviómetro del evento.")
    vobs = QOBS.sum() * 86.4 / A_KM2; f_ = []
    for c in EVENTOS:
        par = parametros(c); s = diario(c["Q"]) if c["Q"] is not None else None
        d_pico = (c["tpk"] - pd.Timedelta(seconds=1)).normalize(); r = {"Corrida": c["nombre"], "Δt (h)": c["dt"], "CN medio": np.average(par["CN efectivo"], weights=par["Área (km²)"]),
             "Lag medio (min)": np.average(par["Lag (min)"], weights=par["Área (km²)"]), "Qp simulado (m³/s)": c["qp"], "V simulado (mm)": c["vol"],
             "Error en el volumen (%)": 100 * (c["vol"] / vobs - 1), "Desfase del pico (días)": (d_pico - QOBS.idxmax()).days}
        if s is not None:
            d = pd.concat([QOBS.rename("o"), s.rename("s")], axis=1).dropna(); o, m = d.o, d.s
            r.update({"Qp simulado (m³/s)": m.max(), "NSE": 1 - ((o - m) ** 2).sum() / ((o - o.mean()) ** 2).sum(), "RMSE (m³/s)": np.sqrt(((o - m) ** 2).mean()), "PBIAS (%)": 100 * (o - m).sum() / o.sum()})
            r["Desempeño"] = calificar(r["NSE"], r["PBIAS (%)"])
        r["Error en el pico (%)"] = 100 * (r["Qp simulado (m³/s)"] / QOBS.max() - 1); f_.append(r)
        if c["dt"] >= 6: print(f"⚠️  {c['nombre']} se corrió con Δt = {c['dt']:g} h. El hidrograma unitario del SCS necesita Δt ≤ 0,29·Lag: "
                               "repite la corrida con 15 minutos o 1 hora en Control Specifications (la lluvia puede seguir siendo diaria).")
    CAL = pd.DataFrame(f_).set_index("Corrida")
    print(f"\nObservado: pico diario {QOBS.max():.1f} m³/s el {QOBS.idxmax():%d/%m/%Y} · volumen {vobs:.1f} mm"); display(CAL.dropna(axis=1, how="all").round(2))
    con = [c for c in EVENTOS if c["Q"] is not None]
    if not con: print("ℹ️  Sin el .dss del evento no hay NSE, RMSE ni PBIAS. El pico simulado es el instantáneo del resumen; el observado es una media diaria.")
    FINAL = SIM_FINAL if SIM_FINAL in CAL.index else (CAL.NSE.idxmax() if "NSE" in CAL else CAL.index[-1])
    if SIM_FINAL and FINAL != SIM_FINAL: print(f"⚠️  No encuentro la corrida SIM_FINAL = {SIM_FINAL}.")
    print("Corrida final:", FINAL, "(la de mejor NSE; si otra equilibra mejor el NSE y el PBIAS, escríbela en SIM_FINAL)" if len(EVENTOS) > 1 and not SIM_FINAL else "")
    if len({c["basin"] for c in EVENTOS}) < len(EVENTOS):
        print("⚠️  Varias corridas del evento usan el mismo Basin Model: HEC-HMS solo guarda sus últimos valores y el retardo de las anteriores se pierde. Haz una copia del Basin Model para cada calibración.")
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6.5), sharex=True, gridspec_kw={"height_ratios": [1, 2.6]})
    medio = pd.Timedelta(hours=12)
    a1.bar(POBS.index + medio, POBS, width=0.8, color="#5B9BB5"); a1.invert_yaxis(); a1.set_ylabel("Lluvia (mm/día)")
    a2.plot(QOBS.index + medio, QOBS, "o-", color="k", lw=1, ms=6, label="Observado o provisto (media diaria)", zorder=5)
    for c in con:
        s = diario(c["Q"]); final = c["nombre"] == FINAL
        a2.plot(s.index + medio, s, lw=2.4 if final else 1, alpha=1 if final else 0.6, color="crimson" if final else None, label=f"{c['nombre']} (media diaria) · NSE {CAL.loc[c['nombre'], 'NSE']:.2f}")
    if not con:
        for c in EVENTOS: a2.plot((c["tpk"] - pd.Timedelta(seconds=1)).normalize() + medio, c["qp"], "D", ms=9, label=f"Pico de {c['nombre']}: {c['qp']:.0f} m³/s")
    a2.set_ylabel("Caudal (m³/s)"); a2.legend(frameon=False, fontsize=9)
    a2.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%d/%m"))
    for a in (a1, a2): a.grid(alpha=0.3)
    fig.suptitle(f"Paso 5 · Evento de {dias[0]:%m/%Y} · {CUENCA}", fontweight="bold"); plt.tight_layout(); plt.savefig("salidas/P3r_05_calibracion.png", dpi=150); plt.show()
else: print("·  Sin corridas del evento todavía (paso 5).")
""")

md(r"""
### 5B · Con qué valores corro las calibraciones (solo el evento)
Se calibra **solo con el evento**, porque es la única corrida que se puede comparar con un caudal observado. Las tormentas de
diseño no tienen caudal con que compararlas. Aquí **no** se prueba hacia arriba y hacia abajo, como en la sensibilidad: la comparación con el río
dice hacia dónde mover cada parámetro, uno a la vez.

- **`P5_calib_1` (número de curva).** El CN manda en el **volumen**. El cuaderno busca el factor que, aplicado a los CN de
  todas las subcuencas, hace que el volumen simulado sea el observado, y recalcula el Ia. El retardo no cambia. El factor se
  limita a ±30 %. Si pasa de ±15 %, el problema no es solo el CN (humedad antecedente, lluvia, caudal provisto) y eso se discute.
- **`P5_calib_2` (retardo).** El retardo manda en la **hora y la forma** del pico. Se dejan el CN y el Ia de `P5_calib_1` y el
  retardo cambia 20 %: **menor** si tu pico llega tarde o es bajo; **mayor** si llega temprano o es alto. Es **un solo**
  sentido, el que acerca tu pico al observado, y es un primer tanteo.

**¿Por qué el CN de `P5_calib_1` no es el que tenías?** Porque calibrar es justamente cambiarlo hasta que el modelo dé el volumen del
río. El CN original es el que tenía tu corrida del evento inicial; el nuevo sale de compararla con el río. El cuaderno lo hace en cuatro pasos y
muestra la tabla:
1. Compara el volumen simulado con el observado y ve cuánto sobra o falta.
2. Prueba un **mismo factor** para el CN de todas las subcuencas: CN nuevo = CN original × factor.
3. Con cada CN nuevo calcula $S = 25\,400/CN - 254$, $Ia = 0{,}2\,S$ y la escorrentía $P_e = (P - Ia)^2/(P + 0{,}8\,S)$.
4. Se queda con el factor que iguala el volumen de toda la cuenca.

| | Calibración 1 | Sensibilidad |
|---|---|---|
| Pregunta | ¿Qué CN reproduce el volumen del río? | ¿Cuánto se mueve el pico si el CN cambia? |
| Cambio del CN | El que **resulte** de tu evento | **±10 %** fijo |
| Tormenta | Evento | T25 |

Son **puntos de partida**, no la respuesta. Si puedes mejorar, corre `P5_calib_3`, `P5_calib_4`… y defiende por qué paraste.

**En HEC-HMS, paso a paso:**
1. Clic derecho sobre el Basin Model `Semidistribuido_Evento` → **Create Copy** → nómbralo `Evento_Calib_1`.
2. En cada subcuenca de la copia: pestaña *Loss*, escribe **Curve Number** e **Initial Abstraction** de la tabla `P5_calib_1`.
   No toques el retardo.
3. En el Meteorologic Model `Evento`, pestaña *Basins*: **Include Subbasins: Yes** para `Evento_Calib_1`. Revisa que cada
   subcuenca tenga su pluviómetro.
4. **Compute → Create Compute → Simulation Run**: `P5_calib_1`, con `Evento_Calib_1`, `Evento` y `Control_Evento`. Córrela.
5. Clic derecho sobre `Evento_Calib_1` → **Create Copy** → `Evento_Calib_2`. Ahora cambia solo **Lag Time** (pestaña
   *Transform*) con la tabla `P5_calib_2`. Repite los puntos 3 y 4 y corre `P5_calib_2`.

Usa una **copia por corrida**: si editas el mismo modelo, HEC-HMS borra los valores anteriores.
""")
code(r"""
PROP = DEDONDE = None
ia = lambda cn: 0.2 * (25400 / cn - 254)
def valores(cns, lags, factor_cn, factor_lag):
    cn = np.minimum(np.asarray(cns, float) * factor_cn, 98).round(2); return cn, ia(cn).round(2), (np.asarray(lags, float) * factor_lag).round(1)
HOJA = {}                                                       # hoja de valores: una tabla por corrida, para copiar en HEC-HMS
def copiar(corrida, origen, copia, met, control, subs, v, cambia):
    t = pd.DataFrame({"Subcuenca": list(subs), "Curve Number": v[0], "Initial Abstraction (mm)": v[1], "Lag Time (min)": v[2]})
    HOJA[corrida] = t.assign(**{"Corrida": corrida, "Copia de": origen, "Nombre de la copia": copia, "Meteorologic Model": met, "Control": control, "Qué cambia": cambia})
    print(f"\n▶ {corrida} · cambia: {cambia}\n  Copia «{origen}» como «{copia}» · Meteorologic Model «{met}» · Control «{control}»"); display(t)
if INICIAL is None: print("·  Primero corre el evento inicial (parte 1).")
else:
    pi_ = parametros(INICIAL); ar = pi_["Área (km²)"].values; cn0 = cn_escrito(pi_)
    LAG0 = pi_["Lag (min)"].fillna(parametros(BASE).set_index("Subcuenca")["Lag (min)"].reindex(pi_.Subcuenca).reset_index(drop=True)).values      # si se perdió, el de diseño
    pt = np.array([INICIAL["elem"][n]["Precipitation Total"] for n in pi_.Subcuenca])
    exceso = lambda f: float(np.average([pe_scs(p, min(c * f, 98)) for p, c in zip(pt, cn0)], weights=ar))
    meta = exceso(1) - (INICIAL["vol"] - vobs)                    # el exceso debe cambiar lo que le sobra o le falta al volumen
    def buscar_factor(cns, objetivo):
        a_, b_ = 0.70, 1.30
        for _ in range(60):
            m_ = (a_ + b_) / 2
            if np.average([pe_scs(p, min(c * m_, 98)) for p, c in zip(pt, cns)], weights=ar) < objetivo: a_ = m_
            else: b_ = m_
        return (a_ + b_) / 2
    F_CN = buscar_factor(cn0, meta)
    c1 = CALIBS[0] if CALIBS else None; ref = CAL.loc[(c1 or INICIAL)["nombre"]]
    pico_rel = (ref["Qp simulado (m³/s)"] * (1 if c1 else exceso(F_CN) / exceso(1))) / QOBS.max()       # pico que queda después de cambiar el CN
    desf = ref["Desfase del pico (días)"]; F_LAG = 0.8 if desf > 0 or (desf == 0 and pico_rel < 1) else 1.2
    motivo = "tu pico llega tarde" if desf > 0 else ("tu pico llega temprano" if desf < 0 else ("el pico quedaría bajo" if pico_rel < 1 else "el pico quedaría alto"))
    print(f"Volumen observado {vobs:.1f} mm · simulado en {INICIAL['nombre']} {INICIAL['vol']:.1f} mm ({100 * (INICIAL['vol'] / vobs - 1):+.0f} %)")
    print(f"P5_calib_1: CN × {F_CN:.3f} ({100 * (F_CN - 1):+.1f} %), retardo sin cambio.")
    if abs(F_CN - 1) > 0.15: print(f"⚠️  Es un cambio grande. Suele indicar que la humedad antecedente supuesta (AMC {AMC}) no representa ese día, o que la lluvia o el caudal provisto tienen error. Discútelo en tu capítulo." + (" Además llegó al límite de ±30 %: el volumen no se cierra solo con el CN." if F_CN < 0.701 or F_CN > 1.299 else ""))
    print(f"P5_calib_2: el CN de P5_calib_1 y retardo × {F_LAG} ({motivo}).")
    if abs(F_CN - 1) < 0.01: print("ℹ️  El volumen ya cierra: el CN casi no cambia. Usa P5_calib_1 para retardo × 0,8 y P5_calib_2 para retardo × 1,2, y compara.")
    if INICIAL["dt"] >= 6: print(f"⚠️  Antes, cambia Time Interval a 15 minutos en el Control del evento y repite {INICIAL['nombre']}: con Δt = {INICIAL['dt']:g} h el pico y su hora no son confiables, y el sentido del cambio del retardo puede ser otro.")
    v1 = valores(cn0, LAG0, F_CN, 1); v2 = valores(cn0, LAG0, F_CN, F_LAG)
    if c1:                                                      # ya corriste la primera: la segunda parte de lo que usaste
        p1 = parametros(c1); v2 = valores(cn_escrito(p1), p1["Lag (min)"].fillna(pd.Series(LAG0)), 1, F_LAG)
    PROP = pd.DataFrame({"Subcuenca": pi_.Subcuenca, "CN inicial": cn0.round(2), "Ia inicial (mm)": ia(cn0).round(2), "Lag inicial (min)": LAG0.round(1)})
    print(f"\nDe aquí partes · {INICIAL['nombre']} (Basin Model «{INICIAL['basin']}»)"); display(PROP)
    cn1 = np.minimum(cn0 * F_CN, 98); esc = lambda cns: np.array([pe_scs(p, c) for p, c in zip(pt, cns)]); e0_, e1_ = esc(cn0), esc(cn1)
    DEDONDE = pd.DataFrame({"Subcuenca": [*pi_.Subcuenca, "Toda la cuenca (media por área)"], "Área (km²)": [*ar, ar.sum()], "Lluvia del evento (mm)": [*pt, np.average(pt, weights=ar)],
        "CN original": [*cn0, np.average(cn0, weights=ar)], "Factor": [F_CN] * (len(ar) + 1), "CN nuevo": [*cn1, np.average(cn1, weights=ar)],
        "Escorrentía antes (mm)": [*e0_, np.average(e0_, weights=ar)], "Escorrentía después (mm)": [*e1_, np.average(e1_, weights=ar)]})
    print("\n¿De dónde sale el CN de P5_calib_1? CN nuevo = CN original × factor. El factor es el mismo en todas las subcuencas")
    print(f"y se busca hasta que la escorrentía de toda la cuenca baje o suba lo que le falta al volumen: {e0_ @ ar / ar.sum():.1f} − ({INICIAL['vol']:.1f} − {vobs:.1f}) = {meta:.1f} mm.")
    display(DEDONDE.round({"Área (km²)": 1, "Lluvia del evento (mm)": 2, "CN original": 2, "Factor": 4, "CN nuevo": 2, "Escorrentía antes (mm)": 1, "Escorrentía después (mm)": 1}))
    # ¿Y si el evento hubiera partido de otro CN? Cambia el factor; el CN al que se llega, casi no
    cd_ = pd.Series(cn_escrito(parametros(BASE)), index=parametros(BASE).Subcuenca).reindex(pi_.Subcuenca).values
    if not AMC.startswith("II (") and not np.isnan(cd_).any():
        ca_ = 4.2 * cd_ / (10 - 0.058 * cd_) if AMC.startswith("I (") else 23 * cd_ / (10 + 0.13 * cd_)
        med = lambda x: np.average(x, weights=ar); f_ = []
        for q_, c_ in (("CN de diseño (AMC II)", cd_), (f"CN del evento (AMC {AMC})", ca_)):
            k_ = buscar_factor(c_, meta); f_.append((q_, med(c_), med([pe_scs(p, c) for p, c in zip(pt, c_)]), k_, med(np.minimum(c_ * k_, 98))))
        PARTIDA = pd.DataFrame(f_, columns=["Si el evento inicial parte del…", "CN medio de partida", "Escorrentía con ese CN (mm)", "Factor", "CN medio al que llega"])
        tope = any(x < 0.701 or x > 1.299 for x in PARTIDA["Factor"])
        print("\n¿Importa de qué CN parte el evento inicial? " + ("Aquí sí: uno de los factores llegó al límite de ±30 % y no cierra el volumen." if tope else "Cambia el factor, pero el CN al que se llega es casi el mismo, porque lo fija el volumen del río:")); display(PARTIDA.round({"CN medio de partida": 1, "Escorrentía con ese CN (mm)": 1, "Factor": 3, "CN medio al que llega": 1}))
        cual = "de diseño" if abs(med(cn0) - med(cd_)) < abs(med(cn0) - med(ca_)) else "del evento"
        print(f"Tu {INICIAL['nombre']} corrió con CN medio {med(cn0):.1f}: es el {cual}. Dilo así en el apartado 3.4.")
    copiar("P5_calib_1", INICIAL["basin"], "Evento_Calib_1", INICIAL["met"], INICIAL["control"], pi_.Subcuenca, v1, "CN e Ia")
    copiar("P5_calib_2", c1["basin"] if c1 else "Evento_Calib_1", "Evento_Calib_2", INICIAL["met"], INICIAL["control"], pi_.Subcuenca, v2, "solo el retardo")
    print(f"Llevas {len(CALIBS)} calibración(es)." + (" Necesitas al menos dos." if len(CALIBS) < 2 else " Tienes el mínimo; sigue solo si puedes explicar qué mejorarías."))
""")

md(r"""
### 5C · Tormenta de 25 años con el modelo calibrado
La calibración sirve si cambia algo: aquí se vuelve a correr **una** tormenta de diseño, la de 25 años, con lo que aprendiste del
evento. Las de 10 y 100 años no se repiten. Se corre **después** de elegir tu calibración final.

- **Retardo:** se aplica el mismo factor que usaste entre el evento inicial y tu calibración final.
- **Número de curva:** el diseño usa el suelo en condición normal (AMC II) y tu evento pudo ocurrir con el suelo más seco o más
  húmedo. Por eso solo se corrige lo que la humedad **no** explica. Si tu CN calibrado queda **entre** el CN de diseño y el CN
  con que empezó el evento, la humedad basta para explicarlo y el CN de diseño **no cambia**. Si queda **fuera** de ese
  rango, el CN de diseño se corrige en la proporción en que se sale.

*Ejemplo:* diseño 71, evento inicial 85 (suelo húmedo), calibrado 66. Como 66 es menor que 71, el factor es 66/71 = 0,93. Si
el calibrado fuera 78, quedaría entre 71 y 85 y el factor sería 1.

**En HEC-HMS:** copia `Semidistribuido` como `Semidistribuido_Calibrado` y escribe el CN, el Ia y el retardo de la tabla. En el
Meteorologic Model `Diseno_T25` pon **Include Subbasins: Yes** para la copia. Corre `P5_T25_calibrado` con `Control_Diseno` y
vuelve a subir el proyecto.

> **Límite que debes escribir en tu capítulo.** El evento suele ser mucho menor que la tormenta de 25 años y tiene datos
> diarios: aplicar su calibración al diseño es una **extrapolación**. Por eso se presentan los dos resultados, antes y después.
""")
code(r"""
DISCAL = PCAL = None
if INICIAL is None or not CALIBS: print("·  Primero corre tus calibraciones (5B): de ellas salen los parámetros de diseño calibrados.")
elif FINAL == INICIAL["nombre"]: print(f"ℹ️  Tu mejor corrida sigue siendo {FINAL}: ninguna calibración la mejoró en NSE. Prueba otra, o elige en SIM_FINAL la que equilibre mejor el volumen.")
else:
    pf_ = parametros(RES[FINAL]); pd_ = parametros(BASE)
    cf, ci, cd = (float(np.average(x, weights=w)) for x, w in ((cn_escrito(pf_), ar), (cn0, ar), (cn_escrito(pd_), pd_["Área (km²)"])))
    lo, hi = min(ci, cd), max(ci, cd); FC = cf / lo if cf < lo else (cf / hi if cf > hi else 1.0); lf = pf_["Lag (min)"]
    FL = float(np.average(lf, weights=ar) / np.average(LAG0, weights=ar)) if lf.notna().all() else np.nan
    print(f"CN medio: diseño {cd:.1f} · {INICIAL['nombre']} {ci:.1f} · {FINAL} {cf:.1f} → factor para el diseño: CN × {FC:.3f} · retardo × {FL:.2f}")
    if FC == 1: print("ℹ️  Tu CN calibrado queda dentro de lo que explica la humedad del suelo: el CN de diseño no cambia.")
    if FC == 1 and FL == 1: print("ℹ️  El diseño calibrado es igual al inicial: no hace falta repetir la tormenta. Escríbelo como resultado.")
    if np.isnan(FL): print("⚠️  No se puede leer el retardo de tu calibración final (falta el .basin o lo pisó otra corrida): usa el factor que anotaste."); FL = 1.0
    if BASE["papel"] != "T25": print("⚠️  Falta la tormenta de 25 años inicial: es la base de esta tabla.")
    v = valores(cn_escrito(pd_), pd_["Lag (min)"], FC, FL)
    PCAL = pd.DataFrame({"Subcuenca": pd_.Subcuenca, "CN de diseño": cn_escrito(pd_).round(2), "Lag de diseño (min)": pd_["Lag (min)"].round(1), "CN calibrado": v[0], "Ia calibrada (mm)": v[1], "Lag calibrado (min)": v[2]})
    copiar("P5_T25_calibrado", BASE["basin"], "Semidistribuido_Calibrado", BASE["met"], BASE["control"], pd_.Subcuenca, v, "CN, Ia y retardo calibrados")
PARES = {T: (c, POR_PAPEL[f"T{T} calibrado"]) for T, c in DIS.items() if f"T{T} calibrado" in POR_PAPEL}
if PARES:
    DISCAL = pd.DataFrame([(T, a["qp"], b["qp"], 100 * (b["qp"] / a["qp"] - 1), horas(a), horas(b), a["vol"], b["vol"], b["vol"] / b["P"]) for T, (a, b) in PARES.items()],
                          columns=["T (años)", "Qp inicial (m³/s)", "Qp calibrado (m³/s)", "Cambio del pico (%)", "Hora del pico inicial (h)", "Hora del pico calibrado (h)", "V inicial (mm)", "V calibrado (mm)", "C calibrado"])
    print("\nDiseño antes y después de calibrar"); display(DISCAL.round(2))
    if PCAL is not None:
        for T, (a, b) in PARES.items():
            usado = parametros(b).set_index("Subcuenca")["CN efectivo"].reindex(PCAL.Subcuenca).values
            if np.nanmax(np.abs(usado - PCAL["CN calibrado"].values)) > 1: print(f"⚠️  {b['nombre']} corrió con CN {', '.join(f'{x:.1f}' for x in usado)}, distintos de la tabla de arriba: revisa sus valores o explica por qué.")
    y_ = np.arange(len(PARES)); fig, ax = plt.subplots(1, 2, figsize=(14, 4.8), gridspec_kw={"width_ratios": [1.7, 1]})
    for T, (a, b) in PARES.items():
        if a["Q"] is not None and b["Q"] is not None:
            ax[0].plot(horas(a, a["Q"].index), a["Q"], ls="--", lw=1.4, color=COL.get(T), label=f"T = {T} · inicial"); ax[0].plot(horas(b, b["Q"].index), b["Q"], lw=2.4, color=COL.get(T), label=f"T = {T} · calibrado")
    ax[0].set_xlabel("Horas desde el inicio de la simulación"); ax[0].set_ylabel("Caudal en la salida (m³/s)"); ax[0].set_title("Hidrogramas en la salida")
    if ax[0].lines: ax[0].legend(frameon=False, fontsize=9)
    else: ax[0].text(0.5, 0.5, "Sin .dss no hay hidrogramas", ha="center", transform=ax[0].transAxes)
    ax[1].bar(y_ - 0.2, DISCAL["Qp inicial (m³/s)"], 0.4, color="#B8C9D1", label="Inicial"); ax[1].bar(y_ + 0.2, DISCAL["Qp calibrado (m³/s)"], 0.4, color="#1F6F8B", label="Calibrado")
    for y, r in zip(y_, DISCAL.itertuples()): ax[1].text(y + 0.2, r[3], f"{r[4]:+.0f} %", ha="center", va="bottom", fontsize=9)
    ax[1].set_xticks(y_, [f"T = {T}" for T in PARES]); ax[1].margins(y=0.18); ax[1].set_ylabel("Caudal pico (m³/s)"); ax[1].legend(frameon=False, fontsize=9); ax[1].set_title("Caudal pico")
    for a in ax: a.grid(alpha=0.3)
    fig.suptitle(f"Paso 5C · Diseño antes y después de calibrar · {CUENCA}", fontweight="bold"); plt.tight_layout(); plt.savefig("salidas/P3r_08_diseno_calibrado.png", dpi=150); plt.show()
elif DIS: print("·  Sin la tormenta de 25 años calibrada todavía: corre P5_T25_calibrado.")
""")

md(r"""
---
## Paso 6 · Sensibilidad del caudal pico de 25 años · Sesión 3.3
> **Aula virtual:** *Práctica 3. Paso 6: sensibilidad del caudal pico de 25 años al número de curva y al tiempo de retardo.*

Cada corrida cambia **un** parámetro respecto de la corrida de 25 años. El **índice de sensibilidad** es el cambio relativo del
pico dividido entre el cambio relativo del parámetro: $IS = (\Delta Q_p/Q_p)/(\Delta x/x)$. Si |IS| > 1, el pico
reacciona **más** que el parámetro: ese parámetro hay que medirlo con más cuidado. *Ejemplo inventado:* si el parámetro sube 10 % y el
pico sube 5 %, IS = 0,5; si sube 10 % y el pico baja 4 %, IS = −0,4. El signo dice hacia dónde; el tamaño, cuánto.

Se hace **solo con la tormenta de 25 años** y con los valores **originales** de `P4_T25`, no con los calibrados. No necesita caudal
observado: solo mide cuánto se mueve el pico. Son cuatro corridas y en cada una cambia **una** cosa:

| Corrida | CN | Ia | Retardo |
|---|---|---|---|
| `P4_T25` (ya la tienes: es la base) | Original | Original | Original |
| `P6_CN_menos10` | × 0,90 | Se recalcula | Original |
| `P6_CN_mas10` | × 1,10 (máximo 98) | Se recalcula | Original |
| `P6_Lag_menos20` | Original | Original | × 0,80 |
| `P6_Lag_mas20` | Original | Original | × 1,20 |

El **Ia no tiene corrida propia**: depende del CN ($Ia = 0{,}2\,S$), así que se mueve con él.

**Compara con el índice, no con el largo de las barras.** El CN cambia 10 % y el retardo 20 %, porque el pico suele responder
menos al retardo y con un cambio pequeño casi no se vería. Como el empujón es distinto, las barras no se comparan entre sí: divide
siempre entre el cambio del parámetro. El de mayor |IS| es el más sensible.

**Cuidado con la hora del pico.** HEC-HMS la informa en pasos del intervalo de cálculo. Con intervalo de 1 hora, el cambio del retardo
puede no verse en la hora, o verse como un salto de 1 hora, aunque el caudal pico sí cambie.

**En HEC-HMS, para cada una de las cuatro:**
1. Clic derecho sobre `Semidistribuido` → **Create Copy** → nómbralo como dice la tabla (`Sens_CN_menos10`…). Siempre copias el
   **original**, no la copia anterior: así no se acumulan los cambios.
2. Escribe los valores de su tabla en **todas** las subcuencas.
3. En el Meteorologic Model `Diseno_T25`, pestaña *Basins*: **Include Subbasins: Yes** para la copia.
4. Crea y corre la Simulation Run con el nombre de la corrida, la copia, `Diseno_T25` y `Control_Diseno`.
""")
code(r"""
if "T25" in POR_PAPEL:
    b_ = POR_PAPEL["T25"]; ps_ = parametros(b_); cs_, ls_ = cn_escrito(ps_), ps_["Lag (min)"]; f_ = []
    print(f"De aquí partes · {b_['nombre']} (Basin Model «{b_['basin']}»)"); display(pd.DataFrame({"Subcuenca": ps_.Subcuenca, "CN": cs_.round(2), "Ia (mm)": ia(cs_).round(2), "Lag (min)": ls_.round(1)}))
    for n, fc, fl, q in (("CN_menos10", 0.9, 1, "CN −10 % e Ia"), ("CN_mas10", 1.1, 1, "CN +10 % e Ia"), ("Lag_menos20", 1, 0.8, "solo el retardo, −20 %"), ("Lag_mas20", 1, 1.2, "solo el retardo, +20 %")):
        copiar(f"P6_{n}", b_["basin"], f"Sens_{n}", b_["met"], b_["control"], ps_.Subcuenca, valores(cs_, ls_, fc, fl), q)
    VSENS = pd.concat([HOJA[f"P6_{n}"] for n in ("CN_menos10", "CN_mas10", "Lag_menos20", "Lag_mas20")], ignore_index=True)
else: VSENS = None; print("·  Primero la tormenta de 25 años (parte 1).")
""")
code(r"""
SENS = None; b0 = POR_PAPEL.get("T25"); f_ = []
for p_, c in POR_PAPEL.items():
    m = re.fullmatch(r"(CN|Lag)([+-]\d+)", p_)
    if m and b0:
        x = int(m.group(2)); dq = 100 * (c["qp"] / b0["qp"] - 1)
        f_.append((c["nombre"], m.group(1), x, c["qp"], dq, dq / x, horas(c) - horas(b0), c["vol"] - b0["vol"]))
if f_:
    SENS = pd.DataFrame(f_, columns=["Simulación", "Parámetro", "Cambio (%)", "Qp (m³/s)", "ΔQp (%)", "Índice IS", "Δ hora del pico (h)", "Δ volumen (mm)"]).sort_values(["Parámetro", "Cambio (%)"])
    display(SENS.round(2))
    fig, (ax, a2) = plt.subplots(1, 2, figsize=(13, 3.8), gridspec_kw={"width_ratios": [1.8, 1]}); v = SENS["ΔQp (%)"]
    ax.barh([f"{p} {c:+d} %" for p, c in zip(SENS["Parámetro"], SENS["Cambio (%)"])], v, color=["#B3541A" if x > 0 else "#1F6F8B" for x in v])
    for y, x in enumerate(v): ax.text(x, y, f" {x:+.1f} % ", va="center", ha="left" if x > 0 else "right", fontsize=9)
    ax.axvline(0, color="k", lw=0.8); ax.set_xlim(-v.abs().max() * 1.35, v.abs().max() * 1.35); ax.grid(axis="x", alpha=0.3)
    ax.set_xlabel(f"Cambio del caudal pico respecto de {b0['nombre']} ({b0['qp']:.0f} m³/s), %"); ax.set_title(f"Paso 6 · Sensibilidad del pico de 25 años · {CUENCA}", fontweight="bold")
    ism = SENS.groupby("Parámetro")["Índice IS"].apply(lambda x: x.abs().mean())
    a2.bar(ism.index, ism, color="#1F6F8B", width=0.5); a2.axhline(1, color="k", ls=":", lw=1); a2.margins(y=0.2); a2.grid(axis="y", alpha=0.3); a2.set_ylabel("|IS| medio"); a2.set_title("Índice de sensibilidad (este se compara)")
    for y, x in enumerate(ism): a2.text(y, x, f"{x:.2f}", ha="center", va="bottom")
    plt.tight_layout(); plt.savefig("salidas/P3r_06_sensibilidad.png", dpi=150); plt.show()
    print(f"El parámetro que más mueve el pico en tu cuenca es el {ism.idxmax()}: por cada 1 % que cambia, el pico cambia {ism.max():.2f} %.")
else: print("·  Sin corridas de sensibilidad (CN ±10 %, Lag ±20 %) o sin la T25 de base.")
""")

md(r"""
### Hoja de valores · todas las corridas nuevas en una sola tabla
Es el resumen de lo que escribes en HEC-HMS. Cada fila es una corrida y cada columna, una subcuenca. Se guarda también en el ZIP como
`hoja_de_valores_….csv`. `P5_T25_calibrado` aparece cuando ya subiste tus calibraciones.
""")
code(r"""
VALORES = None
if HOJA:
    VALORES = pd.concat(HOJA.values(), ignore_index=True)
    ancho = VALORES.pivot(index="Corrida", columns="Subcuenca", values=["Curve Number", "Initial Abstraction (mm)", "Lag Time (min)"]).loc[list(HOJA)]
    ancho.columns = [f"{ {'Curve Number': 'CN', 'Initial Abstraction (mm)': 'Ia (mm)', 'Lag Time (min)': 'Lag (min)'}[a] } · {b}" for a, b in ancho.columns]
    ancho.insert(0, "Tormenta", [HOJA[c]["Meteorologic Model"].iloc[0] for c in HOJA]); ancho.insert(1, "Copia de", [HOJA[c]["Copia de"].iloc[0] for c in HOJA])
    ancho["¿Ya la corriste?"] = ["✅" if any(b == c and "✅" in d for b, d in zip(PLAN["Corrida"], PLAN["¿Está en tu proyecto?"])) else "⬜" for c in HOJA]
    display(ancho)
    if "P5_T25_calibrado" not in HOJA: print("ℹ️  Falta P5_T25_calibrado: sus valores salen después de correr y subir tus calibraciones.")
else: print("·  Sin valores todavía: necesitas P4_T25 y P5_evento_inicial (parte 1).")
""")

md(r"""
---
## Sesión 3.4 · Flujo base: separación del hidrograma y BFI
> **Aula virtual (sesión 3.4):** *Componentes del hidrograma: escorrentía directa y flujo base; curva de recesión;
> métodos de separación (gráficos y filtro digital); índice de flujo base (BFI). Separación del flujo base en un
> hidrograma real de la cuenca y cierre del capítulo 3.*

El caudal de un río tiene dos partes: la **escorrentía directa**, que llega rápido después de la lluvia, y el
**flujo base**, que sale despacio del agua subterránea y mantiene el río en el estiaje. Se usa el **caudal diario real**
de tu cuenca en los últimos 30 años, descargado en el paso 5 (GEOGloWS corregido: decláralo).

| Método | Cómo traza el flujo base | Dónde se aplica |
|---|---|---|
| **Caudal constante** (gráfico) | Línea horizontal desde el inicio de la subida hasta que la bajada vuelve a ese caudal | Tu evento de calibración |
| **Línea recta** (gráfico) | Recta desde el inicio de la subida hasta $N$ días después del pico, con $N = 0{,}827\,A^{0{,}2}$ ($A$ en km², Linsley et al.) | Tu evento de calibración |
| **Filtro digital de Lyne y Hollick** | $f_t = \alpha\,f_{t-1} + \tfrac{1+\alpha}{2}\,(Q_t - Q_{t-1})$, con $f_t \ge 0$; flujo base $b_t = Q_t - f_t$; $\alpha = 0{,}925$ y tres pasadas (ida, vuelta, ida) | Toda la serie diaria |

- **Índice de flujo base:** $BFI = \sum b_t / \sum Q_t$. Cerca de 0: río que vive de las lluvias; cerca de 1: río que
  vive del agua subterránea.
- **Curva de recesión:** en días sin lluvia el caudal baja como $Q_t = Q_0\,k^t$, con $k$ (por día) entre 0 y 1.
  Aquí se mide en **todas** las bajadas largas de la serie, cuando ya casi solo queda flujo base. En el paso 5 usaste
  (si activaste el flujo base) otra $k$, medida en la **cola de un solo evento**: por eso suele salir menor. Compáralas
  en el apartado 3.6 del capítulo.

**Ejemplo a mano (filtro, primer día).** El caudal sube de 10 a 30 m³/s y $f_0 = 0$:
$f_1 = 0{,}925 \cdot 0 + 0{,}9625 \cdot (30 - 10) = 19{,}25$ m³/s de escorrentía directa, así que el flujo base es
$b_1 = 30 - 19{,}25 = 10{,}75$ m³/s.

> **Mano antes que modelo.** Antes de ejecutar, escribe tu predicción: un río de la costa de Manabí, con lluvias de
> enero a mayo y un estiaje largo, ¿tendrá un BFI mayor o menor que 0,5? ¿Por qué?
""")
code(r"""
BF_RES = None
def lyne_hollick(q, a=0.925, pasadas=3):
    # Flujo base con el filtro de Lyne y Hollick: pasadas de ida, vuelta e ida
    b = np.asarray(q, float).copy()
    for k_ in range(pasadas):
        x = b if k_ % 2 == 0 else b[::-1]
        f = np.zeros_like(x)
        for i in range(1, len(x)):
            f[i] = min(max(a * f[i - 1] + (1 + a) / 2 * (x[i] - x[i - 1]), 0.0), x[i])   # 0 ≤ f ≤ Q
        y = np.clip(x - f, 0, x)
        b = y if k_ % 2 == 0 else y[::-1]
    return b

# 1) Serie diaria de los últimos 30 años y su lluvia (descargadas en el paso 5)
QS = Q_DIA.dropna(); QS = QS[QS.index >= QS.index.max() - pd.DateOffset(years=30)].asfreq("D"); PS = P_DIA; MIN_SEG = 30
if QOBS is None or QOBS.isna().any():                 # sin evento en HEC-HMS: la mayor crecida de la serie
    p_ = QS.idxmax(); QOBS = QS.reindex(pd.date_range(p_ - pd.Timedelta(days=4), p_ + pd.Timedelta(days=8))); POBS = P_DIA.reindex(QOBS.index)
    print(f"Sin evento completo en HEC-HMS: la separación gráfica usa la mayor crecida de la serie ({p_:%d/%m/%Y}).")

# 2) Filtro digital por tramos sin datos faltantes
BF = pd.Series(np.nan, index=QS.index)
seg = QS.isna().cumsum()
for _, g in QS.dropna().groupby(seg[QS.notna()]):
    if len(g) >= MIN_SEG: BF.loc[g.index] = lyne_hollick(g.values)
ok = BF.notna()
BFI = float(BF[ok].sum() / QS[ok].sum()) if ok.any() else np.nan
anual = pd.DataFrame({"Q": QS[ok], "b": BF[ok]}).groupby(QS[ok].index.year).agg(dias=("Q", "size"), Q=("Q", "sum"), b=("b", "sum"))
anual = anual[anual.dias >= 300]; anual["BFI"] = anual.b / anual.Q
print(f"Serie diaria: {QS.notna().sum()} días con dato, {QS.index.min():%Y}–{QS.index.max():%Y} · {ORIGEN_QD}")
print(f"BFI (Lyne y Hollick, α = 0,925, 3 pasadas) = {BFI:.2f}" + (f" · por año: {anual.BFI.min():.2f} a {anual.BFI.max():.2f} ({len(anual)} años completos)" if len(anual) else ""))

# 3) Curva de recesión: tramos de 6 días o más en que el caudal baja sin lluvia importante (< 2 mm)
baja = QS.diff() < 0
if PS is not None: baja &= PS.reindex(QS.index).fillna(np.inf) < 2      # sin dato de lluvia: no se usa ese día
grupo = (baja != baja.shift()).cumsum()
ratios, TRAMOS_REC = [], []
for _, g in QS[baja].groupby(grupo[baja]):
    if len(g) >= 6:
        g2 = g.iloc[2:]; ratios += list((g2 / g2.shift(1)).dropna()); TRAMOS_REC.append(g)   # sin los 2 primeros días (aún hay escorrentía directa)
K_SERIE = float(np.median(ratios)) if ratios else np.nan
print(f"Constante de recesión de la serie k = {K_SERIE:.3f} por día ({len(TRAMOS_REC)} tramos de bajada)")

# 4) Métodos gráficos sobre el evento de calibración
q = QOBS.astype(float); pico = q.idxmax(); ini = q.loc[:pico].idxmin(); q_ini = q.loc[ini]
N_DIAS = 0.827 * A_KM2 ** 0.2; fin = min(pico + pd.Timedelta(days=int(round(N_DIAS))), q.index.max())
t_ = (q.index - ini).days.values.astype(float)
b_const = q.copy(); m_ = q.index >= ini
b_const[m_] = np.minimum(q[m_], q_ini)
recta = np.interp(t_, [0, (fin - ini).days], [q_ini, q.loc[fin]])
b_recta = q.copy(); m2 = (q.index >= ini) & (q.index <= fin); b_recta[m2] = np.minimum(q[m2], recta[m2])
b_filtro = BF.reindex(q.index)
if b_filtro.isna().any(): b_filtro = pd.Series(lyne_hollick(q.values), index=q.index)
P_EV = POBS.loc[ini:].sum()
if q.loc[pico:].min() > q_ini: print(f"⚠️  La bajada no vuelve a {q_ini:.1f} m³/s dentro de la ventana: el método del caudal constante queda incompleto.")
if q.loc[pico:fin].iloc[1:].diff().gt(0).any(): print("⚠️  Hay una nueva subida antes del día N: la línea recta corta un segundo pico. Discútelo en el capítulo.")
def volumen_mm(serie): return float(serie.loc[ini:].sum() * 86400 / (A_KM2 * 1e3))
filas = []
for nombre, b_ in (("Caudal constante", b_const), ("Línea recta", b_recta), ("Filtro de Lyne y Hollick", b_filtro)):
    ed = volumen_mm(q - b_); vb = volumen_mm(b_)
    filas.append((nombre, ed, vb, 100 * vb / (ed + vb), ed / P_EV if P_EV > 0 else np.nan))
SEP = pd.DataFrame(filas, columns=["Método", "Escorrentía directa (mm)", "Flujo base (mm)", "Flujo base del evento (%)", "C = directa / lluvia"])
print(f"\nEvento del {pico.date()}: inicio de la subida {ini.date()} ({q_ini:.1f} m³/s) · N = 0,827 · {A_KM2:.0f}^0,2 = {N_DIAS:.1f} días · lluvia desde el inicio {P_EV:.0f} mm")
display(SEP.round(2))

fig, axs = plt.subplots(1, 3, figsize=(16, 4.6), gridspec_kw={"width_ratios": [1.2, 1.6, 1]})
ax = axs[0]
ax.plot(q.index, q, "o-", color="#12263A", lw=2, label="Caudal medio diario")
ax.plot(q.index, b_const, "--", color="#B3541A", label="Caudal constante")
ax.plot(q.index, b_recta, "-.", color="#7A5C99", label=f"Línea recta (N = {N_DIAS:.1f} d)")
ax.plot(q.index, b_filtro, color="#1F6F8B", lw=2, label="Filtro de Lyne y Hollick")
ax.fill_between(q.index, b_filtro, q, color="#5B9BB5", alpha=0.25, label="Escorrentía directa (filtro)")
ax.set_ylabel("Caudal (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=7.5); ax.tick_params(axis="x", rotation=45)
ax.set_title("Separación en el evento de calibración", fontsize=10, fontweight="bold")
ax = axs[1]
anio = pico.year if (QS.index.year == pico.year).sum() > 300 and ok[QS.index.year == pico.year].any() else (anual.index[-1] if len(anual) else pico.year)
qa, ba = QS[QS.index.year == anio], BF[BF.index.year == anio]
ax.plot(qa.index, qa, color="#12263A", lw=1.2, label="Caudal diario"); ax.fill_between(ba.index, 0, ba, color="#1F6F8B", alpha=0.5, label="Flujo base (filtro)")
bfi_a = anual.BFI.get(anio, np.nan)
ax.set_ylabel("Caudal (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=8)
ax.set_title(f"Año {anio}" + (f" · BFI del año = {bfi_a:.2f}" if not pd.isna(bfi_a) else ""), fontsize=10, fontweight="bold")
ax = axs[2]
if TRAMOS_REC:
    g = max(TRAMOS_REC, key=len); d_ = np.arange(len(g))
    ax.semilogy(d_, g.values, "o", color="#12263A", label=f"Bajada más larga ({g.index[0]:%d/%m/%Y})")
    k_t = float(np.exp(np.polyfit(d_[2:], np.log(g.values[2:]), 1)[0]))          # ajuste de ln Q = ln Q0 + t·ln k en esa bajada
    ax.semilogy(d_[2:], g.values[2] * k_t ** (d_[2:] - 2), color="crimson", label=f"Ajuste de esta bajada: k = {k_t:.3f}")
    if not pd.isna(K_SERIE): ax.semilogy(d_[2:], g.values[2] * K_SERIE ** (d_[2:] - 2), ls=":", color="gray", label=f"Mediana de todas las bajadas: k = {K_SERIE:.3f}")
    ax.legend(frameon=False, fontsize=8)
ax.set_xlabel("Días desde el inicio de la bajada"); ax.set_ylabel("Caudal (m³/s, escala log)"); ax.grid(alpha=0.3, which="both")
ax.set_title("Curva de recesión", fontsize=10, fontweight="bold")
fig.suptitle(f"Sesión 3.4 · Flujo base · {CUENCA} · BFI = {BFI:.2f}", fontweight="bold")
plt.tight_layout(); plt.savefig("salidas/P3r_07_flujo_base.png", dpi=150); plt.show()
BF_RES = [("BFI (Lyne y Hollick, α = 0,925, 3 pasadas)", round(BFI, 3), "—", ORIGEN_QD),
          ("Período de la serie diaria", f"{QS.index.min():%Y}–{QS.index.max():%Y}", "", ORIGEN_QD),
          ("Constante de recesión de la serie", round(K_SERIE, 3), "1/día", "tramos de bajada sin lluvia"),
          ("Días N de la línea recta", round(N_DIAS, 1), "días", "N = 0,827 A^0,2")]
for _, r in SEP.iterrows():
    BF_RES.append((f"Escorrentía directa del evento · {r.Método}", round(r["Escorrentía directa (mm)"], 1), "mm", f"evento del {pico.date()}"))
pd.DataFrame({"fecha": QS.index.date, "Q (m³/s)": QS.values, "Flujo base (m³/s)": BF.values}).to_csv(
    f"salidas/flujo_base_{CUENCA}_{SLUG}.csv", index=False, encoding="utf-8-sig")
""")


md(r"""
---
## Expediente del capítulo 3 y descarga
Junta lo que ya tengas. Guarda este ZIP: sus figuras y tablas van en la versión final del capítulo 3 y en el proyecto integrador.
""")
code(r"""
fu = "HEC-HMS · simulaciones del estudiante"; exp = [("3.0", "Simulaciones leídas de HEC-HMS", len(RES), "n.º", "archivos .results (TAC)"), ("3.1", "Área en la salida", round(A_KM2, 1), "km²", fu), ("3.1", "CN medio efectivo", round(CN_MEDIO, 1), "—", fu)]
for _, r in PAR.iterrows(): exp += [("3.1", f"{r.Subcuenca} · área", round(r["Área (km²)"], 1), "km²", fu), ("3.1", f"{r.Subcuenca} · CN efectivo", round(r["CN efectivo"], 1), "—", fu)]
if P3 is not None:
    for _, r in P3.iterrows(): exp.append(("3.2", f"Qp T=25 · {r.Hidrograma}", round(r["Qp (m³/s)"]), "m³/s", fu if "HEC" in r.Hidrograma else "método de la Unidad II"))
if P4 is not None:
    for _, r in P4.iterrows(): exp += [("3.3", f"{k.split(' (')[0]} T={int(r['T (años)'])}", round(r[k], d), u, fu) for k, d, u in (("Qp (m³/s)", 0, "m³/s"), ("Hora del pico (h)", 1, "h"), ("Volumen V (mm)", 1, "mm"), ("C = V/P", 2, "—"), ("q (m³/s/km²)", 2, "m³/s/km²"))]
if TRAMO is not None:
    for _, r in TRAMO.iterrows(): exp.append(("3.3", f"Atenuación en {r.Tramo} T={int(r['T (años)'])}", round(r["Atenuación (%)"], 1), "%", fu))
if CAL is not None:
    exp += [("3.4", "Corrida final del evento", FINAL, "", fu), ("3.4", "Origen del caudal observado", ORIGEN_EV, "", ""), ("3.4", "Humedad antecedente", AMC, "", f"P5 = {P5D:.0f} mm")]
    for k, u in (("NSE", "—"), ("RMSE (m³/s)", "m³/s"), ("PBIAS (%)", "%"), ("Error en el pico (%)", "%"), ("Error en el volumen (%)", "%")):
        if k in CAL and pd.notna(CAL.loc[FINAL, k]): exp.append(("3.4", k.split(" (")[0], round(CAL.loc[FINAL, k], 2), u, fu))
if DISCAL is not None:
    for _, r in DISCAL.iterrows(): exp += [("3.4", f"Qp calibrado T={int(r['T (años)'])}", round(r["Qp calibrado (m³/s)"]), "m³/s", fu), ("3.4", f"Cambio del pico al calibrar T={int(r['T (años)'])}", round(r["Cambio del pico (%)"], 1), "%", fu)]
if SENS is not None:
    for _, r in SENS.iterrows(): exp.append(("3.5", f"ΔQp {r['Parámetro']} {r['Cambio (%)']:+d} %", round(r["ΔQp (%)"], 1), "%", fu))
exp += [("3.6", *x) for x in BF_RES]
EXP = pd.DataFrame([("3",) + x for x in exp], columns=["capitulo", "apartado", "campo", "valor", "unidad", "fuente"])
for nombre, df in (("expediente_P3_resultados", EXP), ("registro_simulaciones", REVISION), ("parametros", PAR), ("tabla_3_2_sintesis", P4), ("aporte_subcuencas", SUBT), ("transito_tramo", TRAMO), ("calibracion", CAL), ("diseno_calibrado", DISCAL), ("de_donde_sale_el_CN", DEDONDE), ("hoja_de_valores", VALORES), ("corridas_que_faltan", PLAN), ("sensibilidad", SENS)):
    if df is not None: df.to_csv(f"salidas/{nombre}_{CUENCA}_{SLUG}.csv", index=nombre == "calibracion", encoding="utf-8-sig")
paquete = shutil.make_archive(f"Practica3_Resultados_{CUENCA}_{SLUG}", "zip", "salidas"); print("✅ Paquete:", paquete)
try:
    from google.colab import files; files.download(paquete)
except ImportError: print("Descárgalo desde el panel de archivos.")
EXP
""")

md(r"""
---
## Para tu capítulo 3 (cinco líneas debajo de cada figura)
1. **3.1 Modelo.** Presenta el esquema del modelo y la tabla de parámetros. ¿Por qué dividiste la cuenca así?
2. **3.2 HEC-HMS frente a la Unidad II.** ¿Se cumplió tu predicción? ¿Por qué el hidrograma curvilíneo de HEC-HMS da
   otro pico que el triangular?
3. **3.3 Diseño y tránsito.** ¿Cuántas horas tarda en llegar el pico de 100 años? ¿Cuánto lo atenúa el tramo? ¿Qué
   significa para una alerta temprana en tu cuenca?
4. **3.4 Calibración.** Cuenta qué cambiaste en cada corrida y por qué. ¿Tu NSE es satisfactorio? Si el caudal fue un
   «evento provisto» o los datos son diarios, di qué limita eso. ¿Cuánto cambió tu caudal de 25 años al usar el modelo
   calibrado, y con cuál de los dos diseñarías?
5. **3.5 Sensibilidad.** ¿Qué parámetro manda en tu cuenca? ¿Qué dato medirías mejor si tuvieras presupuesto?
6. **3.6 Flujo base (sesión 3.4).** ¿Qué parte del caudal de tu río viene del agua subterránea (BFI)? ¿Coinciden los
   métodos gráficos con el filtro digital en tu evento? ¿Se parece la constante de recesión de la serie a la que usaste
   en HEC-HMS?
7. **3.7 Cierre del capítulo 3.** En cinco líneas: para qué sirve tu modelo (alerta, diseño de una obra, ordenamiento),
   qué tan confiable es (NSE, origen de los datos) y qué harías para mejorarlo.

**Lista de cierre del capítulo 3:** esquema del modelo (3.1) · tabla de parámetros (3.1) · figura HEC-HMS frente a la
Unidad II (3.2) · hidrogramas de 10, 25 y 100 años y tránsito (3.3) · calibración con su tabla de indicadores (3.4) · diseño antes y después de calibrar (3.4) ·
tornado de sensibilidad (3.5) · separación del flujo base y BFI (3.6) · conclusión (3.7) · registro de simulaciones.
""")
save(sys.argv[1] if len(sys.argv) > 1 else "P3_analisis_resultados_hec_hms.ipynb")
