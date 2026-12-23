"""Arma un proyecto de HEC-HMS (4.14) sin correr, a partir de la salida del cuaderno P3_insumos_hec_hms.

Entrada: la carpeta 'salidas' del cuaderno (HMS_<cuenca>_<x>.xlsx, modelo_….gpkg, mapa_hms_….zip) y el .gpkg de la cuenca.
Salida:  un ZIP con la carpeta del proyecto: 3 Basin Models, 4 Meteorologic Models, 2 Control Specifications, 4 pluviómetros
         y las 5 corridas de la parte 1 definidas, sin resultados.
Uso:     python scripts/unidad3/build_proyectos_hms.py <Cuenca> <carpeta salidas> <cuenca.gpkg> datos/hms_proyectos
Usa solo las claves de archivo que aparecen en un proyecto guardado por HEC-HMS 4.14 (datos/hms_carrizal.zip).
No incluye flujo base ni Q_observado: el estudiante los añade en HEC-HMS (guía del cuaderno, paso 5).
"""
import glob, os, shutil, sys, tempfile, zipfile
import geopandas as gpd, numpy as np, pandas as pd
from hecdss import HecDss
from hecdss.regular_timeseries import RegularTimeSeries
from pyproj import CRS

CUENCA, SAL, GPKG, DEST = sys.argv[1:5]
PROY = f"P3_{CUENCA}"
LIBRO = glob.glob(f"{SAL}/HMS_{CUENCA}_*.xlsx")[0]
hoja = lambda n: pd.read_excel(LIBRO, sheet_name=n)
SUB, TRA, CTRL, LLU, EV = (hoja(n) for n in ("Subcuencas", "Tramos", "Control", "Lluvia_diseno", "Evento"))
DATOS = hoja("Datos").set_index("Dato").Valor
AGR, SEM = SUB[SUB.Modelo.str.startswith("AGREGADO")], SUB[SUB.Modelo.str.startswith("SEMI")]
SELLO = [("Last Modified Date", "23 December 2026"), ("Last Modified Time", "08:00:00")]
fecha = lambda t: f"{t.day} {t:%B} {t.year}"


def bloque(clave, nombre, pares):
    return "\r\n".join([f"{clave}: {nombre}"] + [f"     {k}: {v}" if k else "" for k, v in pares] + ["End:", "", ""])


# --- Posición de cada elemento en el mapa ---
g = glob.glob(f"{SAL}/modelo_{CUENCA}_*.gpkg")[0]
capa = lambda n: gpd.read_file(g, layer=n).to_crs(32717).set_index("nombre")
S, T, U = capa("subcuencas"), capa("tramos"), capa("uniones")
XY = {n: (p.x, p.y) for n, p in S.representative_point().items()}
XY.update({n: (p.x, p.y) for n, p in U.geometry.items()})
XY["W_Cuenca"] = (lambda p: (p.x, p.y))(S.union_all().representative_point())
FIN = {n: XY[a] for n, a in zip(TRA["Nombre (Reach)"], TRA["Downstream"])}
INI = {n: l.coords[0] for n, l in T.geometry.items()}


def lienzo(n):
    a, b = (FIN[n], INI[n]) if n in FIN else (XY[n], XY[n])
    return [("Canvas X", a[0]), ("Canvas Y", a[1]), ("From Canvas X", b[0]), ("From Canvas Y", b[1])]


def basin(nombre, subs, cn="Curve Number", ia="Initial Abstraction (MM)", tramos=True):
    t = bloque("Basin", nombre, SELLO + [("Version", "4.14"), ("Filepath Separator", "\\"), ("Unit System", "Metric"), ("Missing Flow To Zero", "No"),
        ("Enable Flow Ratio", "No"), ("Compute Local Flow At Junctions", "No"), ("Unregulated Output Required", "No"), ("", ""), ("Enable Sediment Routing", "No")])
    for _, r in subs.iterrows():
        n = r["Nombre (Subbasin)"]
        t += bloque("Subbasin", n, SELLO + lienzo(n) + [("Area", round(r["Area (KM2)"], 3)), ("Downstream", r.Downstream), ("", ""), ("Discretization", "None"), ("File", ""), ("", ""),
            ("Canopy", "None"), ("Allow Simultaneous Precip Et", "No"), ("Plant Uptake Method", "None"), ("", ""), ("Surface", "None"), ("", ""),
            ("LossRate", "SCS"), ("Percent Impervious Area", "0.0"), ("Curve Number", round(r[cn], 2)), ("Initial Abstraction", round(r[ia], 2)), ("", ""),
            ("Transform", "SCS"), ("Lag", round(r["Lag Time (MIN)"], 2)), ("Unitgraph Type", "STANDARD"), ("", ""), ("Baseflow", "None")])
    if tramos:
        for u in U.index:
            if u != "Salida": t += bloque("Junction", u, SELLO + lienzo(u) + [("Downstream", u.replace("J_Union", "R_Tramo"))])
        for _, r in TRA.iterrows():
            n = r["Nombre (Reach)"]
            t += bloque("Reach", n, SELLO + lienzo(n) + [("Downstream", r.Downstream), ("", ""), ("Route", "Muskingum"), ("Initial Variable", "Combined Inflow"),
                ("Muskingum K", round(r["Muskingum K (HR)"], 3)), ("Muskingum x", r["Muskingum X"]), ("Muskingum Steps", int(r["Number of Subreaches"])), ("Channel Loss", "None")])
    t += bloque("Sink", "Salida", SELLO + lienzo("Salida"))
    return t + "Basin Spatial Properties: \r\n     Coordinate System: " + CRS.from_epsg(32717).to_wkt("WKT1_GDAL") + "\r\nEnd:\r\n"


tmp = tempfile.mkdtemp(); D = f"{tmp}/{PROY}"; os.makedirs(f"{D}/maps")
def escribir(archivo, texto):
    with open(f"{D}/{archivo}", "w", encoding="utf-8", newline="") as f: f.write(texto)

BASINS = {"Agregado": basin("Agregado", AGR, tramos=False), "Semidistribuido": basin("Semidistribuido", SEM),
          "Semidistribuido_Evento": basin("Semidistribuido_Evento", SEM, "CN evento", "Ia evento (mm)")}
for n, t in BASINS.items(): escribir(f"{n}.basin", t)

# --- Control: mismas fechas e intervalo del libro ---
C = {}
for _, r in CTRL.iterrows():
    a, b = pd.to_datetime(r["Start Date"], format="%d%b%Y"), pd.to_datetime(r["End Date"], format="%d%b%Y")
    dt = 60 if "Hour" in r["Time Interval"] else int(r["Time Interval"].split()[0])
    assert dt <= 60 and dt <= 0.29 * SUB["Lag Time (MIN)"].min() + 0.5, "Δt demasiado grande para el hidrograma unitario"
    C[r.Nombre] = (a, b, dt)
    escribir(f"{r.Nombre}.control", bloque("Control", r.Nombre, SELLO + [("Version", "4.14"), ("Time Zone ID", "America/Guayaquil"), ("Time Zone GMT Offset", "-18000000"),
             ("Start Date", fecha(a)), ("Start Time", "00:00"), ("End Date", fecha(b)), ("End Time", "00:00"), ("Time Interval", dt)]))

# --- Pluviómetros: cada valor lleva la hora en que TERMINA su intervalo (el primero, 01:00; en el evento, las 24:00 de ese día) ---
HecDss.set_global_debug_level(0)
PLUV = {f"P_{T_}": ("1HOUR", "1Hour", C["Control_Diseno"], LLU[T_].values, pd.Timedelta(hours=1)) for T_ in ("T10", "T25", "T100")}
PLUV["P_evento"] = ("1DAY", "1Day", C["Control_Evento"], EV["P (mm)"].values, pd.Timedelta(days=1))
gage = "Gage Manager: \r\n     Gage Manager: \r\n     Version: 4.14\r\n     Filepath Separator: \\\r\nEnd: \r\n\r\n"
with HecDss(f"{D}/{PROY}.dss") as dss:
    for n, (e, e_dss, (a, b, _), v, paso) in PLUV.items():
        t = [a + paso * (i + 1) for i in range(len(v))]
        assert t[-1] == b, f"{n}: la lluvia no cubre la simulación"
        dss.put(RegularTimeSeries.create(np.asarray(v, float).round(3), times=[x.to_pydatetime() for x in t], units="MM", data_type="PER-CUM", interval=int(paso.total_seconds()), path=f"//{n}/PRECIP-INC//{e_dss}/GAGE/"))
        gage += bloque("Gage", n, [("Gage", n), ("Gage Type", "Precipitation")] + SELLO + [("Reference Height Units", "Meters"), ("Reference Height", "9.9999"), ("Data Source Type", "Manual Entry"),
            ("Filename", f"{PROY}.dss"), ("Pathname", f"//{n}/PRECIP-INC//{e}/GAGE/"), ("Variant", "Variant-1"), ("  Start Time", f"{fecha(a)}, 00:00"), ("  End Time", f"{fecha(b)}, 00:00"), ("End Variant", "Variant-1")])
escribir(f"{PROY}.gage", gage)

# --- Meteorologic Models ---
METS = {"Diseno_T10": ("P_T10", ["Agregado", "Semidistribuido"]), "Diseno_T25": ("P_T25", ["Agregado", "Semidistribuido"]), "Diseno_T100": ("P_T100", ["Agregado", "Semidistribuido"]),
        "Evento": ("P_evento", ["Semidistribuido_Evento"])}
for m, (p, bs) in METS.items():
    t = bloque("Meteorology", m, SELLO + [("Version", "4.14"), ("Unit System", "Metric"), ("Set Missing Data to Default", "No"), ("Precipitation Method", "Specified Average")] +
        [(f"{k} Method", "None") for k in ("Air Temperature", "Atmospheric Pressure", "Dew Point", "Wind Speed", "Shortwave Radiation", "Longwave Radiation", "Snowmelt")] +
        [("Evapotranspiration Method", "No Evapotranspiration")] + [("Use Basin Model", b) for b in bs])
    t += bloque("Precip Method Parameters", "Specified Average", SELLO + [("Allow Depth Override", "No")])
    for n in ([] if m == "Evento" else ["W_Cuenca"]) + list(SEM["Nombre (Subbasin)"]): t += bloque("Subbasin", n, SELLO + [("Gage", p)])
    escribir(f"{m}.met", t)

# --- Corridas de la parte 1 (sin ejecutar) y archivo del proyecto ---
RUNS = [("P3_T25_agregado", "Agregado", "Diseno_T25", "Control_Diseno")] + [(f"P4_{x}", "Semidistribuido", f"Diseno_{x}", "Control_Diseno") for x in ("T10", "T25", "T100")] + [("P5_evento_inicial", "Semidistribuido_Evento", "Evento", "Control_Evento")]
escribir(f"{PROY}.run", "".join(bloque("Run", r, [("Default Description", "Yes"), ("Log File", f"{r}.log"), ("DSS File", f"{r}.dss"), ("Is Save Spatial Results", "No")] + SELLO +
         [("Basin", b), ("Precip", m), ("Control", c), ("Save State Type", "None"), ("Time-Series Output", "Save All"), ("Time Series Results Manager Start", ""), ("Time Series Results Manager End", "")]) for r, b, m, c in RUNS))
escribir(f"{PROY}.hms", bloque("Project", PROY, [("Description", f"Practica 3, cuenca {CUENCA}. Parametros del cuaderno P3_insumos_hec_hms"), ("Version", "4.14"), ("Filepath Separator", "\\"), ("DSS File Name", f"{PROY}.dss"), ("Time Zone ID", "America/Guayaquil")]) +
         "".join(bloque("Precipitation", m, [("Filename", f"{m}.met"), ("Description", "")] + SELLO) for m in METS) + "".join(bloque("Basin", b, [("Filename", f"{b}.basin"), ("Description", "")] + SELLO) for b in BASINS) +
         "".join(bloque("Control", c, [("FileName", f"{c}.control"), ("Description", "")]) for c in C))

with zipfile.ZipFile(glob.glob(f"{SAL}/mapa_hms_{CUENCA}.zip")[0]) as z: z.extractall(f"{D}/maps")
shutil.copy(GPKG, f"{D}/cuenca_{CUENCA}.gpkg"); shutil.copy(LIBRO, f"{D}/HMS_{CUENCA}.xlsx")
os.makedirs(DEST, exist_ok=True); z = shutil.make_archive(f"{DEST}/hms_{CUENCA.lower()}", "zip", tmp, PROY); shutil.rmtree(tmp)
print(f"{CUENCA}: {SEM['Area (KM2)'].sum():.1f} km² · CN {float(DATOS['CN de la cuenca (AMC II)']):.1f} · tc {float(DATOS['tc de la cuenca (h)']):.1f} h · P24 " + "/".join(f"{LLU[x].sum():.1f}" for x in ("T10", "T25", "T100")) +
      f" mm · Δt {C['Control_Evento'][2]} min · evento {DATOS['Evento de calibración: pico']} · {len(SEM)} subcuencas · {os.path.getsize(z) / 1024:.0f} KB")
