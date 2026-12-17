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

Las hojas que sigan vacías se saltan: ejecuta este cuaderno **al final de cada sesión**, con lo que llevas.

> **Formativa de la Unidad III (2 puntos).** Se hace **solo con las corridas de HEC-HMS**: este cuaderno ya **no se pide**
> para la formativa y no resta puntos. Entrega, **hasta el miércoles 23 de diciembre de 2026 a las 23:59**, el borrador del
> capítulo 3 (PDF), el libro `HMS_<cuenca>_<estudiante>.xlsx` con el Registro completo y la carpeta del proyecto de
> HEC-HMS en ZIP. Detalles y rúbrica: [guía de la formativa](https://github.com/crispaliz/hidrologia-espam/blob/main/formativas/U3_formativa_HEC-HMS.md). Este cuaderno queda como apoyo opcional.

## Los pasos de la Práctica 3, tal como están en el aula virtual
| Sesión | Paso (aula virtual) | Bloque de este cuaderno | Apartado del capítulo 3 |
|---|---|---|---|
| 3.1 | **Paso 1.** Esquema conceptual de la cuenca y reconocimiento de HEC-HMS | — (cuaderno de insumos) | 3.1 |
| 3.1 | **Paso 2.** Configuración del proyecto con los parámetros del capítulo 2 | — (cuaderno de insumos) | 3.1 |
| 3.2 | **Paso 3.** Simulación de la tormenta de 25 años y contraste con el hidrograma triangular del capítulo 2 | Paso 3 | 3.2 |
| 3.2 | **Paso 4.** Tránsito por el cauce principal y simulación de las tormentas de 10 y 100 años | Paso 4 | 3.3 |
| 3.3 | **Paso 5.** Calibración con un evento observado o provisto, ajustando el número de curva y el tiempo de retardo | Paso 5 | 3.4 |
| 3.3 | **Paso 6.** Sensibilidad del caudal pico de 25 años al número de curva y al tiempo de retardo | Paso 6 | 3.5 |
| 3.4 | Separación del flujo base en un hidrograma real de la cuenca y cierre del capítulo 3 | Sesión 3.4 | 3.6 y 3.7 |

Los bloques 1 y 2 (configuración y lectura del libro) se ejecutan siempre. Al final, el bloque «Expediente del
capítulo 3 y descarga» junta todo lo que ya tengas.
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
---
## Pasos 1 y 2 · Sesión 3.1
> **Aula virtual:** *Práctica 3. Paso 1: esquema conceptual de la cuenca (subcuencas, tramos y punto de salida) y
> reconocimiento de HEC-HMS. Paso 2: configuración del proyecto de la cuenca con los parámetros del capítulo 2.*

Estos dos pasos no tienen simulaciones que analizar. Sus productos (el esquema del modelo y las tablas de parámetros)
salen del **cuaderno de insumos** (`P3_02_esquema_modelo.png` y las hojas *Subcuencas* y *Tramos* del libro) y van
en el apartado 3.1 del capítulo.
""")

md(r"""
---
## Paso 3 · Tormenta de 25 años frente al hidrograma triangular del capítulo 2 · Sesión 3.2
> **Aula virtual:** *Práctica 3. Paso 3: simulación de la tormenta de 25 años y contraste con el hidrograma triangular
> del capítulo 2.*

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
---
## Paso 4 · Tránsito por el cauce principal y tormentas de 10 y 100 años · Sesión 3.2
> **Aula virtual:** *Práctica 3. Paso 4: tránsito por el cauce principal en HEC-HMS y simulación de las tormentas de
> 10 y 100 años.*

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
---
## Paso 5 · Calibración ajustando el número de curva y el tiempo de retardo · Sesión 3.3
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

**Con datos diarios, «satisfactorio» no siempre es posible.** La hoja *Datos* trae el **NSE alcanzable** de tu evento
(la prueba rápida del cuaderno de insumos). Tu meta es acercarte a ese valor con una calibración ordenada y registrada.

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
    NSE_REF = numero(DATOS.get("NSE alcanzable del evento (prueba rápida)", np.nan))
    if not pd.isna(NSE_REF):
        print(f"Referencia: en este evento, la prueba rápida del cuaderno de insumos alcanzó NSE = {NSE_REF:.2f} cambiando solo el CN y el retardo."
              + (" Tu calibración llegó a esa referencia o la superó." if f_.NSE >= NSE_REF - 0.05 else " Todavía puedes acercarte: sigue probando un cambio a la vez."))
    if len(P5) < 3: print("⚠️  Tienes menos de 3 corridas del evento: una calibración necesita varias pruebas registradas.")
else:
    print("·  Sin simulaciones del paso 5 todavía (hojas P5_…).")
''')

md(r"""
---
## Paso 6 · Sensibilidad del caudal pico de 25 años · Sesión 3.3
> **Aula virtual:** *Práctica 3. Paso 6: sensibilidad del caudal pico de 25 años al número de curva y al tiempo de retardo.*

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

md(r"""
---
## Sesión 3.4 · Flujo base: separación del hidrograma y BFI
> **Aula virtual (sesión 3.4):** *Componentes del hidrograma: escorrentía directa y flujo base; curva de recesión;
> métodos de separación (gráficos y filtro digital); índice de flujo base (BFI). Separación del flujo base en un
> hidrograma real de la cuenca y cierre del capítulo 3.*

El caudal de un río tiene dos partes: la **escorrentía directa**, que llega rápido después de la lluvia, y el
**flujo base**, que sale despacio del agua subterránea y mantiene el río en el estiaje. Se usa el **caudal diario real**
de tu cuenca: la hoja *Caudal_diario* del libro (la misma fuente de tu evento de calibración).

| Método | Cómo traza el flujo base | Dónde se aplica |
|---|---|---|
| **Caudal constante** (gráfico) | Línea horizontal desde el inicio de la subida hasta que la bajada vuelve a ese caudal | Tu evento de calibración |
| **Línea recta** (gráfico) | Recta desde el inicio de la subida hasta $N$ días después del pico, con $N = 0{,}827\,A^{0{,}2}$ ($A$ en km², Linsley et al.) | Tu evento de calibración |
| **Filtro digital de Lyne y Hollick** | $f_t = \alpha\,f_{t-1} + \tfrac{1+\alpha}{2}\,(Q_t - Q_{t-1})$, con $f_t \ge 0$; flujo base $b_t = Q_t - f_t$; $\alpha = 0{,}925$ y tres pasadas (ida, vuelta, ida) | Toda la serie diaria |

- **Índice de flujo base:** $BFI = \sum b_t / \sum Q_t$. Cerca de 0: río que vive de las lluvias; cerca de 1: río que
  vive del agua subterránea.
- **Curva de recesión:** en días sin lluvia el caudal baja como $Q_t = Q_0\,k^t$, con $k$ (por día) entre 0 y 1.
  Aquí se mide en **todas** las bajadas largas de la serie, cuando ya casi solo queda flujo base. En el paso 5 usaste
  otra $k$, medida en la **cola de un solo evento** (aún con escorrentía directa): por eso suele salir menor. Compáralas
  en el apartado 3.6 del capítulo.

**Ejemplo a mano (filtro, primer día).** El caudal sube de 10 a 30 m³/s y $f_0 = 0$:
$f_1 = 0{,}925 \cdot 0 + 0{,}9625 \cdot (30 - 10) = 19{,}25$ m³/s de escorrentía directa, así que el flujo base es
$b_1 = 30 - 19{,}25 = 10{,}75$ m³/s.

> **Mano antes que modelo.** Antes de ejecutar, escribe tu predicción: un río de la costa de Manabí, con lluvias de
> enero a mayo y un estiaje largo, ¿tendrá un BFI mayor o menor que 0,5? ¿Por qué?
""")
code(r'''
BF_RES = None
def lyne_hollick(q, a=0.925, pasadas=3):
    """Flujo base con el filtro de Lyne y Hollick: pasadas de ida, vuelta e ida."""
    b = np.asarray(q, float).copy()
    for k_ in range(pasadas):
        x = b if k_ % 2 == 0 else b[::-1]
        f = np.zeros_like(x)
        for i in range(1, len(x)):
            f[i] = min(max(a * f[i - 1] + (1 + a) / 2 * (x[i] - x[i - 1]), 0.0), x[i])   # 0 ≤ f ≤ Q
        y = np.clip(x - f, 0, x)
        b = y if k_ % 2 == 0 else y[::-1]
    return b

# 1) Serie diaria: la hoja Caudal_diario (o, si tu libro es de una versión anterior, solo el evento)
if "Caudal_diario" in LIBRO.sheet_names:
    QD = hoja("Caudal_diario"); QD["fecha"] = pd.to_datetime(QD["fecha"]); QD = QD.set_index("fecha").asfreq("D")
    QS = QD["Q (m³/s)"].astype(float)
    PS = QD["P media de la cuenca (mm)"].astype(float) if "P media de la cuenca (mm)" in QD else None
    ORIGEN_QD = str(DATOS.get("Caudal diario (hoja Caudal_diario): origen", DATOS["Evento: origen del caudal"]))
    MIN_SEG = 30
else:
    print("⚠️  Tu libro no tiene la hoja Caudal_diario (es de una versión anterior del cuaderno de insumos).")
    print("    Vuelve a ejecutar el cuaderno de insumos para tenerla. Por ahora se usan solo los días del evento:")
    print("    un BFI de tan pocos días NO representa tu cuenca.")
    QS = QOBS.asfreq("D"); PS = POBS.asfreq("D"); ORIGEN_QD = str(DATOS["Evento: origen del caudal"]); MIN_SEG = 5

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
K_EVENTO = numero(DATOS.get("Constante de recesión del evento k (1/día)", np.nan))
print(f"Constante de recesión de la serie k = {K_SERIE:.3f} por día ({len(TRAMOS_REC)} tramos de bajada)"
      + (f" · la del evento que usaste en HEC-HMS: {K_EVENTO:.3f}" if not pd.isna(K_EVENTO) else ""))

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
plt.tight_layout(); plt.savefig("salidas/P3r_06_flujo_base.png", dpi=150); plt.show()
BF_RES = [("BFI (Lyne y Hollick, α = 0,925, 3 pasadas)", round(BFI, 3), "—", ORIGEN_QD),
          ("Período de la serie diaria", f"{QS.index.min():%Y}–{QS.index.max():%Y}", "", ORIGEN_QD),
          ("Constante de recesión de la serie", round(K_SERIE, 3), "1/día", "tramos de bajada sin lluvia"),
          ("Días N de la línea recta", round(N_DIAS, 1), "días", "N = 0,827 A^0,2")]
for _, r in SEP.iterrows():
    BF_RES.append((f"Escorrentía directa del evento · {r.Método}", round(r["Escorrentía directa (mm)"], 1), "mm", f"evento del {pico.date()}"))
pd.DataFrame({"fecha": QS.index.date, "Q (m³/s)": QS.values, "Flujo base (m³/s)": BF.values}).to_csv(
    f"salidas/flujo_base_{CUENCA}_{SLUG}.csv", index=False, encoding="utf-8-sig")
''')


md(r"""
---
## Expediente del capítulo 3 y descarga
Ejecútalo al final de cada sesión: junta lo que ya tengas. Para la formativa ya no se pide este ZIP (ver la guía de la formativa).
""")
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
if BF_RES is not None:
    exp += [("3.6", k_, v_, u_, f_) for k_, v_, u_, f_ in BF_RES]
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
6. **3.6 Flujo base (sesión 3.4).** ¿Qué parte del caudal de tu río viene del agua subterránea (BFI)? ¿Coinciden los
   métodos gráficos con el filtro digital en tu evento? ¿Se parece la constante de recesión de la serie a la que usaste
   en HEC-HMS?
7. **3.7 Cierre del capítulo 3.** En cinco líneas: para qué sirve tu modelo (alerta, diseño de una obra, ordenamiento),
   qué tan confiable es (NSE, origen de los datos) y qué harías para mejorarlo.

**Lista de cierre del capítulo 3:** esquema del modelo (3.1) · tabla de parámetros (3.1) · figura HEC-HMS frente a la
Unidad II (3.2) · hidrogramas de 10, 25 y 100 años y tránsito (3.3) · calibración con su tabla de indicadores (3.4) ·
tornado de sensibilidad (3.5) · separación del flujo base y BFI (3.6) · conclusión (3.7) · registro de simulaciones.
""")
save(sys.argv[1] if len(sys.argv) > 1 else "P3_analisis_resultados_hec_hms.ipynb")
