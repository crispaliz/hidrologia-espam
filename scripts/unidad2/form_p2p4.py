FORM_MD = r"""
## 4 · Formulario de tu hoja a mano ✍️ (no toques el código)
1. Ejecuta el cuaderno **hasta aquí**, copia en tu hoja los datos del bloque 3 y resuelve la hoja con calculadora.
2. Escribe tus resultados en las casillas, tal como están en la hoja. Puedes usar coma o punto decimal.
3. Pulsa **«Revisar mi hoja»**. El cuaderno compara cada valor con el suyo (acepta hasta 5 % de diferencia), te da una
   pista donde no coincide y guarda tus valores en `salidas/hoja_P2p4_….csv`.
4. Corrige **de arriba abajo**: un error en tp se arrastra a Qp. Puedes revisar las veces que quieras.
5. Sigue con el resto del cuaderno (*Entorno de ejecución → Ejecutar las celdas posteriores*). Si llenaste el
   formulario después de ejecutar todo, vuelve a ejecutar el bloque 10 para que tus valores entren al expediente.

Los valores se quedan guardados mientras no reinicies el entorno: si vuelves a ejecutar esta celda, el formulario se
llena con lo último que revisaste.
"""

FORM_CODE = r'''
# Valores del cuaderno (los mismos del bloque 4b y 5), para comparar con la hoja
_de = 2 * np.sqrt(TC_H); _tp = _de / 2 + 0.6 * TC_H; _tb = 2.67 * _tp
_S = 25400 / CN2 - 254; _Ia = 0.2 * _S
REF = {"de": _de, "tp": _tp, "tb": _tb, "S": _S, "Ia": _Ia}
for T in T_DISENO:
    _pde = float(P_D(_de, T)); _pe = float(Pe(_pde, CN2))
    REF.update({f"Pde_{T}": _pde, f"Pe_{T}": _pe, f"Qp_{T}": 0.208 * A_km2 * _pe / _tp, f"V_{T}": _pe * A_km2 * 1000})
UNA = [("de", "Duración de la lluvia en exceso de", "h"), ("tp", "Tiempo al pico tp", "h"), ("tb", "Tiempo base tb", "h"),
       ("S", "Retención potencial S", "mm"), ("Ia", "Abstracción inicial Ia", "mm")]
POR_T = [("Pde", "Lluvia de duración de, Pde", "mm"), ("Pe", "Lluvia efectiva Pe", "mm"),
         ("Qp", "Caudal pico Qp", "m³/s"), ("V", "Volumen escurrido V", "m³")]
CLAVES = [(k, c, u, None) for k, c, u in UNA] + [(f"{k}_{T}", c, u, T) for k, c, u in POR_T for T in T_DISENO]
HOJA_CSV = f"salidas/hoja_P2p4_{CUENCA}_{SLUG}.csv"
MANO = globals().get("MANO", {})
if not MANO and os.path.exists(HOJA_CSV):
    _h = pd.read_csv(HOJA_CSV).dropna(subset=["a_mano"])
    MANO = dict(zip(_h.clave, _h.a_mano.astype(float)))

def _pista(k, v):
    r = v / REF[k] if REF[k] else np.nan; base = k.split("_")[0]
    if base == "tp" and abs(v / (0.6 * TC_H) - 1) <= 0.05: return "olvidaste sumar de/2"
    if base == "tb" and abs(v / (2.67 * MANO.get("tp", np.nan)) - 1) <= 0.02: return "tb está bien con tu tp: el error viene de tp"
    if base == "Ia" and abs(v / (0.2 * MANO.get("S", np.nan)) - 1) <= 0.02: return "Ia está bien con tu S: el error viene de S"
    if base == "Pde" and abs(v / PT24(int(k.split("_")[1])) - 1) <= 0.05: return "falta multiplicar por (de·60/1440)^0,25"
    if base == "Pe" and abs(v / REF["Pde_" + k.split("_")[1]] - 1) <= 0.05: return "esa es Pde: falta restar Ia y aplicar la fórmula del CN"
    if base == "Qp" and abs(r * 2.67 - 1) <= 0.06: return "¿dividiste entre tb en lugar de tp?"
    if base == "Qp" and (abs(r / 3.6 - 1) <= 0.06 or abs(r * 3.6 - 1) <= 0.06): return "revisa el 0,208 (factor 3,6 de unidades)"
    if base == "V" and any(abs(r / f - 1) <= 0.06 for f in (1e-3, 1e3, 1e-6, 1e6)): return "unidades: V = Pe·A·1000 con Pe en mm y A en km² da m³"
    if base == "de" and abs(v / np.sqrt(TC_H) - 1) <= 0.05: return "falta el 2 de de = 2·√tc"
    return "revisa la sustitución, los redondeos y las unidades"

_caja = lambda: w.Text(placeholder="—", layout=w.Layout(width="140px"))
CAMPOS = {k: _caja() for k, *_ in CLAVES}
for k, txt in CAMPOS.items():
    if k in MANO: txt.value = f"{MANO[k]:g}".replace(".", ",")
_et = lambda s, b=False: w.HTML(f"<b>{s}</b>" if b else s)
g1 = [_et("Tiempos y retención (una vez)", True), _et("Tu valor", True), _et("Unidad", True)]
for k, c, u in UNA: g1 += [_et(c), CAMPOS[k], _et(u)]
g2 = [_et("Para cada periodo de retorno", True)] + [_et(f"T = {T} años", True) for T in T_DISENO] + [_et("Unidad", True)]
for k, c, u in POR_T: g2 += [_et(c)] + [CAMPOS[f"{k}_{T}"] for T in T_DISENO] + [_et(u)]
G1 = w.GridBox(g1, layout=w.Layout(grid_template_columns="300px 150px 60px", grid_gap="4px 8px"))
G2 = w.GridBox(g2, layout=w.Layout(grid_template_columns="300px " + "150px " * len(T_DISENO) + "60px", grid_gap="4px 8px"))
BOTON = w.Button(description="Revisar mi hoja", button_style="primary", icon="check", layout=w.Layout(width="200px"))
SALIDA = w.Output()

def revisar(_=None):
    MANO.clear(); filas = []
    for k, c, u, T in CLAVES:
        v = _num(CAMPOS[k].value); ref = REF[k]
        if v is None: est, dif = "✍️ vacío", np.nan
        elif v == "error": est, dif, v = "❌ no es un número", np.nan, np.nan
        else:
            MANO[k] = v; dif = 100 * (v / ref - 1) if ref else np.nan
            est = "✅ coincide" if abs(dif) <= 5 else "⚠️ " + _pista(k, v)
        filas.append((k, c + (f" · T={T}" if T else ""), u, v, ref, dif, est))
    TABLA = pd.DataFrame(filas, columns=["clave", "campo", "unidad", "a_mano", "cuaderno", "dif_%", "revisión"])
    TABLA["cuaderno"] = TABLA["cuaderno"].round(3); TABLA["dif_%"] = TABLA["dif_%"].round(1)
    TABLA.to_csv(HOJA_CSV, index=False, encoding="utf-8-sig")
    globals()["TABLA_HOJA"] = TABLA
    with SALIDA:
        clear_output()
        display(TABLA.drop(columns="clave").style.format({"a_mano": "{:,.2f}", "cuaderno": "{:,.2f}", "dif_%": "{:+.1f}"}, na_rep="—").hide(axis="index"))
        ok = (TABLA["revisión"] == "✅ coincide").sum(); n = len(TABLA); vac = TABLA["revisión"].str.startswith("✍️").sum()
        print(f"{ok} de {n} valores coinciden · {vac} casillas vacías · guardado en {HOJA_CSV}")
        for T in T_DISENO:
            q, tb_, V = MANO.get(f"Qp_{T}"), MANO.get("tb"), MANO.get(f"V_{T}")
            if None not in (q, tb_, V) and V:
                e = 100 * (0.5 * q * tb_ * 3600 / V - 1)
                print(f"Tu verificación del volumen T={T}: ½·Qp·tb·3600 = {0.5 * q * tb_ * 3600:,.0f} m³ · V = {V:,.0f} m³ · "
                      f"{e:+.1f} % " + ("✅" if abs(e) <= 2 else "⚠️ más del 2 %: revisa unidades"))
        if ok == n: print("🎉 Tu hoja coincide con el cuaderno. Sigue con el bloque 4b.")
BOTON.on_click(revisar)
display(w.VBox([w.HTML(f"<h4>Hoja de {ESTUDIANTE} · cuenca {CUENCA} · A = {A_km2:.1f} km² · tc = {TC_H} h · CN {CN2:.1f}</h4>"),
                G1, w.HTML("<br>"), G2, w.HTML("<br>"), BOTON, SALIDA]))
if MANO: revisar()
'''

DATOS_MD = r"""
## 3 · Datos de entrada de tu cuenca ✍️ (formulario: no toques el código)
1. Escribe tu **tiempo de concentración (Kirpich)** del capítulo 1, en horas (expediente_P2, apartado 1.3). Es
   **obligatorio**: con él se calcula todo lo demás.
2. Escribe el **área**, el **CN** y las **P₂₄** tal como están en tus expedientes de los pasos 1, 2 y 3. Son
   opcionales: el cuaderno los compara con los que acaba de recalcular, para que confirmes que copiaste bien.
3. Pulsa **«Guardar datos»**. Aparece la tabla que copias en la sección 1 de tu hoja.
4. Sigue con *Entorno de ejecución → Ejecutar las celdas posteriores*.

Si ejecutas todo el cuaderno de una vez, se detiene aquí hasta que guardes tu tc: es normal. Los cálculos usan
siempre el área, el CN y las P₂₄ del cuaderno; si no coinciden con tus expedientes, la tabla te dice dónde mirar.
"""

DATOS_CODE = r'''
import ipywidgets as w
from IPython.display import display, clear_output

def _num(txt):
    """Lee un número escrito con coma o punto decimal; None si está vacío, "error" si no es un número."""
    t = str(txt).strip().replace(" ", "").replace(" ", "")
    if not t: return None
    if t.count(",") == 1 and t.count(".") >= 1: t = t.replace(".", "").replace(",", ".")   # 5.150.000,5
    elif t.count(".") > 1: t = t.replace(".", "")                                         # 5.150.000
    else: t = t.replace(",", ".")
    try: return float(t)
    except ValueError: return "error"

DATOS_CSV = f"salidas/datos_P2p4_{CUENCA}_{SLUG}.csv"
CALC = {"A": A_km2, "CN": CN2, **{f"P24_{T}": PT24(T) for T in T_DISENO}}
FILAS_D = ([("tc", "Tiempo de concentración (Kirpich) tc", "h", "capítulo 1, apartado 1.3 (obligatorio)"),
            ("A", "Área A", "km²", "capítulo 1 o paso 1"), ("CN", "Número de curva ponderado (AMC II)", "—", "paso 3")]
           + [(f"P24_{T}", f"Lluvia de 24 h, T = {T} años", "mm", "paso 2 (Gumbel × 1,13)") for T in T_DISENO])
TUYO = {}
if os.path.exists(DATOS_CSV):
    _d = pd.read_csv(DATOS_CSV).dropna(subset=["tu_valor"])
    TUYO = dict(zip(_d.clave, _d.tu_valor.astype(float)))
TC_H = globals().get("TC_H") or TUYO.get("tc")

def _pista_d(k, v):
    r = v / CALC[k]
    if k == "A" and any(abs(r / f - 1) <= 0.03 for f in (1e6, 100)): return "unidades: el área va en km² (1 km² = 100 ha = 10⁶ m²)"
    if k == "CN" and abs(v / CN3 - 1) <= 0.02: return "ese es el CN de AMC III: aquí va el de AMC II"
    if k.startswith("P24"):
        T = int(k.split("_")[1])
        if abs(v / PT_diaria(T) - 1) <= 0.02: return "falta el factor 1,13 de lluvia diaria a 24 h"
        if any(abs(v / PT24(t) - 1) <= 0.02 for t in T_DISENO if t != T): return "parece la P24 de otro periodo de retorno"
    return "no coincide con el cuaderno: ¿usaste el mismo .gpkg, CUENCA y RADIO_KM que en los pasos anteriores?"

CAMPOS_D = {k: w.Text(placeholder="obligatorio" if k == "tc" else "de tu expediente", layout=w.Layout(width="150px"))
            for k, *_ in FILAS_D}
if TC_H: CAMPOS_D["tc"].value = f"{TC_H:g}".replace(".", ",")
for k, v in TUYO.items():
    if k in CAMPOS_D and k != "tc": CAMPOS_D[k].value = f"{v:g}".replace(".", ",")
_g = [w.HTML(f"<b>{s}</b>") for s in ("Dato", "Tu valor", "Unidad", "De dónde sale")]
for k, c, u, o in FILAS_D: _g += [w.HTML(c), CAMPOS_D[k], w.HTML(u), w.HTML(f"<i>{o}</i>")]
GD = w.GridBox(_g, layout=w.Layout(grid_template_columns="300px 160px 50px 300px", grid_gap="4px 8px"))
BOTON_D = w.Button(description="Guardar datos", button_style="primary", icon="save", layout=w.Layout(width="200px"))
SALIDA_D = w.Output()

def guardar(_=None):
    global TC_H, DAT
    filas, tc = [], _num(CAMPOS_D["tc"].value)
    with SALIDA_D:
        clear_output()
        if tc in (None, "error") or not 0 < tc < 200:
            print("❌ Escribe tu tiempo de concentración en horas (por ejemplo 10,8) y vuelve a pulsar «Guardar datos»."); return
        if tc > 48:
            print(f"⚠️  tc = {tc:g} h es muy largo para una cuenca de Manabí: ¿está en minutos? ({tc:g} min = {tc / 60:.2f} h)")
        cambio = TC_H is not None and abs(tc - TC_H) > 1e-9 and "REF" in globals()
        TC_H = tc
        for k, c, u, o in FILAS_D:
            v = tc if k == "tc" else _num(CAMPOS_D[k].value)
            nb = tc if k == "tc" else CALC[k]
            if k == "tc": est = "✅ guardado"
            elif v is None: est = "— sin comparar"
            elif v == "error": est, v = "❌ no es un número", np.nan
            else: est = "✅ coincide" if abs(v / nb - 1) <= 0.02 else "⚠️ " + _pista_d(k, v)
            filas.append((k, c, v, round(nb, 2), u, o, est))
        DAT = pd.DataFrame(filas, columns=["clave", "Dato", "tu_valor", "Valor (cópialo en la hoja)", "Unidad", "De dónde sale", "Revisión"])
        DAT.to_csv(DATOS_CSV, index=False, encoding="utf-8-sig")
        display(DAT.drop(columns=["clave", "tu_valor"]).style.format({"Valor (cópialo en la hoja)": "{:,.2f}"}).hide(axis="index"))
        print(f"✅ Datos guardados en {DATOS_CSV}. Copia la columna «Valor» en la sección 1 de tu hoja y "
              "sigue con Entorno de ejecución → Ejecutar las celdas posteriores.")
        if cambio: print("⚠️  Cambiaste tc: vuelve a ejecutar desde el bloque 4 para que el formulario y los cálculos usen el nuevo valor.")
BOTON_D.on_click(guardar)
display(w.VBox([w.HTML(f"<h4>Datos de {ESTUDIANTE} · cuenca {CUENCA}</h4>"), GD, w.HTML("<br>"), BOTON_D, SALIDA_D]))
if TC_H: guardar()
else:
    class FaltaTc(Exception): pass
    raise FaltaTc("Escribe tu tc en el formulario de arriba y pulsa «Guardar datos»; luego ejecuta las celdas posteriores.")
'''
