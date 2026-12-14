"""Genera notebooks/P3_analisis_resultados_hec_hms.ipynb (Práctica 3: análisis de los resultados de HEC-HMS).

Uso:  python scripts/unidad3/build_p3_resultados.py notebooks/P3_analisis_resultados_hec_hms.ipynb
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unidad2"))
from common import md, code, save

md(r"""
# Práctica 3 · Análisis de los resultados de HEC-HMS
### Hidrología (1CIA-502) · Ingeniería Ambiental · ESPAM MFL · Unidad III (modelación)
**Docente:** Ing. Cristian Paliz Acosta, MSc.

Este cuaderno **no corre HEC-HMS**: lee lo que tú simulaste y lo convierte en tablas, figuras y el expediente del
capítulo 3. Solo necesitas el libro `HMS_<cuenca>_<estudiante>.xlsx` que te dio el cuaderno de insumos, con:

- la tabla de resultados de cada simulación pegada en la celda **A1** de su hoja (`P3_T25_agregado`, `P4_T25`, …);
- la hoja **Registro** con las columnas amarillas llenas.

Las hojas que sigan vacías se saltan: puedes ejecutar este cuaderno después de cada paso de la práctica.

> **Formativa de la Unidad III (2 puntos).** Se entrega cuando ya corriste **todos** los pasos (1 a 6), **hasta el
> domingo 27 de diciembre a las 23:59**, en el aula virtual: el libro `HMS_<cuenca>_<estudiante>.xlsx` con el Registro
> completo y el ZIP que descarga el bloque 7 de este cuaderno. El registro de simulaciones es la evidencia de la TAC.

| Bloque | Qué analiza | Paso | Apartado del capítulo 3 |
|---|---|---|---|
| 2 | Lectura de las simulaciones y revisión del Registro | Todos | Registro de simulaciones (TAC) |
| 3 | HEC-HMS frente a tu hidrograma a mano de la Unidad II | 3 | 3.2 |
| 4 | Modelo semidistribuido, T = 10, 25 y 100 años y tránsito en el tramo | 4 | 3.3 |
| 5 | **Calibración**: Nash-Sutcliffe, RMSE, sesgo y error en el pico | 5 | 3.4 |
| 6 | **Sensibilidad** del caudal pico al CN y al retardo | 6 | 3.5 |
| 7 | Expediente del capítulo 3 y descarga | — | — |
""")

md(r"""
## Cómo copiar los resultados de HEC-HMS al libro
1. En HEC-HMS, pestaña **Results** → tu simulación → elemento `Salida` → **Time-Series Table**.
2. Haz clic dentro de la tabla, **Ctrl+A** (seleccionar todo) y **Ctrl+C** (copiar).
3. En el libro de Excel (o Google Sheets), ve a la hoja con el **mismo nombre de la simulación**, haz clic en la
   celda **A1** y **Ctrl+V**. No importa si se copian o no los encabezados: el cuaderno los reconoce.
4. Del **Summary Table** de `Salida`, anota en la hoja **Registro** el caudal pico, la hora del pico y el volumen.
5. Guarda el libro como `.xlsx` (en Google Sheets: *Archivo → Descargar → Microsoft Excel*).

> **Mano antes que modelo.** Antes de ejecutar cada bloque, mira el Summary de HEC-HMS y escribe en tu cuaderno qué
> esperas ver: ¿el pico semidistribuido será mayor o menor que el agregado? ¿Qué parámetro moverá más el pico?
""")

md(r"""
## 1 · CONFIGURACIÓN ✍️ (única celda que editas)
- **ESTUDIANTE** y **CUENCA:** los mismos del cuaderno de insumos.
- **SIM_FINAL:** nombre de tu calibración final (p. ej. `"P5_calib_3"`). Con `None` se usa la que marcaste con «sí» en
  el Registro y, si no marcaste ninguna, la de mejor Nash-Sutcliffe.
""")
code(r'''
ESTUDIANTE = "Apellidos Nombres"
CUENCA     = "Carrizal"
SIM_FINAL  = None
''')

md(r"""
## 2 · Subir el libro y leer las simulaciones
Al ejecutar aparece **Elegir archivos**: sube tu `HMS_<cuenca>_<estudiante>.xlsx`. Para cada hoja, el cuaderno
reconoce la fecha, la hora y la columna de caudal de salida (*Outflow*), y te dice qué columna usó.
""")
code(r'''
import os, glob, re, datetime as dt, unicodedata, warnings, shutil
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from IPython.display import display
warnings.filterwarnings("ignore")
SLUG = unicodedata.normalize("NFKD", ESTUDIANTE).encode("ascii", "ignore").decode().replace(" ", "_")
for d in ("salidas", "entradas"): os.makedirs(d, exist_ok=True)
try:
    from google.colab import files
    for nombre, contenido in files.upload().items():
        open(os.path.join("entradas", nombre), "wb").write(contenido)
except ImportError:
    print("Fuera de Colab: se lee el libro que esté en la carpeta 'entradas/'.")
libros = sorted(glob.glob("entradas/HMS_*.xlsx")) or sorted(glob.glob("entradas/*.xlsx"))
if not libros: raise SystemExit("❌ No subiste el libro HMS_<cuenca>_<estudiante>.xlsx del cuaderno de insumos.")
LIBRO = pd.ExcelFile(libros[-1]); print("✅ Libro:", os.path.basename(libros[-1]))
hoja = lambda n: pd.read_excel(LIBRO, n)
DATOS = hoja("Datos").set_index("Dato").Valor
A_KM2 = float(DATOS["Área de la cuenca (km²)"]); DT_MIN = float(DATOS["Δt (min)"])
REG = hoja("Registro"); REF = hoja("Referencia_U2"); HREF = hoja("Referencia_U2_hidrogramas").set_index("hora")
EV = hoja("Evento"); EV["fecha"] = pd.to_datetime(EV["fecha"])
CTRL = hoja("Control").set_index("Nombre")
if str(DATOS["Cuenca"]) != CUENCA: print(f"⚠️  El libro es de la cuenca {DATOS['Cuenca']}, pero en la celda 1 pusiste {CUENCA}.")

MESES = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}
MESES.update({"ene": 1, "abr": 4, "ago": 8, "dic": 12})
def a_fecha(v):
    """Fecha de HEC-HMS ('01Jan2026'), de Excel (datetime) o texto común."""
    if isinstance(v, (pd.Timestamp, dt.datetime)): return pd.Timestamp(v).normalize()
    if isinstance(v, dt.date): return pd.Timestamp(v)
    s = str(v).strip()
    m = re.match(r"^(\d{1,2})[\s\-/]?([A-Za-z]{3})[a-z]*[\s\-/,]?(\d{4})", s)
    if m and m.group(2).lower() in MESES: return pd.Timestamp(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1)))
    try: return pd.Timestamp(pd.to_datetime(s, dayfirst=True)).normalize()
    except Exception: return pd.NaT
def a_horas(v):
    """Hora como número de horas: '00:30' → 0.5 ; '24:00' → 24 ; objeto time de Excel ; fracción de día."""
    if isinstance(v, dt.time): return v.hour + v.minute / 60 + v.second / 3600
    if isinstance(v, (pd.Timestamp, dt.datetime)): return v.hour + v.minute / 60
    if isinstance(v, (int, float, np.floating)) and not pd.isna(v) and 0 <= v < 1: return float(v) * 24
    m = re.match(r"^\s*(\d{1,2}):(\d{2})", str(v))
    return int(m.group(1)) + int(m.group(2)) / 60 if m else np.nan
def numero(v):
    if isinstance(v, (int, float, np.floating)): return float(v)
    try: return float(str(v).replace(",", ".").strip())
    except ValueError: return np.nan

def leer_sim(nombre, tramo=False):
    """Serie de caudal de una hoja pegada desde HEC-HMS. Devuelve (DataFrame con índice de tiempo, mensaje)."""
    if nombre not in LIBRO.sheet_names: return None, "no existe la hoja"
    raw = pd.read_excel(LIBRO, nombre, header=None, dtype=object)
    if raw.shape[0] < 3: return None, "vacía"
    # Encabezados: la fila (de las 5 primeras) que contiene 'date' o 'fecha'
    fila_h = next((i for i in range(min(5, len(raw))) if any(re.search(r"date|fecha|outflow|flow", str(x), re.I) for x in raw.iloc[i])), None)
    if fila_h is not None:
        cab = [str(x) for x in raw.iloc[fila_h]]; datos = raw.iloc[fila_h + 1:].reset_index(drop=True)
    else:
        cab = [f"col{j}" for j in range(raw.shape[1])]; datos = raw
    datos = datos.dropna(how="all")
    # Fecha y hora: primeras columnas que se dejan leer como tales
    fechas = datos.iloc[:, 0].map(a_fecha); horas = datos.iloc[:, 1].map(a_horas) if datos.shape[1] > 1 else pd.Series(np.nan, index=datos.index)
    if fechas.notna().mean() < 0.8: return None, "no se reconoce la columna de fechas (la primera)"
    if horas.notna().mean() < 0.8:
        t = pd.to_datetime(datos.iloc[:, 0], errors="coerce"); ini_num = 1
    else:
        t = fechas + pd.to_timedelta(horas, unit="h"); ini_num = 2          # '24:00' pasa solo al día siguiente
    num = datos.iloc[:, ini_num:].apply(lambda c: c.map(numero)); num.columns = cab[ini_num:ini_num + num.shape[1]]
    num = num.loc[:, num.notna().mean() > 0.5]
    if num.empty: return None, "no hay columnas de caudal"
    num.index = pd.DatetimeIndex(t); num = num[num.index.notna()]
    nombres = [c.lower() for c in num.columns]
    if tramo:
        ent = next((c for c in num.columns if "inflow" in c.lower()), num.columns[0])
        sal = next((c for c in num.columns if "outflow" in c.lower()), num.columns[min(1, num.shape[1] - 1)])
        return pd.DataFrame({"entrada": num[ent], "salida": num[sal]}), f"entrada = «{ent}», salida = «{sal}»"
    obs_col = next((c for c in num.columns if "observ" in c.lower()), None)
    col = next((c for c in num.columns if "outflow" in c.lower()), None) or next((c for c in num.columns if "total flow" in c.lower()), None)
    if col is None:
        cands = [c for c in num.columns if c != obs_col]
        if len(cands) == 1: col = cands[0]
        else:   # la salida de una unión es la suma de sus entradas
            err = {c: np.nanmean(np.abs(num[c] - num[[x for x in cands if x != c]].sum(axis=1))) / (num[c].abs().mean() + 1e-9) for c in cands}
            col = min(err, key=err.get)
            if err[col] > 0.02: col = max(cands, key=lambda c: num[c].sum())
    out = pd.DataFrame({"Q": num[col]})
    if obs_col: out["Q_obs_hms"] = num[obs_col]
    return out, f"caudal de salida = «{col}»" + (f" · observado = «{obs_col}»" if obs_col else "")

SIMS = {}
print(f"{'Simulación':<20} Estado")
for n in REG["Simulación (hoja)"]:
    s, msg = leer_sim(n, tramo=n.startswith("P4_tramo"))
    if s is not None:
        SIMS[n] = s; print(f"✅ {n:<18} {len(s)} filas · {s.index.min():%d/%m/%Y %H:%M} → {s.index.max():%d/%m/%Y %H:%M} · {msg}")
    else:
        print(f"·  {n:<18} {msg}")
if not SIMS: raise SystemExit("❌ Ninguna hoja tiene resultados. Pega las tablas de HEC-HMS en la celda A1 de cada hoja.")

def resumen(q):
    """Pico, hora del pico y volumen (mm sobre la cuenca) de una serie de caudal."""
    dt_h = np.median(np.diff(q.index.values).astype("timedelta64[s]").astype(float)) / 3600
    return q.max(), q.idxmax(), q.sum() * dt_h * 3600 / (A_KM2 * 1e3)

# Revisión del Registro: lo que copiaste del Summary frente a la tabla
filas = []
for _, r in REG.iterrows():
    n = r["Simulación (hoja)"]; s = SIMS.get(n)
    if s is None or n.startswith("P4_tramo"): continue
    qp, tpk, vol = resumen(s.Q); escrito = numero(r["Caudal pico HEC-HMS (m³/s)"])
    est = "✍️ falta en el Registro" if pd.isna(escrito) else ("✅" if abs(escrito / qp - 1) <= 0.02 else "⚠️ no coincide: revisa la copia")
    filas.append((n, r["Paso"], r["Qué cambiaste / descripción"], qp, tpk, vol, escrito, est))
REVISION = pd.DataFrame(filas, columns=["Simulación", "Paso", "Descripción", "Qp tabla (m³/s)", "Hora del pico", "Volumen (mm)", "Qp en el Registro", "Revisión"])
print(f"\nRegistro de simulaciones (evidencia de TAC): {len(REVISION)} simulaciones con resultados")
display(REVISION.round(2))
''')

md(r"""
## 3 · Paso 3: HEC-HMS frente a tu hidrograma de la Unidad II
Tres hidrogramas para la **misma** cuenca y la **misma** tormenta de 25 años:

| Hidrograma | Lluvia | Hidrograma unitario |
|---|---|---|
| Triangular a mano (Unidad II) | Un solo bloque de duración $d_e$ | Triángulo del SCS |
| Tormenta de 24 h (Unidad II, cuaderno) | 24 bloques de 1 h | Triángulo del SCS, sumado por convolución |
| **HEC-HMS agregado** | 24 bloques de 1 h, repartidos cada Δt | **Curvilíneo** del SCS (*PRF 484*) |

Si HEC-HMS y la convolución de 24 h se parecen, tu modelo está bien armado: las diferencias vienen de la forma
del hidrograma unitario y del intervalo de cálculo, no de un error al escribir los datos.
""")
code(r'''
cols = {10: "#5B9BB5", 25: "#1F6F8B", 100: "#12263A"}
def horas_desde_inicio(s):
    return (s.index - pd.Timestamp("2026-01-01")).total_seconds() / 3600
if "P3_T25_agregado" in SIMS:
    s = SIMS["P3_T25_agregado"]; qp, tpk, vol = resumen(s.Q); th = horas_desde_inicio(s)
    ref = REF.set_index("T (años)").loc[25]
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(th, s.Q, lw=2.4, color="crimson", label=f"HEC-HMS agregado · Qp = {qp:.0f} m³/s")
    ax.plot(HREF.index, HREF["Q24h_T25 (m³/s)"], lw=1.8, color="#1F6F8B", label=f"Tormenta de 24 h (U II) · Qp = {ref['Qp tormenta 24 h (m³/s)']:.0f} m³/s")
    ax.plot(HREF.index, HREF["Qtri_T25 (m³/s)"], lw=1.5, ls="--", color="k", label=f"Triangular a mano (U II) · Qp = {ref['Qp triangular (m³/s)']:.0f} m³/s")
    ax.set_xlabel("Horas desde el inicio de la tormenta"); ax.set_ylabel("Caudal (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False)
    ax.set_xlim(0, max(th[s.Q > 0.01 * qp].max(), HREF.index.max()) + 2)
    ax.set_title(f"Paso 3 · T = 25 años · {CUENCA}: HEC-HMS frente a los métodos de la Unidad II", fontweight="bold")
    plt.tight_layout(); plt.savefig("salidas/P3r_01_hms_vs_unidad2.png", dpi=150); plt.show()
    v24 = HREF["Q24h_T25 (m³/s)"].sum() * 3600 / (A_KM2 * 1e3)
    P3 = pd.DataFrame([("Triangular a mano (U II)", ref["Qp triangular (m³/s)"], HREF["Qtri_T25 (m³/s)"].idxmax(), ref["Pe triangular (mm)"]),
                       ("Tormenta de 24 h (U II)", ref["Qp tormenta 24 h (m³/s)"], ref["Hora del pico 24 h"], v24),
                       ("HEC-HMS agregado", qp, (tpk - pd.Timestamp("2026-01-01")).total_seconds() / 3600, vol)],
                      columns=["Hidrograma", "Qp (m³/s)", "Hora del pico (h)", "Volumen (mm)"])
    P3["Qp / Qp HEC-HMS"] = P3["Qp (m³/s)"] / qp
    display(P3.round(2))
    print(f"HEC-HMS da {100 * (qp / ref['Qp tormenta 24 h (m³/s)'] - 1):+.0f} % de pico frente a la tormenta de 24 h y "
          f"{100 * (qp / ref['Qp triangular (m³/s)'] - 1):+.0f} % frente a tu triangular a mano.")
else:
    P3 = None; print("·  Sin la hoja P3_T25_agregado: corre esa simulación (paso 3) y pégala.")
''')

md(r"""
## 4 · Paso 4: modelo semidistribuido y tránsito en el cauce
- **Agregado frente a semidistribuido (T = 25):** al dividir la cuenca, cada subcuenca tiene su propio retardo y el
  hidrograma de la parte alta llega a la salida **después** y **más aplanado** por el tramo.
- **T = 10, 25 y 100 años:** cuánto crece el pico con la tormenta. El **caudal específico** (m³/s por km²) permite
  comparar tu cuenca con las de tus compañeros.
- **Tramo (opcional):** el tránsito de Muskingum **retrasa** y **atenúa** el pico. Atenuación = 1 − Qp salida / Qp entrada.
""")
code(r'''
P4 = []
fig, ax = plt.subplots(figsize=(11, 5))
for T in (10, 25, 100):
    n = f"P4_T{T}"
    if n in SIMS:
        s = SIMS[n]; qp, tpk, vol = resumen(s.Q); th = horas_desde_inicio(s)
        ax.plot(th, s.Q, lw=2, color=cols[T], label=f"Semidistribuido T = {T} · Qp = {qp:.0f} m³/s")
        P4.append((f"Semidistribuido T={T}", T, qp, (tpk - pd.Timestamp("2026-01-01")).total_seconds() / 3600, vol, qp / A_KM2))
if "P3_T25_agregado" in SIMS:
    s = SIMS["P3_T25_agregado"]; qp, tpk, vol = resumen(s.Q)
    ax.plot(horas_desde_inicio(s), s.Q, lw=1.4, ls="--", color="crimson", label=f"Agregado T = 25 · Qp = {qp:.0f} m³/s")
    P4.append(("Agregado T=25", 25, qp, (tpk - pd.Timestamp("2026-01-01")).total_seconds() / 3600, vol, qp / A_KM2))
if P4:
    ax.set_xlabel("Horas desde el inicio de la tormenta"); ax.set_ylabel("Caudal en la salida (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False)
    ax.set_title(f"Paso 4 · Hidrogramas de diseño en la salida · {CUENCA}", fontweight="bold")
    plt.tight_layout(); plt.savefig("salidas/P3r_02_hidrogramas_diseno.png", dpi=150); plt.show()
    P4 = pd.DataFrame(P4, columns=["Simulación", "T (años)", "Qp (m³/s)", "Hora del pico (h)", "Volumen (mm)", "Caudal específico (m³/s/km²)"])
    display(P4.round(3))
    if {"Semidistribuido T=25", "Agregado T=25"} <= set(P4.Simulación):
        a_, s_ = P4.set_index("Simulación").loc["Agregado T=25"], P4.set_index("Simulación").loc["Semidistribuido T=25"]
        print(f"Semidistribuido frente a agregado (T = 25): pico {100 * (s_['Qp (m³/s)'] / a_['Qp (m³/s)'] - 1):+.0f} %, "
              f"llega {s_['Hora del pico (h)'] - a_['Hora del pico (h)']:+.1f} h, volumen {s_['Volumen (mm)'] - a_['Volumen (mm)']:+.1f} mm")
else:
    P4 = None; fig.clf(); plt.close(fig); print("·  Sin simulaciones del paso 4 todavía.")
TRAMO = None
if "P4_tramo_T25" in SIMS:
    s = SIMS["P4_tramo_T25"]; th = horas_desde_inicio(s)
    qi, qo = s.entrada.max(), s.salida.max(); ti, to = th[s.entrada.values.argmax()], th[s.salida.values.argmax()]
    TRAMO = pd.Series({"Qp de entrada (m³/s)": qi, "Qp de salida (m³/s)": qo, "Atenuación (%)": 100 * (1 - qo / qi), "Retraso del pico (h)": to - ti})
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.plot(th, s.entrada, lw=2, color="#5B9BB5", label=f"Entra al tramo · {qi:.0f} m³/s"); ax.plot(th, s.salida, lw=2, color="#12263A", label=f"Sale del tramo · {qo:.0f} m³/s")
    ax.annotate("", (to, qo), (ti, qi), arrowprops=dict(arrowstyle="->", color="crimson", lw=1.5))
    ax.set_xlabel("Horas"); ax.set_ylabel("Caudal (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False)
    ax.set_title(f"Tránsito de Muskingum en el tramo · atenuación {TRAMO['Atenuación (%)']:.1f} % · retraso {TRAMO['Retraso del pico (h)']:.1f} h", fontweight="bold")
    plt.tight_layout(); plt.savefig("salidas/P3r_03_transito_tramo.png", dpi=150); plt.show()
    display(TRAMO.round(2).to_frame("Tramo"))
''')

md(r"""
## 5 · Paso 5: calibración con el evento real
Los caudales observados son **medias diarias**, así que el cuaderno promedia el hidrograma de HEC-HMS por día y
compara día con día. Indicadores (Moriasi et al., 2007):

| Indicador | Fórmula | Ideal | Satisfactorio |
|---|---|---|---|
| Nash-Sutcliffe | $NSE = 1 - \dfrac{\sum (Q_{obs} - Q_{sim})^2}{\sum (Q_{obs} - \bar Q_{obs})^2}$ | 1 | > 0,50 |
| Raíz del error cuadrático medio | $RMSE = \sqrt{\overline{(Q_{obs} - Q_{sim})^2}}$ | 0 m³/s | lo más bajo posible |
| Sesgo | $PBIAS = 100\,\dfrac{\sum (Q_{obs} - Q_{sim})}{\sum Q_{obs}}$ | 0 % | ±25 % |
| Error en el pico | $100\,(Q_{p,sim} - Q_{p,obs})/Q_{p,obs}$ | 0 % | ±20 % |

**PBIAS positivo = el modelo subestima.** Calibra **un parámetro a la vez**, ajustando el **número de curva** y el
**tiempo de retardo**: el CN mueve sobre todo el volumen y el pico; el retardo mueve el momento del pico y su forma.
""")
code(r'''
QOBS = EV.set_index("fecha")["Q observado (m³/s)"]; POBS = EV.set_index("fecha")["P (mm)"]
def diario(q):
    """Media diaria de un hidrograma de HEC-HMS; los valores a las 24:00 cuentan para el día que termina."""
    q = q.copy(); q.index = q.index - pd.Timedelta(seconds=1)
    return q.groupby(q.index.normalize()).mean()
def indicadores(sim_d):
    d = pd.concat([QOBS.rename("obs"), sim_d.rename("sim")], axis=1).dropna()
    o, s = d.obs, d.sim
    nse = 1 - ((o - s) ** 2).sum() / ((o - o.mean()) ** 2).sum()
    return pd.Series({"NSE": nse, "RMSE (m³/s)": np.sqrt(((o - s) ** 2).mean()), "PBIAS (%)": 100 * (o - s).sum() / o.sum(),
                      "Error en el pico (%)": 100 * (s.max() / o.max() - 1), "Días comparados": len(d)})
def calificar(nse, pb):
    if nse > 0.75 and abs(pb) < 10: return "muy bueno"
    if nse > 0.65 and abs(pb) < 15: return "bueno"
    if nse > 0.50 and abs(pb) < 25: return "satisfactorio"
    return "insatisfactorio"
P5 = {n: SIMS[n] for n in REG["Simulación (hoja)"] if n.startswith("P5_") and n in SIMS}
CAL = None
if P5:
    CAL = pd.DataFrame({n: indicadores(diario(s.Q)) for n, s in P5.items()}).T
    CAL["Calificación"] = [calificar(a, b) for a, b in zip(CAL.NSE, CAL["PBIAS (%)"])]
    CAL["Qué cambiaste"] = REG.set_index("Simulación (hoja)").reindex(CAL.index)["Qué cambiaste / descripción"].fillna("")
    marcada = REG[REG["¿Calibración final? (sí)"].astype(str).str.strip().str.lower().isin(["sí", "si", "x", "yes"])]["Simulación (hoja)"]
    FINAL = SIM_FINAL or (marcada.iloc[0] if len(marcada) and marcada.iloc[0] in CAL.index else CAL.NSE.idxmax())
    print(f"Calibración final: {FINAL}" + ("" if SIM_FINAL or len(marcada) else " (la de mejor NSE: márcala en el Registro)"))
    display(CAL.round({"NSE": 3, "RMSE (m³/s)": 2, "PBIAS (%)": 1, "Error en el pico (%)": 1}))
    fig, (axp, ax) = plt.subplots(2, 1, figsize=(11, 6.5), sharex=True, gridspec_kw={"height_ratios": [1, 2.6]})
    axp.bar(POBS.index + pd.Timedelta(hours=12), POBS, width=0.8, color="#5B9BB5"); axp.invert_yaxis(); axp.set_ylabel("Lluvia (mm/día)")
    ax.plot(QOBS.index + pd.Timedelta(hours=12), QOBS, "o", color="k", ms=6, label="Observado (media diaria)", zorder=5)
    for n, s in P5.items():
        final = n == FINAL
        ax.plot(s.index, s.Q, lw=2.4 if final else 0.9, alpha=1 if final else 0.6, color="crimson" if final else None,
                label=f"{n} · NSE {CAL.loc[n, 'NSE']:.2f}" + (" (final)" if final else ""))
    ax.set_ylabel("Caudal (m³/s)"); ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=8)
    fig.suptitle(f"Paso 5 · Calibración con el evento del {DATOS['Evento de calibración: pico']} · {CUENCA}", fontweight="bold")
    plt.tight_layout(); plt.savefig("salidas/P3r_04_calibracion.png", dpi=150); plt.show()
    f_ = CAL.loc[FINAL]
    print(f"{FINAL}: NSE = {f_.NSE:.2f}, RMSE = {f_['RMSE (m³/s)']:.1f} m³/s, PBIAS = {f_['PBIAS (%)']:+.1f} %, error en el pico = "
          f"{f_['Error en el pico (%)']:+.1f} % → {f_.Calificación}.")
    print("Origen del caudal observado:", DATOS["Evento: origen del caudal"])
    if len(P5) < 3: print("⚠️  Tienes menos de 3 corridas del evento: una calibración necesita varias pruebas registradas.")
else:
    print("·  Sin simulaciones del paso 5 todavía (hojas P5_…).")
''')

md(r"""
## 6 · Paso 6: sensibilidad del caudal pico
Cada corrida cambia **un** parámetro respecto de `P4_T25`. El **índice de sensibilidad** es el cambio relativo del
pico dividido entre el cambio relativo del parámetro: $IS = (\Delta Q_p/Q_p)/(\Delta x/x)$. Si |IS| > 1, el pico
reacciona **más** que el parámetro: ese parámetro hay que medirlo con más cuidado.
""")
code(r'''
SENS = None
if "P4_T25" in SIMS:
    qb, tb_, vb = resumen(SIMS["P4_T25"].Q); hb = (tb_ - pd.Timestamp("2026-01-01")).total_seconds() / 3600
    CASOS = [("P6_CN_menos10", "CN", -10), ("P6_CN_mas10", "CN", 10), ("P6_Lag_menos20", "Lag", -20), ("P6_Lag_mas20", "Lag", 20)]
    filas = []
    for n, par, cambio in CASOS:
        if n in SIMS:
            q, t_, v = resumen(SIMS[n].Q); h_ = (t_ - pd.Timestamp("2026-01-01")).total_seconds() / 3600
            filas.append((n, par, cambio, q, 100 * (q / qb - 1), (100 * (q / qb - 1)) / cambio, h_ - hb, v - vb))
    if filas:
        SENS = pd.DataFrame(filas, columns=["Simulación", "Parámetro", "Cambio (%)", "Qp (m³/s)", "ΔQp (%)", "Índice IS", "Δ hora del pico (h)", "Δ volumen (mm)"])
        display(SENS.round(2))
        fig, ax = plt.subplots(figsize=(9, 3.8))
        etiquetas = [f"{p} {c:+d} %" for p, c in zip(SENS.Parámetro, SENS["Cambio (%)"])]
        ax.barh(etiquetas, SENS["ΔQp (%)"], color=["#B3541A" if v > 0 else "#1F6F8B" for v in SENS["ΔQp (%)"]])
        for y_, v in enumerate(SENS["ΔQp (%)"]): ax.text(v, y_, f" {v:+.1f} % ", va="center", ha="left" if v > 0 else "right", fontsize=9)
        ax.axvline(0, color="k", lw=0.8); ax.set_xlabel(f"Cambio del caudal pico respecto de P4_T25 ({qb:.0f} m³/s), %"); ax.grid(axis="x", alpha=0.3)
        lim = SENS["ΔQp (%)"].abs().max() * 1.35; ax.set_xlim(-lim, lim)
        ax.set_title(f"Paso 6 · Sensibilidad del pico de 25 años · {CUENCA}", fontweight="bold")
        plt.tight_layout(); plt.savefig("salidas/P3r_05_sensibilidad.png", dpi=150); plt.show()
        print(f"Rango de caudales pico para T = 25 años: {SENS['Qp (m³/s)'].min():.0f} a {SENS['Qp (m³/s)'].max():.0f} m³/s (base {qb:.0f} m³/s)")
        manda = SENS.groupby("Parámetro")["Índice IS"].apply(lambda x: x.abs().mean()).idxmax()
        print(f"El parámetro que más mueve el pico en tu cuenca es el {manda}.")
    else:
        print("·  Sin simulaciones del paso 6 todavía (hojas P6_…).")
else:
    print("·  Falta P4_T25, que es la base de la sensibilidad.")
''')

md("## 7 · Expediente del capítulo 3 y descarga")
code(r'''
fu = "HEC-HMS · simulaciones del estudiante"; exp = []
exp += [("3.0", "Simulaciones registradas con resultados", len(REVISION), "n.º", "Registro (TAC)"),
        ("3.0", "Simulaciones de calibración", len(P5), "n.º", "Registro (TAC)")]
if P3 is not None:
    for _, r in P3.iterrows(): exp.append(("3.2", f"Qp T=25 · {r.Hidrograma}", round(r["Qp (m³/s)"], 0), "m³/s", fu if "HEC" in r.Hidrograma else "Unidad II"))
if P4 is not None:
    for _, r in P4.iterrows():
        exp += [("3.3", f"Qp {r.Simulación}", round(r["Qp (m³/s)"], 0), "m³/s", fu), ("3.3", f"Hora del pico {r.Simulación}", round(r["Hora del pico (h)"], 1), "h", fu),
                ("3.3", f"Volumen {r.Simulación}", round(r["Volumen (mm)"], 1), "mm", fu)]
if TRAMO is not None:
    exp += [("3.3", "Atenuación del pico en el tramo (T=25)", round(TRAMO["Atenuación (%)"], 1), "%", fu), ("3.3", "Retraso del pico en el tramo (T=25)", round(TRAMO["Retraso del pico (h)"], 1), "h", fu)]
if CAL is not None:
    f_ = CAL.loc[FINAL]
    exp += [("3.4", "Calibración final", FINAL, "", str(f_["Qué cambiaste"])), ("3.4", "NSE (diario)", round(f_.NSE, 3), "—", fu),
            ("3.4", "RMSE (diario)", round(f_["RMSE (m³/s)"], 2), "m³/s", fu), ("3.4", "PBIAS", round(f_["PBIAS (%)"], 1), "%", fu),
            ("3.4", "Error en el pico diario", round(f_["Error en el pico (%)"], 1), "%", fu), ("3.4", "Calificación (Moriasi et al., 2007)", f_.Calificación, "", fu),
            ("3.4", "Origen del caudal observado", str(DATOS["Evento: origen del caudal"]), "", "cuaderno de insumos")]
if SENS is not None:
    for _, r in SENS.iterrows(): exp.append(("3.5", f"ΔQp {r.Parámetro} {r['Cambio (%)']:+d} %", round(r["ΔQp (%)"], 1), "%", fu))
    exp.append(("3.5", "Rango de Qp T=25 (sensibilidad)", f"{SENS['Qp (m³/s)'].min():.0f}–{SENS['Qp (m³/s)'].max():.0f}", "m³/s", fu))
EXP = pd.DataFrame([("3",) + x for x in exp], columns=["capitulo", "apartado", "campo", "valor", "unidad", "fuente"])
EXP.to_csv(f"salidas/expediente_P3_resultados_{CUENCA}_{SLUG}.csv", index=False, encoding="utf-8-sig")
REVISION.to_csv(f"salidas/registro_simulaciones_{CUENCA}_{SLUG}.csv", index=False, encoding="utf-8-sig")
if CAL is not None: CAL.to_csv(f"salidas/calibracion_{CUENCA}_{SLUG}.csv", encoding="utf-8-sig")
paquete = shutil.make_archive(f"Practica3_Resultados_{CUENCA}_{SLUG}", "zip", "salidas")
print("✅ Paquete:", paquete)
try:
    from google.colab import files; files.download(paquete)
except ImportError:
    print("Descárgalo desde el panel de archivos de Colab.")
EXP
''')

md(r"""
---
## Para tu capítulo 3 (cinco líneas debajo de cada figura)
1. **3.1 Modelo.** Presenta el esquema del modelo y la tabla de parámetros. ¿Por qué dividiste la cuenca así?
2. **3.2 HEC-HMS frente a la Unidad II.** ¿Se cumplió tu predicción? ¿Por qué el hidrograma curvilíneo de HEC-HMS da
   otro pico que el triangular?
3. **3.3 Diseño y tránsito.** ¿Cuántas horas tarda en llegar el pico de 100 años? ¿Cuánto lo atenúa el tramo? ¿Qué
   significa para una alerta temprana en tu cuenca?
4. **3.4 Calibración.** Cuenta qué cambiaste en cada corrida y por qué. ¿Tu NSE es satisfactorio? Si el caudal fue un
   «evento provisto» o los datos son diarios, di qué limita eso.
5. **3.5 Sensibilidad.** ¿Qué parámetro manda en tu cuenca? ¿Qué dato medirías mejor si tuvieras presupuesto?
""")
save(sys.argv[1] if len(sys.argv) > 1 else "P3_analisis_resultados_hec_hms.ipynb")
