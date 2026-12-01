#!/usr/bin/env python3
"""
Tags numeradas 1-100 para impressao 3D.

Formato: triangulo equilatero com as pontas arredondadas, ponta para baixo,
um furo em cada ponta de cima, numero em relevo no centro.

  python3 gera-tags.py                 # 20 mm (padrao)
  python3 gera-tags.py --largura 27    # tamanho exato da moeda de R$ 1

Saida em stl/:
  tag-001.stl ... tag-100.stl   uma por arquivo
  mesa-1a100.stl                as 100 numa mesa so (grade 10 x 10)
  preview.png                   vista de cima de algumas tags
"""
import argparse
import math
import os

import numpy as np
import trimesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

ap = argparse.ArgumentParser()
ap.add_argument("--largura", type=float, default=20.0, help="largura total (mm)")
ap.add_argument("--raio", type=float, default=None, help="raio das pontas (mm)")
ap.add_argument("--furo", type=float, default=2.5, help="diametro dos furos (mm)")
ap.add_argument("--espessura", type=float, default=2.4, help="espessura da base (mm)")
ap.add_argument("--relevo", type=float, default=0.6, help="altura do numero (mm)")
ap.add_argument("--margem", type=float, default=0.9, help="folga numero/borda (mm)")
ap.add_argument("--de", type=int, default=1)
ap.add_argument("--ate", type=int, default=100)
ap.add_argument("--saida", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl"))
a = ap.parse_args()

W = a.largura
R = a.raio if a.raio is not None else W * 0.175          # 3,5 mm em 20 mm
s = W - 2 * R                                            # lado do triangulo "nucleo"
h = s * math.sqrt(3) / 2
# nucleo com ponta para baixo; as pontas de cima ficam em y = 0
nucleo = Polygon([(-s / 2, 0), (s / 2, 0), (0, -h)])
contorno = nucleo.buffer(R, resolution=48)               # pontas com raio R
furos = [Point(-s / 2, 0).buffer(a.furo / 2, resolution=32),
         Point(s / 2, 0).buffer(a.furo / 2, resolution=32)]
base2d = contorno.difference(unary_union(furos))
# area onde o numero pode ficar: dentro da borda e longe dos furos
livre = contorno.buffer(-a.margem).difference(
    unary_union([f.buffer(a.margem) for f in furos]))


def texto(n):
    """Contorno 2D do numero, altura de 1 unidade (cap height), centrado."""
    tp = TextPath((0, 0), str(n), size=1.0, prop=FontProperties(fname=FONTE))
    aneis = [Polygon(p) for p in tp.to_polygons() if len(p) >= 3]
    aneis = [p if p.is_valid else p.buffer(0) for p in aneis]
    # regra par/impar: anel dentro de numero impar de outros = buraco
    geo = None
    for p in sorted(aneis, key=lambda p: -p.area):
        dentro = sum(1 for q in aneis if q is not p and q.area > p.area and q.contains(p))
        geo = p if geo is None else (geo.difference(p) if dentro % 2 else geo.union(p))
    minx, miny, maxx, maxy = geo.bounds
    return affinity.translate(geo, -(minx + maxx) / 2, -(miny + maxy) / 2)


numeros = list(range(a.de, a.ate + 1))
glifos = {n: texto(n) for n in numeros}

# uma altura de numero so para todos (fica uniforme): a maior que faz o pior
# caso caber, procurando tambem a melhor altura vertical do centro
cy0 = -h / 3
melhor = (0, cy0)
for cy in np.linspace(cy0 + 1.0, cy0 - 1.0, 21):
    lo, hi = 0.5, W
    for _ in range(30):
        m = (lo + hi) / 2
        ok = all(livre.contains(affinity.translate(affinity.scale(g, m, m, origin=(0, 0)), 0, cy))
                 for g in glifos.values())
        lo, hi = (m, hi) if ok else (lo, m)
    if lo > melhor[0]:
        melhor = (lo, cy)
escala, cy = melhor


def extrudar(geo, altura, z0=0.0):
    polys = list(geo.geoms) if geo.geom_type == "MultiPolygon" else [geo]
    ms = [trimesh.creation.extrude_polygon(p, altura) for p in polys]
    m = trimesh.util.concatenate(ms)
    m.apply_translation((0, 0, z0))
    return m


base = extrudar(base2d, a.espessura)


def tag(n):
    g = affinity.translate(affinity.scale(glifos[n], escala, escala, origin=(0, 0)), 0, cy)
    rel = extrudar(g, a.relevo + 0.01, a.espessura - 0.01)
    m = trimesh.boolean.union([base, rel], engine="manifold")
    return m, g


os.makedirs(a.saida, exist_ok=True)
mesa, prev = [], []
passo = W + 3
cols = 10
for i, n in enumerate(numeros):
    m, g = tag(n)
    assert m.is_watertight, n
    m.export(os.path.join(a.saida, f"tag-{n:03d}.stl"))
    c = m.copy()
    c.apply_translation(((i % cols) * passo, -(i // cols) * (h + 2 * R + 3), 0))
    mesa.append(c)
    if n in (1, 7, 42, 88, 100):
        prev.append((n, g))
trimesh.util.concatenate(mesa).export(os.path.join(a.saida, f"mesa-{a.de}a{a.ate}.stl"))

# preview
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, axs = plt.subplots(1, len(prev), figsize=(3 * len(prev), 3.2))
for ax, (n, g) in zip(np.atleast_1d(axs), prev):
    for geo, cor in ((base2d, "#d9d9d9"), (g, "#1f4e79")):
        for p in (geo.geoms if geo.geom_type == "MultiPolygon" else [geo]):
            ax.fill(*p.exterior.xy, color=cor)
            for it in p.interiors:
                ax.fill(*it.xy, color="#d9d9d9" if cor != "#d9d9d9" else "white")
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(f"{n}")
fig.suptitle(f"Tag {W:g} mm  |  numero {escala * 0.73:.1f} mm de altura  |  furos {a.furo:g} mm")
fig.savefig(os.path.join(a.saida, "preview.png"), dpi=150, bbox_inches="tight")

b = base.bounds
print(f"largura {b[1][0]-b[0][0]:.2f} mm x altura {b[1][1]-b[0][1]:.2f} mm x "
      f"espessura {a.espessura + a.relevo:.2f} mm")
print(f"raio das pontas {R:.2f} mm, furos {a.furo} mm, parede no furo {R - a.furo/2:.2f} mm")
print(f"altura dos digitos ~{escala * 0.73:.2f} mm, centro em y={cy:.2f}")
print(f"{len(numeros)} tags em {a.saida}")
