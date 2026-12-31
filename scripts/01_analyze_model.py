
import bpy
import os

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

MODEL = os.path.join(
    ROOT, "models", "xuan_tian_original.glb"
)

REPORT = os.path.join(
    ROOT, "reports", "model_analysis.txt"
)

os.makedirs(os.path.dirname(REPORT), exist_ok=True)

if not os.path.exists(MODEL):
    raise FileNotFoundError(
        "Model xuan_tian_original.glb belum ditemukan!"
    )

# Bersihkan scene Blender
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

# Import model GLB
bpy.ops.import_scene.gltf(filepath=MODEL)

meshes = [
    obj for obj in bpy.context.scene.objects
    if obj.type == "MESH"
]

lines = [
    "XUAN TIAN 3D MODEL ANALYSIS",
    "===========================",
    f"Jumlah mesh: {len(meshes)}"
]

for obj in meshes:
    lines.extend([
        "",
        f"Nama: {obj.name}",
        f"Vertices: {len(obj.data.vertices)}",
        f"Polygons: {len(obj.data.polygons)}",
        f"Material slots: {len(obj.material_slots)}",
        f"Dimensi: {tuple(round(v, 4) for v in obj.dimensions)}"
    ])

with open(REPORT, "w", encoding="utf-8") as file:
    file.write("\n".join(lines))

print("\n".join(lines))
print("Analisis selesai.")
