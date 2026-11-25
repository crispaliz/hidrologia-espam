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
import ipywidgets as w
from IPython.display import display, clear_output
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

def _num(txt):
    t = str(txt).strip().replace(" ", "").replace(" ", "")
    if not t: return None
    if t.count(",") == 1 and t.count(".") >= 1: t = t.replace(".", "").replace(",", ".")   # 5.150.000,5
    elif t.count(".") > 1: t = t.replace(".", "")                                         # 5.150.000
    else: t = t.replace(",", ".")
    try: return float(t)
    except ValueError: return "error"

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
