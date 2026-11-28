# Batterie-Ständer: 2x 9V-Block + 4x AA, stehend
from manifold3d import Manifold, CrossSection
import trimesh, numpy as np

T = 0.7                       # Spiel
V9 = (26.5 + T, 17.5 + T)     # 9V-Block Grundfläche
AA_D = 14.5 + T               # AA-Durchmesser
WALL, GAP = 4.0, 3.0          # Außenwand / Steg
FLOOR, DEPTH = 3.0, 25.0      # Boden / Taschentiefe
CH = 1.0                      # Einführfase oben
R = 4.0                       # Eckenradius

W = 4*AA_D + 3*GAP + 2*WALL
D = V9[1] + AA_D + GAP + 2*WALL
H = FLOOR + DEPTH

base = CrossSection.square((W-2*R, D-2*R), center=True).offset(R, join_type=1, circular_segments=64)
body = base.extrude(H)

cuts = []
# 9V-Taschen (vorne)
y9 = -D/2 + WALL + V9[1]/2
for sx in (-1, 1):
    x = sx * (V9[0]/2 + GAP/2 + 2)
    p = Manifold.cube((V9[0], V9[1], DEPTH+1), center=True).translate((x, y9, FLOOR + (DEPTH+1)/2))
    f = CrossSection.square(V9, center=True).extrude(CH+0.01, scale_top=((V9[0]+2*CH)/V9[0], (V9[1]+2*CH)/V9[1])).translate((x, y9, H-CH))
    cuts += [p, f]
# AA-Löcher (hinten)
yaa = D/2 - WALL - AA_D/2
for i in range(4):
    x = -W/2 + WALL + AA_D/2 + i*(AA_D+GAP)
    cuts.append(Manifold.cylinder(DEPTH+1, AA_D/2, AA_D/2, 96).translate((x, yaa, FLOOR)))
    cuts.append(Manifold.cylinder(CH+0.01, AA_D/2, AA_D/2+CH, 96).translate((x, yaa, H-CH)))

for c in cuts:
    body = body - c

m = body.to_mesh()
tm = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts)
print("watertight:", tm.is_watertight, "Maße:", np.round(tm.extents, 1), "Volumen cm3:", round(tm.volume/1000, 1))
tm.export("batteriehalter_2x9V_4xAA.stl")
