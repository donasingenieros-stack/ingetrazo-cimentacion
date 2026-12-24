# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
# Cimentación desde parcela — extensión de IngeTrazo
# (c) 2026 Donas Ingenieros, con ayuda de Claude.
"""Cimentación desde parcela.

Dibuja una cimentación de zapatas aisladas y vigas (de atado o centradoras)
a partir del contorno de una parcela.

1. Parcela: seleccione una cara, un contorno cerrado de aristas o un grupo
   con la cara de la parcela y use Extensiones ▸ Cimentación ▸ Nueva
   cimentación desde la parcela seleccionada (sin selección se usa una
   parcela de 20 × 15 m que luego se puede cambiar).
2. Ejes: la parcela se divide en «ejes X» (numerados 1, 2, 3…) y «ejes Y»
   (A, B, C…), paralelos o perpendiculares al lado de parcela elegido. El
   número de ejes y la separación al lindero se cambian, o se escriben las
   luces una a una («5; 6; 5,5»).
3. Zapatas: en cada cruce de ejes dentro de la parcela, una zapata de
   1 × 1 × 1 m. Si la zapata centrada se sale de la parcela se desplaza lo
   justo hacia dentro (zapata excéntrica de medianera o de esquina); el
   pilar sigue en el eje.
4. Vigas: se marcan los ejes que llevan viga; entre cada dos zapatas
   seguidas del eje hay una viga, centrada en el eje o a un lado u otro,
   y también se mantiene dentro de la parcela.
5. Zapatas y vigas se cambian todas, las elegidas o una a una (en la lista
   del panel o con un clic en el modelo: Extensiones ▸ Cimentación ▸ Elegir
   zapatas y vigas con clic). Armado de zapatas: parrilla inferior y
   superior en las dos direcciones (número de barras y diámetro),
   recubrimiento y patilla (ángulo y longitud). Armado de vigas: barras
   superiores, inferiores y de piel (a media altura), cercos (diámetro y
   separación), recubrimiento y anclaje en las zapatas; las barras
   superiores e inferiores pueden terminar recta o en patilla (90°, 135°,
   180°) con su longitud, y la parrilla superior de la zapata tiene su
   propia patilla. Ninguna barra pasa del límite de la parcela menos el
   recubrimiento (se recortan; el peso sale de la longitud real de cada
   barra) y el anclaje en una zapata llega como mucho a su cara opuesta.
   Placa de anclaje del pilar: cada zapata lleva un TIPO de placa (o «sin
   placa», y entonces arranque de hormigón). Los tipos (PA-1, PA-2…) se
   crean y cambian en el diálogo «Tipos de placa…»: medidas y espesor,
   número de pernos (4, 6, 8, 12 o 16, en el perímetro), diámetro,
   distancia al borde, longitud anclada, patilla (recta, 90°, 135°, 180°,
   hacia el centro) y su longitud, resalto y mortero; con el peso al
   momento. Los pernos no bajan del fondo de la zapata menos el
   recubrimiento.
   Rótulos (textos de IngeTrazo): nombre de cada eje en la capa
   «Cimentación · Texto ejes» y nombre de cada zapata y viga en
   «Cimentación · Texto armado». El armado completo va en la pestaña
   «Cuadro de armado» del panel, con la notación de planos (EHE-08 /
   Código Estructural): «Inf. #5Ø12 c/22 X ; 5Ø12 c/22 Y», placa y pernos,
   «2Ø16 sup ; 2Ø16 inf ; cØ8 c/20»; hormigón y acero de cada elemento y
   totales (hormigón, acero de armado, placas y pernos).
   Cotas (cotas de IngeTrazo, capa «Cimentación · Cotas»): parciales entre
   ejes y total, en X y en Y. Las distancias entre ejes se cambian en el
   panel (un campo por luz) o editando el texto de una cota en el modelo
   (escribir «6» en la cota de 6,72 recoloca los ejes; en la total, se
   reparte en proporción). Clic derecho sobre una zapata o viga ▸ «Editar
   zapata Z1-A…» la abre elegida en el panel.
   Eliminar zapatas o vigas (y rehacer todo: las vigas se reconectan con
   la zapata siguiente del eje, rótulos, cotas, cuadro y mediciones): clic
   derecho ▸ «Eliminar zapata Z1-A», «Eliminar elegidas» en el panel, Supr
   con la herramienta «Elegir con clic», o borrándola dentro del grupo con
   Supr (se aplica al salir del grupo). Se recuperan con «Recuperar
   elegidas» (salen en la lista como «eliminada»).
   Materiales y norma: hormigón (HA-25…HA-50) y acero (B400S/B500S). El
   anclaje de las vigas en las zapatas se calcula por el método simplificado
   de EHE-08 art. 69.5 (lb = m·Ø² ≥ fyk/20·Ø en posición I; 1,4·m·Ø² ≥
   fyk/14·Ø en posición II —barras superiores—; β = 0,7 con patilla; no
   menos de 10Ø, 15 cm ni lb/3), con aviso si no cabe en la zapata. Las
   barras más largas que la barra comercial (12 m) llevan solapes α·lb,neta,
   que se miden. Despuntes: % sobre el acero neto en mediciones y cuadros.
   Zapatas tipo: las iguales se agrupan (Z-1, Z-2…) con su cuadro.
   Despiece: planilla de barras con marca, forma (tramos en cm), Ø, nº,
   longitud y peso; copiar a Excel o CSV.
   Plano DXF: planta con parcela, ejes, zapatas, pilares, placas y pernos,
   vigas, cotas, nombres y cuadros (resumen, zapatas tipo, vigas y despiece).
   La rueda del ratón no cambia los valores del panel (solo las flechas o
   escribiendo el número).
6. Pesos en tiempo real en cada pestaña y panel de mediciones: hormigón de
   zapatas, vigas, limpieza y arranques de pilar, encofrado, excavación,
   acero por diámetro y cuantía (kg/m³); se copia o se exporta a CSV.

La cimentación es UN grupo («Cimentación 1»). Sus parámetros se guardan en
el grupo y viajan con el .igz; cada zapata y cada viga es un grupo con su
hormigón y su armadura (las iguales comparten componente). Capas:
Cimentación · Hormigón / Armaduras / Limpieza / Pilares / Ejes / Parcela
(oculte «Hormigón» para ver las armaduras).

Tiempo real: cualquier cambio del panel se dibuja al momento; los cambios
seguidos (menos de 4 s entre uno y otro) cuentan como un paso de deshacer.

Instalación: copiar este archivo como «cimentacion_parcela.py» en
%APPDATA%\\ingetrazo\\plugins\\ y reiniciar IngeTrazo.
"""
from __future__ import annotations

import copy
import json
import logging
import math
import os
import time
import uuid

log = logging.getLogger("ingetrazo.plugins.cimentacion_parcela")

KEY = "cimentacion_parcela"      # fija: no depende del nombre del archivo (que lleva la versión)
VERSION = "0.11.1"
NOMBRE = "Cimentación"
ACERO = 7850.0                   # kg/m³
PROFUNDIDAD = 0.50               # cara superior de zapatas bajo la parcela (al crear)
FUSION_S = 4.0                  # cambios más seguidos que esto = un solo paso de deshacer
DIAMETROS = (6, 8, 10, 12, 14, 16, 20, 25, 32)
ANGULOS = (0, 90, 135, 180)

ZAP_DEF = dict(activa=True, A=1.0, B=1.0, h=1.0, du=0.0, dv=0.0, auto=True, rec=0.05,
               inf_nx=5, inf_dx=12, inf_ny=5, inf_dy=12,
               sup_nx=0, sup_dx=12, sup_ny=0, sup_dy=12,
               pat_ang=90, pat_l=0.15, sup_pat_ang=90, sup_pat_l=0.15, placa="PA-1")
# tipos de placa de anclaje (a × b en mm a lo largo de X × Y; e espesor en mm)
PLACA_BASE = dict(a=300, b=300, e=15, n=4, d=16, borde=50, L=0.50, pat_ang=90, pat_l=0.15,
                  mortero=0.03, resalto=0.08)
PLACAS_DEF = {"PA-1": dict(PLACA_BASE),
              "PA-2": dict(PLACA_BASE, a=400, b=400, e=20, d=20, L=0.60, pat_l=0.20),
              "PA-3": dict(PLACA_BASE, a=500, b=500, e=25, n=8, d=25, borde=60, L=0.70, pat_l=0.25)}
PERNOS = {4: (2, 2), 6: (3, 2), 8: (3, 3), 12: (4, 4), 16: (5, 5)}   # nº → (por lado X, por lado Y)
VIG_DEF = dict(activa=True, b=0.40, h=0.40, dz=0.0, pos="centro", exc=0.0, auto=True, rec=0.04,
               sup_n=2, sup_d=16, inf_n=2, inf_d=16, piel_n=0, piel_d=12,
               sup_pat_ang=0, sup_pat_l=0.30, inf_pat_ang=0, inf_pat_l=0.30,
               cer_d=8, cer_s=0.20, anclaje=0.40)
PARAM_DEF = dict(parcela=[[0.0, 0.0], [20.0, 0.0], [20.0, 15.0], [0.0, 15.0]], z_parcela=0.0,
                 lado=0, orient="paralelo", nx=4, ny=3, margen=0.15, sep_x="", sep_y="",
                 cota=-0.5, limpieza=True, e_limpieza=0.10,
                 ver_armado=True, ver_ejes=True, txt_ejes=True, txt_armado=True, cotas=True,
                 pilares=True, pilar_a=0.30, pilar_b=0.30, pilar_h=0.50,
                 hormigon="HA-25", acero="B500S", anclaje_norma=True, coef_solape=1.4,
                 l_barra=12.0, despunte=5.0,
                 zap=ZAP_DEF, zap_ov={}, vig=VIG_DEF, vig_ov={}, vig_ejes={}, placas=PLACAS_DEF)
POSICIONES = (("centro", "Centrada en el eje"), ("mas", "A un lado (+)"), ("menos", "Al otro lado (−)"))

CAPAS = {"hormigon": "Cimentación · Hormigón", "armadura": "Cimentación · Armaduras",
         "limpieza": "Cimentación · Limpieza", "pilar": "Cimentación · Pilares",
         "ejes": "Cimentación · Ejes", "parcela": "Cimentación · Parcela",
         "placa": "Cimentación · Placas y pernos",
         "txt_ejes": "Cimentación · Texto ejes", "txt_armado": "Cimentación · Texto armado",
         "cotas": "Cimentación · Cotas"}
COLORES = {"hormigon": (0.72, 0.72, 0.70), "armadura": (0.62, 0.22, 0.12),
           "limpieza": (0.52, 0.52, 0.50), "pilar": (0.85, 0.83, 0.78),
           "placa": (0.36, 0.45, 0.56), "perno": (0.20, 0.22, 0.25)}
MATERIALES = {"hormigon": "Hormigón armado", "armadura": "Acero B500S",
              "limpieza": "Hormigón de limpieza", "pilar": "Hormigón pilar",
              "placa": "Acero S275JR", "perno": "Acero pernos"}


class ErrorCimentacion(Exception):
    pass


# =============================================================================
# 1. Utilidades
# =============================================================================

def kgm(d_mm: float) -> float:
    """Peso por metro de una barra de diámetro d (mm)."""
    return math.pi * (d_mm / 1000.0) ** 2 / 4.0 * ACERO


def num(v: float, d: int = 2) -> str:
    """Número con coma decimal y punto de miles (1.234,56)."""
    s = f"{v:,.{d}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def letra(j: int) -> str:
    s = ""
    j += 1
    while j > 0:
        j, r = divmod(j - 1, 26)
        s = chr(65 + r) + s
    return s


def _mezclar(base: dict, extra) -> dict:
    out = copy.deepcopy(base)
    if isinstance(extra, dict):
        for k, v in extra.items():
            if k in base and isinstance(base[k], dict) and k not in ("zap_ov", "vig_ov", "vig_ejes", "placas"):
                out[k] = _mezclar(base[k], v)
            else:
                out[k] = copy.deepcopy(v)
    return out


def normalizar(p) -> dict:
    p = _mezclar(PARAM_DEF, p or {})
    for k in ("zap_ov", "vig_ov", "vig_ejes"):
        if not isinstance(p.get(k), dict):
            p[k] = {}
    if not isinstance(p.get("placas"), dict):
        p["placas"] = copy.deepcopy(PLACAS_DEF)
    p["placas"] = {str(k): _mezclar(PLACA_BASE, v) for k, v in p["placas"].items()}
    p["nx"] = max(1, int(p["nx"]))
    p["ny"] = max(1, int(p["ny"]))
    p["parcela"] = [[float(a), float(b)] for a, b in p["parcela"]]
    return p


def parse_luces(txt: str) -> list[float]:
    """«5; 6; 5,5» o «5 6 5.5» → [5.0, 6.0, 5.5]."""
    out = []
    for t in str(txt or "").replace("\n", ";").replace(" ", ";").split(";"):
        t = t.strip().replace(",", ".")
        if not t:
            continue
        try:
            v = float(t)
        except ValueError:
            continue
        if v > 0:
            out.append(v)
    return out


# ---------------------------------------------------------------- polígonos

def area_signo(poly) -> float:
    s = 0.0
    for i in range(len(poly)):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % len(poly)]
        s += x0 * y1 - x1 * y0
    return s / 2.0


def limpiar_poligono(pts) -> list[list[float]]:
    """Quita puntos repetidos y alineados; sentido antihorario."""
    p = []
    for x, y in pts:
        if not p or math.hypot(x - p[-1][0], y - p[-1][1]) > 1e-6:
            p.append([float(x), float(y)])
    if len(p) > 1 and math.hypot(p[0][0] - p[-1][0], p[0][1] - p[-1][1]) <= 1e-6:
        p.pop()
    cambio = True
    while cambio and len(p) > 3:
        cambio = False
        for i in range(len(p)):
            a, b, c = p[i - 1], p[i], p[(i + 1) % len(p)]
            cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
            if abs(cr) < 1e-9 * max(1.0, math.hypot(c[0] - a[0], c[1] - a[1])):
                p.pop(i)
                cambio = True
                break
    if len(p) < 3:
        raise ErrorCimentacion("La parcela necesita al menos 3 vértices.")
    if area_signo(p) < 0:
        p.reverse()
    return p


def dist_segmento(pt, a, b) -> float:
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 <= 0 else max(0.0, min(1.0, ((pt[0] - a[0]) * dx + (pt[1] - a[1]) * dy) / L2))
    return math.hypot(pt[0] - a[0] - t * dx, pt[1] - a[1] - t * dy)


def punto_en_parcela(pt, poly, tol=1e-3) -> bool:
    """Dentro o sobre el borde (a menos de tol)."""
    if punto_dentro(pt, poly):
        return True
    n = len(poly)
    return any(dist_segmento(pt, poly[i], poly[(i + 1) % n]) <= tol for i in range(n))


def punto_dentro(pt, poly) -> bool:
    x, y = pt
    dentro = False
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        if (y0 > y) != (y1 > y):
            xc = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
            if xc > x:
                dentro = not dentro
    return dentro


def _orient(a, b, c) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _cruzan(a, b, c, d) -> bool:
    """Cruce propio (no en los extremos) de los segmentos ab y cd."""
    o1, o2 = _orient(a, b, c), _orient(a, b, d)
    o3, o4 = _orient(c, d, a), _orient(c, d, b)
    return (o1 > 0 > o2 or o1 < 0 < o2) and (o3 > 0 > o4 or o3 < 0 < o4)


def rect_dentro(u0, v0, u1, v1, poly, tol=1e-3) -> bool:
    """¿El rectángulo [u0,u1]×[v0,v1] está dentro del polígono? (tocar el borde vale)."""
    u0, v0, u1, v1 = u0 + tol, v0 + tol, u1 - tol, v1 - tol
    if u1 <= u0 or v1 <= v0:
        return False
    esq = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    if not all(punto_dentro(c, poly) for c in esq):
        return False
    for x, y in poly:            # ningún vértice de la parcela dentro del rectángulo
        if u0 < x < u1 and v0 < y < v1:
            return False
    n = len(poly)
    for k in range(4):
        a, b = esq[k], esq[(k + 1) % 4]
        for i in range(n):
            if _cruzan(a, b, poly[i], poly[(i + 1) % n]):
                return False
    return True


def buscar_desplazamiento(prueba, lim_u, lim_v, paso=0.01):
    """Menor desplazamiento (du, dv) con prueba(du, dv) cierto, dentro de los
    límites; None si no hay ninguno."""
    if prueba(0.0, 0.0):
        return 0.0, 0.0
    mejor = None
    nu, nv = int(lim_u / paso + 1e-9), int(lim_v / paso + 1e-9)
    for k in range(1, max(nu, nv) + 1):            # primero en una sola dirección
        d = k * paso
        for du, dv in ((d, 0.0), (-d, 0.0), (0.0, d), (0.0, -d)):
            if abs(du) <= lim_u + 1e-9 and abs(dv) <= lim_v + 1e-9 and prueba(du, dv):
                mejor = (du, dv)
                break
        if mejor:
            break
    # luego en las dos (esquinas): rejilla gruesa y afinado
    g = 0.05
    cand = []
    for i in range(-int(lim_u / g + 1e-9), int(lim_u / g + 1e-9) + 1):
        for j in range(-int(lim_v / g + 1e-9), int(lim_v / g + 1e-9) + 1):
            if i and j:
                cand.append((math.hypot(i * g, j * g), i * g, j * g))
    cand.sort()
    dmej = math.hypot(*mejor) if mejor else math.inf
    for dist, du, dv in cand:
        if dist >= dmej:
            break
        if prueba(du, dv):
            fino = mejor if mejor else (du, dv)
            dfin = math.hypot(*fino) if mejor else dist
            if dist < dfin:
                fino, dfin = (du, dv), dist
            for a in range(-5, 6):
                for b in range(-5, 6):
                    x, y = du + a * paso, dv + b * paso
                    if abs(x) <= lim_u + 1e-9 and abs(y) <= lim_v + 1e-9:
                        dd = math.hypot(x, y)
                        if dd < dfin and prueba(x, y):
                            fino, dfin = (x, y), dd
            mejor = fino
            break
    return mejor


# =============================================================================
# 2. Cálculo (sin tocar el documento)
# =============================================================================

def marco(p):
    """Origen y ejes locales (u, v) a partir del lado de referencia."""
    poly = p["parcela"]
    n = len(poly)
    i = int(p["lado"]) % n
    a, b = poly[i], poly[(i + 1) % n]
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    if L < 1e-9:
        raise ErrorCimentacion("El lado de referencia tiene longitud nula.")
    u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    v = (-u[1], u[0])                       # parcela antihoraria: v hacia dentro
    if p["orient"] == "perpendicular":
        u, v = v, (-u[0], -u[1])
    return (a[0], a[1]), u, v


def a_local(pt, O, u, v):
    dx, dy = pt[0] - O[0], pt[1] - O[1]
    return (dx * u[0] + dy * u[1], dx * v[0] + dy * v[1])


def a_global(uu, vv, O, u, v):
    return (O[0] + uu * u[0] + vv * v[0], O[1] + uu * u[1] + vv * v[1])


def posiciones_ejes(n, lo, hi, margen, luces_txt):
    luces = parse_luces(luces_txt)
    a = lo + margen
    if luces:
        pos = [a]
        for s in luces:
            pos.append(pos[-1] + s)
        return pos
    b = hi - margen
    if n == 1 or b <= a:
        return [(lo + hi) / 2.0]
    return [a + k * (b - a) / (n - 1) for k in range(n)]


# ---------------------------------------------------------------- armaduras
# Cada barra es una polilínea en coordenadas del elemento (x, y del elemento,
# z absoluta): {"desc", "d" (mm), "pts": [(x, y, z)…], "extra" (m de ganchos
# no dibujados), "cerrada"}. El peso sale de la longitud real de la polilínea,
# recortada para que ninguna barra pase del límite de la parcela menos el
# recubrimiento.

def _ok_parcela(pt, poly, rec) -> bool:
    if not punto_dentro(pt, poly):
        return False
    n = len(poly)
    return all(dist_segmento(pt, poly[i], poly[(i + 1) % n]) >= rec - 1e-6 for i in range(n))


def recortar(a, b, poly, rec):
    """Tramo [s0, s1] ⊂ [0, 1] del segmento a→b (coordenadas de la parcela)
    a no menos de rec del lindero; None si no queda nada."""
    def ok(s):
        return _ok_parcela((a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s), poly, rec)
    if ok(0.0) and ok(1.0) and ok(0.5):
        return 0.0, 1.0
    m = next((s / 40 for s in [20] + [20 + k * sg for k in range(1, 21) for sg in (-1, 1)] if ok(s / 40)), None)
    if m is None:
        return None

    def borde(malo, bueno):
        if ok(malo):
            return malo
        for _ in range(30):
            c = (malo + bueno) / 2
            if ok(c):
                bueno = c
            else:
                malo = c
        return bueno
    s0, s1 = borde(0.0, m), borde(1.0, m)
    return (s0, s1) if s1 - s0 > 1e-4 else None


def _poli_patillas(P, t0, t1, z, ang, leg, arriba, d):
    """Barra recta de t0 a t1 con patillas en los dos extremos (P(t, z, dt) → punto)."""
    pts = [P(t0, z), P(t1, z)]
    if not ang or leg <= 1e-6:
        return pts
    sz = 1.0 if arriba else -1.0
    if ang == 90:
        return [P(t0, z + sz * leg)] + pts + [P(t1, z + sz * leg)]
    if ang == 135:
        c = leg * math.sqrt(0.5)
        return [P(t0, z + sz * c, c)] + pts + [P(t1, z + sz * c, -c)]
    hz = max(4 * d, 0.03)                       # 180°: gancho
    return ([P(t0, z + sz * hz, leg), P(t0, z + sz * hz)] + pts
            + [P(t1, z + sz * hz), P(t1, z + sz * hz, -leg)])


def long_poli(pts, cerrada=False) -> float:
    s = sum(math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1))
    return s + (math.dist(pts[-1], pts[0]) if cerrada and len(pts) > 2 else 0.0)


def resumir_barras(geo):
    """[(descripción, nº, Ø, longitud media)], kg, {Ø: kg}."""
    grupos, tot, por_d = {}, 0.0, {}
    for b in geo:
        L = long_poli(b["pts"], b.get("cerrada")) + b.get("extra", 0.0)
        g = grupos.setdefault((b["desc"], b["d"]), [0, 0.0])
        g[0] += 1
        g[1] += L
        kg = L * kgm(b["d"])
        tot += kg
        por_d[b["d"]] = por_d.get(b["d"], 0.0) + kg
    resumen = [(desc, n, d, L / n) for (desc, d), (n, L) in grupos.items()]
    return resumen, tot, por_d


def geo_zapata(z, z_inf, a_parcela, poly):
    """Barras de la zapata (coordenadas de la zapata, centro en 0, 0).
    a_parcela(x, y) → punto en coordenadas de la parcela."""
    A, B, h, r = z["A"], z["B"], z["h"], z["rec"]
    out = []
    for capa, nombre in (("inf", "inferior"), ("sup", "superior")):
        nx, ny = int(z[f"{capa}_nx"]), int(z[f"{capa}_ny"])
        dx, dy = z[f"{capa}_dx"] / 1000.0, z[f"{capa}_dy"] / 1000.0
        ang = int(z["pat_ang"] if capa == "inf" else z["sup_pat_ang"])
        leg = min(z["pat_l"] if capa == "inf" else z["sup_pat_l"], max(0.0, h - 2 * r))
        if capa == "inf":
            zx = z_inf + r + dx / 2
            zy = zx + dx / 2 + dy / 2
        else:
            zx = z_inf + h - r - dx / 2
            zy = zx - dx / 2 - dy / 2
        arriba = capa == "inf"
        for dirc, n, d, zz in (("x", nx, dx, zx), ("y", ny, dy, zy)):
            if n <= 0:
                continue
            luz, ancho = (A, B) if dirc == "x" else (B, A)
            for f in _reparto(n, -ancho / 2 + r + d / 2, ancho / 2 - r - d / 2):
                def P(t, zc, dt=0.0, _f=f, _x=dirc == "x"):
                    return (t + dt, _f, zc) if _x else (_f, t + dt, zc)
                t0, t1 = -luz / 2 + r, luz / 2 - r
                a = a_parcela(*P(t0, 0)[:2])
                b = a_parcela(*P(t1, 0)[:2])
                s = recortar(a, b, poly, r)
                if s is None:
                    continue
                t0, t1 = t0 + (t1 - t0) * s[0], t0 + (t1 - t0) * s[1]
                out.append({"desc": f"Parrilla {nombre} dir. {dirc.upper()}", "d": int(z[f"{capa}_d{dirc}"]),
                            "pts": _poli_patillas(P, t0, t1, zz, ang, leg, arriba, d)})
    return out


def posiciones_pernos(t):
    """[(x, y)] de los pernos en coordenadas de la placa (centro en 0, 0)."""
    nxs, nys = PERNOS.get(int(t["n"]), PERNOS[4])
    a, b, e = t["a"] / 1000.0, t["b"] / 1000.0, t["borde"] / 1000.0
    xb, yb = max(0.0, a / 2 - e), max(0.0, b / 2 - e)
    xs = _reparto(nxs, -xb, xb)
    ys = _reparto(nys, -yb, yb)
    pts = [(x, s * yb) for s in (-1, 1) for x in xs]
    pts += [(s * xb, y) for s in (-1, 1) for y in ys[1:-1]]
    return pts


def calc_placa(t, cota, fondo_util):
    """Placa y pernos de un tipo (coordenadas del pilar; z absoluta).
    fondo_util: cota más baja a la que puede llegar un perno (fondo de la
    zapata + recubrimiento). Devuelve dict con caja, pernos y pesos."""
    a, b, e = t["a"] / 1000.0, t["b"] / 1000.0, t["e"] / 1000.0
    z0 = cota + t["mortero"]
    z1 = z0 + e
    d = t["d"] / 1000.0
    z_top = z1 + t["resalto"]
    z_bot = max(cota - t["L"], fondo_util)
    ang = int(t["pat_ang"])
    pernos = []
    for x, y in posiciones_pernos(t):
        r = math.hypot(x, y)
        ux, uy = (-x / r, -y / r) if r > 1e-9 else (1.0, 0.0)      # patilla hacia el centro
        lp = t["pat_l"]
        pts = [(x, y, z_top), (x, y, z_bot)]
        if ang == 90 and lp > 0:
            pts.append((x + ux * lp, y + uy * lp, z_bot))
        elif ang == 135 and lp > 0:
            c = lp * math.sqrt(0.5)
            pts.append((x + ux * c, y + uy * c, z_bot + c))
        elif ang == 180 and lp > 0:
            hk = max(4 * d, 0.04)
            pts += [(x + ux * hk, y + uy * hk, z_bot), (x + ux * hk, y + uy * hk, z_bot + lp)]
        pernos.append({"desc": "Perno", "d": int(t["d"]), "pts": pts})
    kg_placa = a * b * e * ACERO
    kg_pernos = sum(long_poli(pr["pts"]) * kgm(pr["d"]) for pr in pernos)
    return dict(a=a, b=b, e=e, z0=z0, z1=z1, pernos=pernos, kg_placa=kg_placa, kg_pernos=kg_pernos,
                L_perno=long_poli(pernos[0]["pts"]) if pernos else 0.0, corto=cota - t["L"] < fondo_util - 1e-9)


# ---------------------------------------------------------------- anclaje y solape (EHE-08, art. 69.5)
# Coeficiente m (tabla 69.5.1.2.a) por hormigón: (B400S, B500S)
M_EHE = {"HA-25": (1.2, 1.5), "HA-30": (1.0, 1.3), "HA-35": (0.9, 1.2),
         "HA-40": (0.8, 1.1), "HA-45": (0.7, 1.0), "HA-50": (0.7, 1.0)}
HORMIGONES = tuple(M_EHE)
ACEROS = ("B400S", "B500S")


def lb_basica(d_mm, hormigon, acero, posicion=1) -> float:
    """Longitud básica de anclaje (m), método simplificado de EHE-08 69.5.1.2:
    posición I  lb = m·Ø² ≥ fyk/20·Ø ; posición II  lb = 1,4·m·Ø² ≥ fyk/14·Ø (Ø y lb en mm)."""
    m = M_EHE.get(hormigon, M_EHE["HA-25"])[1 if acero == "B500S" else 0]
    fyk = 500.0 if acero == "B500S" else 400.0
    d = float(d_mm)
    lb = max(m * d * d, fyk / 20.0 * d) if posicion == 1 else max(1.4 * m * d * d, fyk / 14.0 * d)
    return lb / 1000.0


def lb_neta(d_mm, hormigon, acero, posicion=1, patilla=False) -> float:
    """Longitud neta de anclaje (m): β·lb con β = 0,7 con patilla o gancho (1 recta),
    y no menos de 10Ø, 15 cm ni lb/3 (EHE-08 69.5.1.2; As,nec/As,real = 1)."""
    lb = lb_basica(d_mm, hormigon, acero, posicion)
    beta = 0.7 if patilla else 1.0
    return max(beta * lb, 10 * d_mm / 1000.0, 0.15, lb / 3.0)


def piezas_solape(L, lmax, ls):
    """(nº de piezas, longitud añadida por solapes) de una barra de longitud L
    con barras comerciales de lmax y solapes de ls."""
    if lmax <= 0 or L <= lmax or ls >= lmax:
        return 1, 0.0
    n = math.ceil((L - ls) / (lmax - ls) - 1e-9)
    return n, (n - 1) * ls


def geo_viga(vg, L, z_inf, anc, tope_inf0, tope_inf1, z_techo, a_parcela, poly, ls=None, lmax=0.0):
    """Barras de la viga (x de 0 a L a lo largo de la viga, y transversal).
    anc = {"sup"|"inf"|"piel": (anclaje en zapata 1, en zapata 2)}; tope_inf:
    fondo útil (patillas hacia abajo); z_techo: techo útil (patillas hacia
    arriba); ls = {capa: solape} y lmax = barra comercial (solapes medidos)."""
    b, h, r = vg["b"], vg["h"], vg["rec"]
    dc = vg["cer_d"] / 1000.0
    z_sup = z_inf + h
    out = []
    ls = ls or {}

    def longitudinal(capa, desc, d_mm, y, zc, ang, leg, arriba):
        d = d_mm / 1000.0

        def P(t, zz, dt=0.0, _y=y):
            return (t + dt, _y, zz)
        a0, a1 = anc[capa]
        t0, t1 = -a0, L + a1
        s = recortar(a_parcela(t0, y), a_parcela(t1, y), poly, r)
        if s is None:
            return
        t0, t1 = t0 + (t1 - t0) * s[0], t0 + (t1 - t0) * s[1]
        if arriba:
            lg = min(leg, max(0.0, z_techo - zc))
        else:
            lg = min(leg, max(0.0, zc - max(tope_inf0, tope_inf1)))
        barra_ = {"desc": desc, "d": int(d_mm), "pts": _poli_patillas(P, t0, t1, zc, ang, lg, arriba, d)}
        n, extra = piezas_solape(long_poli(barra_["pts"]), lmax, ls.get(capa, 0.0))
        if n > 1:
            barra_.update(extra=extra, piezas=n, ls=ls[capa])
        out.append(barra_)

    for capa, nombre in (("sup", "Superior"), ("inf", "Inferior")):
        n, d_mm = int(vg[f"{capa}_n"]), vg[f"{capa}_d"]
        if n <= 0:
            continue
        d = d_mm / 1000.0
        zc = (z_sup - r - dc - d / 2) if capa == "sup" else (z_inf + r + dc + d / 2)
        for y in _reparto(n, -b / 2 + r + dc + d / 2, b / 2 - r - dc - d / 2):
            longitudinal(capa, nombre, d_mm, y, zc, int(vg[f"{capa}_pat_ang"]), vg[f"{capa}_pat_l"], capa == "inf")
    npiel, dp_mm = int(vg["piel_n"]), vg["piel_d"]
    if npiel > 0:
        dp = dp_mm / 1000.0
        for y in (-b / 2 + r + dc + dp / 2, b / 2 - r - dc - dp / 2):
            for zc in _reparto(npiel + 2, z_inf + r + dc, z_sup - r - dc)[1:-1]:
                longitudinal("piel", "Piel (2 caras)", dp_mm, y, zc, 0, 0.0, False)
    if dc > 0 and vg["cer_s"] > 0 and L > 0:
        nc = max(2, int(math.floor(max(0.0, L - 0.10) / vg["cer_s"] + 1e-9)) + 1)
        y0, y1 = -b / 2 + r + dc / 2, b / 2 - r - dc / 2
        z0, z1 = z_inf + r + dc / 2, z_sup - r - dc / 2
        for x in (_reparto(nc, 0.05, L - 0.05) if L > 0.1 else [L / 2]):
            out.append({"desc": "Cercos", "d": int(vg["cer_d"]), "cerrada": True,
                        "pts": [(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)],
                        "extra": 2 * 10 * dc})
    return out


def calcular(p) -> dict:
    """Ejes, zapatas, vigas y mediciones a partir de los parámetros."""
    p = normalizar(p)
    poly_g = limpiar_poligono(p["parcela"])
    p["parcela"] = poly_g
    O, u, v = marco(p)
    poly = [a_local(q, O, u, v) for q in poly_g]
    umin = min(q[0] for q in poly)
    umax = max(q[0] for q in poly)
    vmin = min(q[1] for q in poly)
    vmax = max(q[1] for q in poly)
    xs = posiciones_ejes(p["nx"], umin, umax, p["margen"], p["sep_x"])
    ys = posiciones_ejes(p["ny"], vmin, vmax, p["margen"], p["sep_y"])
    avisos = []
    ejes_x = [{"nombre": str(i + 1), "pos": x} for i, x in enumerate(xs)]
    ejes_y = [{"nombre": letra(j), "pos": y} for j, y in enumerate(ys)]
    cota = p["cota"]

    # ---- zapatas
    zapatas = []
    for i, ex in enumerate(ejes_x):
        for j, ey in enumerate(ejes_y):
            pu, pv = ex["pos"], ey["pos"]
            if not punto_en_parcela((pu, pv), poly):
                continue
            key = f"{ex['nombre']}{ey['nombre']}"
            z = dict(p["zap"])
            z.update(p["zap_ov"].get(key, {}))
            A, B = max(0.05, z["A"]), max(0.05, z["B"])
            z["A"], z["B"] = A, B
            du, dv = z["du"], z["dv"]
            aviso = ""
            if z["auto"]:
                def prueba(a, b, _u=pu + du, _v=pv + dv, _A=A, _B=B):
                    return rect_dentro(_u + a - _A / 2, _v + b - _B / 2, _u + a + _A / 2, _v + b + _B / 2, poly)
                lim_u = max(0.0, A / 2 - p["pilar_a"] / 2)
                lim_v = max(0.0, B / 2 - p["pilar_b"] / 2)
                d = buscar_desplazamiento(prueba, lim_u, lim_v)
                if d is None:
                    aviso = "no cabe en la parcela sin dejar el pilar fuera de la zapata"
                else:
                    du, dv = du + d[0], dv + d[1]
            elif not rect_dentro(pu + du - A / 2, pv + dv - B / 2, pu + du + A / 2, pv + dv + B / 2, poly):
                aviso = "se sale de la parcela"
            geo = geo_zapata(z, cota - z["h"], lambda x, y, _u=pu + du, _v=pv + dv: (_u + x, _v + y), poly)
            barras, kg, por_d = resumir_barras(geo)
            placa = None
            t = p["placas"].get(z.get("placa") or "")
            if t is not None:
                placa = calc_placa(t, cota, cota - z["h"] + z["rec"])
                placa["tipo"] = z["placa"]
                if not aviso and not rect_dentro(pu - placa["a"] / 2, pv - placa["b"] / 2,
                                                 pu + placa["a"] / 2, pv + placa["b"] / 2, poly):
                    aviso = f"la placa {z['placa']} se sale de la parcela"
                if placa["corto"]:
                    placa["aviso"] = "pernos acortados al canto de la zapata"
            zapatas.append(dict(key=key, nombre=f"Z{ex['nombre']}-{ey['nombre']}", i=i, j=j,
                                pu=pu, pv=pv, cu=pu + du, cv=pv + dv, du=du, dv=dv, z=z,
                                geo=geo, barras=barras, kg=kg, por_d=por_d, aviso=aviso, placa=placa,
                                vol=A * B * z["h"], z_sup=cota, z_inf=cota - z["h"]))
            if aviso and z["activa"]:
                avisos.append(f"Zapata Z{ex['nombre']}-{ey['nombre']}: {aviso}.")
    # ---- zapatas tipo: iguales en medidas, armado (también el recortado) y placa → Z-1, Z-2…
    firmas = {}
    for zp in zapatas:
        if not zp["z"]["activa"]:
            zp["tipo"] = ""
            continue
        z = zp["z"]
        f = (tuple(round(float(z[k]), 3) for k in ("A", "B", "h", "rec")),
             tuple(sorted((d, n, round(L, 2)) for _x, n, d, L in zp["barras"])),
             z.get("placa") if zp.get("placa") else "")
        if f not in firmas:
            firmas[f] = f"Z-{len(firmas) + 1}"
        zp["tipo"] = firmas[f]
    por_ij = {(zp["i"], zp["j"]): zp for zp in zapatas if zp["z"]["activa"]}

    # ---- vigas
    vigas = []

    def viga(eje, dirc, f1, f2, lat0):
        """dirc 'v': viga a lo largo de un eje X (u constante); 'u': de un eje Y."""
        key = f"{eje['nombre']}:{(ejes_y if dirc == 'v' else ejes_x)[f1['j'] if dirc == 'v' else f1['i']]['nombre']}-" \
              f"{(ejes_y if dirc == 'v' else ejes_x)[f2['j'] if dirc == 'v' else f2['i']]['nombre']}"
        vg = dict(p["vig"])
        vg.update(p["vig_ov"].get(key, {}))
        b, h = max(0.05, vg["b"]), max(0.05, vg["h"])
        vg["b"], vg["h"] = b, h
        off = {"centro": 0.0, "mas": b / 2, "menos": -b / 2}.get(vg["pos"], 0.0) + vg["exc"]
        if dirc == "v":
            s0 = f1["cv"] + f1["z"]["B"] / 2
            s1 = f2["cv"] - f2["z"]["B"] / 2
        else:
            s0 = f1["cu"] + f1["z"]["A"] / 2
            s1 = f2["cu"] - f2["z"]["A"] / 2
        L = s1 - s0
        aviso = ""

        def caja(o):
            c = lat0 + o
            if dirc == "v":
                return (c - b / 2, s0, c + b / 2, s1)
            return (s0, c - b / 2, s1, c + b / 2)
        if L > 0.01 and vg["auto"] and not rect_dentro(*caja(off), poly):
            d = buscar_desplazamiento(lambda a, _b: rect_dentro(*caja(off + a), poly), b, 0.0)
            if d is None:
                aviso = "se sale de la parcela"
            else:
                off += d[0]
        # anclaje: según EHE-08 (o el valor fijo), dentro de cada zapata y como mucho
        # hasta su cara opuesta menos el recubrimiento; si no cabe, aviso
        largo = "B" if dirc == "v" else "A"
        cabe0 = max(0.0, f1["z"][largo] - f1["z"]["rec"])
        cabe1 = max(0.0, f2["z"][largo] - f2["z"]["rec"])
        anc, ls, nec, falta = {}, {}, {}, []
        for capa, pos in (("sup", 2), ("inf", 1), ("piel", 1)):
            d_mm = vg[f"{capa}_d"]
            pat = capa != "piel" and int(vg[f"{capa}_pat_ang"]) > 0
            if p["anclaje_norma"]:
                need = lb_neta(d_mm, p["hormigon"], p["acero"], pos, pat)
                ls[capa] = p["coef_solape"] * lb_neta(d_mm, p["hormigon"], p["acero"], pos, False)
            else:
                need = vg["anclaje"]
                ls[capa] = p["coef_solape"] * vg["anclaje"]
            nec[capa] = need
            anc[capa] = (min(need, cabe0), min(need, cabe1))
            n_capa = int(vg["piel_n"]) if capa == "piel" else int(vg[f"{capa}_n"])
            if p["anclaje_norma"] and n_capa > 0 and min(cabe0, cabe1) < need - 1e-3:
                falta.append(f"{capa} Ø{int(d_mm)} necesita {num(need)} m y cabe {num(min(cabe0, cabe1))} m")
        if falta:
            aviso = (aviso + "; " if aviso else "") + "anclaje insuficiente (" + "; ".join(falta) + \
                    ") — ponga patilla o agrande la zapata"
        z_inf_v = cota + vg["dz"] - h
        lat = lat0 + off
        if dirc == "v":
            a_parc = lambda x, y, _l=lat, _s=s0: (_l - y, _s + x)      # noqa: E731  (y de la viga = −u)
        else:
            a_parc = lambda x, y, _l=lat, _s=s0: (_s + x, _l + y)      # noqa: E731
        geo = geo_viga(vg, max(0.0, L), z_inf_v, anc,
                       f1["z_inf"] + f1["z"]["rec"], f2["z_inf"] + f2["z"]["rec"],
                       min(cota + vg["dz"], cota) - vg["rec"], a_parc, poly,
                       ls=ls, lmax=p["l_barra"]) if L > 0.01 else []
        barras, kg, por_d = resumir_barras(geo)
        vigas.append(dict(key=key, nombre=f"V{key}", dir=dirc, eje=eje["nombre"], s0=s0, s1=s1, L=L,
                          lat=lat, off=off, v=vg, geo=geo, barras=barras, kg=kg, por_d=por_d,
                          anc=anc, anc_nec=nec, ls=ls,
                          aviso=aviso, vol=b * h * max(0.0, L),
                          z_sup=cota + vg["dz"], z_inf=cota + vg["dz"] - h))
        if aviso and vg["activa"]:
            avisos.append(f"Viga V{key}: {aviso}.")

    for i, ex in enumerate(ejes_x):
        if not p["vig_ejes"].get(ex["nombre"], True):
            continue
        fila = [por_ij[(i, j)] for j in range(len(ejes_y)) if (i, j) in por_ij]
        for f1, f2 in zip(fila, fila[1:]):
            viga(ex, "v", f1, f2, ex["pos"])
    for j, ey in enumerate(ejes_y):
        if not p["vig_ejes"].get(ey["nombre"], True):
            continue
        fila = [por_ij[(i, j)] for i in range(len(ejes_x)) if (i, j) in por_ij]
        for f1, f2 in zip(fila, fila[1:]):
            viga(ey, "u", f1, f2, ey["pos"])
    for vg in vigas:
        if vg["L"] <= 0.01:
            vg["aviso"] = "las zapatas se tocan: sin viga"

    res = dict(p=p, O=O, u=u, v=v, poly=poly, poly_g=poly_g, bbox=(umin, vmin, umax, vmax),
               ejes_x=ejes_x, ejes_y=ejes_y, zapatas=zapatas, vigas=vigas, avisos=avisos)
    res["med"] = mediciones(res)
    return res


def vigas_validas(res):
    return [vg for vg in res["vigas"] if vg["v"]["activa"] and vg["L"] > 0.01]


def zapatas_validas(res):
    return [z for z in res["zapatas"] if z["z"]["activa"]]


def mediciones(res) -> dict:
    p = res["p"]
    e = p["e_limpieza"] if p["limpieza"] else 0.0
    zs, vs = zapatas_validas(res), vigas_validas(res)
    m = {}
    m["n_zap"] = len(zs)
    m["n_vig"] = len(vs)
    m["h_zap"] = sum(z["vol"] for z in zs)
    m["h_vig"] = sum(v["vol"] for v in vs)
    m["h_lim"] = sum(z["z"]["A"] * z["z"]["B"] * e for z in zs) + sum(v["v"]["b"] * v["L"] * e for v in vs)
    m["h_pil"] = (len(zs) * p["pilar_a"] * p["pilar_b"] * p["pilar_h"]) if p["pilares"] else 0.0
    m["enc_zap"] = sum(2 * (z["z"]["A"] + z["z"]["B"]) * z["z"]["h"] for z in zs)
    m["enc_vig"] = sum(2 * v["v"]["h"] * v["L"] for v in vs)
    m["exc"] = (sum(z["z"]["A"] * z["z"]["B"] * (z["z"]["h"] + e) for z in zs)
                + sum(v["v"]["b"] * v["L"] * (v["v"]["h"] + e - v["v"]["dz"]) for v in vs))
    m["sup_parcela"] = abs(area_signo(res["poly"]))
    m["kg_zap"] = sum(z["kg"] for z in zs)
    m["kg_vig"] = sum(v["kg"] for v in vs)
    m["d_zap"], m["d_vig"] = {}, {}
    for z in zs:
        for d, kg in z["por_d"].items():
            m["d_zap"][d] = m["d_zap"].get(d, 0.0) + kg
    for v in vs:
        for d, kg in v["por_d"].items():
            m["d_vig"][d] = m["d_vig"].get(d, 0.0) + kg
    # zapatas tipo (Z-1, Z-2…)
    tipos = {}
    for z in zs:
        t = tipos.setdefault(z["tipo"], {"tipo": z["tipo"], "n": 0, "zap": [], "ej": z})
        t["n"] += 1
        t["zap"].append(z["nombre"])
    m["tipos"] = sorted(tipos.values(), key=lambda t: int(t["tipo"].split("-")[1]))
    m["despunte"] = p["despunte"]
    # placas de anclaje y pernos
    m["placas"], m["d_pernos"] = {}, {}
    for z in zs:
        pl = z.get("placa")
        if not pl:
            continue
        t = m["placas"].setdefault(pl["tipo"], {"n": 0, "kg": 0.0, "ej": pl})
        t["n"] += 1
        t["kg"] += pl["kg_placa"]
        for pr in pl["pernos"]:
            m["d_pernos"][pr["d"]] = m["d_pernos"].get(pr["d"], 0.0) + long_poli(pr["pts"]) * kgm(pr["d"])
    m["kg_placas"] = sum(t["kg"] for t in m["placas"].values())
    m["kg_pernos"] = sum(m["d_pernos"].values())
    m["n_pernos"] = sum(len(z["placa"]["pernos"]) for z in zs if z.get("placa"))
    if res["p"]["pilares"]:      # el arranque de hormigón solo donde no hay placa
        m["h_pil"] = sum(1 for z in zs if not z.get("placa")) * res["p"]["pilar_a"] * res["p"]["pilar_b"] * res["p"]["pilar_h"]
    return m


def texto_armado_zapata(z) -> str:
    partes = []
    for capa, nombre in (("inf", "inf."), ("sup", "sup.")):
        nx, ny = int(z[f"{capa}_nx"]), int(z[f"{capa}_ny"])
        if nx or ny:
            t = []
            if nx:
                t.append(f"X {nx}Ø{z[f'{capa}_dx']}")
            if ny:
                t.append(f"Y {ny}Ø{z[f'{capa}_dy']}")
            partes.append(f"{nombre} " + " · ".join(t))
    return "; ".join(partes) or "sin armado"


def filas_medicion(res) -> list[tuple]:
    """[(capítulo, concepto, unidad, cantidad)] para la tabla y el CSV."""
    m = res["med"]
    f = [("Hormigón", "Zapatas", "m³", m["h_zap"]),
         ("Hormigón", "Vigas de cimentación", "m³", m["h_vig"])]
    if res["p"]["pilares"]:
        f.append(("Hormigón", "Arranques de pilar", "m³", m["h_pil"]))
    f.append(("Hormigón", "TOTAL hormigón estructural", "m³", m["h_zap"] + m["h_vig"] + m["h_pil"]))
    if res["p"]["limpieza"]:
        f.append(("Hormigón", f"Limpieza (e = {num(res['p']['e_limpieza'], 2)} m)", "m³", m["h_lim"]))
    f += [("Encofrado", "Laterales de zapatas", "m²", m["enc_zap"]),
          ("Encofrado", "Laterales de vigas", "m²", m["enc_vig"]),
          ("Excavación", "Pozos y zanjas (sin taludes)", "m³", m["exc"])]
    acero = f"Acero {res['p']['acero']}"
    for d in sorted(m["d_zap"]):
        f.append((acero, f"Zapatas Ø{d}", "kg", m["d_zap"][d]))
    for d in sorted(m["d_vig"]):
        f.append((acero, f"Vigas Ø{d}", "kg", m["d_vig"][d]))
    tot = m["kg_zap"] + m["kg_vig"]
    pct = m.get("despunte", 0.0)
    f += [(acero, "Zapatas", "kg", m["kg_zap"]),
          (acero, "Vigas (con solapes de barras > " + num(res["p"]["l_barra"], 0) + " m)", "kg", m["kg_vig"]),
          (acero, "Total acero neto", "kg", tot)]
    if pct:
        f.append((acero, f"Despuntes ({num(pct, 1)} %)", "kg", tot * pct / 100.0))
    f.append((acero, "TOTAL acero" + (" con despuntes" if pct else ""), "kg", tot * (1 + pct / 100.0)))
    hz = m["h_zap"] + m["h_vig"]
    f.append(("Cuantía", "Acero neto / hormigón (zapatas + vigas)", "kg/m³", tot / hz if hz > 0 else 0.0))
    if m["placas"]:
        for nombre in sorted(m["placas"]):
            t = m["placas"][nombre]
            pl = t["ej"]
            f.append(("Placas S275JR", f"{nombre} {num(pl['a'] * 1000, 0)}×{num(pl['b'] * 1000, 0)}×"
                      f"{num(pl['e'] * 1000, 0)} mm · {len(pl['pernos'])} pernos", "ud", t["n"]))
            f.append(("Placas S275JR", f"{nombre} ({num(pl['kg_placa'], 1)} kg/ud)", "kg", t["kg"]))
        for d in sorted(m["d_pernos"]):
            f.append(("Pernos de anclaje", f"Pernos Ø{d}", "kg", m["d_pernos"][d]))
        f.append(("Pernos de anclaje", "Pernos", "ud", m["n_pernos"]))
        f.append(("Placas y pernos", "TOTAL placas + pernos", "kg", m["kg_placas"] + m["kg_pernos"]))
    f.append(("Unidades", "Zapatas", "ud", m["n_zap"]))
    f.append(("Unidades", "Vigas", "ud", m["n_vig"]))
    f.append(("Parcela", "Superficie", "m²", m["sup_parcela"]))
    for t in m["tipos"]:
        z = t["ej"]
        f.append((f"Zapata tipo {t['tipo']}",
                  f"{num(z['z']['A'])}×{num(z['z']['B'])}×{num(z['z']['h'])} m · "
                  f"{texto_armado_zapata(z['z'])} · {num(z['kg'], 1)} kg/ud",
                  "ud", t["n"]))
    return f


# ---------------------------------------------------------------- zapatas tipo y despiece
CABECERA_TIPOS = ["Tipo", "Nº", "A×B×h (m)", "Armado", "Placa", "Zapatas", "m³/ud", "kg/ud"]


def filas_tipos(res) -> list:
    out = []
    for t in res["med"]["tipos"]:
        z = t["ej"]
        lineas = texto_zapata(z).split("\n")[1:]
        armado = [x for x in lineas if not x.startswith(z["placa"]["tipo"])] if z.get("placa") else lineas
        placa = lineas[-1] if z.get("placa") else "—"
        out.append((t["tipo"], t["n"], f"{num(z['z']['A'])}×{num(z['z']['B'])}×{num(z['z']['h'])}",
                    "\n".join(armado), placa, ", ".join(t["zap"]), z["vol"], z["kg"]))
    return out


CABECERA_DESPIECE = ["Marca", "Elementos", "Descripción", "Forma (cm)", "Ø", "Nº", "L/ud (m)", "L total (m)",
                     "Peso (kg)"]


def _forma(b) -> str:
    """Longitudes de los tramos en cm («15+120+15»); cercos «□ 31×31 + 2×8»."""
    pts = b["pts"]
    if b.get("cerrada"):
        lados = [math.dist(pts[k], pts[(k + 1) % len(pts)]) for k in range(len(pts))]
        gancho = b.get("extra", 0.0) / 2
        return f"□ {lados[0] * 100:.0f}×{lados[1] * 100:.0f} + 2×{gancho * 100:.0f}"
    tramos = [math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]
    return "+".join(f"{t * 100:.0f}" for t in tramos)


def despiece(res) -> list:
    """Planilla de barras: [(marca, elementos, descripción, forma, Ø, nº, L/ud, L total, kg)].
    Las barras iguales (mismo Ø y misma forma) llevan la misma marca."""
    grupos = {}
    orden = []

    def meter(elem, b, familia):
        forma = _forma(b)
        L = long_poli(b["pts"], b.get("cerrada")) + b.get("extra", 0.0)
        desc = f"{familia} · {b['desc']}"
        if b.get("piezas", 1) > 1:
            desc += f" ({b['piezas']} piezas, solape {num(b['ls'])} m)"
        k = (desc, b["d"], forma, round(L, 2))
        if k not in grupos:
            grupos[k] = {"elem": [], "n": 0, "L": L}
            orden.append(k)
        g = grupos[k]
        g["n"] += 1
        if elem not in g["elem"]:
            g["elem"].append(elem)
    for z in zapatas_validas(res):
        for b in z["geo"]:
            meter(z["nombre"], b, "Zapata")
        if z.get("placa"):
            for b in z["placa"]["pernos"]:
                meter(z["nombre"], b, f"Placa {z['placa']['tipo']}")
    for v in vigas_validas(res):
        for b in v["geo"]:
            meter(v["nombre"], b, "Viga")
    out = []
    for k, (desc, d, forma, _L) in enumerate(orden, 1):
        g = grupos[(desc, d, forma, _L)]
        elem = ", ".join(g["elem"][:6]) + (f"… (+{len(g['elem']) - 6})" if len(g["elem"]) > 6 else "")
        out.append((k, elem, desc, forma, d, g["n"], g["L"], g["n"] * g["L"], g["n"] * g["L"] * kgm(d)))
    return out


# =============================================================================
# 3. Geometría (malla)
# =============================================================================

def _newell(pts):
    nx = ny = nz = 0.0
    for i in range(len(pts)):
        x0, y0, z0 = pts[i]
        x1, y1, z1 = pts[(i + 1) % len(pts)]
        nx += (y0 - y1) * (z0 + z1)
        ny += (z0 - z1) * (x0 + x1)
        nz += (x0 - x1) * (y0 + y1)
    return nx, ny, nz


def _cara(mesh, pts, attrs):
    from PySide6.QtGui import QVector3D
    f = mesh.add_face([QVector3D(*q) for q in pts])
    f.attrs = copy.deepcopy(attrs)
    return f


def prisma(mesh, cap, ext, attrs):
    n = _newell(cap)
    if n[0] * ext[0] + n[1] * ext[1] + n[2] * ext[2] < 0:
        cap = list(reversed(cap))
    top = [(q[0] + ext[0], q[1] + ext[1], q[2] + ext[2]) for q in cap]
    _cara(mesh, list(reversed(cap)), attrs)
    _cara(mesh, top, attrs)
    k = len(cap)
    for i in range(k):
        a, b = cap[i], cap[(i + 1) % k]
        _cara(mesh, [a, b, top[(i + 1) % k], top[i]], attrs)


def caja(mesh, x0, y0, z0, x1, y1, z1, attrs):
    prisma(mesh, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], (0, 0, z1 - z0), attrs)


def barra(mesh, p, q, d, attrs, lados=6):
    """Redondo de diámetro d (m) entre p y q."""
    w = (q[0] - p[0], q[1] - p[1], q[2] - p[2])
    ln = math.sqrt(w[0] ** 2 + w[1] ** 2 + w[2] ** 2)
    if ln <= 1e-9:
        return
    e = (w[0] / ln, w[1] / ln, w[2] / ln)
    ref = (0.0, 0.0, 1.0) if abs(e[2]) < 0.9 else (1.0, 0.0, 0.0)
    a = (e[1] * ref[2] - e[2] * ref[1], e[2] * ref[0] - e[0] * ref[2], e[0] * ref[1] - e[1] * ref[0])
    la = math.sqrt(sum(c * c for c in a))
    a = tuple(c / la for c in a)
    b = (e[1] * a[2] - e[2] * a[1], e[2] * a[0] - e[0] * a[2], e[0] * a[1] - e[1] * a[0])
    r = d / 2
    cap = []
    for i in range(lados):
        c, s = math.cos(2 * math.pi * i / lados), math.sin(2 * math.pi * i / lados)
        cap.append(tuple(p[k] + r * (c * a[k] + s * b[k]) for k in range(3)))
    prisma(mesh, cap, w, attrs)


def _reparto(n, a, b):
    if n <= 0:
        return []
    if n == 1:
        return [(a + b) / 2]
    return [a + k * (b - a) / (n - 1) for k in range(n)]


def malla_hormigon_zapata(z, z_inf, attrs):
    from core.mesh import Mesh
    m = Mesh()
    caja(m, -z["A"] / 2, -z["B"] / 2, z_inf, z["A"] / 2, z["B"] / 2, z_inf + z["h"], attrs)
    return m


def malla_hormigon_viga(vg, L, z_inf, attrs):
    from core.mesh import Mesh
    m = Mesh()
    caja(m, 0.0, -vg["b"] / 2, z_inf, L, vg["b"] / 2, z_inf + vg["h"], attrs)
    return m


def malla_barras(geo, attrs):
    """Malla de las barras (polilíneas) de un elemento."""
    from core.mesh import Mesh
    m = Mesh()
    for b in geo:
        d = b["d"] / 1000.0
        pts = list(b["pts"])
        if b.get("cerrada"):
            pts.append(pts[0])
        lados = 4 if b.get("cerrada") else 6
        for k in range(len(pts) - 1):
            barra(m, pts[k], pts[k + 1], d, attrs, lados=lados)
    return m


def firma_barras(geo) -> tuple:
    return tuple((b["d"], bool(b.get("cerrada")), tuple(tuple(round(c, 4) for c in q) for q in b["pts"]))
                 for b in geo)

def _mat(scene, clave) -> dict:
    """Atributos de cara del material de la extensión (lo crea si falta)."""
    try:
        from core.materials import Material
        nombre = MATERIALES[clave]
        if nombre not in scene.materials:
            scene.materials[nombre] = Material(nombre, color=COLORES[clave])
        return scene.materials[nombre].face_attrs()
    except Exception:  # noqa: BLE001
        r, g, b = COLORES[clave]
        return {"color": (r, g, b, 1.0)}


def _capa(scene, clave) -> str:
    nombre = CAPAS[clave]
    try:
        from core.layers import Layer
        if nombre not in {ly.name for ly in scene.layers}:
            scene.layers.append(Layer(nombre))
    except Exception:  # noqa: BLE001
        log.exception("capa")
    return nombre


def _xform(x, y, ang_rad):
    from PySide6.QtGui import QMatrix4x4, QVector3D
    m = QMatrix4x4()
    m.translate(QVector3D(x, y, 0.0))
    m.rotate(math.degrees(ang_rad), 0.0, 0.0, 1.0)
    return m


def _grupo(mesh, nombre, capa=None, xform=None, componente=False, ext=None, ifc=None):
    from PySide6.QtGui import QMatrix4x4
    from core.group import Group
    g = Group(mesh, name=nombre)
    g.xform = QMatrix4x4(xform) if xform is not None else QMatrix4x4()
    g.component = componente
    g.layer = capa
    if ext:
        g.ext = {KEY: ext}
    if ifc:
        try:
            from core.bim import tag_group
            tag_group(g, ifc, nombre)
        except Exception:  # noqa: BLE001
            pass
    return g


def _contenedor(nombre, hijos, capa=None, ext=None):
    from core.group import Group
    g = Group(name=nombre)
    g.adopt(hijos)
    g.component = False
    g.layer = capa
    if ext:
        g.ext = {KEY: ext}
    return g


def construir(scene, res) -> list:
    """Grupos de la cimentación (sin añadirlos al documento)."""
    from PySide6.QtGui import QVector3D
    from core.mesh import Mesh
    p = res["p"]
    O, u, v = res["O"], res["u"], res["v"]
    ang_u = math.atan2(u[1], u[0])
    ang_v = math.atan2(v[1], v[0])
    at = {k: _mat(scene, k) for k in COLORES}
    cap = {k: _capa(scene, k) for k in CAPAS}
    compartidas = {}

    def compartida(firma, fabrica):
        m = compartidas.get(firma)
        if m is None:
            m = compartidas[firma] = fabrica()
        return m

    hijos = []
    # ---- zapatas
    zaps = []
    for zp in zapatas_validas(res):
        z = zp["z"]
        x, y = a_global(zp["cu"], zp["cv"], O, u, v)
        xf = _xform(x, y, ang_u)
        ext = {"zapata": zp["key"]}
        fh = ("zh", round(z["A"], 4), round(z["B"], 4), round(z["h"], 4), round(zp["z_inf"], 4))
        partes = [_grupo(compartida(fh, lambda: malla_hormigon_zapata(z, zp["z_inf"], at["hormigon"])),
                         f"{zp['nombre']} · Hormigón", cap["hormigon"], xf, True, ext, "IfcFooting")]
        if p["ver_armado"] and zp["barras"]:
            fa = ("za",) + firma_barras(zp["geo"])
            partes.append(_grupo(compartida(fa, lambda: malla_barras(zp["geo"], at["armadura"])),
                                 f"{zp['nombre']} · Armadura", cap["armadura"], xf, True, ext,
                                 "IfcReinforcingBar"))
        pl = zp.get("placa")
        if pl:
            xp, yp = a_global(zp["pu"], zp["pv"], O, u, v)
            xfp = _xform(xp, yp, ang_u)
            fp = ("pl", pl["tipo"], round(pl["a"], 4), round(pl["b"], 4), round(pl["e"], 4), round(pl["z0"], 4))

            def malla_placa(_pl=pl):
                mp_ = Mesh()
                caja(mp_, -_pl["a"] / 2, -_pl["b"] / 2, _pl["z0"], _pl["a"] / 2, _pl["b"] / 2, _pl["z1"], at["placa"])
                return mp_
            partes.append(_grupo(compartida(fp, malla_placa), f"{zp['nombre']} · Placa {pl['tipo']}",
                                 cap["placa"], xfp, True, ext, "IfcPlate"))
            fpe = ("pe",) + firma_barras(pl["pernos"])
            partes.append(_grupo(compartida(fpe, lambda _pl=pl: malla_barras(_pl["pernos"], at["perno"])),
                                 f"{zp['nombre']} · Pernos", cap["placa"], xfp, True, ext,
                                 "IfcMechanicalFastener"))
        zaps.append(_contenedor(zp["nombre"], partes, ext=ext))
    if zaps:
        hijos.append(_contenedor("Zapatas", zaps))

    # ---- vigas
    vigs = []
    for vg in vigas_validas(res):
        w = vg["v"]
        if vg["dir"] == "v":
            x, y = a_global(vg["lat"], vg["s0"], O, u, v)
            ang = ang_v
        else:
            x, y = a_global(vg["s0"], vg["lat"], O, u, v)
            ang = ang_u
        xf = _xform(x, y, ang)
        ext = {"viga": vg["key"]}
        fh = ("vh", round(w["b"], 4), round(w["h"], 4), round(vg["L"], 4), round(vg["z_inf"], 4))
        partes = [_grupo(compartida(fh, lambda: malla_hormigon_viga(w, vg["L"], vg["z_inf"], at["hormigon"])),
                         f"{vg['nombre']} · Hormigón", cap["hormigon"], xf, True, ext, "IfcFooting")]
        if p["ver_armado"] and vg["barras"]:
            fa = ("va",) + firma_barras(vg["geo"])
            partes.append(_grupo(compartida(fa, lambda: malla_barras(vg["geo"], at["armadura"])),
                                 f"{vg['nombre']} · Armadura", cap["armadura"], xf, True, ext,
                                 "IfcReinforcingBar"))
        vigs.append(_contenedor(vg["nombre"], partes, ext=ext))
    if vigs:
        hijos.append(_contenedor("Vigas", vigs))

    # ---- hormigón de limpieza (un solo grupo)
    if p["limpieza"] and p["e_limpieza"] > 0 and (zaps or vigs):
        m = Mesh()
        e = p["e_limpieza"]

        def caja_global(u0, v0, u1, v1, z0, z1):
            pts = [a_global(a, b, O, u, v) for a, b in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
            prisma(m, [(x, y, z0) for x, y in pts], (0, 0, z1 - z0), at["limpieza"])
        for zp in zapatas_validas(res):
            z = zp["z"]
            caja_global(zp["cu"] - z["A"] / 2, zp["cv"] - z["B"] / 2, zp["cu"] + z["A"] / 2,
                        zp["cv"] + z["B"] / 2, zp["z_inf"] - e, zp["z_inf"])
        for vg in vigas_validas(res):
            b = vg["v"]["b"]
            if vg["dir"] == "v":
                caja_global(vg["lat"] - b / 2, vg["s0"], vg["lat"] + b / 2, vg["s1"], vg["z_inf"] - e, vg["z_inf"])
            else:
                caja_global(vg["s0"], vg["lat"] - b / 2, vg["s1"], vg["lat"] + b / 2, vg["z_inf"] - e, vg["z_inf"])
        hijos.append(_grupo(m, "Hormigón de limpieza", cap["limpieza"]))

    # ---- arranques de pilar (en el cruce de ejes)
    if p["pilares"] and zaps:
        a, b, hp = p["pilar_a"], p["pilar_b"], p["pilar_h"]
        mp = Mesh()
        caja(mp, -a / 2, -b / 2, p["cota"], a / 2, b / 2, p["cota"] + hp, at["pilar"])
        pils = []
        for zp in zapatas_validas(res):
            if zp.get("placa"):            # pilar metálico: placa en lugar de arranque de hormigón
                continue
            x, y = a_global(zp["pu"], zp["pv"], O, u, v)
            pils.append(_grupo(mp, f"P{zp['key']}", cap["pilar"], _xform(x, y, ang_u), True,
                               {"zapata": zp["key"]}, "IfcColumn"))
        if pils:
            hijos.append(_contenedor("Arranques de pilar", pils, cap["pilar"]))

    # ---- ejes (líneas y círculos de rótulo) y parcela
    z_e = max(p["cota"], p["z_parcela"]) + 0.01      # ejes sobre el terreno (se ven encima de la parcela)
    if p["ver_ejes"]:
        m = Mesh()
        umin, vmin, umax, vmax = res["bbox"]
        sobra, rad = 1.5, 0.35

        def linea(a, b):
            m.add_edge(QVector3D(a[0], a[1], z_e), QVector3D(b[0], b[1], z_e))

        def circulo(cu, cv):
            pts = [a_global(cu + rad * math.cos(2 * math.pi * k / 16), cv + rad * math.sin(2 * math.pi * k / 16), O, u, v)
                   for k in range(16)]
            for k in range(16):
                linea(pts[k], pts[(k + 1) % 16])
        for ex in res["ejes_x"]:
            linea(a_global(ex["pos"], vmin - sobra, O, u, v), a_global(ex["pos"], vmax + sobra, O, u, v))
            circulo(ex["pos"], vmin - sobra - rad)
        for ey in res["ejes_y"]:
            linea(a_global(umin - sobra, ey["pos"], O, u, v), a_global(umax + sobra, ey["pos"], O, u, v))
            circulo(umin - sobra - rad, ey["pos"])
        hijos.append(_grupo(m, "Ejes", cap["ejes"]))
    m = Mesh()
    pg = res["poly_g"]
    zp_ = p["z_parcela"]
    for k in range(len(pg)):
        a, b = pg[k], pg[(k + 1) % len(pg)]
        m.add_edge(QVector3D(a[0], a[1], zp_), QVector3D(b[0], b[1], zp_))
    hijos.append(_grupo(m, "Parcela", cap["parcela"]))
    return hijos


# =============================================================================
# 4. Documento: crear / regenerar (un paso de deshacer)
# =============================================================================

# ---------------------------------------------------------------- rótulos (textos)
# Notación de armado habitual en planos (EHE-08 / Código Estructural):
#   nØd = n barras de diámetro d mm;  c/s = separación s en cm;
#   # = parrilla (emparrillado);  cØd c/s = cercos de Ø d cada s cm.

def _cm(v: float) -> str:
    return f"{v * 100:.0f}"


def _sep_cm(n, luz, rec, d_mm):
    """Separación (cm) entre n barras repartidas en luz − 2·rec."""
    if n <= 1:
        return ""
    s = (luz - 2 * rec - d_mm / 1000.0) / (n - 1)
    return f" c/{s * 100:.0f}"


def texto_zapata(zp) -> str:
    z = zp["z"]
    lineas = [f"{zp['nombre']}  {num(z['A'])}×{num(z['B'])}×{num(z['h'])}"]
    for capa, nombre in (("inf", "Inf."), ("sup", "Sup.")):
        nx, ny = int(z[f"{capa}_nx"]), int(z[f"{capa}_ny"])
        if not (nx or ny):
            continue
        partes = []
        if nx:
            partes.append(f"{nx}Ø{int(z[f'{capa}_dx'])}{_sep_cm(nx, z['B'], z['rec'], z[f'{capa}_dx'])} X")
        if ny:
            partes.append(f"{ny}Ø{int(z[f'{capa}_dy'])}{_sep_cm(ny, z['A'], z['rec'], z[f'{capa}_dy'])} Y")
        lineas.append(f"{nombre} #" + " ; ".join(partes))
    pl = zp.get("placa")
    if pl:
        n = len(pl["pernos"])
        d = pl["pernos"][0]["d"] if n else 0
        lineas.append(f"{pl['tipo']} {num(pl['a'] * 1000, 0)}×{num(pl['b'] * 1000, 0)}×{num(pl['e'] * 1000, 0)}"
                      f" · {n}Ø{d} L={num(pl['L_perno'])}")
    return "\n".join(lineas)


def texto_viga(vg) -> str:
    w = vg["v"]
    partes = []
    if w["sup_n"] > 0:
        partes.append(f"{int(w['sup_n'])}Ø{int(w['sup_d'])} sup")
    if w["inf_n"] > 0:
        partes.append(f"{int(w['inf_n'])}Ø{int(w['inf_d'])} inf")
    if w["piel_n"] > 0:
        partes.append(f"2×{int(w['piel_n'])}Ø{int(w['piel_d'])} piel")
    if w["cer_d"] > 0 and w["cer_s"] > 0:
        partes.append(f"cØ{int(w['cer_d'])} c/{w['cer_s'] * 100:.0f}")
    return f"{vg['nombre']}  {_cm(w['b'])}×{_cm(w['h'])}\n" + " ; ".join(partes)


def rotulos(res) -> list:
    """[(capa, ancla (x, y, z), desplazamiento (dx, dy, dz), texto)] en
    coordenadas de la cimentación."""
    p = res["p"]
    O, u, v = res["O"], res["u"], res["v"]
    out = []
    z_t = max(p["cota"], p["z_parcela"]) + 0.01
    if p["txt_ejes"]:
        umin, vmin, umax, vmax = res["bbox"]
        sobra, rad = 1.5, 0.35
        for ex in res["ejes_x"]:
            x, y = a_global(ex["pos"], vmin - sobra - rad, O, u, v)
            out.append(("txt_ejes", (x, y, z_t), (0.0, 0.0, 0.0), ex["nombre"]))
        for ey in res["ejes_y"]:
            x, y = a_global(umin - sobra - rad, ey["pos"], O, u, v)
            out.append(("txt_ejes", (x, y, z_t), (0.0, 0.0, 0.0), ey["nombre"]))
    if p["txt_armado"]:
        for zp in zapatas_validas(res):
            z = zp["z"]
            ax, ay = a_global(zp["cu"] + z["A"] / 2, zp["cv"] - z["B"] / 2, O, u, v)
            dx, dy = a_global(0.4, -0.4, (0.0, 0.0), u, v)      # directriz hacia fuera, en diagonal
            out.append(("txt_armado", (ax, ay, zp["z_sup"]), (dx, dy, 0.0), zp["nombre"]))
        for vg in vigas_validas(res):
            sm = (vg["s0"] + vg["s1"]) / 2
            if vg["dir"] == "v":
                ax, ay = a_global(vg["lat"], sm, O, u, v)
                dx, dy = a_global(0.5, 0.0, (0.0, 0.0), u, v)
            else:
                ax, ay = a_global(sm, vg["lat"], O, u, v)
                dx, dy = a_global(0.0, 0.5, (0.0, 0.0), u, v)
            out.append(("txt_armado", (ax, ay, vg["z_sup"]), (dx, dy, 0.0), vg["nombre"]))
    return out


def _poner_rotulos(scene, contenedor, previo, res):
    """Quita los rótulos de la versión anterior de la cimentación y pone los nuevos
    (en coordenadas del mundo: los textos de IngeTrazo no van dentro de grupos)."""
    from PySide6.QtGui import QVector3D
    try:
        from core.textlabel import TextLabel
    except Exception:  # noqa: BLE001
        return []
    lista = getattr(scene, "text_labels", None)
    if lista is None:
        return []
    viejos = ((getattr(previo, "ext", None) or {}).get(KEY) or {}).get("textos") or [] if previo is not None else []
    if viejos:
        firmas = {(t["capa"], t["texto"], tuple(round(c, 3) for c in t["ancla"])) for t in viejos}
        for t in list(lista):
            try:
                a = t.anchor
                f = (t.layer, t.text, (round(a.x(), 3), round(a.y(), 3), round(a.z(), 3)))
            except Exception:  # noqa: BLE001
                continue
            if f in firmas:
                lista.remove(t)
    xf = getattr(contenedor, "xform", None)
    guardados = []
    for capa, ancla, desp, texto in rotulos(res):
        nombre = _capa(scene, capa)
        a = QVector3D(*ancla)
        b = QVector3D(ancla[0] + desp[0], ancla[1] + desp[1], ancla[2] + desp[2])
        if xf is not None:
            a, b = xf.map(a), xf.map(b)
        off = b - a
        lista.append(TextLabel(a, off, texto, nombre))
        guardados.append({"capa": nombre, "texto": texto, "ancla": [a.x(), a.y(), a.z()]})
    return guardados


# ---------------------------------------------------------------- cotas de ejes
def texto_luces(luces) -> str:
    return "; ".join(f"{s:.3f}".rstrip("0").rstrip(".").replace(".", ",") for s in luces)


def luces_de(res, eje) -> list:
    ps = [e["pos"] for e in (res["ejes_x"] if eje == "x" else res["ejes_y"])]
    return [b - a for a, b in zip(ps, ps[1:])]


def cotas(res) -> list:
    """[{eje, i (-1 = total), a, b, desp, valor}] en coordenadas de la cimentación.
    Cotas parciales entre ejes y total, por debajo (X) y a la izquierda (Y) de la parcela."""
    p = res["p"]
    if not p["cotas"]:
        return []
    O, u, v = res["O"], res["u"], res["v"]
    umin, vmin, umax, vmax = res["bbox"]
    z = max(p["cota"], p["z_parcela"]) + 0.01
    out = []
    for eje, ejes in (("x", res["ejes_x"]), ("y", res["ejes_y"])):
        ps = [e["pos"] for e in ejes]
        if len(ps) < 2:
            continue

        def P(t, _eje=eje):
            x, y = a_global(t, vmin, O, u, v) if _eje == "x" else a_global(umin, t, O, u, v)
            return (x, y, z)
        hacia = (-v[0], -v[1]) if eje == "x" else (-u[0], -u[1])       # hacia fuera de la parcela
        for k, (a, b) in enumerate(zip(ps, ps[1:])):
            out.append(dict(eje=eje, i=k, a=P(a), b=P(b), desp=(hacia[0] * 0.6, hacia[1] * 0.6, 0.0), valor=b - a))
        if len(ps) > 2:
            out.append(dict(eje=eje, i=-1, a=P(ps[0]), b=P(ps[-1]), desp=(hacia[0] * 1.1, hacia[1] * 1.1, 0.0),
                            valor=ps[-1] - ps[0]))
    return out


def _r3(q) -> tuple:
    return (round(q[0], 3), round(q[1], 3), round(q[2], 3))


def _poner_cotas(scene, contenedor, previo, res):
    """Quita las cotas de la versión anterior y pone las nuevas (Scene.dimensions)."""
    from PySide6.QtGui import QVector3D
    try:
        from core.dimension import Dimension
    except Exception:  # noqa: BLE001
        return []
    lista = getattr(scene, "dimensions", None)
    if lista is None:
        return []
    viejas = (((getattr(previo, "ext", None) or {}).get(KEY) or {}).get("cotas") or []) if previo is not None else []
    if viejas:
        firmas = {(c["capa"], tuple(c["a"]), tuple(c["b"])) for c in viejas}
        for d in list(lista):
            try:
                f = (d.layer, _r3((d.a.x(), d.a.y(), d.a.z())), _r3((d.b.x(), d.b.y(), d.b.z())))
            except Exception:  # noqa: BLE001
                continue
            if f in firmas:
                lista.remove(d)
    xf = getattr(contenedor, "xform", None)
    nombre = _capa(scene, "cotas") if res["p"]["cotas"] else None
    guardadas = []
    for c in cotas(res):
        a = QVector3D(*c["a"])
        b = QVector3D(*c["b"])
        o = QVector3D(c["a"][0] + c["desp"][0], c["a"][1] + c["desp"][1], c["a"][2] + c["desp"][2])
        if xf is not None:
            a, b, o = xf.map(a), xf.map(b), xf.map(o)
        lista.append(Dimension(a, b, o - a, nombre))
        guardadas.append({"capa": nombre, "a": list(_r3((a.x(), a.y(), a.z()))),
                          "b": list(_r3((b.x(), b.y(), b.z()))), "eje": c["eje"], "i": c["i"], "valor": c["valor"]})
    return guardadas


def _numero(txt):
    t = str(txt or "").strip().lower().replace("m", "").replace(" ", "").replace(",", ".")
    try:
        return float(t)
    except ValueError:
        return None


def revisar_cotas(viewport) -> bool:
    """Si el usuario ha cambiado el texto de una cota de ejes (p. ej. «6,72» → «6»),
    recoloca los ejes con esa medida. True si ha cambiado algo."""
    scene = viewport.scene
    lista = getattr(scene, "dimensions", None)
    if not lista or getattr(scene, "edit_group", None) is not None:
        return False
    for g in cimentaciones(scene):
        recs = g.ext[KEY].get("cotas") or []
        if not recs:
            continue
        por_firma = {(c["capa"], tuple(c["a"]), tuple(c["b"])): c for c in recs}
        for d in lista:
            txt = getattr(d, "text", None)
            if not txt or "<>" in txt:
                continue
            try:
                c = por_firma.get((d.layer, _r3((d.a.x(), d.a.y(), d.a.z())), _r3((d.b.x(), d.b.y(), d.b.z()))))
            except Exception:  # noqa: BLE001
                continue
            if c is None:
                continue
            nuevo = _numero(txt)
            d.text = None                       # la cota vuelve a mostrar la medida real
            if nuevo is None or nuevo <= 0 or abs(nuevo - c["valor"]) < 1e-4:
                continue
            p = params_de(g)
            res = calcular(p)
            luces = luces_de(res, c["eje"])
            if c["i"] < 0:
                luces = [s * nuevo / c["valor"] for s in luces]
            elif c["i"] < len(luces):
                luces[c["i"]] = nuevo
            p["sep_" + c["eje"]] = texto_luces(luces)
            p["n" + c["eje"]] = len(luces) + 1
            aplicar(viewport, p, gid=g.ext[KEY]["id"], fusionar=False)
            viewport.flash_status(f"Cimentación: eje{'s' if c['i'] < 0 else ''} recolocado{'s' if c['i'] < 0 else ''} "
                                  f"con la cota de {num(nuevo)} m.", 5000)
            return True
    return False


# ---------------------------------------------------------------- eliminar elementos
def poner_activa(p, tipo, claves, activa) -> dict:
    """Marca zapatas («zap») o vigas («vig») como eliminadas (activa=False) o recuperadas."""
    ov = p[f"{tipo}_ov"]
    for c in claves:
        d = ov.setdefault(c, {})
        if activa == p[tipo].get("activa", True):
            d.pop("activa", None)
        else:
            d["activa"] = activa
        if not d:
            del ov[c]
    return p


def eliminar(viewport, gid, tipo, claves, activa=False):
    g = por_id(viewport.scene, gid)
    if g is None or not claves:
        return
    if getattr(viewport.scene, "edit_group", None) is not None:
        viewport.flash_status("Cimentación: salga del grupo que está editando para eliminar.", 5000)
        return
    p = poner_activa(params_de(g), tipo, claves, activa)
    aplicar(viewport, p, gid=gid, fusionar=False)
    que = ("zapata" if tipo == "zap" else "viga") + ("s" if len(claves) > 1 else "")
    viewport.flash_status(f"Cimentación: {len(claves)} {que} {'eliminada' if not activa else 'recuperada'}"
                          f"{'s' if len(claves) > 1 else ''}; rehecho todo.", 5000)


def claves_presentes(g) -> tuple[set, set]:
    """Zapatas y vigas que siguen en el grupo de la cimentación."""
    zs, vs = set(), set()
    pila = list(getattr(g, "children", None) or [])
    while pila:
        h = pila.pop()
        d = (getattr(h, "ext", None) or {}).get(KEY) or {}
        if d.get("zapata") and getattr(h, "children", None):
            zs.add(d["zapata"])
        elif d.get("viga") and getattr(h, "children", None):
            vs.add(d["viga"])
        pila.extend(getattr(h, "children", None) or [])
    return zs, vs


def revisar_borrados(viewport) -> bool:
    """Si el usuario ha borrado con Supr una zapata o viga dentro del grupo, la
    marca como eliminada y rehace todo (al salir de la edición del grupo)."""
    scene = viewport.scene
    if getattr(scene, "edit_group", None) is not None:
        return False
    for g in cimentaciones(scene):
        try:
            p = params_de(g)
            res = calcular(p)
        except Exception:  # noqa: BLE001
            continue
        zs, vs = claves_presentes(g)
        if not zs and not vs:
            continue                    # grupo vacío o de otra versión: no tocar
        # prudencia: si no se ve NINGUNA zapata (o viga) no se da nada por borrado
        # (grupo a medio abrir, versión anterior…); para quitarlas todas, el panel
        faltan_z = ({z["key"] for z in zapatas_validas(res)} - zs) if zs else set()
        faltan_v = ({v["key"] for v in vigas_validas(res)} - vs) if vs else set()
        if not faltan_z and not faltan_v:
            continue
        poner_activa(p, "zap", faltan_z, False)
        poner_activa(p, "vig", faltan_v, False)
        aplicar(viewport, p, gid=g.ext[KEY]["id"], fusionar=False)
        viewport.flash_status(f"Cimentación: {len(faltan_z)} zapata(s) y {len(faltan_v)} viga(s) borradas; "
                              "rehecho todo (se recuperan en el panel).", 6000)
        return True
    return False


# ---------------------------------------------------------------- plano 2D (DXF)
CAPAS_DXF = {"PARCELA": 3, "EJES": 1, "ZAPATAS": 7, "VIGAS": 7, "PILARES": 8, "PLACAS": 5,
             "COTAS": 2, "TEXTOS": 7, "CUADROS": 7}


def exportar_dxf(res, ruta, xf=None, titulo="Cimentación") -> str:
    """Planta de cimentación en DXF (metros): parcela, ejes rotulados, zapatas,
    vigas, pilares, placas y pernos, cotas de ejes, nombres y cuadros (zapatas
    tipo, vigas, despiece y resumen). Devuelve la ruta escrita."""
    import ezdxf
    from PySide6.QtGui import QVector3D
    p = res["p"]
    O, u, v = res["O"], res["u"], res["v"]

    def W(uu, vv):                                   # coordenadas locales → plano (mundo)
        x, y = a_global(uu, vv, O, u, v)
        if xf is not None:
            q = xf.map(QVector3D(x, y, 0.0))
            return (q.x(), q.y())
        return (x, y)

    def Wg(x, y):                                    # ya en coordenadas de la cimentación
        if xf is not None:
            q = xf.map(QVector3D(x, y, 0.0))
            return (q.x(), q.y())
        return (x, y)
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.M
    for nombre, color in CAPAS_DXF.items():
        doc.layers.add(nombre, color=color)
    doc.layers.get("EJES").dxf.linetype = "CENTER" if "CENTER" in doc.linetypes else "Continuous"
    # fuente TrueType: la SHX por defecto no tiene Ø, ³ ni ·
    if "CIM" not in doc.styles:
        doc.styles.new("CIM", dxfattribs={"font": "arial.ttf"})
    if "CIM" not in doc.dimstyles:
        doc.dimstyles.new("CIM", dxfattribs={"dimtxsty": "CIM", "dimtxt": 0.20, "dimasz": 0.12, "dimdec": 2, "dimexe": 0.10,
                                             "dimexo": 0.05, "dimtad": 1, "dimgap": 0.05, "dimdsep": ord(","),
                                             "dimtsz": 0.10, "dimblk": "ARCHTICK"})
    msp = doc.modelspace()
    ang_u = math.degrees(math.atan2(u[1], u[0]))
    ang_v = math.degrees(math.atan2(v[1], v[0]))

    def rect(u0, v0, u1, v1, capa):
        msp.add_lwpolyline([W(u0, v0), W(u1, v0), W(u1, v1), W(u0, v1)], close=True, dxfattribs={"layer": capa})

    def texto(t, pos, alto=0.20, capa="TEXTOS", rot=0.0, centro=False):
        e = msp.add_text(t, height=alto, rotation=rot, dxfattribs={"layer": capa, "style": "CIM"})
        e.set_placement(pos, align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER if centro
                        else ezdxf.enums.TextEntityAlignment.BOTTOM_LEFT)
        return e

    # parcela
    msp.add_lwpolyline([Wg(*q) for q in res["poly_g"]], close=True, dxfattribs={"layer": "PARCELA"})
    # ejes con su círculo y nombre
    umin, vmin, umax, vmax = res["bbox"]
    sobra, rad = 1.5, 0.35
    for ex in res["ejes_x"]:
        msp.add_line(W(ex["pos"], vmin - sobra), W(ex["pos"], vmax + sobra), dxfattribs={"layer": "EJES"})
        c = W(ex["pos"], vmin - sobra - rad)
        msp.add_circle(c, rad, dxfattribs={"layer": "EJES", "linetype": "Continuous"})
        texto(ex["nombre"], c, 0.30, "EJES", centro=True)
    for ey in res["ejes_y"]:
        msp.add_line(W(umin - sobra, ey["pos"]), W(umax + sobra, ey["pos"]), dxfattribs={"layer": "EJES"})
        c = W(umin - sobra - rad, ey["pos"])
        msp.add_circle(c, rad, dxfattribs={"layer": "EJES", "linetype": "Continuous"})
        texto(ey["nombre"], c, 0.30, "EJES", centro=True)
    # zapatas, pilares, placas y pernos
    for zp in zapatas_validas(res):
        z = zp["z"]
        rect(zp["cu"] - z["A"] / 2, zp["cv"] - z["B"] / 2, zp["cu"] + z["A"] / 2, zp["cv"] + z["B"] / 2, "ZAPATAS")
        a, b = p["pilar_a"], p["pilar_b"]
        rect(zp["pu"] - a / 2, zp["pv"] - b / 2, zp["pu"] + a / 2, zp["pv"] + b / 2, "PILARES")
        pl = zp.get("placa")
        if pl:
            rect(zp["pu"] - pl["a"] / 2, zp["pv"] - pl["b"] / 2, zp["pu"] + pl["a"] / 2, zp["pv"] + pl["b"] / 2,
                 "PLACAS")
            for pr in pl["pernos"]:
                x, y = pr["pts"][0][0], pr["pts"][0][1]
                msp.add_circle(W(zp["pu"] + x, zp["pv"] + y), pr["d"] / 2000.0, dxfattribs={"layer": "PLACAS"})
        texto(f"{zp['nombre']} ({zp['tipo']})", W(zp["cu"] + z["A"] / 2 + 0.10, zp["cv"] - z["B"] / 2 - 0.30),
              0.18, rot=ang_u)
    # vigas
    for vg in vigas_validas(res):
        b = vg["v"]["b"]
        if vg["dir"] == "v":
            rect(vg["lat"] - b / 2, vg["s0"], vg["lat"] + b / 2, vg["s1"], "VIGAS")
            pos = W(vg["lat"] + b / 2 + 0.10, (vg["s0"] + vg["s1"]) / 2)
            rot = ang_v
        else:
            rect(vg["s0"], vg["lat"] - b / 2, vg["s1"], vg["lat"] + b / 2, "VIGAS")
            pos = W((vg["s0"] + vg["s1"]) / 2, vg["lat"] + b / 2 + 0.10)
            rot = ang_u
        texto(vg["nombre"], pos, 0.16, rot=rot)
    # cotas de ejes
    for c in cotas(dict(res, p=dict(p, cotas=True))):
        a = Wg(c["a"][0], c["a"][1])
        bb = Wg(c["b"][0], c["b"][1])
        dist = math.hypot(*c["desp"][:2])
        dim = msp.add_aligned_dim(p1=a, p2=bb, distance=-dist if c["eje"] == "x" else dist,
                                  dimstyle="CIM", dxfattribs={"layer": "COTAS"})
        dim.render()

    # cuadros a la derecha de la planta
    xs = [W(q[0], q[1])[0] for q in res["poly"]]
    ys = [W(q[0], q[1])[1] for q in res["poly"]]
    x0, y0 = max(xs) + 4.0, max(ys) + 1.0
    alto, fila = 0.16, 0.40

    def tabla(x, y, titulo_t, cab, filas, anchos):
        texto(titulo_t, (x, y + 0.15), 0.25, "CUADROS")
        y -= fila
        total = sum(anchos)
        todas = [cab] + filas
        lineas_y = [y + fila]
        for r in todas:
            n_l = max(str(c).count("\n") + 1 for c in r)
            xc = x
            for c, w in zip(r, anchos):
                for k, linea in enumerate(str(c).split("\n")):
                    texto(linea, (xc + 0.06, y + fila - 0.28 - k * 0.26), alto, "CUADROS")
                xc += w
            y -= fila + (n_l - 1) * 0.26
            lineas_y.append(y + fila)
        for yy in lineas_y:
            msp.add_line((x, yy), (x + total, yy), dxfattribs={"layer": "CUADROS"})
        xc = x
        for w in [0] + anchos:
            xc += w
            msp.add_line((xc, lineas_y[0]), (xc, lineas_y[-1]), dxfattribs={"layer": "CUADROS"})
        return y - 1.0

    y = y0
    m = res["med"]
    pct = m.get("despunte", 0.0)
    tot_ac = m["kg_zap"] + m["kg_vig"]
    resumen = [["Hormigón estructural", f"{num(m['h_zap'] + m['h_vig'] + m['h_pil'], 2)} m³"],
               ["Hormigón de limpieza", f"{num(m['h_lim'], 2)} m³"],
               [f"Acero {p['acero']} neto", f"{num(tot_ac, 1)} kg"],
               [f"Acero con despuntes ({num(pct, 1)} %)", f"{num(tot_ac * (1 + pct / 100), 1)} kg"],
               ["Placas S275JR + pernos", f"{num(m.get('kg_placas', 0) + m.get('kg_pernos', 0), 1)} kg"],
               ["Hormigón / acero", f"{p['hormigon']} / {p['acero']}"]]
    y = tabla(x0, y, f"{titulo} — RESUMEN", ["Concepto", "Cantidad"], resumen, [5.0, 2.6])
    y = tabla(x0, y, "CUADRO DE ZAPATAS TIPO", CABECERA_TIPOS[:6],
              [[t[0], str(t[1]), t[2], t[3], t[4], t[5]] for t in filas_tipos(res)], [0.9, 0.6, 2.2, 5.6, 4.6, 5.0])
    filas_v = [[v["nombre"], f"{num(v['v']['b'])}×{num(v['v']['h'])}", num(v["L"]),
                texto_viga(v).split("\n", 1)[1]] for v in vigas_validas(res)]
    y = tabla(x0, y, "CUADRO DE VIGAS", ["Viga", "b×h (m)", "L (m)", "Armado"], filas_v, [1.6, 1.4, 1.0, 6.4])
    filas_d = [[str(r[0]), r[2], r[3], f"Ø{r[4]}", str(r[5]), num(r[6]), num(r[8], 1)] for r in despiece(res)]
    tabla(x0, y, "DESPIECE DE BARRAS", ["Marca", "Descripción", "Forma (cm)", "Ø", "Nº", "L/ud (m)", "Peso (kg)"],
          filas_d, [0.9, 6.2, 3.0, 0.8, 0.8, 1.3, 1.4])
    doc.saveas(ruta)
    return ruta


CABECERA_CUADRO = ["Elemento", "Dimensiones (m)", "Armado", "Hormigón (m³)", "Acero (kg)", "Placa + pernos (kg)"]


def filas_cuadro(res) -> tuple[list, dict]:
    """Cuadro de armado: [(elemento, dimensiones, armado, m³, kg acero, kg placa)] y totales."""
    filas = []
    for zp in zapatas_validas(res):
        z = zp["z"]
        lineas = texto_zapata(zp).split("\n")[1:]
        pl = zp.get("placa")
        filas.append((f"{zp['nombre']} ({zp['tipo']})", f"{num(z['A'])}×{num(z['B'])}×{num(z['h'])}", "\n".join(lineas),
                      zp["vol"], zp["kg"], (pl["kg_placa"] + pl["kg_pernos"]) if pl else 0.0))
    for vg in vigas_validas(res):
        w = vg["v"]
        filas.append((vg["nombre"], f"{num(w['b'])}×{num(w['h'])} L={num(vg['L'])}",
                      texto_viga(vg).split("\n", 1)[1], vg["vol"], vg["kg"], 0.0))
    m = res["med"]
    tot = {"h_estr": m["h_zap"] + m["h_vig"] + m["h_pil"], "h_zap": m["h_zap"], "h_vig": m["h_vig"],
           "h_pil": m["h_pil"], "h_lim": m["h_lim"], "kg_arm": m["kg_zap"] + m["kg_vig"],
           "kg_placas": m.get("kg_placas", 0.0), "kg_pernos": m.get("kg_pernos", 0.0)}
    return filas, tot


def es_cimentacion(g) -> bool:
    d = (getattr(g, "ext", None) or {}).get(KEY)
    return bool(d and d.get("cimentacion"))


def cimentaciones(scene) -> list:
    return [g for g in scene.groups if es_cimentacion(g)]


def por_id(scene, gid):
    for g in cimentaciones(scene):
        if g.ext[KEY].get("id") == gid:
            return g
    return None


def params_de(g) -> dict:
    return normalizar((g.ext or {}).get(KEY, {}).get("params"))


def _siguiente_nombre(scene) -> str:
    usados = {g.name for g in scene.groups}
    i = 1
    while f"Cimentación {i}" in usados:
        i += 1
    return f"Cimentación {i}"


def _pila_deshacer(hist):
    for n in ("undo_stack", "_undo_stack", "_undo", "undo_list", "_stack", "stack",
              "_commands", "commands", "_done", "done"):
        w = getattr(hist, n, None)
        if isinstance(w, list):
            return w
    return None


_ULTIMO = {"cmd": None, "id": None, "t": 0.0}


def aplicar(viewport, params, gid=None, nombre=None, fusionar=True):
    """Crea (gid None) o regenera la cimentación. Devuelve (gid, res).
    Los cambios seguidos sobre la misma cimentación se funden en un paso."""
    from core.history import SnapshotImport
    res = calcular(params)                          # errores antes de tocar el documento
    p = res["p"]
    hist = viewport.history
    nuevo_id = gid or uuid.uuid4().hex
    if (fusionar and gid and _ULTIMO["cmd"] is not None and _ULTIMO["id"] == gid
            and time.time() - _ULTIMO["t"] < FUSION_S):
        pila = _pila_deshacer(hist)
        if pila and pila[-1] is _ULTIMO["cmd"]:
            try:
                hist.undo()
            except Exception:  # noqa: BLE001
                log.exception("deshacer vista previa")

    def mutar(scene):
        previo = por_id(scene, gid) if gid else None
        hijos = construir(scene, res)
        ext = {"cimentacion": True, "id": nuevo_id, "version": VERSION,
               "params": json.loads(json.dumps(p))}
        c = _contenedor(previo.name if previo is not None else (nombre or _siguiente_nombre(scene)),
                        hijos, ext=ext)
        if previo is not None:
            from PySide6.QtGui import QMatrix4x4
            try:
                c.xform = QMatrix4x4(previo.xform)
            except Exception:  # noqa: BLE001
                pass
            if getattr(previo, "uid", None):
                c.uid = previo.uid
            c.layer = getattr(previo, "layer", None)
            idx = scene.groups.index(previo)
            scene.groups.remove(previo)
            try:
                scene.selection.discard(previo)
            except Exception:  # noqa: BLE001
                pass
            scene.groups.insert(idx, c)
        else:
            scene.groups.append(c)
            try:
                scene.selection.clear()
                scene.selection.add(c)
            except Exception:  # noqa: BLE001
                pass
        try:
            c.ext[KEY]["textos"] = _poner_rotulos(scene, c, previo, res)
        except Exception:  # noqa: BLE001
            log.exception("rótulos")
        try:
            c.ext[KEY]["cotas"] = _poner_cotas(scene, c, previo, res)
        except Exception:  # noqa: BLE001
            log.exception("cotas")
        data = getattr(scene, "plugin_data", None)
        if data is not None:
            data.setdefault(KEY, {})["ultimo"] = json.loads(json.dumps(
                {k: p[k] for k in p if k not in ("parcela", "zap_ov", "vig_ov", "vig_ejes", "z_parcela")}))

    cmd = SnapshotImport(mutar)
    hist.execute(cmd)
    err = getattr(hist, "last_error", None)
    if err:
        raise ErrorCimentacion(str(err).split(": ", 1)[-1])
    _ULTIMO.update(cmd=cmd, id=nuevo_id, t=time.time())
    try:
        viewport.notify_scene_changed()
    except Exception:  # noqa: BLE001
        pass
    viewport.update()
    return nuevo_id, res


def ultimos_params(scene) -> dict:
    data = getattr(scene, "plugin_data", None) or {}
    return normalizar((data.get(KEY) or {}).get("ultimo") or {})


# ---------------------------------------------------------------- parcela de la selección

def _matriz_mundo(ent):
    g = getattr(ent, "owner", None)
    xf = getattr(g, "xform", None) if g is not None else None
    return xf


def _mapear(xf, pos):
    if xf is None:
        return pos.x(), pos.y(), pos.z()
    q = xf.map(pos)
    return q.x(), q.y(), q.z()


def parcela_de_seleccion(scene):
    """(puntos [(x, y)], z) de la cara / contorno / grupo seleccionado, o None."""
    sel = list(getattr(scene, "selection", []) or [])
    caras, aristas, grupos = [], [], []
    for e in sel:
        if hasattr(e, "loop"):
            caras.append((e, _matriz_mundo(e)))
        elif hasattr(e, "v0") and hasattr(e, "v1"):
            aristas.append(e)
        elif getattr(e, "mesh", None) is not None or hasattr(e, "adopt"):
            grupos.append(e)
    for g in grupos:
        if es_cimentacion(g):
            continue
        mesh = getattr(g, "mesh", None)
        if mesh is not None:
            xf = getattr(g, "xform", None)
            for f in mesh.faces:
                caras.append((f, xf))
    mejor = None
    for f, xf in caras:
        pts = [_mapear(xf, vt.position) for vt in f.loop]
        if len(pts) < 3:
            continue
        a = abs(area_signo([(x, y) for x, y, _z in pts]))
        zs = [q[2] for q in pts]
        if max(zs) - min(zs) > 0.05 * max(1.0, math.sqrt(a)):   # solo caras (casi) horizontales
            continue
        if mejor is None or a > mejor[0]:
            mejor = (a, pts)
    if mejor is not None and mejor[0] > 1e-6:
        pts = mejor[1]
        return [(x, y) for x, y, _z in pts], min(q[2] for q in pts)
    if len(aristas) >= 3:
        vecinos = {}
        for e in aristas:
            vecinos.setdefault(id(e.v0), []).append(e)
            vecinos.setdefault(id(e.v1), []).append(e)
        if all(len(l) == 2 for l in vecinos.values()):
            e0 = aristas[0]
            xf = _matriz_mundo(e0)
            inicio, act, previa = e0.v0, e0.v1, e0
            pts = [_mapear(xf, inicio.position)]
            for _ in range(len(aristas)):
                pts.append(_mapear(xf, act.position))
                sig = [e for e in vecinos[id(act)] if e is not previa]
                if not sig:
                    break
                previa = sig[0]
                act = previa.v1 if previa.v0 is act else previa.v0
                if act is inicio:
                    return [(x, y) for x, y, _z in pts], min(q[2] for q in pts)
    return None


# =============================================================================
# 5. Selección con clic en la vista
# =============================================================================

def _cajas_mundo(g, res):
    """[(tipo, clave, 8 esquinas en coordenadas del mundo)] de zapatas y vigas."""
    O, u, v = res["O"], res["u"], res["v"]
    from PySide6.QtGui import QVector3D
    xf = getattr(g, "xform", None)

    def esquinas(u0, v0, u1, v1, z0, z1):
        out = []
        for zz in (z0, z1):
            for a, b in ((u0, v0), (u1, v0), (u1, v1), (u0, v1)):
                x, y = a_global(a, b, O, u, v)
                q = QVector3D(x, y, zz)
                if xf is not None:
                    q = xf.map(q)
                out.append((q.x(), q.y(), q.z()))
        return out
    out = []
    for zp in zapatas_validas(res):
        z = zp["z"]
        out.append(("zapata", zp["key"], esquinas(zp["cu"] - z["A"] / 2, zp["cv"] - z["B"] / 2,
                                                   zp["cu"] + z["A"] / 2, zp["cv"] + z["B"] / 2,
                                                   zp["z_inf"], zp["z_sup"])))
    for vg in vigas_validas(res):
        b = vg["v"]["b"]
        if vg["dir"] == "v":
            c = esquinas(vg["lat"] - b / 2, vg["s0"], vg["lat"] + b / 2, vg["s1"], vg["z_inf"], vg["z_sup"])
        else:
            c = esquinas(vg["s0"], vg["lat"] - b / 2, vg["s1"], vg["lat"] + b / 2, vg["z_inf"], vg["z_sup"])
        out.append(("viga", vg["key"], c))
    return out


def _envolvente(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], q) <= 0:
            hi.pop()
        hi.append(q)
    return lo[:-1] + hi[:-1]


def elemento_en_pixel(viewport, x, y):
    """(gid, tipo, clave) de la zapata o viga visible en el píxel, o None."""
    import numpy as np
    from PySide6.QtGui import QVector3D
    V = viewport.camera.view_matrix()
    mejor = None
    for g in cimentaciones(viewport.scene):
        try:
            res = calcular(params_de(g))
        except Exception:  # noqa: BLE001
            continue
        for tipo, clave, esq in _cajas_mundo(g, res):
            arr = np.array(esq, dtype=float)
            px, py, fr = viewport.world_to_pixels(arr)
            px = np.asarray(px, dtype=float).ravel()
            py = np.asarray(py, dtype=float).ravel()
            if not np.asarray(fr, dtype=bool).all():
                continue
            hull = _envolvente([(float(a), float(b)) for a, b in zip(px, py)])
            if len(hull) < 3 or not punto_dentro((x, y), hull):
                continue
            prof = max(V.map(QVector3D(*q)).z() for q in esq)     # mayor = más cerca de la cámara
            if mejor is None or prof > mejor[0]:
                mejor = (prof, g.ext[KEY]["id"], tipo, clave)
    return None if mejor is None else mejor[1:]


def elemento_bajo_cursor(viewport):
    """elemento_en_pixel en la posición actual del ratón (para el clic derecho)."""
    from PySide6.QtGui import QCursor
    w = viewport if hasattr(viewport, "mapFromGlobal") else getattr(viewport, "widget", None)
    if w is None or not cimentaciones(viewport.scene):
        return None
    q = w.mapFromGlobal(QCursor.pos())
    if not (0 <= q.x() < w.width() and 0 <= q.y() < w.height()):
        return None
    return elemento_en_pixel(viewport, float(q.x()), float(q.y()))


def _clase_herramienta(app, al_elegir, al_borrar=None):
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication
    from tools.base import Tool

    class HerramientaCimentacion(Tool):
        name = "Elegir zapatas y vigas"
        shortcut = None
        description = "Clic en una zapata o viga para elegirla (Mayús/Ctrl: añadir)."
        uses_snap = False
        box_select = False

        def on_activate(self, viewport) -> None:
            viewport.flash_status("Clic en una zapata o viga para elegirla; Mayús o Ctrl para añadir "
                                  "(Esc para terminar).", 8000)

        def on_deactivate(self, viewport) -> None:
            viewport.update()

        def on_hover(self, ctx) -> None:
            pass

        def on_click(self, ctx) -> None:
            vp = ctx.viewport
            try:
                r = elemento_en_pixel(vp, float(ctx.screen.x()), float(ctx.screen.y()))
            except Exception:  # noqa: BLE001
                log.exception("elegir con clic")
                r = None
            if r is None:
                vp.flash_status("Ahí no hay ninguna zapata ni viga.", 2500)
                return
            mods = QApplication.keyboardModifiers()
            sumar = bool(mods & (Qt.ShiftModifier | Qt.ControlModifier))
            al_elegir(r[0], r[1], r[2], sumar)

        def on_key(self, viewport, key, modifiers) -> bool:
            if key in (Qt.Key_Delete, Qt.Key_Backspace) and al_borrar is not None:
                al_borrar()
                return True
            if key == Qt.Key_Escape:
                fn = getattr(app.window, "_activate_tool", None)
                if callable(fn):
                    try:
                        fn("select")
                        return True
                    except Exception:  # noqa: BLE001
                        pass
            return False

    return HerramientaCimentacion


# =============================================================================
# 6. Panel (Qt)
# =============================================================================

CAMPOS_ZAP = [  # (clave, etiqueta, tipo, mín, máx, decimales/paso)
    ("activa", "Zapata activa (desmarcar = eliminada)", "bool"),
    ("A", "Ancho A (dir. X)", "m", 0.2, 20.0),
    ("B", "Largo B (dir. Y)", "m", 0.2, 20.0),
    ("h", "Canto", "m", 0.2, 5.0),
    ("auto", "Desplazar para no salir de la parcela", "bool"),
    ("du", "Desplazamiento X", "m", -10.0, 10.0),
    ("dv", "Desplazamiento Y", "m", -10.0, 10.0),
    ("rec", "Recubrimiento", "m", 0.0, 0.2),
    ("-", "Parrilla inferior"),
    ("inf_nx", "Barras dir. X (nº)", "int", 0, 200),
    ("inf_dx", "Ø dir. X", "diam"),
    ("inf_ny", "Barras dir. Y (nº)", "int", 0, 200),
    ("inf_dy", "Ø dir. Y", "diam"),
    ("-", "Parrilla superior (0 barras = sin)"),
    ("sup_nx", "Barras dir. X (nº)", "int", 0, 200),
    ("sup_dx", "Ø dir. X", "diam"),
    ("sup_ny", "Barras dir. Y (nº)", "int", 0, 200),
    ("sup_dy", "Ø dir. Y", "diam"),
    ("-", "Patillas (anclaje en los extremos)"),
    ("pat_ang", "Parrilla inferior: ángulo", "ang"),
    ("pat_l", "Parrilla inferior: longitud", "m", 0.0, 2.0),
    ("sup_pat_ang", "Parrilla superior: ángulo", "ang"),
    ("sup_pat_l", "Parrilla superior: longitud", "m", 0.0, 2.0),
    ("-", "Placa de anclaje del pilar (tipos: botón «Tipos de placa…»)"),
    ("placa", "Tipo de placa", "placa"),
]
CAMPOS_VIG = [
    ("activa", "Viga activa (desmarcar = eliminada)", "bool"),
    ("b", "Ancho b", "m", 0.1, 3.0),
    ("h", "Canto h", "m", 0.1, 3.0),
    ("dz", "Cara superior sobre la cota de cimentación", "m", -3.0, 3.0),
    ("pos", "Posición respecto al eje", "pos"),
    ("exc", "Desplazamiento adicional", "m", -5.0, 5.0),
    ("auto", "Desplazar para no salir de la parcela", "bool"),
    ("rec", "Recubrimiento", "m", 0.0, 0.2),
    ("anclaje", "Anclaje fijo en zapatas (sin EHE-08)", "m", 0.0, 3.0),
    ("-", "Armadura longitudinal"),
    ("sup_n", "Superior (nº)", "int", 0, 30),
    ("sup_d", "Ø superior", "diam"),
    ("sup_pat_ang", "Superior: terminación (patilla hacia abajo)", "ang"),
    ("sup_pat_l", "Superior: longitud de patilla", "m", 0.0, 2.0),
    ("inf_n", "Inferior (nº)", "int", 0, 30),
    ("inf_d", "Ø inferior", "diam"),
    ("inf_pat_ang", "Inferior: terminación (patilla hacia arriba)", "ang"),
    ("inf_pat_l", "Inferior: longitud de patilla", "m", 0.0, 2.0),
    ("piel_n", "Piel, a media altura (nº por cara)", "int", 0, 10),
    ("piel_d", "Ø piel", "diam"),
    ("-", "Cercos"),
    ("cer_d", "Ø cercos (0 = sin)", "diam0"),
    ("cer_s", "Separación de cercos", "m", 0.05, 1.0),
]


def _clase_panel():
    from PySide6.QtCore import Qt, QTimer
    from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
                                   QDoubleSpinBox, QFileDialog, QFormLayout, QGridLayout,
                                   QHBoxLayout, QHeaderView, QLabel, QLineEdit, QListWidget,
                                   QListWidgetItem, QPushButton, QScrollArea, QSpinBox,
                                   QTableWidget, QTableWidgetItem, QTabWidget, QVBoxLayout,
                                   QWidget)

    # La rueda del ratón NO cambia valores ni listas (se cambiaban sin querer al
    # pasar por encima): el valor se escribe o se cambia con las flechas, y la
    # rueda sigue desplazando el panel.
    class SinRuedaD(QDoubleSpinBox):
        def wheelEvent(self, e):  # noqa: N802
            e.ignore()

    class SinRuedaI(QSpinBox):
        def wheelEvent(self, e):  # noqa: N802
            e.ignore()

    class SinRuedaC(QComboBox):
        def wheelEvent(self, e):  # noqa: N802
            e.ignore()

    def spin_m(lo, hi, dec=3, paso=0.05, suf=" m"):
        s = SinRuedaD()
        s.setRange(lo, hi)
        s.setDecimals(2)                # al centímetro («1.000 m» parecía mil metros)
        s.setSingleStep(paso)
        s.setSuffix(suf)
        s.setKeyboardTracking(False)
        return s

    def spin_i(lo, hi):
        s = SinRuedaI()
        s.setRange(lo, hi)
        s.setKeyboardTracking(False)
        return s

    def combo(items):
        c = SinRuedaC()
        for dato, texto in items:
            c.addItem(texto, dato)
        return c

    def desplazable(w):
        sa = QScrollArea()
        sa.setWidgetResizable(True)
        sa.setWidget(w)
        sa.setFrameShape(QScrollArea.NoFrame)
        return sa

    def poner(w, val):
        w.blockSignals(True)
        try:
            if isinstance(w, QCheckBox):
                w.setChecked(bool(val))
            elif isinstance(w, QComboBox):
                i = w.findData(val)
                w.setCurrentIndex(max(0, i))
            elif isinstance(w, QSpinBox):
                w.setValue(int(val))
            elif isinstance(w, QDoubleSpinBox):
                w.setValue(float(val))
            elif isinstance(w, QLineEdit):
                w.setText(str(val))
        finally:
            w.blockSignals(False)

    def leer(w):
        if isinstance(w, QCheckBox):
            return w.isChecked()
        if isinstance(w, QComboBox):
            return w.currentData()
        if isinstance(w, (QSpinBox, QDoubleSpinBox)):
            return w.value()
        if isinstance(w, QLineEdit):
            return w.text()
        return None

    def conectar(w, fn):
        for sig in ("toggled", "currentIndexChanged", "valueChanged", "editingFinished"):
            if hasattr(w, sig) and not (sig == "valueChanged" and isinstance(w, QLineEdit)):
                getattr(w, sig).connect(lambda *_a: fn())
                return

    def formulario(campos, al_cambiar):
        """(widget, {clave: control}) de una lista de campos."""
        cont = QWidget()
        f = QFormLayout(cont)
        f.setContentsMargins(0, 0, 0, 0)
        ctr = {}
        for c in campos:
            k = c[0]
            if k == "-":
                lb = QLabel(f"<b>{c[1]}</b>")
                f.addRow(lb)
                continue
            t = c[2]
            if t == "bool":
                w = QCheckBox(c[1])
                f.addRow(w)
            else:
                if t == "m":
                    w = spin_m(c[3], c[4], 3, 0.01 if c[4] <= 0.5 else 0.05)
                elif t == "int":
                    w = spin_i(c[3], c[4])
                elif t in ("diam", "diam0"):
                    w = combo([(d, f"Ø{d}") for d in DIAMETROS])
                    if t == "diam0":
                        w.insertItem(0, "sin cercos", 0)
                elif t == "ang":
                    w = combo([(a, "recta (sin patilla)" if a == 0 else f"patilla {a}°") for a in ANGULOS])
                elif t == "pos":
                    w = combo(list(POSICIONES))
                elif t == "placa":
                    w = SinRuedaC()             # lo llena el panel con los tipos de placa
                else:
                    continue
                f.addRow(c[1], w)
            ctr[k] = w
            conectar(w, lambda _k=k: al_cambiar(_k))
        return cont, ctr

    def dialogo_tipos_placa(parent, placas):
        """Diálogo de tipos de placa. Devuelve (placas nuevas, {nombre viejo: nombre nuevo}) o None."""
        from PySide6.QtWidgets import QDialog, QDialogButtonBox, QMessageBox
        filas = [{"orig": n, "nombre": n, "t": dict(t)} for n, t in sorted(placas.items())]
        dlg = QDialog(parent)
        dlg.setWindowTitle("Tipos de placa de anclaje")
        dlg.resize(640, 520)
        lay = QHBoxLayout(dlg)
        izq = QVBoxLayout()
        lista = QListWidget()
        izq.addWidget(lista, 1)
        botones = QHBoxLayout()
        b_nuevo, b_dup, b_borrar = QPushButton("Nuevo"), QPushButton("Duplicar"), QPushButton("Borrar")
        for b in (b_nuevo, b_dup, b_borrar):
            botones.addWidget(b)
        izq.addLayout(botones)
        lay.addLayout(izq, 1)
        der = QVBoxLayout()
        f = QFormLayout()
        der.addLayout(f)
        ctr = {}
        nombre = QLineEdit()
        f.addRow("Nombre", nombre)

        def mm(lo, hi, paso):
            s = SinRuedaI()
            s.setRange(lo, hi)
            s.setSingleStep(paso)
            s.setSuffix(" mm")
            return s
        campos = [("a", "Ancho a (dir. X)", mm(100, 2000, 10)),
                  ("b", "Largo b (dir. Y)", mm(100, 2000, 10)),
                  ("e", "Espesor", mm(5, 100, 1)),
                  ("-", "Pernos", None),
                  ("n", "Número de pernos", combo([(n, f"{n} pernos") for n in sorted(PERNOS)])),
                  ("d", "Diámetro", combo([(d, f"Ø{d}") for d in (12, 16, 20, 25, 32)])),
                  ("borde", "Distancia al borde de la placa", mm(20, 300, 5)),
                  ("L", "Longitud anclada en el hormigón", spin_m(0.1, 3.0, 2, 0.05)),
                  ("pat_ang", "Patilla", combo([(a, "recta (sin patilla)" if a == 0 else f"patilla {a}°")
                                                for a in ANGULOS])),
                  ("pat_l", "Longitud de patilla", spin_m(0.0, 1.0, 2, 0.01)),
                  ("resalto", "Resalto sobre la placa (tuercas)", spin_m(0.0, 0.3, 2, 0.01)),
                  ("mortero", "Mortero de nivelación bajo la placa", spin_m(0.0, 0.2, 2, 0.01))]
        for k, et, w in campos:
            if k == "-":
                f.addRow(QLabel(f"<b>{et}</b>"))
                continue
            f.addRow(et, w)
            ctr[k] = w
        info = QLabel("")
        info.setWordWrap(True)
        info.setStyleSheet("QLabel { background: rgba(40,120,200,0.10); padding: 6px; }")
        der.addWidget(info)
        der.addStretch(1)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        der.addWidget(bb)
        lay.addLayout(der, 2)
        estado = {"i": -1, "cargando": False}

        def pintar_lista():
            lista.blockSignals(True)
            lista.clear()
            for fl in filas:
                lista.addItem(fl["nombre"])
            lista.blockSignals(False)

        def peso():
            i = estado["i"]
            if not (0 <= i < len(filas)):
                info.setText("")
                return
            t = filas[i]["t"]
            c = calc_placa(t, 0.0, -99.0)
            info.setText(f"<b>{filas[i]['nombre']}</b>: placa {num(c['kg_placa'], 1)} kg · "
                         f"{len(c['pernos'])} pernos Ø{int(t['d'])} de {num(c['L_perno'])} m → "
                         f"{num(c['kg_pernos'], 1)} kg<br><b>Total por placa: "
                         f"{num(c['kg_placa'] + c['kg_pernos'], 1)} kg</b><br>"
                         "<span style='color:#7f8c8d'>Los pernos se acortan si la zapata no tiene canto "
                         "suficiente (fondo − recubrimiento).</span>")

        def cargar(i):
            estado["i"] = i
            ok = 0 <= i < len(filas)
            for w in list(ctr.values()) + [nombre]:
                w.setEnabled(ok)
            if not ok:
                peso()
                return
            estado["cargando"] = True
            nombre.setText(filas[i]["nombre"])
            for k, w in ctr.items():
                poner(w, filas[i]["t"][k])
            estado["cargando"] = False
            peso()

        def cambio(*_a):
            i = estado["i"]
            if estado["cargando"] or not (0 <= i < len(filas)):
                return
            for k, w in ctr.items():
                filas[i]["t"][k] = leer(w)
            peso()
            lista.item(i).setText(filas[i]["nombre"])

        def cambio_nombre():
            i = estado["i"]
            if estado["cargando"] or not (0 <= i < len(filas)):
                return
            filas[i]["nombre"] = nombre.text().strip()
            lista.item(i).setText(filas[i]["nombre"])
            peso()

        def libre(base):
            usados = {fl["nombre"] for fl in filas}
            k = 1
            while f"{base}{k}" in usados:
                k += 1
            return f"{base}{k}"

        def nuevo():
            filas.append({"orig": None, "nombre": libre("PA-"), "t": dict(PLACA_BASE)})
            pintar_lista()
            lista.setCurrentRow(len(filas) - 1)

        def duplicar():
            i = estado["i"]
            if 0 <= i < len(filas):
                filas.append({"orig": None, "nombre": libre(filas[i]["nombre"] + "-"), "t": dict(filas[i]["t"])})
                pintar_lista()
                lista.setCurrentRow(len(filas) - 1)

        def borrar():
            i = estado["i"]
            if 0 <= i < len(filas):
                filas.pop(i)
                pintar_lista()
                lista.setCurrentRow(min(i, len(filas) - 1))
                if not filas:
                    cargar(-1)

        for w in ctr.values():
            conectar(w, cambio)
        nombre.textEdited.connect(lambda *_a: cambio_nombre())
        lista.currentRowChanged.connect(cargar)
        b_nuevo.clicked.connect(nuevo)
        b_dup.clicked.connect(duplicar)
        b_borrar.clicked.connect(borrar)
        res = {"ok": False}

        def aceptar():
            nombres = [fl["nombre"] for fl in filas]
            if any(not n for n in nombres) or len(set(nombres)) != len(nombres):
                QMessageBox.warning(dlg, "Tipos de placa", "Cada tipo necesita un nombre, y no puede haber dos iguales.")
                return
            res["ok"] = True
            dlg.accept()
        bb.accepted.connect(aceptar)
        bb.rejected.connect(dlg.reject)
        pintar_lista()
        if filas:
            lista.setCurrentRow(0)
        else:
            cargar(-1)
        dlg.exec()
        if not res["ok"]:
            return None
        nuevas = {fl["nombre"]: fl["t"] for fl in filas}
        renombres = {fl["orig"]: fl["nombre"] for fl in filas if fl["orig"]}
        return nuevas, renombres

    class PanelCimentacion(QWidget):
        def __init__(self, app):
            super().__init__()
            self.app = app
            self.gid = None
            self.params = None
            self.res = None
            self._cargando = False
            self._json_guardado = None
            self.herramienta = None
            lay = QVBoxLayout(self)
            lay.setContentsMargins(4, 4, 4, 4)
            self.titulo = QLabel("Sin cimentación: seleccione la parcela y pulse «Nueva».")
            self.titulo.setWordWrap(True)
            lay.addWidget(self.titulo)
            fila = QHBoxLayout()
            b_nueva = QPushButton("Nueva desde la selección")
            b_nueva.setToolTip("Crea una cimentación con la cara, el contorno o el grupo seleccionado como parcela.")
            b_nueva.clicked.connect(self.nueva)
            b_parc = QPushButton("Cambiar parcela")
            b_parc.setToolTip("Toma como parcela la cara o el contorno seleccionado (conserva los demás parámetros).")
            b_parc.clicked.connect(self.cambiar_parcela)
            fila.addWidget(b_nueva)
            fila.addWidget(b_parc)
            lay.addLayout(fila)
            self.tabs = QTabWidget()
            lay.addWidget(self.tabs, 1)
            self.estado = QLabel("")
            self.estado.setWordWrap(True)
            lay.addWidget(self.estado)

            # ---- pestaña Parcela y ejes
            w = QWidget()
            f = QFormLayout(w)
            self.g = {}

            def gen(k, ctrl, etiqueta=None):
                self.g[k] = ctrl
                if etiqueta is None:
                    f.addRow(ctrl)
                else:
                    f.addRow(etiqueta, ctrl)
                conectar(ctrl, lambda _k=k: self.cambio_general(_k))
            self.lado = spin_i(1, 1)
            gen("lado", self.lado, "Lado de referencia")
            self.lado_info = QLabel("")
            f.addRow("", self.lado_info)
            gen("orient", combo([("paralelo", "Ejes X paralelos al lado"),
                                 ("perpendicular", "Ejes X perpendiculares al lado")]), "Orientación")
            gen("nx", spin_i(1, 60), "Nº de ejes X (1, 2, 3…)")
            gen("ny", spin_i(1, 60), "Nº de ejes Y (A, B, C…)")
            gen("margen", spin_m(-5.0, 20.0, 3, 0.05), "Primer eje a")
            le = QLineEdit()
            le.setPlaceholderText("vacío = reparto igual; p. ej. 5; 6; 5,5")
            gen("sep_x", le, "Luces entre ejes X")
            le = QLineEdit()
            le.setPlaceholderText("vacío = reparto igual")
            gen("sep_y", le, "Luces entre ejes Y")
            self.ejes_info = QLabel("")
            self.ejes_info.setWordWrap(True)
            f.addRow(self.ejes_info)
            nota = QLabel("<b>Distancias entre ejes</b> — con las flechas, escribiendo el número "
                          "o cambiando el texto de la cota en el modelo")
            nota.setWordWrap(True)
            f.addRow(nota)
            self.caja_luces = QWidget()
            self.rej_luces = QGridLayout(self.caja_luces)
            self.rej_luces.setContentsMargins(0, 0, 0, 0)
            f.addRow(self.caja_luces)
            f.addRow(QLabel("<b>Cotas y extras</b>"))
            gen("cotas", QCheckBox("Acotar los ejes (capa «Cotas»)"))
            gen("cota", spin_m(-50.0, 50.0, 3, 0.05), "Cara superior de zapatas")
            gen("limpieza", QCheckBox("Hormigón de limpieza"))
            gen("e_limpieza", spin_m(0.0, 0.5, 3, 0.01), "Espesor de limpieza")
            gen("pilares", QCheckBox("Arranques de pilar en los ejes"))
            gen("pilar_a", spin_m(0.1, 2.0, 3, 0.05), "Pilar dir. X")
            gen("pilar_b", spin_m(0.1, 2.0, 3, 0.05), "Pilar dir. Y")
            gen("pilar_h", spin_m(0.05, 5.0, 3, 0.05), "Altura del arranque")
            f.addRow(QLabel("<b>Materiales, anclajes y despuntes</b>"))
            gen("hormigon", combo([(x, x) for x in HORMIGONES]), "Hormigón")
            gen("acero", combo([(x, x) for x in ACEROS]), "Acero")
            gen("anclaje_norma", QCheckBox("Anclaje y solape de vigas según EHE-08 (art. 69.5)"))
            gen("coef_solape", spin_m(1.0, 2.0, 2, 0.1, ""), "Coeficiente de solape α")
            gen("l_barra", spin_m(6.0, 18.0, 2, 0.5), "Barra comercial (solapes)")
            gen("despunte", spin_m(0.0, 25.0, 2, 0.5, " %"), "Despuntes")
            gen("ver_armado", QCheckBox("Dibujar armaduras"))
            gen("ver_ejes", QCheckBox("Dibujar ejes"))
            gen("txt_ejes", QCheckBox("Rótulos de ejes (capa «Texto ejes»)"))
            gen("txt_armado", QCheckBox("Rótulos de armado (capa «Texto armado»)"))
            self.info_general = QLabel("")
            self.info_general.setWordWrap(True)
            f.addRow(self.info_general)
            self.tabs.addTab(desplazable(w), "Parcela y ejes")

            # ---- pestaña Zapatas
            w = QWidget()
            v = QVBoxLayout(w)
            self.lista_z = QListWidget()
            self.lista_z.setSelectionMode(QAbstractItemView.ExtendedSelection)
            self.lista_z.setMinimumHeight(130)
            self.lista_z.itemSelectionChanged.connect(self.sel_z_cambiada)
            v.addWidget(QLabel("Zapatas (Ctrl/Mayús para elegir varias):"))
            v.addWidget(self.lista_z)
            fila = QHBoxLayout()
            for texto, fn in (("Todas", lambda: self.lista_z.selectAll()),
                              ("Con clic en el modelo", self.activar_herramienta),
                              ("Valores por defecto", lambda: self.restablecer("zap"))):
                b = QPushButton(texto)
                b.clicked.connect(fn)
                fila.addWidget(b)
            v.addLayout(fila)
            fila = QHBoxLayout()
            for texto, fn in (("Eliminar elegidas", lambda: self.eliminar_elegidas("zap")),
                              ("Recuperar elegidas", lambda: self.eliminar_elegidas("zap", True))):
                b = QPushButton(texto)
                b.clicked.connect(fn)
                fila.addWidget(b)
            v.addLayout(fila)
            self.info_z = QLabel("")
            self.info_z.setWordWrap(True)
            self.info_z.setStyleSheet("QLabel { background: rgba(40,120,200,0.10); padding: 4px; }")
            v.addWidget(self.info_z)
            fw, self.cz = formulario(CAMPOS_ZAP, lambda k: self.cambio_elemento("zap", k))
            v.addWidget(fw)
            b = QPushButton("Tipos de placa…")
            b.setToolTip("Crear, cambiar, duplicar o borrar tipos de placa de anclaje (medidas, pernos, patilla).")
            b.clicked.connect(self.tipos_placa)
            v.addWidget(b)
            v.addStretch(1)
            self.tabs.addTab(desplazable(w), "Zapatas")

            # ---- pestaña Vigas
            w = QWidget()
            v = QVBoxLayout(w)
            v.addWidget(QLabel("<b>Ejes con viga</b> (una viga entre cada dos zapatas seguidas):"))
            self.caja_ejes = QWidget()
            self.rej_ejes = QGridLayout(self.caja_ejes)
            self.rej_ejes.setContentsMargins(0, 0, 0, 0)
            self.chk_ejes = {}
            v.addWidget(self.caja_ejes)
            self.lista_v = QListWidget()
            self.lista_v.setSelectionMode(QAbstractItemView.ExtendedSelection)
            self.lista_v.setMinimumHeight(130)
            self.lista_v.itemSelectionChanged.connect(self.sel_v_cambiada)
            v.addWidget(QLabel("Vigas (Ctrl/Mayús para elegir varias):"))
            v.addWidget(self.lista_v)
            fila = QHBoxLayout()
            for texto, fn in (("Todas", lambda: self.lista_v.selectAll()),
                              ("Con clic en el modelo", self.activar_herramienta),
                              ("Valores por defecto", lambda: self.restablecer("vig"))):
                b = QPushButton(texto)
                b.clicked.connect(fn)
                fila.addWidget(b)
            v.addLayout(fila)
            fila = QHBoxLayout()
            for texto, fn in (("Eliminar elegidas", lambda: self.eliminar_elegidas("vig")),
                              ("Recuperar elegidas", lambda: self.eliminar_elegidas("vig", True))):
                b = QPushButton(texto)
                b.clicked.connect(fn)
                fila.addWidget(b)
            v.addLayout(fila)
            self.info_v = QLabel("")
            self.info_v.setWordWrap(True)
            self.info_v.setStyleSheet("QLabel { background: rgba(40,120,200,0.10); padding: 4px; }")
            v.addWidget(self.info_v)
            fw, self.cv = formulario(CAMPOS_VIG, lambda k: self.cambio_elemento("vig", k))
            v.addWidget(fw)
            v.addStretch(1)
            self.tabs.addTab(desplazable(w), "Vigas")

            # ---- pestaña Mediciones
            w = QWidget()
            v = QVBoxLayout(w)
            self.tabla = QTableWidget(0, 4)
            self.tabla.setHorizontalHeaderLabels(["Capítulo", "Concepto", "Ud", "Cantidad"])
            self.tabla.setEditTriggers(QTableWidget.NoEditTriggers)
            self.tabla.verticalHeader().setVisible(False)
            hh = self.tabla.horizontalHeader()
            hh.setSectionResizeMode(QHeaderView.ResizeToContents)
            hh.setSectionResizeMode(1, QHeaderView.Stretch)
            v.addWidget(self.tabla, 1)
            fila = QHBoxLayout()
            b = QPushButton("Copiar (Excel)")
            b.clicked.connect(self.copiar)
            fila.addWidget(b)
            b = QPushButton("Exportar CSV…")
            b.clicked.connect(self.exportar_csv)
            fila.addWidget(b)
            v.addLayout(fila)
            self.tabs.addTab(w, "Mediciones")

            # ---- pestaña Cuadro de armado (el armado completo; en el modelo solo van los nombres)
            w = QWidget()
            v = QVBoxLayout(w)
            self.totales = QLabel("")
            self.totales.setWordWrap(True)
            self.totales.setStyleSheet("QLabel { background: rgba(40,120,200,0.10); padding: 6px; }")
            v.addWidget(self.totales)
            v.addWidget(QLabel("<b>Zapatas tipo</b>"))
            self.cuadro_tipos = QTableWidget(0, len(CABECERA_TIPOS))
            self.cuadro_tipos.setHorizontalHeaderLabels(CABECERA_TIPOS)
            self.cuadro_tipos.setEditTriggers(QTableWidget.NoEditTriggers)
            self.cuadro_tipos.setWordWrap(True)
            self.cuadro_tipos.verticalHeader().setVisible(False)
            self.cuadro_tipos.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
            self.cuadro_tipos.setMaximumHeight(170)
            v.addWidget(self.cuadro_tipos)
            v.addWidget(QLabel("<b>Por elemento</b>"))
            self.cuadro = QTableWidget(0, len(CABECERA_CUADRO))
            self.cuadro.setHorizontalHeaderLabels(CABECERA_CUADRO)
            self.cuadro.setEditTriggers(QTableWidget.NoEditTriggers)
            self.cuadro.setWordWrap(True)
            self.cuadro.verticalHeader().setVisible(False)
            self.cuadro.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
            self.cuadro.itemSelectionChanged.connect(self.sel_cuadro)
            v.addWidget(self.cuadro, 1)
            fila = QHBoxLayout()
            b = QPushButton("Copiar cuadro (Excel)")
            b.clicked.connect(self.copiar_cuadro)
            fila.addWidget(b)
            b = QPushButton("Exportar plano DXF…")
            b.clicked.connect(self.exportar_plano)
            fila.addWidget(b)
            v.addLayout(fila)
            self.tabs.addTab(w, "Cuadro de armado")

            # ---- pestaña Despiece (planilla de barras)
            w = QWidget()
            v = QVBoxLayout(w)
            self.info_desp = QLabel("")
            self.info_desp.setWordWrap(True)
            self.info_desp.setStyleSheet("QLabel { background: rgba(40,120,200,0.10); padding: 6px; }")
            v.addWidget(self.info_desp)
            self.tabla_desp = QTableWidget(0, len(CABECERA_DESPIECE))
            self.tabla_desp.setHorizontalHeaderLabels(CABECERA_DESPIECE)
            self.tabla_desp.setEditTriggers(QTableWidget.NoEditTriggers)
            self.tabla_desp.verticalHeader().setVisible(False)
            self.tabla_desp.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
            v.addWidget(self.tabla_desp, 1)
            fila = QHBoxLayout()
            for texto, fn in (("Copiar despiece (Excel)", lambda: self.copiar_despiece("\t")),
                              ("Exportar despiece CSV…", self.exportar_despiece),
                              ("Exportar plano DXF…", self.exportar_plano)):
                b = QPushButton(texto)
                b.clicked.connect(fn)
                fila.addWidget(b)
            v.addLayout(fila)
            self.tabs.addTab(w, "Despiece")


            self.t_regen = QTimer(self)
            self.t_regen.setSingleShot(True)
            self.t_regen.setInterval(250)
            self.t_regen.timeout.connect(self.regenerar)
            self.t_sondeo = QTimer(self)
            self.t_sondeo.setInterval(700)
            self.t_sondeo.timeout.connect(self.sondear)
            self.t_sondeo.start()
            self.refrescar_ui()

        # ------------------------------------------------------------ documento
        def vp(self):
            return self.app.viewport

        def sondear(self):
            """Sigue a la cimentación activa (selección, deshacer, otro documento)."""
            if not self.isVisible() or self.t_regen.isActive():
                return
            try:
                scene = self.vp().scene
            except Exception:  # noqa: BLE001
                return
            todas = cimentaciones(scene)
            elegida = None
            for e in list(getattr(scene, "selection", []) or []):
                if e in todas:
                    elegida = e
                    break
            if elegida is None and self.gid:
                elegida = por_id(scene, self.gid)
            if elegida is None and len(todas) == 1:
                elegida = todas[0]
            if elegida is None:
                if self.gid is not None:
                    self.gid, self.params, self.res, self._json_guardado = None, None, None, None
                    self.refrescar_ui()
                return
            d = elegida.ext[KEY]
            js = json.dumps(d.get("params"), sort_keys=True)
            if d.get("id") != self.gid or js != self._json_guardado:
                self.cargar(elegida)
            self.seleccion_del_modelo(scene)

        def seleccion_del_modelo(self, scene):
            """Si se han elegido zapatas o vigas dentro del grupo, marcarlas en las listas."""
            zs, vs = set(), set()
            for e in list(getattr(scene, "selection", []) or []):
                d = (getattr(e, "ext", None) or {}).get(KEY) or {}
                if d.get("zapata"):
                    zs.add(d["zapata"])
                if d.get("viga"):
                    vs.add(d["viga"])
            if zs and zs != self.claves_sel(self.lista_z):
                self.marcar(self.lista_z, zs)
                self.tabs.setCurrentIndex(1)
            if vs and vs != self.claves_sel(self.lista_v):
                self.marcar(self.lista_v, vs)
                self.tabs.setCurrentIndex(2)

        def cargar(self, g):
            self.gid = g.ext[KEY].get("id")
            self.params = params_de(g)
            self._json_guardado = json.dumps(g.ext[KEY].get("params"), sort_keys=True)
            self.nombre = g.name
            self.recalcular()
            self.refrescar_ui()

        def recalcular(self):
            try:
                self.res = calcular(self.params)
                self.params = self.res["p"]
                self.estado.setText("<span style='color:#c0392b'>⚠ " + "<br>⚠ ".join(self.res["avisos"]) + "</span>"
                                    if self.res["avisos"] else "")
            except Exception as ex:  # noqa: BLE001
                self.res = None
                self.estado.setText(f"<span style='color:#c0392b'>⚠ {ex}</span>")

        def programar(self):
            self.recalcular()
            self.refrescar_info()
            self.t_regen.start()

        def regenerar(self):
            if self.params is None or self.res is None:
                return
            try:
                scene = self.vp().scene
                eg = getattr(scene, "edit_group", None)
                g = por_id(scene, self.gid)
                if g is None:
                    self.estado.setText("<span style='color:#c0392b'>⚠ La cimentación ya no está en el documento.</span>")
                    return
                if eg is not None:
                    self.vp().flash_status("Cimentación: salga del grupo que está editando para ver los cambios.", 5000)
                    self.t_regen.start(1500)
                    return
                gid, res = aplicar(self.vp(), self.params, gid=self.gid)
                self._json_guardado = json.dumps(json.loads(json.dumps(res["p"])), sort_keys=True)
            except Exception as ex:  # noqa: BLE001
                log.exception("regenerar cimentación")
                self.estado.setText(f"<span style='color:#c0392b'>⚠ {ex}</span>")

        def nueva(self):
            vp = self.vp()
            scene = vp.scene
            if getattr(scene, "edit_group", None) is not None:
                vp.flash_status("Cimentación: salga del grupo que está editando.", 5000)
                return
            p = ultimos_params(scene)
            par = parcela_de_seleccion(scene)
            if par is None:
                vp.flash_status("Cimentación: sin cara ni contorno seleccionado; parcela de 20 × 15 m "
                                "(cámbiela con «Cambiar parcela»).", 8000)
                p["parcela"] = copy.deepcopy(PARAM_DEF["parcela"])
                p["z_parcela"] = 0.0
                p["cota"] = -PROFUNDIDAD
            else:
                pts, z = par
                p["parcela"] = [list(q) for q in limpiar_poligono(pts)]
                p["z_parcela"] = z
                p["cota"] = z - PROFUNDIDAD
                p["lado"] = self._lado_mas_largo(p["parcela"])
            p["zap_ov"], p["vig_ov"], p["vig_ejes"] = {}, {}, {}
            try:
                gid, res = aplicar(vp, p, fusionar=False)
            except Exception as ex:  # noqa: BLE001
                log.exception("nueva cimentación")
                self.estado.setText(f"<span style='color:#c0392b'>⚠ {ex}</span>")
                return
            _ULTIMO["t"] = 0.0          # el primer cambio después de crear es otro paso
            g = por_id(scene, gid)
            if g is not None:
                self.cargar(g)
            self.tabs.setCurrentIndex(0)

        @staticmethod
        def _lado_mas_largo(poly):
            n = len(poly)
            return max(range(n), key=lambda i: math.hypot(poly[(i + 1) % n][0] - poly[i][0],
                                                          poly[(i + 1) % n][1] - poly[i][1]))

        def cambiar_parcela(self):
            if self.params is None:
                self.nueva()
                return
            scene = self.vp().scene
            g = por_id(scene, self.gid)
            par = parcela_de_seleccion(scene)
            if par is None or g is None:
                self.vp().flash_status("Cimentación: seleccione la cara o el contorno de la nueva parcela.", 6000)
                return
            pts, z = par
            xf = getattr(g, "xform", None)
            if xf is not None:                          # al sistema local de la cimentación
                from PySide6.QtGui import QVector3D
                inv, ok = xf.inverted()
                if ok:
                    loc = [inv.map(QVector3D(x, y, z)) for x, y in pts]
                    pts = [(q.x(), q.y()) for q in loc]
                    z = loc[0].z()
            self.params["parcela"] = [list(q) for q in limpiar_poligono(pts)]
            self.params["z_parcela"] = z
            self.params["lado"] = self._lado_mas_largo(self.params["parcela"])
            self.refrescar_ui()
            self.programar()

        # ------------------------------------------------------------ cambios
        def cambio_general(self, k):
            if self._cargando or self.params is None:
                return
            val = leer(self.g[k])
            if k == "lado":
                val = int(val) - 1
            self.params[k] = val
            if k in ("nx", "ny"):                     # con luces escritas: alargar o acortar la lista
                eje = k[1]
                luces = parse_luces(self.params["sep_" + eje])
                if luces:
                    n = max(1, int(val)) - 1
                    luces = (luces + [luces[-1]] * n)[:n]
                    self.params["sep_" + eje] = texto_luces(luces)
            if k in ("nx", "ny", "sep_x", "sep_y", "lado", "orient"):
                self.recalcular()
                self.refrescar_ui()
                self.t_regen.start()
            else:
                self.programar()

        def claves_sel(self, lista):
            return {it.data(Qt.UserRole) for it in lista.selectedItems()}

        def marcar(self, lista, claves):
            lista.blockSignals(True)
            primero = None
            for k in range(lista.count()):
                it = lista.item(k)
                on = it.data(Qt.UserRole) in claves
                it.setSelected(on)
                if on and primero is None:
                    primero = it
            lista.blockSignals(False)
            if primero is not None:
                lista.scrollToItem(primero)
            (self.sel_z_cambiada if lista is self.lista_z else self.sel_v_cambiada)()

        def efectivo(self, tipo, clave):
            base = dict(self.params[tipo])
            base.update(self.params[f"{tipo}_ov"].get(clave, {}))
            return base

        def cambio_elemento(self, tipo, k):
            if self._cargando or self.params is None:
                return
            lista = self.lista_z if tipo == "zap" else self.lista_v
            ctr = self.cz if tipo == "zap" else self.cv
            claves = self.claves_sel(lista)
            if not claves:
                self.estado.setText("Elija primero una o varias "
                                    + ("zapatas" if tipo == "zap" else "vigas") + " en la lista.")
                return
            val = leer(ctr[k])
            todas = {lista.item(i).data(Qt.UserRole) for i in range(lista.count())}
            ov = self.params[f"{tipo}_ov"]
            if claves >= todas:          # todas: cambia el valor por defecto
                self.params[tipo][k] = val
                for c in list(ov):
                    ov[c].pop(k, None)
                    if not ov[c]:
                        del ov[c]
            else:
                for c in claves:
                    d = ov.setdefault(c, {})
                    if val == self.params[tipo].get(k):
                        d.pop(k, None)
                    else:
                        d[k] = val
                    if not d:
                        del ov[c]
            self.recalcular()
            self.refrescar_listas()
            self.refrescar_info()
            self.t_regen.start()

        def eliminar_elegidas(self, tipo, recuperar=False):
            """Elimina (o recupera) las zapatas / vigas elegidas y rehace todo."""
            if self.params is None:
                return
            lista = self.lista_z if tipo == "zap" else self.lista_v
            claves = self.claves_sel(lista)
            if not claves:
                self.estado.setText("Elija primero en la lista lo que quiere "
                                    + ("recuperar." if recuperar else "eliminar."))
                return
            poner_activa(self.params, tipo, claves, recuperar)
            self.recalcular()
            self.refrescar_listas()
            self._cargar_form(tipo)
            self.refrescar_info()
            self.t_regen.start()

        def restablecer(self, tipo):
            if self.params is None:
                return
            lista = self.lista_z if tipo == "zap" else self.lista_v
            claves = self.claves_sel(lista)
            if not claves:
                return
            ov = self.params[f"{tipo}_ov"]
            for c in claves:
                ov.pop(c, None)
            self.recalcular()
            self.refrescar_listas()
            (self.sel_z_cambiada if tipo == "zap" else self.sel_v_cambiada)()
            self.t_regen.start()

        def cambio_eje(self, nombre, on):
            if self._cargando or self.params is None:
                return
            if on:
                self.params["vig_ejes"].pop(nombre, None)
            else:
                self.params["vig_ejes"][nombre] = False
            self.recalcular()
            self.refrescar_listas()
            self.refrescar_info()
            self.t_regen.start()

        def sel_z_cambiada(self):
            self._cargar_form("zap")
            self.refrescar_info()

        def sel_v_cambiada(self):
            self._cargar_form("vig")
            self.refrescar_info()

        def _cargar_form(self, tipo):
            if self.params is None:
                return
            lista = self.lista_z if tipo == "zap" else self.lista_v
            ctr = self.cz if tipo == "zap" else self.cv
            sel = [it.data(Qt.UserRole) for it in lista.selectedItems()]
            vals = self.efectivo(tipo, sel[0]) if sel else self.params[tipo]
            if tipo == "zap":
                self._llenar_placas()
            self._cargando = True
            for k, w in ctr.items():
                poner(w, vals.get(k))
                w.setEnabled(bool(sel))
            self._cargando = False

        # ------------------------------------------------------------ placas de anclaje
        def _llenar_placas(self):
            w = self.cz.get("placa")
            if w is None or self.params is None:
                return
            w.blockSignals(True)
            w.clear()
            w.addItem("sin placa (arranque de hormigón)", "")
            for nombre in sorted(self.params["placas"]):
                t = self.params["placas"][nombre]
                w.addItem(f"{nombre}  {t['a']:.0f}×{t['b']:.0f}×{t['e']:.0f} · {int(t['n'])}Ø{int(t['d'])}", nombre)
            w.blockSignals(False)

        def tipos_placa(self):
            if self.params is None:
                return
            r = dialogo_tipos_placa(self, self.params["placas"])
            if r is None:
                return
            nuevas, renombres = r
            p = self.params

            def traducir(v):
                return renombres.get(v, "") if v else v
            p["placas"] = nuevas
            p["zap"]["placa"] = traducir(p["zap"].get("placa", ""))
            for c, d in list(p["zap_ov"].items()):
                if "placa" in d:
                    d["placa"] = traducir(d["placa"])
                    if d["placa"] == p["zap"]["placa"]:
                        del d["placa"]
                if not d:
                    del p["zap_ov"][c]
            self.recalcular()
            self.refrescar_listas()
            self._cargar_form("zap")
            self.refrescar_info()
            self.t_regen.start()

        # ------------------------------------------------------------ elegir con clic
        def activar_herramienta(self):
            app = self.app
            if self.herramienta is None:
                self.herramienta = _clase_herramienta(
                    app, self.elegido,
                    lambda: self.eliminar_elegidas("vig" if self.tabs.currentIndex() == 2 else "zap"))()
            vp, win = app.viewport, app.window
            vp.set_active_tool(self.herramienta)
            for action in getattr(win, "_tool_actions", {}).values():
                action.setChecked(False)
            label = getattr(win, "_tool_label", None)
            if label is not None:
                label.setText("Cimentación: clic en zapatas o vigas (Mayús/Ctrl añade, Esc termina)")

        def elegido(self, gid, tipo, clave, sumar):
            scene = self.vp().scene
            if gid != self.gid:
                g = por_id(scene, gid)
                if g is None:
                    return
                self.cargar(g)
            lista = self.lista_z if tipo == "zapata" else self.lista_v
            claves = self.claves_sel(lista) if sumar else set()
            if sumar and clave in claves:
                claves.discard(clave)
            else:
                claves.add(clave)
            self.tabs.setCurrentIndex(1 if tipo == "zapata" else 2)
            self.marcar(lista, claves)
            nombre = ("Z" + clave) if tipo == "zapata" else ("V" + clave)
            self.vp().flash_status(f"Cimentación: {len(claves)} elegida(s) · {nombre}", 3000)

        # ------------------------------------------------------------ pintar el panel
        def refrescar_ui(self):
            hay = self.params is not None
            self.tabs.setEnabled(hay)
            if not hay:
                self.titulo.setText("Sin cimentación: seleccione la cara o el contorno de la parcela "
                                    "y pulse «Nueva desde la selección».")
                self.lista_z.clear()
                self.lista_v.clear()
                self.tabla.setRowCount(0)
                self.cuadro.setRowCount(0)
                self.cuadro_tipos.setRowCount(0)
                self.tabla_desp.setRowCount(0)
                self.totales.setText("")
                return
            p = self.params
            self.titulo.setText(f"<b>{getattr(self, 'nombre', 'Cimentación')}</b> · parcela de "
                                f"{len(p['parcela'])} lados")
            self._cargando = True
            self.lado.setRange(1, len(p["parcela"]))
            for k, w in self.g.items():
                poner(w, p[k] + 1 if k == "lado" else p[k])
            self._cargando = False
            self.reconstruir_ejes()
            self.refrescar_listas()
            self._cargar_form("zap")
            self._cargar_form("vig")
            self.refrescar_info()

        def reconstruir_ejes(self):
            while self.rej_ejes.count():
                it = self.rej_ejes.takeAt(0)
                if it.widget() is not None:
                    it.widget().deleteLater()
            self.chk_ejes = {}
            if self.res is None:
                return
            for fila, (titulo, ejes) in enumerate((("X:", self.res["ejes_x"]), ("Y:", self.res["ejes_y"]))):
                self.rej_ejes.addWidget(QLabel(titulo), fila, 0)
                for c, e in enumerate(ejes, 1):
                    cb = QCheckBox(e["nombre"])
                    cb.setChecked(self.params["vig_ejes"].get(e["nombre"], True))
                    cb.toggled.connect(lambda on, _n=e["nombre"]: self.cambio_eje(_n, on))
                    self.rej_ejes.addWidget(cb, fila, c)
                    self.chk_ejes[e["nombre"]] = cb
            self.rej_ejes.setColumnStretch(max(len(self.res["ejes_x"]), len(self.res["ejes_y"])) + 1, 1)
            # distancias entre ejes: un campo por luz
            while self.rej_luces.count():
                it = self.rej_luces.takeAt(0)
                if it.widget() is not None:
                    it.widget().deleteLater()
            self.sp_luces = {"x": [], "y": []}
            self.luces_orig = {"x": luces_de(self.res, "x"), "y": luces_de(self.res, "y")}
            fila = 0
            for eje in ("x", "y"):
                ejes = self.res["ejes_" + eje]
                for k, s in enumerate(self.luces_orig[eje]):
                    sp = spin_m(0.3, 100.0, 2, 0.05)
                    sp.setValue(s)
                    sp.setToolTip(f"Distancia entre los ejes {ejes[k]['nombre']} y {ejes[k + 1]['nombre']}")
                    sp.valueChanged.connect(lambda _v, _e=eje: self.cambio_luz(_e))
                    lb = QLabel(f"Eje {ejes[k]['nombre']} – {ejes[k + 1]['nombre']}")
                    col = (k % 2) * 2                    # dos luces por fila: etiqueta + campo
                    self.rej_luces.addWidget(lb, fila + k // 2, col)
                    self.rej_luces.addWidget(sp, fila + k // 2, col + 1)
                    self.sp_luces[eje].append(sp)
                fila += (len(self.luces_orig[eje]) + 1) // 2

        def cambio_luz(self, eje):
            if self._cargando or self.params is None:
                return
            # las que no se han tocado conservan su valor exacto (el campo redondea al cm)
            orig = getattr(self, "luces_orig", {}).get(eje, [])
            luces = [o if k < len(orig) and abs(sp.value() - round(o, 2)) < 1e-9 else sp.value()
                     for k, (sp, o) in enumerate(zip(self.sp_luces[eje], orig + [None] * len(self.sp_luces[eje])))]
            self.luces_orig[eje] = list(luces)
            self.params["sep_" + eje] = texto_luces(luces)
            self.params["n" + eje] = len(luces) + 1
            poner(self.g["sep_" + eje], self.params["sep_" + eje])
            self.programar()

        def refrescar_listas(self):
            if self.res is None:
                return
            for lista, elems, tipo in ((self.lista_z, self.res["zapatas"], "zap"),
                                       (self.lista_v, self.res["vigas"], "vig")):
                sel = self.claves_sel(lista)
                lista.blockSignals(True)
                lista.clear()
                for e in elems:
                    if tipo == "zap":
                        z = e["z"]
                        t = (f"{e['nombre']}   {num(z['A'])}×{num(z['B'])}×{num(z['h'])}   "
                             f"{num(e['kg'], 1)} kg")
                        if abs(e["du"]) > 1e-6 or abs(e["dv"]) > 1e-6:
                            t += "   excéntrica"
                        if e.get("placa"):
                            t += f"   {e['placa']['tipo']}"
                        activa = z["activa"]
                    else:
                        w = e["v"]
                        t = (f"{e['nombre']}   {num(w['b'])}×{num(w['h'])}   L {num(e['L'])} m   "
                             f"{num(e['kg'], 1)} kg")
                        activa = w["activa"] and e["L"] > 0.01
                    if e["aviso"]:
                        t += f"   ⚠ {e['aviso']}"
                    if e["key"] in self.params[f"{tipo}_ov"]:
                        t += "   •"
                    it = QListWidgetItem(t if activa else f"{t}   (eliminada)")
                    it.setData(Qt.UserRole, e["key"])
                    if not activa:
                        it.setForeground(Qt.gray)
                    lista.addItem(it)
                    if e["key"] in sel:
                        it.setSelected(True)
                lista.blockSignals(False)

        def refrescar_info(self):
            if self.res is None:
                return
            r, m = self.res, self.res["med"]
            tot_kg = m["kg_zap"] + m["kg_vig"]
            tot_h = m["h_zap"] + m["h_vig"]
            # pestaña general
            lx = [e["pos"] for e in r["ejes_x"]]
            ly = [e["pos"] for e in r["ejes_y"]]
            luz = lambda ps: " · ".join(num(b - a) for a, b in zip(ps, ps[1:])) or "—"  # noqa: E731
            n = len(r["poly_g"])
            i = int(self.params["lado"]) % n
            a, b = r["poly_g"][i], r["poly_g"][(i + 1) % n]
            self.lado_info.setText(f"longitud {num(math.hypot(b[0] - a[0], b[1] - a[1]))} m")
            self.ejes_info.setText(f"Luces X: {luz(lx)} m<br>Luces Y: {luz(ly)} m")
            self.info_general.setText(
                f"<b>{m['n_zap']} zapatas · {m['n_vig']} vigas</b><br>"
                f"Hormigón {num(tot_h, 2)} m³ · Acero {num(tot_kg, 1)} kg"
                f" · {num(tot_kg / tot_h if tot_h else 0, 1)} kg/m³")
            # zapatas elegidas
            sel = self.claves_sel(self.lista_z)
            zs = [z for z in r["zapatas"] if z["key"] in sel and z["z"]["activa"]]
            kg = sum(z["kg"] for z in zs)
            vol = sum(z["vol"] for z in zs)
            txt = f"<b>Elegidas: {len(sel)}</b>"
            if zs:
                txt += f" · acero {num(kg, 1)} kg · hormigón {num(vol, 3)} m³"
                if len(zs) == 1:
                    z = zs[0]
                    txt += f" · {num(kg / vol if vol else 0, 1)} kg/m³<br>" + "<br>".join(
                        f"{d}: {nb}Ø{dd} L={num(L)} m → {num(nb * L * kgm(dd), 1)} kg"
                        for d, nb, dd, L in z["barras"])
                    pl = z.get("placa")
                    if pl:
                        txt += (f"<br>Placa {pl['tipo']}: {num(pl['kg_placa'], 1)} kg · "
                                f"{len(pl['pernos'])} pernos Ø{pl['pernos'][0]['d'] if pl['pernos'] else 0} "
                                f"L={num(pl['L_perno'])} m → {num(pl['kg_pernos'], 1)} kg")
                        if pl.get("aviso"):
                            txt += f" ⚠ {pl['aviso']}"
                kgp = sum(z["placa"]["kg_placa"] + z["placa"]["kg_pernos"] for z in zs if z.get("placa"))
                if kgp:
                    txt += f"<br>Placas y pernos de las elegidas: {num(kgp, 1)} kg"
            txt += (f"<br>Todas las zapatas: {num(m['kg_zap'], 1)} kg · {num(m['h_zap'], 2)} m³"
                    f" · Total cimentación {num(tot_kg, 1)} kg")
            if m.get("kg_placas"):
                txt += f" · Placas + pernos {num(m['kg_placas'] + m['kg_pernos'], 1)} kg"
            self.info_z.setText(txt)
            # vigas elegidas
            sel = self.claves_sel(self.lista_v)
            vs = [v for v in r["vigas"] if v["key"] in sel and v["v"]["activa"] and v["L"] > 0.01]
            kg = sum(v["kg"] for v in vs)
            vol = sum(v["vol"] for v in vs)
            txt = f"<b>Elegidas: {len(sel)}</b>"
            if vs:
                txt += f" · acero {num(kg, 1)} kg · hormigón {num(vol, 3)} m³"
                if len(vs) == 1:
                    vg = vs[0]
                    txt += f" · {num(kg / vol if vol else 0, 1)} kg/m³<br>" + "<br>".join(
                        f"{d}: {nb}Ø{dd} L={num(L)} m → {num(nb * L * kgm(dd), 1)} kg"
                        for d, nb, dd, L in vg["barras"])
                    if vg.get("anc_nec"):
                        norma = "EHE-08" if self.params["anclaje_norma"] else "fijo"
                        txt += ("<br>Anclaje en zapatas (" + norma + "): " + " · ".join(
                            f"{c} {num(vg['anc_nec'][c])} m" for c in ("sup", "inf", "piel")
                            if (int(vg['v']['piel_n']) if c == "piel" else int(vg['v'][f'{c}_n'])) > 0)
                            + " · solape " + " · ".join(f"{c} {num(vg['ls'][c])}" for c in ("sup", "inf")))
                    if vg["aviso"]:
                        txt += f"<br><span style='color:#c0392b'>⚠ {vg['aviso']}</span>"
            txt += (f"<br>Todas las vigas: {num(m['kg_vig'], 1)} kg · {num(m['h_vig'], 2)} m³"
                    f" · Total cimentación {num(tot_kg, 1)} kg")
            self.info_v.setText(txt)
            # mediciones
            filas = filas_medicion(r)
            self.tabla.setRowCount(len(filas))
            for k, (cap, con, ud, cant) in enumerate(filas):
                dec = 0 if ud == "ud" else (1 if ud == "kg" else 2 if ud in ("m²", "kg/m³") else 3)
                vals = [cap, con, ud, num(cant, dec)]
                for c, val in enumerate(vals):
                    it = QTableWidgetItem(val)
                    if c == 3:
                        it.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    if "TOTAL" in con:
                        fnt = it.font()
                        fnt.setBold(True)
                        it.setFont(fnt)
                    self.tabla.setItem(k, c, it)
            self.refrescar_cuadro()

        # ------------------------------------------------------------ cuadro de armado
        def refrescar_cuadro(self):
            if self.res is None:
                self.cuadro.setRowCount(0)
                self.cuadro_tipos.setRowCount(0)
                self.tabla_desp.setRowCount(0)
                self.totales.setText("")
                return
            filas, t = filas_cuadro(self.res)
            claves = [("zap", z["key"]) for z in zapatas_validas(self.res)] + \
                     [("vig", v["key"]) for v in vigas_validas(self.res)]
            self.cuadro.blockSignals(True)
            self.cuadro.setRowCount(len(filas) + 1)
            for k, (el, dim, arm, vol, kg, kgp) in enumerate(filas):
                vals = [el, dim, arm, num(vol, 3), num(kg, 1), num(kgp, 1) if kgp else ""]
                for c, val in enumerate(vals):
                    it = QTableWidgetItem(val)
                    if c >= 3:
                        it.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    if c == 0:
                        it.setData(Qt.UserRole, claves[k])
                    self.cuadro.setItem(k, c, it)
            n = len(filas)
            tot = ["TOTAL", "", "", num(sum(f[3] for f in filas), 3), num(sum(f[4] for f in filas), 1),
                   num(sum(f[5] for f in filas), 1)]
            for c, val in enumerate(tot):
                it = QTableWidgetItem(val)
                fnt = it.font()
                fnt.setBold(True)
                it.setFont(fnt)
                if c >= 3:
                    it.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                self.cuadro.setItem(n, c, it)
            self.cuadro.resizeRowsToContents()
            self.cuadro.blockSignals(False)
            txt = (f"<b>Hormigón estructural: {num(t['h_estr'], 2)} m³</b> "
                   f"(zapatas {num(t['h_zap'], 2)} · vigas {num(t['h_vig'], 2)}"
                   + (f" · arranques {num(t['h_pil'], 2)}" if t["h_pil"] else "") + ")")
            if t["h_lim"]:
                txt += f"<br>Hormigón de limpieza: {num(t['h_lim'], 2)} m³"
            txt += f"<br><b>Acero de armado {self.params['acero']}: {num(t['kg_arm'], 1)} kg</b>"
            if t["h_zap"] + t["h_vig"] > 0:
                txt += f" ({num(t['kg_arm'] / (t['h_zap'] + t['h_vig']), 1)} kg/m³)"
            pct = self.params.get("despunte", 0.0)
            if pct:
                txt += f" · con despuntes ({num(pct, 1)} %): <b>{num(t['kg_arm'] * (1 + pct / 100), 1)} kg</b>"
            if t["kg_placas"] or t["kg_pernos"]:
                txt += (f"<br><b>Placas de anclaje S275JR: {num(t['kg_placas'], 1)} kg</b>"
                        f" · pernos {num(t['kg_pernos'], 1)} kg"
                        f" · total {num(t['kg_placas'] + t['kg_pernos'], 1)} kg")
            self.totales.setText(txt)
            # zapatas tipo
            ft = filas_tipos(self.res)
            self.cuadro_tipos.setRowCount(len(ft))
            for k, fila in enumerate(ft):
                vals = list(fila[:6]) + [num(fila[6], 3), num(fila[7], 1)]
                for c, val in enumerate(vals):
                    it = QTableWidgetItem(str(val))
                    if c in (1, 6, 7):
                        it.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    self.cuadro_tipos.setItem(k, c, it)
            self.cuadro_tipos.resizeRowsToContents()
            # despiece
            fd = despiece(self.res)
            self.tabla_desp.setRowCount(len(fd))
            for k, r in enumerate(fd):
                vals = [str(r[0]), r[1], r[2], r[3], f"Ø{r[4]}", str(r[5]), num(r[6]), num(r[7], 2), num(r[8], 1)]
                for c, val in enumerate(vals):
                    it = QTableWidgetItem(val)
                    if c >= 4:
                        it.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    self.tabla_desp.setItem(k, c, it)
            por_d = {}
            for r in fd:
                por_d[r[4]] = por_d.get(r[4], 0.0) + r[8]
            tot = sum(por_d.values())
            self.info_desp.setText(
                f"<b>{len(fd)} marcas · {sum(r[5] for r in fd)} barras · {num(tot, 1)} kg</b> "
                f"(armado y pernos, sin despuntes)<br>" + " · ".join(f"Ø{d}: {num(kg, 1)} kg" for d, kg in sorted(por_d.items()))
                + "<br><span style='color:#7f8c8d'>Forma: tramos en cm («15+120+15» = patilla + recta + patilla; "
                "«□ 31×31 + 2×8» = cerco con dos ganchos). Barras de más de "
                f"{num(self.params['l_barra'], 0)} m: piezas y solape en la descripción.</span>")

        def copiar_despiece(self, sep="\t"):
            if self.res is None:
                return
            lineas = [sep.join(CABECERA_DESPIECE)]
            for r in despiece(self.res):
                lineas.append(sep.join([str(r[0]), r[1], r[2], r[3], f"Ø{r[4]}", str(r[5]),
                                        f"{r[6]:.2f}".replace(".", ","), f"{r[7]:.2f}".replace(".", ","),
                                        f"{r[8]:.1f}".replace(".", ",")]))
            if sep == "\t":
                QApplication.clipboard().setText("\n".join(lineas))
                self.vp().flash_status("Despiece copiado: péguelo en Excel.", 4000)
            return lineas

        def exportar_despiece(self):
            if self.res is None:
                return
            ruta, _f = QFileDialog.getSaveFileName(self, "Exportar despiece",
                                                   f"{getattr(self, 'nombre', 'Cimentacion')} despiece.csv", "CSV (*.csv)")
            if not ruta:
                return
            if not ruta.lower().endswith(".csv"):
                ruta += ".csv"
            with open(ruta, "w", encoding="utf-8-sig", newline="") as fh:
                fh.write("\r\n".join(self.copiar_despiece(";")) + "\r\n")
            self.vp().flash_status(f"Despiece guardado en {ruta}", 6000)

        def exportar_plano(self):
            if self.res is None:
                return
            ruta, _f = QFileDialog.getSaveFileName(self, "Exportar plano de cimentación",
                                                   f"{getattr(self, 'nombre', 'Cimentacion')}.dxf", "DXF (*.dxf)")
            if not ruta:
                return
            if not ruta.lower().endswith(".dxf"):
                ruta += ".dxf"
            g = por_id(self.vp().scene, self.gid)
            try:
                exportar_dxf(self.res, ruta, getattr(g, "xform", None) if g is not None else None,
                             getattr(self, "nombre", "Cimentación"))
            except Exception as ex:  # noqa: BLE001
                log.exception("exportar DXF")
                self.estado.setText(f"<span style='color:#c0392b'>⚠ No se pudo exportar el DXF: {ex}</span>")
                return
            self.vp().flash_status(f"Plano guardado en {ruta}", 6000)
            try:
                os.startfile(ruta)              # noqa: S606 — abre con el programa de DXF
            except Exception:  # noqa: BLE001
                pass

        def sel_cuadro(self):
            """Al elegir filas del cuadro se eligen esas zapatas / vigas en sus listas."""
            zs, vs = set(), set()
            for it in self.cuadro.selectedItems():
                if it.column() != 0:
                    it = self.cuadro.item(it.row(), 0)
                d = it.data(Qt.UserRole) if it is not None else None
                if d:
                    (zs if d[0] == "zap" else vs).add(d[1])
            if zs:
                self.marcar(self.lista_z, zs)
            if vs:
                self.marcar(self.lista_v, vs)

        def copiar_cuadro(self):
            if self.res is None:
                return
            filas, t = filas_cuadro(self.res)
            lineas = ["\t".join(CABECERA_CUADRO)]
            for el, dim, arm, vol, kg, kgp in filas:
                lineas.append("\t".join([el, dim, arm.replace("\n", " · "), f"{vol:.3f}".replace(".", ","),
                                         f"{kg:.1f}".replace(".", ","), f"{kgp:.1f}".replace(".", ",")]))
            lineas.append("\t".join(["TOTAL", "", "", f"{sum(f[3] for f in filas):.3f}".replace(".", ","),
                                     f"{sum(f[4] for f in filas):.1f}".replace(".", ","),
                                     f"{sum(f[5] for f in filas):.1f}".replace(".", ",")]))
            QApplication.clipboard().setText("\n".join(lineas))
            self.vp().flash_status("Cuadro de armado copiado: péguelo en Excel.", 4000)

        # ------------------------------------------------------------ mediciones
        def _lineas(self, sep):
            filas = filas_medicion(self.res)
            out = [sep.join(["Capítulo", "Concepto", "Ud", "Cantidad"])]
            for cap, con, ud, cant in filas:
                dec = 0 if ud == "ud" else 3
                out.append(sep.join([cap, con, ud, f"{cant:.{dec}f}".replace(".", ",")]))
            return out

        def copiar(self):
            if self.res is not None:
                QApplication.clipboard().setText("\n".join(self._lineas("\t")))
                self.vp().flash_status("Mediciones copiadas: péguelas en Excel.", 4000)

        def exportar_csv(self):
            if self.res is None:
                return
            ruta, _f = QFileDialog.getSaveFileName(self, "Exportar mediciones",
                                                   f"{getattr(self, 'nombre', 'Cimentacion')}.csv", "CSV (*.csv)")
            if not ruta:
                return
            if not ruta.lower().endswith(".csv"):
                ruta += ".csv"
            with open(ruta, "w", encoding="utf-8-sig", newline="") as fh:
                fh.write("\r\n".join(self._lineas(";")) + "\r\n")
            self.vp().flash_status(f"Mediciones guardadas en {ruta}", 6000)

    return PanelCimentacion


# =============================================================================
# 7. Registro en IngeTrazo
# =============================================================================

_ESTADO = {"panel": None, "dock": None, "dlg": None}


def _mostrar_panel(app, pestana=None):
    if _ESTADO["panel"] is None:
        _ESTADO["panel"] = _clase_panel()(app)
        try:
            try:
                _ESTADO["dock"] = app.add_panel("Cimentación", _ESTADO["panel"], panel=KEY, icon="panel_layers")
            except TypeError:
                _ESTADO["dock"] = app.add_panel("Cimentación", _ESTADO["panel"])
        except Exception:  # noqa: BLE001
            log.exception("panel de cimentación")
            _ESTADO["dock"] = None
    panel = _ESTADO["panel"]
    if _ESTADO["dock"] is not None:
        try:
            app.show_panel(_ESTADO["dock"])
        except Exception:  # noqa: BLE001
            log.exception("mostrar panel")
    else:
        from PySide6.QtWidgets import QDialog, QVBoxLayout
        if _ESTADO["dlg"] is None:
            d = QDialog(app.window)
            d.setWindowTitle("Cimentación")
            QVBoxLayout(d).addWidget(panel)
            d.resize(420, 760)
            _ESTADO["dlg"] = d
        _ESTADO["dlg"].show()
        _ESTADO["dlg"].raise_()
    panel.sondear()
    if pestana is not None:
        panel.tabs.setCurrentIndex(pestana)
    return panel


def tipo_outliner(g):
    d = (getattr(g, "ext", None) or {}).get(KEY)
    if not d:
        return None
    try:
        if d.get("cimentacion"):
            res = calcular(d.get("params"))
            m = res["med"]
            return {"type": "Cimentación", "props": [
                ("Zapatas", str(m["n_zap"])), ("Vigas", str(m["n_vig"])),
                ("Hormigón", f"{num(m['h_zap'] + m['h_vig'], 2)} m³"),
                ("Acero", f"{num(m['kg_zap'] + m['kg_vig'], 1)} kg")]}
        if d.get("zapata"):
            return {"type": "Zapata", "props": []}
        if d.get("viga"):
            return {"type": "Viga de cimentación", "props": []}
    except Exception:  # noqa: BLE001
        return None
    return None


def setup(app):
    def nueva():
        _mostrar_panel(app, 0).nueva()

    def panel():
        _mostrar_panel(app)

    def con_clic():
        _mostrar_panel(app).activar_herramienta()

    def medir():
        _mostrar_panel(app, 3)

    acciones = [("Nueva cimentación desde la parcela seleccionada", nueva,
                 "Divide la parcela (cara o contorno seleccionado) en ejes y pone zapatas y vigas."),
                ("Panel de cimentación", panel, "Ejes, zapatas, vigas, armados y pesos en tiempo real."),
                ("Elegir zapatas y vigas con clic", con_clic,
                 "Clic en zapatas o vigas del modelo para editarlas (Mayús/Ctrl añade)."),
                ("Mediciones de cimentación", medir, "Hormigón, encofrado, excavación y acero por diámetro.")]
    sub = None
    try:
        sub = app.add_menu("Cimentación")
    except Exception:  # noqa: BLE001
        sub = None
    if sub is not None:
        for texto, fn, tip in acciones:
            a = sub.addAction(texto + "…" if fn is not con_clic else texto, fn)
            try:
                a.setToolTip(tip)
            except Exception:  # noqa: BLE001
                pass
    else:
        for texto, fn, tip in acciones:
            try:
                app.add_menu_action(f"Cimentación: {texto}", fn, tip=tip)
            except Exception:  # noqa: BLE001
                log.exception("menú")

    def editar_elemento(r):
        p = _mostrar_panel(app)
        p.elegido(r[0], r[1], r[2], False)

    def contexto(menu, selection):
        from PySide6.QtCore import QTimer
        r = None
        try:
            r = elemento_bajo_cursor(app.viewport)
        except Exception:  # noqa: BLE001
            log.exception("zapata o viga bajo el ratón")
        if r is not None:
            nombre = ("zapata Z" if r[1] == "zapata" else "viga V") + r[2]
            tipo = "zap" if r[1] == "zapata" else "vig"
            menu.addSeparator()
            menu.addAction(f"Editar {nombre}…", lambda *_a, _r=r: QTimer.singleShot(0, lambda: editar_elemento(_r)))
            menu.addAction(f"Eliminar {nombre}",
                           lambda *_a, _r=r, _t=tipo: QTimer.singleShot(0, lambda: eliminar(app.viewport, _r[0], _t, {_r[2]})))
            return
        try:
            if not any(es_cimentacion(e) for e in list(selection or [])):
                return
        except Exception:  # noqa: BLE001
            return
        menu.addSeparator()
        menu.addAction("Cimentación: abrir panel…", lambda *_a: QTimer.singleShot(0, panel))

    # cotas de ejes editadas en el modelo → recolocar los ejes
    try:
        from PySide6.QtCore import QTimer
        t = QTimer(app.window)
        t.setInterval(800)

        def vigilar():
            try:
                if not revisar_cotas(app.viewport):
                    revisar_borrados(app.viewport)
            except Exception:  # noqa: BLE001
                log.exception("revisar cotas y borrados")
        t.timeout.connect(vigilar)
        t.start()
        _ESTADO["t_cotas"] = t
    except Exception:  # noqa: BLE001
        log.exception("vigilar cotas")

    try:
        app.add_context_menu(contexto)
    except Exception:  # noqa: BLE001
        pass
    try:
        app.add_outliner_kind(tipo_outliner)
    except Exception:  # noqa: BLE001
        pass
